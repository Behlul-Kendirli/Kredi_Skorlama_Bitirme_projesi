"""Veri indirme, temizleme, bölme ve ön işleme adımları."""
import urllib.request

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from . import config as C

COUNT_COLS = ["30-59 gün gecikme", "60-89 gün gecikme", "90+ gün gecikme"]


def download(force: bool = False) -> None:
    """cs-training.csv dosyasını indirir (yoksa)."""
    C.DATA_DIR.mkdir(exist_ok=True)
    if C.RAW_CSV.exists() and not force:
        return
    print(f"İndiriliyor: {C.DATA_URL}")
    urllib.request.urlretrieve(C.DATA_URL, C.RAW_CSV)


def load_raw() -> pd.DataFrame:
    download()
    df = pd.read_csv(C.RAW_CSV, index_col=0)
    return df.rename(columns=C.COLUMN_NAMES).rename(columns={C.TARGET: "y"})


def data_quality(df: pd.DataFrame) -> dict:
    """Ham verideki eksik ve aykırı değer sayıları."""
    late = df["90+ gün gecikme"]
    return {
        "n_raw": len(df),
        "default_rate": float(df["y"].mean()),
        "missing_income": int(df["Aylık gelir"].isna().sum()),
        "missing_dependents": int(df["Bakmakla yükümlü kişi"].isna().sum()),
        "n_age_zero": int((df["Yaş"] == 0).sum()),
        "n_code_96_98": int((late >= 96).sum()),
        "default_rate_code_96_98": float(df.loc[late >= 96, "y"].mean()),
        "n_util_gt1": int((df["Kredi kullanım oranı"] > 1).sum()),
        "n_duplicates": int(df.duplicated().sum()),
    }


def split(df: pd.DataFrame):
    df = df[df["Yaş"] > 0].copy()          # yaşı 0 olan hatalı kayıt
    y = df.pop("y").values
    return train_test_split(df, y, test_size=C.TEST_SIZE, stratify=y, random_state=C.SEED)


class Preprocessor:
    """Eğitim kümesinden öğrenilen değerlerle eksik/aykırı değer düzeltmesi.

    * Aylık gelir eksikse medyan atanır ve 'Gelir bilgisi yok' göstergesi eklenir.
    * Bakmakla yükümlü kişi eksikse 0 atanır.
    * Kredi kullanım oranı, borç oranı ve gelir %99'luk dilimde kırpılır.
    * Gecikme sayılarındaki 96/98 kodları 'özel kod' olarak 10'a çekilir; böylece
      en yüksek gecikme grubunda kalırlar ama ölçeği bozmazlar.
    """

    def fit(self, X: pd.DataFrame):
        self.income_median_ = float(X["Aylık gelir"].median())
        self.caps_ = {c: float(X[c].quantile(0.99))
                      for c in ["Kredi kullanım oranı", "Borç oranı", "Aylık gelir"]}
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        X = X.copy()
        X[C.MISSING_FLAG] = X["Aylık gelir"].isna().astype(int)
        X["Aylık gelir"] = X["Aylık gelir"].fillna(self.income_median_)
        X["Bakmakla yükümlü kişi"] = X["Bakmakla yükümlü kişi"].fillna(0)
        for c, cap in self.caps_.items():
            X[c] = X[c].clip(upper=cap)
        for c in COUNT_COLS:
            X[c] = X[c].where(X[c] < 96, 10)
        return X

    def fit_transform(self, X):
        return self.fit(X).transform(X)
