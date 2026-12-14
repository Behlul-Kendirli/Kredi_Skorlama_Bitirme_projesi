"""Kanıt ağırlığı (Weight of Evidence, WoE) dönüşümü ve bilgi değeri (IV).

Bir değişkenin k. aralığı için
    WoE_k = ln( (g_k / G) / (b_k / B) )
    IV    = sum_k ( g_k/G - b_k/B ) * WoE_k
burada g_k, b_k aralıktaki iyi (y=0) ve kötü (y=1) müşteri sayıları,
G, B ise toplam iyi ve kötü sayılarıdır.
"""
import numpy as np
import pandas as pd

DISCRETE_BINS = {
    "30-59 gün gecikme": [-np.inf, 0, 1, 2, np.inf],
    "60-89 gün gecikme": [-np.inf, 0, 1, np.inf],
    "90+ gün gecikme": [-np.inf, 0, 1, np.inf],
    "Gayrimenkul kredisi": [-np.inf, 0, 1, 2, np.inf],
    "Bakmakla yükümlü kişi": [-np.inf, 0, 1, 2, np.inf],
    "Gelir bilgisi yok": [-np.inf, 0, np.inf],
}


class WoETransformer:
    def __init__(self, n_quantiles: int = 10, smoothing: float = 0.5):
        self.n_quantiles = n_quantiles
        self.smoothing = smoothing  # boş aralıkta ln(0) oluşmasını önler

    def _edges(self, name, s):
        if name in DISCRETE_BINS:
            return list(DISCRETE_BINS[name])
        q = np.unique(np.quantile(s, np.linspace(0, 1, self.n_quantiles + 1)))
        q[0], q[-1] = -np.inf, np.inf
        return list(q)

    def fit(self, X: pd.DataFrame, y):
        y = np.asarray(y)
        self.features_ = list(X.columns)
        self.edges_, self.tables_, self.iv_ = {}, {}, {}
        for c in self.features_:
            edges = self._edges(c, X[c].values)
            codes = pd.cut(X[c], edges).cat.codes.values
            k = len(edges) - 1
            good = np.bincount(codes[y == 0], minlength=k) + self.smoothing
            bad = np.bincount(codes[y == 1], minlength=k) + self.smoothing
            dg, db = good / good.sum(), bad / bad.sum()
            woe = np.log(dg / db)
            self.edges_[c] = edges
            self.iv_[c] = float(((dg - db) * woe).sum())
            self.tables_[c] = pd.DataFrame({
                "alt": edges[:-1], "üst": edges[1:],
                "n": (good + bad - 2 * self.smoothing).astype(int),
                "temerrüt_oranı": (bad - self.smoothing) / (good + bad - 2 * self.smoothing),
                "WoE": woe})
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        out = {}
        for c in self.features_:
            codes = pd.cut(X[c], self.edges_[c]).cat.codes.values
            out[c] = self.tables_[c]["WoE"].values[codes]
        return pd.DataFrame(out, index=X.index)

    def fit_transform(self, X, y):
        return self.fit(X, y).transform(X)
