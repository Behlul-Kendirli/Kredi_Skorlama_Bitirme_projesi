"""Lojistik regresyon modelleri, başarım ölçütleri ve kredi skor kartı."""
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (brier_score_loss, confusion_matrix, roc_auc_score, roc_curve)
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler

from . import config as C
from .woe import WoETransformer

C_GRID = [0.001, 0.01, 0.1, 1.0, 10.0]
LOG_COLS = ["Aylık gelir", "Borç oranı"]


def _log_tf(X: pd.DataFrame) -> pd.DataFrame:
    X = X.copy()
    for c in LOG_COLS:
        X[c] = np.log1p(X[c])
    return X


def select_C(X, y, make):
    """5 katlı çapraz doğrulama ile düzenlileştirme katsayısı seçimi."""
    cv = StratifiedKFold(5, shuffle=True, random_state=C.SEED)
    scores = {c: float(cross_val_score(make(c), X, y, cv=cv, scoring="roc_auc").mean()) for c in C_GRID}
    return max(scores, key=scores.get), scores


def make_raw_lr(c):
    return make_pipeline(FunctionTransformer(_log_tf), StandardScaler(),
                         LogisticRegression(C=c, max_iter=5000))


def make_woe_lr(c):
    return LogisticRegression(C=c, max_iter=5000)


class WoELogit:
    """Ham veriyi alıp WoE dönüşümü + lojistik regresyon uygulayan tam model."""

    def __init__(self, c=1.0):
        self.c = c

    def fit(self, X, y):
        self.woe = WoETransformer().fit(X, y)
        self.lr = make_woe_lr(self.c).fit(self.woe.transform(X), y)
        self.features_ = list(X.columns)
        return self

    def decision_function(self, X):
        return self.lr.decision_function(self.woe.transform(X))

    def predict_proba(self, X):
        if not isinstance(X, pd.DataFrame):
            X = pd.DataFrame(X, columns=self.features_)
        return self.lr.predict_proba(self.woe.transform(X))


def ks_stat(y, p):
    return float(ks_2samp(p[y == 1], p[y == 0]).statistic)


def evaluate(y, p) -> dict:
    auc = roc_auc_score(y, p)
    fpr, tpr, thr = roc_curve(y, p)
    j = int(np.argmax(tpr - fpr))            # Youden J istatistiği
    th = float(thr[j])
    tn, fp, fn, tp = confusion_matrix(y, (p >= th).astype(int)).ravel()
    return {"AUC": auc, "Gini": 2 * auc - 1, "KS": ks_stat(y, p), "Brier": brier_score_loss(y, p),
            "esik": th, "duyarlilik": tp / (tp + fn), "ozgulluk": tn / (tn + fp),
            "kesinlik": tp / (tp + fp), "TN": int(tn), "FP": int(fp), "FN": int(fn), "TP": int(tp)}


class Scorecard:
    """Skor = ofset - faktör * logit(p_kötü);  faktör = PDO / ln 2,
    ofset = taban_skor - faktör * ln(taban_oran).
    Lojistik model doğrusal olduğu için skor değişkenlere göre puanlara ayrışır:
        puan_i = -faktör * beta_i * WoE_i + (ofset - faktör * alfa) / n
    """

    def __init__(self, model: WoELogit):
        self.m = model
        self.factor = C.PDO / np.log(2)
        self.offset = C.BASE_SCORE - self.factor * np.log(C.BASE_ODDS)
        self.beta = dict(zip(model.features_, model.lr.coef_[0]))
        self.alpha = float(model.lr.intercept_[0])
        self.n = len(model.features_)

    def score(self, X):
        return self.offset - self.factor * self.m.decision_function(X)

    def points(self, X) -> pd.DataFrame:
        W = self.m.woe.transform(X)
        base = (self.offset - self.factor * self.alpha) / self.n
        return pd.DataFrame({c: -self.factor * self.beta[c] * W[c] + base for c in self.m.features_}, index=X.index)

    def table(self) -> pd.DataFrame:
        rows = []
        base = (self.offset - self.factor * self.alpha) / self.n
        for c in self.m.features_:
            t = self.m.woe.tables_[c]
            for _, r in t.iterrows():
                rows.append({"değişken": c, "alt": r["alt"], "üst": r["üst"], "WoE": r["WoE"],
                             "puan": -self.factor * self.beta[c] * r["WoE"] + base})
        return pd.DataFrame(rows)

    def reason_codes(self, x: pd.DataFrame, k: int = 3):
        """Her değişkende alınabilecek en yüksek puana göre kaybedilen puan (ret gerekçesi)."""
        tab = self.table(); pts = self.points(x).iloc[0]
        lost = {c: float(tab.loc[tab["değişken"] == c, "puan"].max() - pts[c]) for c in pts.index}
        return sorted(lost.items(), key=lambda t: -t[1])[:k]
