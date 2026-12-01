import json
import os
import platform
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(r"c:\Trabajos UNT\CICLO VIII\INTERNET DE LAS COSAS\SEMANA 15\Arduino-Proyecto")
EVAL_DIR = ROOT / "articulo" / "evidencias" / "evaluacion"
for sub in ["scripts", "metricas", "predicciones", "figuras", "pruebas", "reproducibilidad"]:
    (EVAL_DIR / sub).mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT))
from src.config import (
    DATASET_PATH,
    DRYING_METHODS,
    FEATURE_COLUMNS,
    RF_MAX_DEPTH,
    RF_N_ESTIMATORS,
    RF_RANDOM_STATE,
    TARGET_COLUMN,
)
from src.ml.model_manager import DryingPredictor

# 1. Load & verify dataset (read-only)
df = pd.read_csv(DATASET_PATH)
assert df.shape == (3828, 5), f"Unexpected shape: {df.shape}"
assert list(df.columns) == ["Metodo_Secado", "Trial", "Tiempo_Transcurrido_Min", "Temp_Grano", "Tiempo_Restante_Horas"]
df["Run_ID"] = df["Metodo_Secado"] + " | " + df["Trial"]

# Helpers
def build_rf_pipeline():
    pre = ColumnTransformer([
        ("cat", OneHotEncoder(categories=[DRYING_METHODS], handle_unknown="ignore"), ["Metodo_Secado"]),
        ("num", "passthrough", ["Temp_Grano"]),
    ])
    return Pipeline([
        ("preprocessor", pre),
        ("regressor", RandomForestRegressor(
            n_estimators=RF_N_ESTIMATORS,
            max_depth=RF_MAX_DEPTH,
            random_state=RF_RANDOM_STATE,
            n_jobs=1,
        )),
    ])

def build_lr_pipeline():
    pre = ColumnTransformer([
        ("cat", OneHotEncoder(categories=[DRYING_METHODS], handle_unknown="ignore"), ["Metodo_Secado"]),
        ("num", "passthrough", ["Temp_Grano"]),
    ])
    return Pipeline([("preprocessor", pre), ("regressor", LinearRegression())])

def build_method_only_lr():
    pre = ColumnTransformer([
        ("cat", OneHotEncoder(categories=[DRYING_METHODS], handle_unknown="ignore"), ["Metodo_Secado"]),
    ])
    return Pipeline([("preprocessor", pre), ("regressor", LinearRegression())])

def compute_metrics(y_true, y_pred):
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    res = y_true - y_pred
    ae = np.abs(res)
    r2 = float(r2_score(y_true, y_pred)) if len(y_true) >= 2 and np.var(y_true) > 0 else None
    mae = float(mean_absolute_error(y_true, y_pred))
    mse = float(mean_squared_error(y_true, y_pred))
    rmse = float(np.sqrt(mse))
    return {
        "n": int(len(y_true)),
        "R2": round(r2, 4) if r2 is not None else None,
        "MAE_h": round(mae, 4),
        "MAE_min": round(mae * 60.0, 2),
        "MSE_h2": round(mse, 4),
        "RMSE_h": round(rmse, 4),
        "Sesgo_h": round(float(np.mean(res)), 4),
        "Mediana_EA_h": round(float(np.median(ae)), 4),
        "P90_EA_h": round(float(np.percentile(ae, 90)), 4),
        "Max_EA_h": round(float(np.max(ae)), 4),
        "Pct_EA_le_45min": round(float(np.mean(ae <= 0.75) * 100.0), 2),
    }

# 2. Main Split: Train = Trial 1 & 2, Test = Trial 3
train_df = df[df["Trial"].isin(["Trial 1", "Trial 2"])].copy()
test_df = df[df["Trial"] == "Trial 3"].copy()
assert set(train_df["Run_ID"]).isdisjoint(set(test_df["Run_ID"]))

X_train, y_train = train_df[FEATURE_COLUMNS], train_df[TARGET_COLUMN]
X_test, y_test = test_df[FEATURE_COLUMNS], test_df[TARGET_COLUMN]

models = {
    "Random Forest": build_rf_pipeline(),
    "Regresión Lineal Múltiple": build_lr_pipeline(),
    "Media por Método": build_method_only_lr(),
    "Dummy (Media Global)": DummyRegressor(strategy="mean"),
}

