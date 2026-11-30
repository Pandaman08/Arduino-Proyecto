from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(r"c:\Trabajos UNT\CICLO VIII\INTERNET DE LAS COSAS\SEMANA 15\Arduino-Proyecto")
EVAL_DIR = ROOT / "articulo" / "evidencias" / "evaluacion"
FIG_DIR = EVAL_DIR / "figuras"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linestyle": "--",
})

PALETTE = {
    "Oven": "#1b4965",
    "MW without Mixing": "#ca6702",
    "MW with Mixing": "#2a9d8f",
}

def save_fig(fig, stem):
    fig.tight_layout()
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight")
    plt.close(fig)

df_raw = pd.read_csv(ROOT / "data" / "dataset_secado_cafe.csv")
preds_t3 = pd.read_csv(EVAL_DIR / "predicciones" / "predicciones_trial3.csv")
rf_t3 = preds_t3[preds_t3["Modelo"] == "Random Forest"].copy()
tbl_b = pd.read_csv(EVAL_DIR / "metricas" / "tabla_b_comparacion_modelos.csv")
tbl_c = pd.read_csv(EVAL_DIR / "metricas" / "tabla_c_validacion_cruzada_loto.csv")
tbl_d = pd.read_csv(EVAL_DIR / "metricas" / "tabla_d_desempeno_por_metodo.csv")
tbl_e = pd.read_csv(EVAL_DIR / "metricas" / "tabla_e_error_por_intervalo.csv")
tbl_f = pd.read_csv(EVAL_DIR / "metricas" / "tabla_f_importancia_variables.csv")

# 1. Observed vs Predicted RF (Trial 3, n=1276, 3 runs)
fig, ax = plt.subplots(figsize=(5.5, 5.2))
for m, g in rf_t3.groupby("Metodo_Secado"):
    ax.scatter(g["Tiempo_Restante_Horas"], g["Tiempo_Restante_Predicho"], s=14, alpha=0.65, color=PALETTE[m], label=f"{m} (n={len(g)})", edgecolors="none")
lim = max(rf_t3["Tiempo_Restante_Horas"].max(), rf_t3["Tiempo_Restante_Predicho"].max()) + 0.5
ax.plot([0, lim], [0, lim], "k--", lw=1.2, label="Predicción perfecta (y = x)")
ax.set_xlim(0, lim)
ax.set_ylim(0, lim)
ax.set_aspect("equal", adjustable="box")
ax.set_xlabel("Tiempo restante de referencia (h)")
ax.set_ylabel("Tiempo restante predicho (h)")
ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig01_obs_vs_pred_rf")

# 2. Model comparison (MAE & RMSE)
fig, ax = plt.subplots(figsize=(6.8, 4.2))
x = np.arange(len(tbl_b))
w = 0.36
ax.bar(x - w/2, tbl_b["MAE_h"], width=w, color="#1b4965", label="MAE (h)")
ax.bar(x + w/2, tbl_b["RMSE_h"], width=w, color="#62b6cb", label="RMSE (h)")
ax.axhline(0.75, color="#b22222", ls="--", lw=1.1, label="Meta MAE = 0,75 h (45 min)")
ax.set_xticks(x)
ax.set_xticklabels(tbl_b["Modelo"], rotation=15, ha="right")
ax.set_ylabel("Error (h)")
ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig02_comparacion_modelos")

# 3. Variable Importance (Grouped MDI & Permutation)
fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.4))
mdi_grp = tbl_f[tbl_f["Variable"].isin(["Metodo_Secado (Agrupado)", "Temp_Grano"])].copy()
mdi_grp["Etiqueta"] = mdi_grp["Variable"].replace({"Metodo_Secado (Agrupado)": "Metodo_Secado", "Temp_Grano": "Temp_Grano"})
axes[0].barh(mdi_grp["Etiqueta"], mdi_grp["MDI_Pct"], color=["#1b4965", "#2a9d8f"])
axes[0].set_xlabel("Importancia MDI (%)")
axes[0].set_xlim(0, 75)

perm_df = tbl_f[tbl_f["Metodo"].str.startswith("Permutación")].copy()
perm_df["Etiqueta"] = perm_df["Variable"].str.replace("Permutación: ", "", regex=False)
axes[1].barh(perm_df["Etiqueta"], perm_df["MDI_Importancia"], xerr=perm_df["MDI_Pct"], color=["#1b4965", "#2a9d8f"], capsize=4)
axes[1].set_xlabel("Caída de R² por permutación")
save_fig(fig, "fig03_importancia_variables")

# 4. Residuals distribution (Trial 3)
fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.hist(rf_t3["Residuo"], bins=28, color="#457b9d", edgecolor="white", alpha=0.9)
ax.axvline(0.0, color="black", ls="--", lw=1.2, label="Residuo = 0 h")
ax.axvline(rf_t3["Residuo"].mean(), color="#b22222", ls="-", lw=1.2, label=f"Media = {rf_t3['Residuo'].mean():.2f} h")
ax.set_xlabel("Residuo = Referencia − Predicho (h)")
ax.set_ylabel("Frecuencia (n = 1276)")
ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig04_distribucion_residuos")

# 5. Residuals vs Reference Remaining Time
fig, ax = plt.subplots(figsize=(6.5, 4.2))
for m, g in rf_t3.groupby("Metodo_Secado"):
    ax.scatter(g["Tiempo_Restante_Horas"], g["Residuo"], s=14, alpha=0.65, color=PALETTE[m], label=m, edgecolors="none")
