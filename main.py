"""Tüm deneyleri çalıştırır; sonuçları results/ klasörüne yazar.

Kullanım:  python main.py
"""
import json
import time

import numpy as np
import pandas as pd

from src import config as C
from src import data, explain, plots
from src.model import Scorecard, WoELogit, evaluate, make_raw_lr, make_woe_lr, select_C
from src.woe import WoETransformer


def main():
    C.RESULTS_DIR.mkdir(exist_ok=True)
    R = {}

    # 1) Veri
    raw = data.load_raw()
    R["veri_kalitesi"] = data.data_quality(raw)
    X_tr, X_te, y_tr, y_te = data.split(raw)
    pre = data.Preprocessor().fit(X_tr)
    X_tr, X_te = pre.transform(X_tr), pre.transform(X_te)
    R["n_egitim"], R["n_test"] = len(X_tr), len(X_te)
    R["temerrut_egitim"], R["temerrut_test"] = float(y_tr.mean()), float(y_te.mean())
    R["on_isleme"] = {"gelir_medyan": pre.income_median_, "kirpma": pre.caps_}
    desc = X_tr.describe().T[["mean", "std", "50%", "min", "max"]]
    desc.columns = ["Ortalama", "Std. sapma", "Medyan", "Min", "Maks"]
    desc.round(3).to_csv(C.RESULTS_DIR / "tanimlayici_istatistik.csv")

    # 2) WoE ve IV
    woe = WoETransformer().fit(X_tr, y_tr)
    R["IV"] = dict(sorted(woe.iv_.items(), key=lambda t: -t[1]))
    plots.iv_bar(woe.iv_)
    plots.woe_bar(woe.tables_["Kredi kullanım oranı"])
    R["woe_kullanim"] = woe.tables_["Kredi kullanım oranı"].round(4).to_dict(orient="records")
    R["woe_90"] = woe.tables_["90+ gün gecikme"].round(4).to_dict(orient="records")

    # 3) Modeller
    t0 = time.time()
    c_raw, cv_raw = select_C(X_tr, y_tr, make_raw_lr)
    raw_lr = make_raw_lr(c_raw).fit(X_tr, y_tr)
    c_woe, cv_woe = select_C(woe.transform(X_tr), y_tr, make_woe_lr)
    # Değişken seçimi: IV < 0.02 olanlar ve işareti beklenenin tersi (β > 0) çıkanlar elenir.
    full = WoELogit(c_woe).fit(X_tr, y_tr)
    R["katsayi_woe_tum"] = dict(zip(X_tr.columns, full.lr.coef_[0].round(4).tolist()))
    Wt = woe.transform(X_tr)
    R["woe_korelasyon_acik_kredi"] = Wt.corr()["Açık kredi sayısı"].round(3).to_dict()
    R["woe_korelasyon_gelir_yok"] = Wt.corr()["Gelir bilgisi yok"].round(3).to_dict()
    feats = [c for c in X_tr.columns if woe.iv_[c] >= 0.02]
    elenen = [(c, "IV < 0.02") for c in X_tr.columns if c not in feats]
    while True:
        m = WoELogit(c_woe).fit(X_tr[feats], y_tr)
        b = pd.Series(m.lr.coef_[0], index=feats)
        if b.max() <= 0:
            break
        elenen.append((b.idxmax(), f"ters işaret (β = {b.max():.3f})")); feats.remove(b.idxmax())
    R["elenen_degiskenler"] = elenen; R["secilen_degiskenler"] = feats
    p_full = full.predict_proba(X_te)[:, 1]
    woe_lr = m
    X_tr_all, X_te_all = X_tr, X_te
    R["egitim_suresi_sn"] = time.time() - t0
    R["cv_auc"] = {"ham": cv_raw, "woe": cv_woe, "C_ham": c_raw, "C_woe": c_woe}

    p_raw, p_woe = raw_lr.predict_proba(X_te)[:, 1], woe_lr.predict_proba(X_te[feats])[:, 1]
    R["basarim"] = {"Ham değişkenli LR": evaluate(y_te, p_raw), "WoE-LR (tüm değişkenler)": evaluate(y_te, p_full),
                    "WoE-LR (skor kartı)": evaluate(y_te, p_woe)}
    R["basarim_egitim"] = {"Ham değişkenli LR": evaluate(y_tr, raw_lr.predict_proba(X_tr)[:, 1]),
                           "WoE-LR (skor kartı)": evaluate(y_tr, woe_lr.predict_proba(X_tr[feats])[:, 1])}
    curves = {"Ham değişkenli LR": (y_te, p_raw, R["basarim"]["Ham değişkenli LR"]["AUC"]),
              "WoE-LR (skor kartı)": (y_te, p_woe, R["basarim"]["WoE-LR (skor kartı)"]["AUC"])}
    plots.roc(curves); plots.calibration(curves); plots.roc_calib(curves)

    lr = raw_lr[-1]
    coef_raw = pd.Series(lr.coef_[0], index=X_tr.columns)
    R["katsayi_ham"] = coef_raw.round(4).to_dict()
    R["odds_orani_ham"] = np.exp(coef_raw).round(4).to_dict()
    R["sabit_ham"] = float(lr.intercept_[0])
    plots.coef_bar(coef_raw)
    R["katsayi_woe"] = dict(zip(feats, woe_lr.lr.coef_[0].round(4).tolist()))
    R["sabit_woe"] = float(woe_lr.lr.intercept_[0])
    import statsmodels.api as sm
    Zs = sm.add_constant(woe_lr.woe.transform(X_tr[feats]))
    sm_fit = sm.Logit(y_tr, Zs).fit(disp=0)
    R["istatistik_woe"] = {c: {"beta": float(sm_fit.params[c]), "se": float(sm_fit.bse[c]), "z": float(sm_fit.tvalues[c]),
                               "p": float(sm_fit.pvalues[c])} for c in Zs.columns}
    X_tr, X_te = X_tr[feats], X_te[feats]

    # 4) Skor kartı
    sc = Scorecard(woe_lr)
    score_te = sc.score(X_te)
    R["skor"] = {"faktor": sc.factor, "ofset": sc.offset, "ort_iyi": float(score_te[y_te == 0].mean()),
                 "ort_kotu": float(score_te[y_te == 1].mean()), "min": float(score_te.min()), "maks": float(score_te.max())}
    plots.score_hist(score_te, y_te)
    sc.table().round(3).to_csv(C.RESULTS_DIR / "skor_karti.csv", index=False)

    # 5) Global SHAP
    sv = explain.linear_shap(woe_lr, X_te, X_tr)
    R["shap_ort_mutlak"] = dict(sorted(zip(X_te.columns, np.abs(sv.values).mean(0).round(4)), key=lambda t: -t[1]))
    lib, lib_base = explain.shap_library_check(woe_lr, X_te.iloc[:2000], X_tr)
    R["shap_kapali_form_vs_kutuphane"] = float(np.abs(lib - sv.values[:2000]).max())
    margin = woe_lr.decision_function(X_te)
    R["shap_toplanabilirlik_hata"] = float(np.abs(sv.values.sum(1) + sv.base_values - margin).max())
    R["shap_taban"] = float(sv.base_values[0])
    plots.shap_beeswarm(sv); plots.shap_bar(sv)
    from scipy.stats import spearmanr
    R["spearman_shap_iv"] = float(spearmanr(pd.Series(R["shap_ort_mutlak"]).reindex(X_te.columns),
                                            pd.Series(woe.iv_).reindex(X_te.columns)).correlation)

    # 6) Yerel açıklama: reddedilen bir başvuru
    th = R["basarim"]["WoE-LR (skor kartı)"]["esik"]
    Xr = X_te.reset_index(drop=True)
    cand = np.where((p_woe > 0.30) & (p_woe < 0.45) & (y_te == 1) & (Xr["90+ gün gecikme"].values == 0))[0]
    i = int(cand[0])
    x0 = Xr.iloc[[i]]
    sv0 = explain.linear_shap(woe_lr, x0, X_tr)
    plots.shap_waterfall(sv0[0])
    R["ornek_ret"] = {"indeks": i, "y": int(y_te[i]), "p": float(p_woe[i]), "skor": float(sc.score(x0)[0]),
                      "x": x0.iloc[0].round(3).to_dict(),
                      "shap": dict(zip(x0.columns, sv0.values[0].round(4))), "taban": float(sv0.base_values[0]),
                      "puanlar": sc.points(x0).iloc[0].round(2).to_dict(),
                      "ret_gerekceleri": [(k, round(v, 2)) for k, v in sc.reason_codes(x0)]}
    j = int(np.where((p_woe < 0.02))[0][0]); x1 = Xr.iloc[[j]]
    sv1 = explain.linear_shap(woe_lr, x1, X_tr)
    plots.shap_waterfall(sv1[0], "shap_waterfall_onay.png")
    R["ornek_onay"] = {"indeks": j, "y": int(y_te[j]), "p": float(p_woe[j]), "skor": float(sc.score(x1)[0]),
                       "x": x1.iloc[0].round(3).to_dict(), "shap": dict(zip(x1.columns, sv1.values[0].round(4)))}

    # 7) Tam Shapley doğrulaması (2^11 koalisyon)
    bg = X_tr.sample(200, random_state=C.SEED)
    t = time.time()
    phi, v0, vN, ncoal = explain.exact_shapley(woe_lr, x0, bg)
    R["tam_shapley"] = {"koalisyon": ncoal, "sure_sn": time.time() - t,
                        "maks_fark": float(np.abs(phi - explain.linear_shap(woe_lr, x0, bg).values[0]).max()),
                        "v_bos": v0, "v_tam": vN, "phi_toplam": float(phi.sum())}

    # 8) LIME
    t = time.time(); e = explain.lime_explain(woe_lr, X_tr, x0); R["lime_sure_sn"] = time.time() - t
    plots.lime_fig(e)
    R["lime"] = {"agirliklar": [(a, round(b, 4)) for a, b in e.as_list()], "R2": float(e.score),
                 "yerel_tahmin": float(np.ravel(e.local_pred)[0]), "model_tahmini": float(p_woe[i])}
    R["lime_kararlilik"] = explain.lime_stability(woe_lr, X_tr, x0)
    t = time.time(); explain.linear_shap(woe_lr, X_te, X_tr); R["shap_sure_tum_test_sn"] = time.time() - t

    # 9) Kısmi bağımlılık
    plots.pdp(woe_lr, X_tr, ["Kredi kullanım oranı", "Yaş"])

    json.dump(R, open(C.RESULTS_DIR / "sonuclar.json", "w"), ensure_ascii=False, indent=1, default=float)
    print(json.dumps(R, ensure_ascii=False, indent=1, default=float))


if __name__ == "__main__":
    main()