global_rows = []
preds_trial3 = []
rf_fitted = None

for name, mdl in models.items():
    mdl.fit(X_train, y_train)
    if name == "Random Forest":
        rf_fitted = mdl
    yp = np.clip(mdl.predict(X_test), 0.0, None) if name == "Random Forest" else mdl.predict(X_test)
    m = compute_metrics(y_test, yp)
    m["Modelo"] = name
    m["Corridas_Prueba"] = int(test_df["Run_ID"].nunique())
    global_rows.append(m)

    part = test_df[["Metodo_Secado", "Trial", "Run_ID", "Tiempo_Transcurrido_Min", "Temp_Grano", TARGET_COLUMN]].copy()
    part["Pliegue"] = "Principal (Trial 3)"
    part["Tiempo_Restante_Predicho"] = np.round(yp, 4)
    part["Residuo"] = np.round(part[TARGET_COLUMN] - yp, 4)
    part["Error_Absoluto"] = np.round(np.abs(part["Residuo"]), 4)
    part["Modelo"] = name
    preds_trial3.append(part)

pd.DataFrame(global_rows)[["Modelo", "n", "Corridas_Prueba", "R2", "MAE_h", "MAE_min", "MSE_h2", "RMSE_h", "Sesgo_h", "Mediana_EA_h", "P90_EA_h", "Max_EA_h", "Pct_EA_le_45min"]].to_csv(
    EVAL_DIR / "metricas" / "tabla_b_comparacion_modelos.csv", index=False
)
preds_t3_df = pd.concat(preds_trial3, ignore_index=True)
preds_t3_df.to_csv(EVAL_DIR / "predicciones" / "predicciones_trial3.csv", index=False)

# 3. By Drying Method (Trial 3)
method_rows = []
for name in models:
    sub_m = preds_t3_df[preds_t3_df["Modelo"] == name]
    maes = []
    for meth, grp in sub_m.groupby("Metodo_Secado"):
        mm = compute_metrics(grp[TARGET_COLUMN], grp["Tiempo_Restante_Predicho"])
        mm["Modelo"] = name
        mm["Metodo_Secado"] = meth
        mm["Corridas"] = int(grp["Run_ID"].nunique())
        method_rows.append(mm)
        maes.append(mm["MAE_h"])
    # Uniform macro average across 3 methods
    method_rows.append({
        "Modelo": name,
        "Metodo_Secado": "Promedio Uniforme (3 métodos)",
        "n": int(len(sub_m)),
        "Corridas": 3,
        "R2": None,
        "MAE_h": round(float(np.mean(maes)), 4),
        "MAE_min": round(float(np.mean(maes) * 60.0), 2),
        "MSE_h2": None, "RMSE_h": None, "Sesgo_h": None,
        "Mediana_EA_h": None, "P90_EA_h": None, "Max_EA_h": None, "Pct_EA_le_45min": None
    })

pd.DataFrame(method_rows).to_csv(EVAL_DIR / "metricas" / "tabla_d_desempeno_por_metodo.csv", index=False)

# 4. Temporal intervals & near-end analysis (RF on Trial 3)
rf_t3 = preds_t3_df[preds_t3_df["Modelo"] == "Random Forest"].copy()
intervals = [
    ("0 a 2 h", (rf_t3[TARGET_COLUMN] >= 0.0) & (rf_t3[TARGET_COLUMN] <= 2.0)),
    ("> 2 a 5 h", (rf_t3[TARGET_COLUMN] > 2.0) & (rf_t3[TARGET_COLUMN] <= 5.0)),
    ("> 5 a 10 h", (rf_t3[TARGET_COLUMN] > 5.0) & (rf_t3[TARGET_COLUMN] <= 10.0)),
    ("> 10 a 14 h", (rf_t3[TARGET_COLUMN] > 10.0) & (rf_t3[TARGET_COLUMN] <= 14.0)),
    ("Ref. histórica <= 10 h", rf_t3[TARGET_COLUMN] <= 10.0),
    ("Ref. histórica 10-30 h", (rf_t3[TARGET_COLUMN] > 10.0) & (rf_t3[TARGET_COLUMN] <= 30.0)),
]
int_rows = []
for label, mask in intervals:
    sub = rf_t3[mask]
    if len(sub) > 0:
        im = compute_metrics(sub[TARGET_COLUMN], sub["Tiempo_Restante_Predicho"])
        im["Intervalo"] = label
        int_rows.append(im)
