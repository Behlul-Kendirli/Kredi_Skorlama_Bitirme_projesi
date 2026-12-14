"""Tezde kullanılan şekiller."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
from sklearn.calibration import calibration_curve
from sklearn.metrics import roc_curve

from . import config as C

plt.rcParams.update({"font.family": ["Liberation Serif", "Times New Roman", "DejaVu Serif"],
                     "font.size": 11, "axes.unicode_minus": False})
BLUE, RED = "#3b5f8f", "#b5443d"


def _save(fig, name):
    C.FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig.tight_layout(); fig.savefig(C.FIG_DIR / name, dpi=200); plt.close(fig)


def woe_bar(table: pd.DataFrame, name="woe_util.png"):
    lab = [f"{max(a, 0):.3f}–{b:.3f}" if np.isfinite(b) else f">{a:.3f}" for a, b in zip(table["alt"], table["üst"])]
    fig, ax1 = plt.subplots(figsize=(7.5, 4))
    ax1.bar(lab, table["temerrüt_oranı"] * 100, color=BLUE)
    ax1.set_ylabel("Temerrüt oranı (%)"); ax1.set_xlabel("Kredi kullanım oranı aralığı")
    ax1.tick_params(axis="x", rotation=45)
    ax2 = ax1.twinx(); ax2.plot(lab, table["WoE"], "o-", color=RED); ax2.set_ylabel("WoE", color=RED)
    _save(fig, name)


def iv_bar(iv: dict):
    s = pd.Series(iv).sort_values()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(s.index, s.values, color=BLUE)
    for v in (0.02, 0.1, 0.3):
        ax.axvline(v, ls="--", lw=0.8, color="gray")
    ax.set_xlabel("Bilgi değeri (IV)"); _save(fig, "iv.png")


def roc(curves: dict):
    fig, ax = plt.subplots(figsize=(5.5, 5))
    for k, (y, p, auc) in curves.items():
        f, t, _ = roc_curve(y, p); ax.plot(f, t, label=f"{k} (AUC = {auc:.3f})")
    ax.plot([0, 1], [0, 1], "k--", lw=0.8)
    ax.set_xlabel("Yanlış pozitif oranı (1 − özgüllük)"); ax.set_ylabel("Doğru pozitif oranı (duyarlılık)")
    ax.legend(loc="lower right", fontsize=9); _save(fig, "roc.png")


def calibration(curves: dict):
    fig, ax = plt.subplots(figsize=(5.5, 5))
    for k, (y, p, _) in curves.items():
        pt, pp = calibration_curve(y, p, n_bins=10, strategy="quantile")
        ax.plot(pp, pt, "o-", label=k, ms=4)
    m = max(ax.get_xlim()[1], ax.get_ylim()[1]); ax.plot([0, m], [0, m], "k--", lw=0.8)
    ax.set_xlabel("Ortalama tahmin edilen olasılık"); ax.set_ylabel("Gözlenen temerrüt oranı")
    ax.legend(fontsize=9); _save(fig, "calibration.png")


def score_hist(score, y):
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(score[y == 0], bins=60, density=True, alpha=0.6, color=BLUE, label="Ödeyen (y = 0)")
    ax.hist(score[y == 1], bins=60, density=True, alpha=0.6, color=RED, label="Temerrüde düşen (y = 1)")
    ax.set_xlabel("Kredi skoru (puan)"); ax.set_ylabel("Yoğunluk"); ax.legend(); _save(fig, "score_hist.png")


def coef_bar(coef: pd.Series, name="coef.png", xlabel="Standartlaştırılmış katsayı (β)"):
    s = coef.sort_values()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(s.index, s.values, color=[RED if v > 0 else BLUE for v in s.values])
    ax.axvline(0, color="k", lw=0.8); ax.set_xlabel(xlabel); _save(fig, name)


def shap_beeswarm(sv):
    plt.figure(); shap.plots.beeswarm(sv, max_display=11, show=False)
    fig = plt.gcf(); fig.set_size_inches(7.5, 5)
    for a in fig.axes:
        if a.get_ylabel() == "Feature value":
            a.set_ylabel("Değişken değeri")
            a.set_yticklabels(["Düşük" if t.get_text() == "Low" else "Yüksek" for t in a.get_yticklabels()])
    fig.axes[0].set_xlabel("SHAP değeri (log-odds üzerindeki etki)")
    _save(fig, "shap_beeswarm.png")


def shap_bar(sv):
    plt.figure(); shap.plots.bar(sv, max_display=11, show=False)
    fig = plt.gcf(); fig.set_size_inches(7, 4.5)
    fig.axes[0].set_xlabel("Ortalama |SHAP değeri| (log-odds)"); _save(fig, "shap_bar.png")


def shap_waterfall(sv1, name="shap_waterfall.png"):
    plt.figure(); shap.plots.waterfall(sv1, max_display=11, show=False)
    fig = plt.gcf(); fig.set_size_inches(8, 5); _save(fig, name)


def lime_fig(exp):
    fig = exp.as_pyplot_figure(label=1); fig.set_size_inches(8, 4.5)
    ax = fig.axes[0]; ax.set_title(""); ax.set_xlabel("LIME ağırlığı (temerrüt sınıfı)")
    _save(fig, "lime.png")


def pdp(model, X, features):
    fig, axs = plt.subplots(1, len(features), figsize=(10, 4))
    Xs = X.sample(300, random_state=C.SEED)
    for ax, f in zip(axs, features):
        grid = np.linspace(X[f].quantile(0.01), X[f].quantile(0.99), 60)
        curves = []
        for g in grid:
            Z = Xs.copy(); Z[f] = g; curves.append(model.predict_proba(Z)[:, 1])
        curves = np.array(curves)
        ax.plot(grid, curves[:, :60], color="#7f99c2", alpha=0.35, lw=0.8)
        ax.plot(grid, curves.mean(1), color=RED, lw=2, label="Kısmi bağımlılık (ortalama)")
        ax.set_xlabel(f); ax.set_ylabel("Temerrüt olasılığı"); ax.set_ylim(0, 0.4); ax.legend(fontsize=10)
    _save(fig, "pdp.png")


def roc_calib(curves: dict):
    """ROC (a) ve kalibrasyon (b) eğrileri tek şekilde."""
    plt.rcParams.update({"font.size": 12})
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.4))
    for k, (y, p, auc) in curves.items():
        f, t, _ = roc_curve(y, p); a.plot(f, t, label=f"{k} (AUC = {auc:.3f})")
        pt, pp = calibration_curve(y, p, n_bins=10, strategy="quantile"); b.plot(pp, pt, "o-", ms=4, label=k)
    a.plot([0, 1], [0, 1], "k--", lw=0.8)
    a.set_xlabel("Yanlış pozitif oranı"); a.set_ylabel("Doğru pozitif oranı"); a.legend(loc="lower right", fontsize=10)
    m = max(b.get_xlim()[1], b.get_ylim()[1]); b.plot([0, m], [0, m], "k--", lw=0.8)
    b.set_xlabel("Ortalama tahmin edilen olasılık"); b.set_ylabel("Gözlenen temerrüt oranı"); b.legend(fontsize=10)
    a.set_title("(a) ROC eğrisi", fontsize=12); b.set_title("(b) Kalibrasyon eğrisi", fontsize=12)
    _save(fig, "roc_kalibrasyon.png")
    plt.rcParams.update({"font.size": 11})
