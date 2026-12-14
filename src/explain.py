"""Açıklanabilirlik yöntemleri: doğrusal SHAP, tam Shapley doğrulaması ve LIME."""
import itertools
from math import factorial

import numpy as np
import pandas as pd
import shap
from lime.lime_tabular import LimeTabularExplainer

from . import config as C


def linear_shap(model, X: pd.DataFrame, background: pd.DataFrame) -> shap.Explanation:
    """Lojistik regresyon için kapalı formdaki SHAP değerleri (log-odds ölçeğinde).

    Değişkenler bağımsız kabul edildiğinde f(x) = alfa + sum beta_j z_j için
        phi_i(x) = beta_i * (z_i - E[z_i]),   phi_0 = E[f(z)]
    olur; burada z, WoE dönüşümü uygulanmış değişken vektörüdür.
    """
    Z, Zb = model.woe.transform(X), model.woe.transform(background)
    beta = model.lr.coef_[0]
    mu = Zb.mean().values
    phi = (Z.values - mu) * beta
    base = float(model.lr.intercept_[0] + beta @ mu)
    return shap.Explanation(values=phi, base_values=np.full(len(X), base),
                            data=X.values, feature_names=list(X.columns))


def shap_library_check(model, X, background):
    """shap.LinearExplainer ile kapalı form sonucunun karşılaştırılması."""
    Z, Zb = model.woe.transform(X), model.woe.transform(background)
    ex = shap.LinearExplainer(model.lr, shap.maskers.Independent(Zb, max_samples=len(Zb)))
    return ex.shap_values(Z), float(np.ravel(ex.expected_value)[0])


def exact_shapley(model, x: pd.DataFrame, background: pd.DataFrame):
    """Shapley formülünün tüm 2^M koalisyon üzerinden doğrudan hesabı.

    v(S) = E_b[ f(x_S, b_{S̄}) ]  (girişimsel / interventional değer fonksiyonu)
    phi_i = sum_{S ⊆ N\\{i}} |S|!(M-|S|-1)!/M! [v(S ∪ {i}) - v(S)]
    """
    feats = list(x.columns); M = len(feats)
    bg = background.reset_index(drop=True)
    cache = {}
    for r in range(M + 1):
        for S in itertools.combinations(range(M), r):
            Zb = bg.copy()
            for j in S:
                Zb.iloc[:, j] = x.iloc[0, j]
            cache[S] = float(model.decision_function(Zb).mean())
    phi = np.zeros(M)
    for i in range(M):
        rest = [j for j in range(M) if j != i]
        for r in range(M):
            w = factorial(r) * factorial(M - r - 1) / factorial(M)
            for S in itertools.combinations(rest, r):
                phi[i] += w * (cache[tuple(sorted(S + (i,)))] - cache[S])
    return phi, cache[()], cache[tuple(range(M))], len(cache)


def lime_explain(model, X_train: pd.DataFrame, x: pd.DataFrame, seed=C.SEED, num_samples=5000):
    ex = LimeTabularExplainer(X_train.values, feature_names=list(X_train.columns),
                              class_names=["Ödeyen", "Temerrüt"], mode="classification",
                              discretize_continuous=True, random_state=seed)
    return ex.explain_instance(x.values[0], model.predict_proba,
                               num_features=X_train.shape[1], num_samples=num_samples)


def lime_stability(model, X_train, x, n_runs=10, k=5):
    """Farklı tohum değerleriyle LIME'ın ilk k değişkeninin ne kadar değiştiği (Jaccard)."""
    runs = [dict(lime_explain(model, X_train, x, seed=s).as_list()) for s in range(n_runs)]
    top = [set(sorted(r, key=lambda t: -abs(r[t]))[:k]) for r in runs]
    jac = [len(a & b) / len(a | b) for a, b in itertools.combinations(top, 2)]
    keys = sorted(set().union(*runs))
    W = np.array([[r.get(t, 0.0) for t in keys] for r in runs])
    return {"jaccard_ort": float(np.mean(jac)), "jaccard_min": float(np.min(jac)),
            "agirlik_std_maks": float(W.std(0).max())}