pd.DataFrame(int_rows).to_csv(EVAL_DIR / "metricas" / "tabla_e_error_por_intervalo.csv", index=False)

near_end_rows = []
for label, thr in [("<= 2 h", 2.0), ("<= 1 h", 1.0), ("<= 45 min (0.75 h)", 0.75), ("<= 30 min (0.50 h)", 0.50), ("<= 15 min (0.25 h)", 0.25)]:
    sub = rf_t3[rf_t3[TARGET_COLUMN] <= thr]
    nm = compute_metrics(sub[TARGET_COLUMN], sub["Tiempo_Restante_Predicho"])
    nm["Umbral"] = label
    nm["Pct_Anticipa_Fin_Res_Pos"] = round(float((sub["Residuo"] > 0).mean() * 100.0), 2)
    nm["Pct_Retrasa_Fin_Res_Neg"] = round(float((sub["Residuo"] < 0).mean() * 100.0), 2)
    near_end_rows.append(nm)
pd.DataFrame(near_end_rows).to_csv(EVAL_DIR / "metricas" / "cercano_al_final_trial3.csv", index=False)

# 5. Leave-One-Trial-Out (3-fold grouped CV)
trials = ["Trial 1", "Trial 2", "Trial 3"]
loto_folds = []
loto_oof_parts = []
for fold_idx, test_trial in enumerate(trials, 1):
    tr = df[df["Trial"] != test_trial]
    te = df[df["Trial"] == test_trial]
    mdl = build_rf_pipeline()
    mdl.fit(tr[FEATURE_COLUMNS], tr[TARGET_COLUMN])
    yp = mdl.predict(te[FEATURE_COLUMNS])
    fm = compute_metrics(te[TARGET_COLUMN], yp)
    fm["Pliegue"] = f"Pliegue {fold_idx} (Prueba: {test_trial})"
    fm["Corridas_Prueba"] = int(te["Run_ID"].nunique())
    loto_folds.append(fm)

    part = te[["Metodo_Secado", "Trial", "Run_ID", "Tiempo_Transcurrido_Min", "Temp_Grano", TARGET_COLUMN]].copy()
    part["Pliegue"] = f"Pliegue {fold_idx}"
    part["Tiempo_Restante_Predicho"] = np.round(yp, 4)
    part["Residuo"] = np.round(part[TARGET_COLUMN] - yp, 4)
    part["Error_Absoluto"] = np.round(np.abs(part["Residuo"]), 4)
    part["Modelo"] = "Random Forest (LOTO OOF)"
    loto_oof_parts.append(part)

loto_oof_df = pd.concat(loto_oof_parts, ignore_index=True)
loto_oof_df.to_csv(EVAL_DIR / "predicciones" / "predicciones_loto_3828.csv", index=False)

# Summary stats across folds + OOF overall
fold_df = pd.DataFrame(loto_folds)
oof_overall = compute_metrics(loto_oof_df[TARGET_COLUMN], loto_oof_df["Tiempo_Restante_Predicho"])
oof_overall["Pliegue"] = "OOF Global (3828 filas, 9 corridas)"
oof_overall["Corridas_Prueba"] = 9
fold_df = pd.concat([fold_df, pd.DataFrame([oof_overall])], ignore_index=True)
fold_df.to_csv(EVAL_DIR / "metricas" / "tabla_c_validacion_cruzada_loto.csv", index=False)

# Per-run metrics (all 9 runs using OOF)
run_rows = []
for rid, grp in loto_oof_df.groupby("Run_ID", sort=False):
    rm = compute_metrics(grp[TARGET_COLUMN], grp["Tiempo_Restante_Predicho"])
    rm["Run_ID"] = rid
    rm["Metodo_Secado"] = grp["Metodo_Secado"].iloc[0]
    rm["Trial"] = grp["Trial"].iloc[0]
    rm["Duracion_h"] = round(float(grp["Tiempo_Transcurrido_Min"].max() / 60.0), 3)
    rm["Temp_Min_C"] = float(grp["Temp_Grano"].min())
    rm["Temp_Max_C"] = float(grp["Temp_Grano"].max())
    # Autocorrelation of residuals
    res_s = pd.Series(grp["Residuo"].values)
    rm["Autocorr_Lag1"] = round(float(res_s.autocorr(lag=1)), 4)
    rm["Autocorr_Lag5"] = round(float(res_s.autocorr(lag=5)), 4)
    rm["Autocorr_Lag10"] = round(float(res_s.autocorr(lag=10)), 4)
    run_rows.append(rm)