ax.axhline(0.0, color="black", ls="--", lw=1.1)
ax.axhline(0.75, color="#b22222", ls=":", lw=1.0, label="±0,75 h (±45 min)")
ax.axhline(-0.75, color="#b22222", ls=":", lw=1.0)
ax.set_xlabel("Tiempo restante de referencia (h)")
ax.set_ylabel("Residuo (h)")
ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig05_residuos_vs_referencia")

# 6. MAE by Drying Method
rf_meth = tbl_d[(tbl_d["Modelo"] == "Random Forest") & (~tbl_d["Metodo_Secado"].str.startswith("Promedio"))].copy()
fig, ax = plt.subplots(figsize=(6.0, 4.0))
colors_m = [PALETTE[m] for m in rf_meth["Metodo_Secado"]]
ax.bar(rf_meth["Metodo_Secado"], rf_meth["MAE_h"], color=colors_m, width=0.52)
ax.axhline(0.75, color="#b22222", ls="--", lw=1.1, label="Meta MAE = 0,75 h (45 min)")
ax.axhline(1.5574, color="#333333", ls=":", lw=1.1, label="MAE global ponderado (1,56 h)")
ax.set_ylabel("MAE (h)")
ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig06_mae_por_metodo")

# 7. MAE by Temporal Interval
rf_int = tbl_e[~tbl_e["Intervalo"].str.startswith("Ref.")].copy()
fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.bar(rf_int["Intervalo"], rf_int["MAE_h"], color="#1b4965", width=0.52)
ax.axhline(0.75, color="#b22222", ls="--", lw=1.1, label="Meta MAE = 0,75 h (45 min)")
ax.set_xlabel("Intervalo de tiempo restante (h)")
ax.set_ylabel("MAE (h)")
ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig07_mae_por_intervalo")

# 8. Time-series Reference vs Predicted (Trial 3, 3 runs)
fig, axes = plt.subplots(1, 3, figsize=(11.0, 3.6), sharey=False)
for ax, m in zip(axes, ["MW with Mixing", "MW without Mixing", "Oven"]):
    g = rf_t3[rf_t3["Metodo_Secado"] == m].sort_values("Tiempo_Transcurrido_Min")
    t_h = g["Tiempo_Transcurrido_Min"] / 60.0
    ax.plot(t_h, g["Tiempo_Restante_Horas"], "k-", lw=1.4, label="Referencia")
    ax.plot(t_h, g["Tiempo_Restante_Predicho"], color=PALETTE[m], lw=1.2, alpha=0.85, label="RF Predicho")
    ax.set_title(f"{m} (Trial 3)")
    ax.set_xlabel("Tiempo transcurrido (h)")
    ax.set_ylabel("Tiempo restante (h)")
    ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig08_curvas_prueba_trial3")

# 9. Original Grain Temperature Curves (all 9 runs)
fig, axes = plt.subplots(1, 3, figsize=(11.0, 3.6), sharey=True)
ls_map = {"Trial 1": "-", "Trial 2": "--", "Trial 3": ":"}
for ax, m in zip(axes, ["MW with Mixing", "MW without Mixing", "Oven"]):
    sub = df_raw[df_raw["Metodo_Secado"] == m]
    for tr, g in sub.groupby("Trial"):
        g = g.sort_values("Tiempo_Transcurrido_Min")
        ax.plot(g["Tiempo_Transcurrido_Min"] / 60.0, g["Temp_Grano"], ls=ls_map[tr], lw=1.1, color=PALETTE[m], label=tr)
    ax.axhline(45.0, color="#b22222", ls="-.", lw=0.9, label="Crítico 45 °C")
    ax.set_title(m)
    ax.set_xlabel("Tiempo transcurrido (h)")
    if ax is axes[0]:
        ax.set_ylabel("Temperatura del grano (°C)")
    ax.legend(frameon=True, facecolor="white")
save_fig(fig, "fig09_curvas_originales_temp")

# 10. LOTO CV Fold Metrics
folds_only = tbl_c.iloc[:3].copy()
fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.6))
x_f = np.arange(3)
axes[0].bar(x_f, folds_only["R2"], color="#1b4965", width=0.5)
axes[0].axhline(0.85, color="#b22222", ls="--", lw=1.1, label="Meta R² = 0,85")
axes[0].set_xticks(x_f)
axes[0].set_xticklabels(["Pliegue 1\n(Trial 1)", "Pliegue 2\n(Trial 2)", "Pliegue 3\n(Trial 3)"])
axes[0].set_ylim(0, 1.0)
axes[0].set_ylabel("R²")
axes[0].legend(frameon=True, facecolor="white")

axes[1].bar(x_f, folds_only["MAE_h"], color="#2a9d8f", width=0.5)
axes[1].axhline(0.75, color="#b22222", ls="--", lw=1.1, label="Meta MAE = 0,75 h")
axes[1].set_xticks(x_f)
axes[1].set_xticklabels(["Pliegue 1\n(Trial 1)", "Pliegue 2\n(Trial 2)", "Pliegue 3\n(Trial 3)"])
axes[1].set_ylabel("MAE (h)")
axes[1].legend(frameon=True, facecolor="white")
save_fig(fig, "fig10_loto_cv")

print("FIGURES GENERATED:", len(list(FIG_DIR.glob("*.png"))), "PNG,", len(list(FIG_DIR.glob("*.svg"))), "SVG")

