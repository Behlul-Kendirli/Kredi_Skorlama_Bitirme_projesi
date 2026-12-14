"""Proje genelinde kullanılan sabitler."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
RAW_CSV = DATA_DIR / "cs-training.csv"
RESULTS_DIR = ROOT / "results"
FIG_DIR = RESULTS_DIR / "figures"

SEED = 42
TEST_SIZE = 0.30

# Veri setinin aynası (Kaggle "Give Me Some Credit" yarışmasının cs-training.csv dosyası).
# Asıl kaynak: https://www.kaggle.com/c/GiveMeSomeCredit/data (Kaggle hesabı gerekir)
DATA_URL = ("https://raw.githubusercontent.com/jalajthanaki/"
            "credit-risk-modelling/master/data/cs-training.csv")

TARGET = "SeriousDlqin2yrs"

# Özgün sütun adı -> tezde kullanılan Türkçe ad
COLUMN_NAMES = {
    "RevolvingUtilizationOfUnsecuredLines": "Kredi kullanım oranı",
    "age": "Yaş",
    "NumberOfTime30-59DaysPastDueNotWorse": "30-59 gün gecikme",
    "DebtRatio": "Borç oranı",
    "MonthlyIncome": "Aylık gelir",
    "NumberOfOpenCreditLinesAndLoans": "Açık kredi sayısı",
    "NumberOfTimes90DaysLate": "90+ gün gecikme",
    "NumberRealEstateLoansOrLines": "Gayrimenkul kredisi",
    "NumberOfTime60-89DaysPastDueNotWorse": "60-89 gün gecikme",
    "NumberOfDependents": "Bakmakla yükümlü kişi",
}
MISSING_FLAG = "Gelir bilgisi yok"

# Kredi kartı (scorecard) ölçekleme parametreleri
PDO = 20      # oranın iki katına çıktığı puan farkı
BASE_SCORE = 600
BASE_ODDS = 50  # 600 puanda iyi/kötü oranı 50:1