pd.DataFrame(run_rows).to_csv(EVAL_DIR / "metricas" / "metricas_por_corrida_9_ensayos.csv", index=False)

# 6. Feature Importance (MDI & Permutation on Trial 3)
ohe = rf_fitted.named_steps["preprocessor"].named_transformers_["cat"]
cat_names = list(ohe.get_feature_names_out(["Metodo_Secado"]))
feat_names = cat_names + ["Temp_Grano"]
mdi = rf_fitted.named_steps["regressor"].feature_importances_

perm = permutation_importance(rf_fitted, X_test, y_test, n_repeats=30, random_state=RF_RANDOM_STATE, n_jobs=1)

imp_rows = []
for fn, val in zip(feat_names, mdi):
    imp_rows.append({"Variable": fn, "MDI_Importancia": round(float(val), 4), "MDI_Pct": round(float(val * 100.0), 2), "Metodo": "MDI (Impureza)"})
imp_rows.append({
    "Variable": "Metodo_Secado (Agrupado)",
    "MDI_Importancia": round(float(sum(mdi[:len(cat_names)])), 4),
    "MDI_Pct": round(float(sum(mdi[:len(cat_names)]) * 100.0), 2),
    "Metodo": "MDI Agrupado"
})
for col_idx, col_name in enumerate(FEATURE_COLUMNS):
    imp_rows.append({
        "Variable": f"Permutación: {col_name}",
        "MDI_Importancia": round(float(perm.importances_mean[col_idx]), 4),
        "MDI_Pct": round(float(perm.importances_std[col_idx]), 4),  # stores std in this col for reference
        "Metodo": "Permutación (n_repeats=30, seed=42, R² drop)"
    })
pd.DataFrame(imp_rows).to_csv(EVAL_DIR / "metricas" / "tabla_f_importancia_variables.csv", index=False)

# 7. Ablation analysis (Trial 1-2 vs Trial 3)
ablation_rows = []
for label, cols, pre in [
    ("Metodo_Secado + Temp_Grano (Actual)", ["Metodo_Secado", "Temp_Grano"], ColumnTransformer([
        ("cat", OneHotEncoder(categories=[DRYING_METHODS], handle_unknown="ignore"), ["Metodo_Secado"]),
        ("num", "passthrough", ["Temp_Grano"]),
    ])),
    ("Solo Metodo_Secado", ["Metodo_Secado"], ColumnTransformer([
        ("cat", OneHotEncoder(categories=[DRYING_METHODS], handle_unknown="ignore"), ["Metodo_Secado"]),
    ])),
    ("Solo Temp_Grano", ["Temp_Grano"], ColumnTransformer([
        ("num", "passthrough", ["Temp_Grano"]),
    ])),
]:
    pipe = Pipeline([("pre", pre), ("reg", RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=1))])
    pipe.fit(train_df[cols], y_train)
    yp = pipe.predict(test_df[cols])
    am = compute_metrics(y_test, yp)
    am["Configuracion"] = label
    ablation_rows.append(am)
pd.DataFrame(ablation_rows).to_csv(EVAL_DIR / "metricas" / "ablacion_variables.csv", index=False)

# 8. Predictor collisions analysis
grp_col = df.groupby(["Metodo_Secado", "Temp_Grano"])[TARGET_COLUMN]
col_stats = grp_col.agg(["count", "nunique", "std", "min", "max"]).reset_index()
col_stats["range"] = col_stats["max"] - col_stats["min"]
ambiguous = col_stats[col_stats["nunique"] > 1]

