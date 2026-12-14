# Veri

`cs-training.csv` — Kaggle **Give Me Some Credit** yarışmasının (2011) eğitim dosyası.

* Asıl kaynak: https://www.kaggle.com/c/GiveMeSomeCredit/data (indirmek için Kaggle hesabı gerekir)
* `python main.py` dosyayı bulamazsa açık bir GitHub aynasından otomatik indirir
  (`src/config.py` içindeki `DATA_URL`).

Yarışmanın `cs-test.csv` dosyasında hedef değişken (SeriousDlqin2yrs) **boştur**, bu yüzden
model başarımı ölçmek için kullanılamaz. Bu projede `cs-training.csv` %70 eğitim / %30 test
olarak katmanlı (stratified) biçimde bölünmüştür (`random_state = 42`).
