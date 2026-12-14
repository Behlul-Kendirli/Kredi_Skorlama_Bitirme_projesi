# Açıklanabilir Yapay Zekâ ile Kredi Skorlama Modeli

Yıldız Teknik Üniversitesi, Matematik Mühendisliği Bölümü, Bitirme Çalışması.

Lojistik regresyona dayalı bir kredi skor kartı kurulmuş ve modelin kararları
SHAP (Shapley değerleri), LIME ve kısmi bağımlılık grafikleriyle açıklanmıştır.

## Kurulum ve çalıştırma

```bash
pip install -r requirements.txt
python main.py
```

Çalıştırma yaklaşık 30 saniye sürer. Bütün sayısal sonuçlar `results/sonuclar.json` dosyasına,
şekiller `results/figures/` klasörüne, skor kartı ise `results/skor_karti.csv` dosyasına yazılır.

## Yapı

| Dosya | İçerik |
|---|---|
| `src/config.py` | Sabitler, sütun adları, skor kartı parametreleri |
| `src/data.py` | Veri indirme, kalite kontrolü, eğitim/test bölmesi, ön işleme |
| `src/woe.py` | Kanıt ağırlığı (WoE) dönüşümü ve bilgi değeri (IV) |
| `src/model.py` | Lojistik regresyon modelleri, AUC/Gini/KS/Brier, skor kartı ve ret gerekçeleri |
| `src/explain.py` | Kapalı formda doğrusal SHAP, 2^M koalisyonla tam Shapley doğrulaması, LIME |
| `src/plots.py` | Tezdeki şekiller |
| `main.py` | Bütün adımları sırayla çalıştırır |

## Veri

Kaggle *Give Me Some Credit* (150.000 başvuru, 10 açıklayıcı değişken). Ayrıntılar `data/README.md` dosyasında.

## Özet sonuçlar (test kümesi, 45.000 başvuru)

| Model | AUC | Gini | KS | Brier |
|---|---|---|---|---|
| Ham değişkenli LR | 0.845 | 0.691 | 0.526 | 0.0518 |
| WoE-LR (skor kartı) | 0.858 | 0.715 | 0.563 | 0.0502 |

## Tez metni

`tez/` klasöründe tezin Word dosyası (`Bitirme_Tezi_Kredi_Skorlama_XAI.docx`) ve kaynağı bulunur.
Metin `tez/tez.md` dosyasında yazılmıştır; Word dosyası YTÜ DD-050 biçim kurallarına göre şöyle üretilir
(pandoc ve LibreOffice gerekir):

```bash
cd tez && python make_ref.py && python build.py
```