# 9. Exploratory inference probes (controlled synthetic inputs, no metrics)
probe_rows = []
for m_in in ["Oven", "MW with Mixing", "MW without Mixing", "Solar (desconocido)"]:
    for t_in in [23.0, 35.0, 38.0, 40.0, 45.0, 50.0]:
        norm_m = DryingPredictor._normalize_method_name(m_in)
        pred_val = float(rf_fitted.predict(pd.DataFrame([{"Metodo_Secado": norm_m, "Temp_Grano": t_in}]))[0])
        domain = "Observado" if (m_in in DRYING_METHODS and 20.6 <= t_in <= 56.8) else "Reasignado a Oven"
        if m_in == "Oven" and t_in == 23.0:
            domain = "Observado (baja densidad / arranque)"
        probe_rows.append({
            "Metodo_Entrada": m_in,
            "Metodo_Normalizado": norm_m,
            "Temp_Grano_C": t_in,
            "Prediccion_Horas": round(max(0.0, pred_val), 2),
            "Clasificacion_Dominio": domain,
        })
pd.DataFrame(probe_rows).to_csv(EVAL_DIR / "metricas" / "sondeos_exploratorios_inferencia.csv", index=False)

# 10. Local inference latency benchmark
sample_in = pd.DataFrame([{"Metodo_Secado": "Oven", "Temp_Grano": 38.0}])
for _ in range(100):
    rf_fitted.predict(sample_in)
latencies_ms = []
for _ in range(1000):
    t0 = time.perf_counter()
    rf_fitted.predict(sample_in)
    latencies_ms.append((time.perf_counter() - t0) * 1000.0)
lat_arr = np.asarray(latencies_ms)
latency_summary = {
    "iterations": 1000,
    "warmup": 100,
    "mean_ms": round(float(np.mean(lat_arr)), 4),
    "median_ms": round(float(np.median(lat_arr)), 4),
    "std_ms": round(float(np.std(lat_arr, ddof=1)), 4),
    "p95_ms": round(float(np.percentile(lat_arr, 95)), 4),
    "min_ms": round(float(np.min(lat_arr)), 4),
    "max_ms": round(float(np.max(lat_arr)), 4),
    "platform": platform.platform(),
    "processor": platform.processor(),
}

# Save master JSON summary
summary = {
    "rf_effective_params": rf_fitted.named_steps["regressor"].get_params(),
    "global_trial3": global_rows,
    "loto_folds": loto_folds,
    "loto_oof_overall": oof_overall,
    "fold_summary": {
        "R2_mean": round(float(fold_df.iloc[:3]["R2"].mean()), 4),
        "R2_std": round(float(fold_df.iloc[:3]["R2"].std(ddof=1)), 4),
        "MAE_mean": round(float(fold_df.iloc[:3]["MAE_h"].mean()), 4),
        "MAE_std": round(float(fold_df.iloc[:3]["MAE_h"].std(ddof=1)), 4),
        "RMSE_mean": round(float(fold_df.iloc[:3]["RMSE_h"].mean()), 4),
        "RMSE_std": round(float(fold_df.iloc[:3]["RMSE_h"].std(ddof=1)), 4),
    },
    "collisions": {
        "total_rows": int(len(df)),
        "unique_pairs": int(len(col_stats)),
        "repeated_rows_count": int(df.duplicated(subset=["Metodo_Secado", "Temp_Grano"]).sum()),
        "ambiguous_pairs_nunique_gt1": int(len(ambiguous)),
        "mean_range_hours_ambiguous": round(float(ambiguous["range"].mean()), 4),
        "max_range_hours_ambiguous": round(float(ambiguous["range"].max()), 4),
        "mean_std_hours_ambiguous": round(float(ambiguous["std"].mean()), 4),
    },
    "latency_ms": latency_summary,
}
with open(EVAL_DIR / "metricas" / "resumen_evaluacion.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2, ensure_ascii=False)

print("EVALUATION COMPLETE")
print("Global Trial 3:", json.dumps(global_rows, indent=2, ensure_ascii=False))
print("LOTO summary:", json.dumps(summary["fold_summary"], indent=2, ensure_ascii=False))
print("LOTO OOF overall:", json.dumps(oof_overall, indent=2, ensure_ascii=False))
print("Collisions:", json.dumps(summary["collisions"], indent=2, ensure_ascii=False))
print("Latency:", json.dumps(latency_summary, indent=2, ensure_ascii=False))

