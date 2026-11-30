"""
Pruebas Unitarias para el Módulo de Machine Learning.
Valida entrenamiento con dataset público Zenodo, inferencia, consistencia y alertas agroindustriales.
"""

from pathlib import Path
import pytest
import pandas as pd
from src.ml.model_manager import (
    DryingPredictor,
    create_synthetic_dataset,
    load_or_train_predictor
)
from src.config import FEATURE_COLUMNS, TARGET_COLUMN, DATASET_PATH


def test_create_synthetic_dataset(tmp_path: Path):
    """Verifica que la generación de dataset sintético cree las columnas requeridas."""
    test_csv = tmp_path / "test_dataset.csv"
    df = create_synthetic_dataset(test_csv, n_samples=50)

    assert test_csv.exists()
    assert len(df) == 50
    for col in FEATURE_COLUMNS + [TARGET_COLUMN]:
        assert col in df.columns
    assert (df['Tiempo_Restante_Horas'] >= 0.0).all()


def test_predictor_train_and_inference(tmp_path: Path):
    """Valida el ciclo de vida completo: entrenamiento, persistencia e inferencia."""
    test_csv = tmp_path / "data.csv"
    test_model = tmp_path / "model.pkl"

    create_synthetic_dataset(test_csv, n_samples=100)

    predictor = DryingPredictor(model_path=test_model, dataset_path=test_csv)
    eval_info = predictor.train()

    assert test_model.exists()
    assert eval_info.is_newly_trained is True
    assert eval_info.r2_score is not None
    assert predictor.is_loaded() is True

    # Inferencia con firma retrocompatible (3 argumentos)
    pred_horas_legacy = predictor.predict(temp_ambiente=28.5, humedad_ambiente=65.0, temp_grano=26.2)
    assert isinstance(pred_horas_legacy, float)
    assert pred_horas_legacy >= 0.0

    # Inferencia especificando método de secado Zenodo
    pred_horas_mw = predictor.predict(temp_grano=35.0, metodo_secado="MW with Mixing")
    assert isinstance(pred_horas_mw, float)
    assert pred_horas_mw >= 0.0

    pred_horas_oven = predictor.predict(temp_grano=35.0, metodo_secado="Oven")
    assert isinstance(pred_horas_oven, float)
    assert pred_horas_oven >= 0.0


def test_zenodo_real_dataset_integrity():
    """Verifica que el dataset real de café en data/dataset_secado_cafe.csv esté disponible y bien formado."""
    assert DATASET_PATH.exists()
    df = pd.read_csv(DATASET_PATH)
    assert len(df) > 3000
    for col in ["Metodo_Secado", "Trial", "Tiempo_Transcurrido_Min", "Temp_Grano", "Tiempo_Restante_Horas"]:
        assert col in df.columns
    assert set(df["Metodo_Secado"].unique()) == {"MW with Mixing", "MW without Mixing", "Oven"}
    assert set(df["Trial"].unique()) == {"Trial 1", "Trial 2", "Trial 3"}


def test_drying_stage_evaluation():
    """Valida las alertas agronómicas de sobrecalentamiento y las fases de secado."""
    # Alerta por sobrecalentamiento de grano (>45°C)
    msg, badge = DryingPredictor.get_drying_stage_info(remaining_hours=15.0, grain_temp=46.5)
    assert "ALERTA" in msg
    assert badge == "alert-danger"

    # Fase inicial (humedad alta, > 30 horas)
    msg, badge = DryingPredictor.get_drying_stage_info(remaining_hours=35.0, grain_temp=30.0)
    assert "Fase 1" in msg

    # Fase final (< 10 horas)
    msg, badge = DryingPredictor.get_drying_stage_info(remaining_hours=5.0, grain_temp=35.0)
    assert "Fase 3" in msg
    assert badge == "status-final"


def test_real_training_path_uses_run_groups(tmp_path: Path):
    predictor = DryingPredictor(model_path=tmp_path / "real.pkl", dataset_path=tmp_path / "unused.csv")
    rows = []
    for run_id, offset in [("R1", 0.0), ("R2", 1.0), ("R3", 2.0), ("R4", 3.0)]:
        rows.append({
            "run_id": run_id,
            "Metodo_Secado": "Oven",
            "Temp_Grano": 28.0 + offset,
            "Tiempo_Restante_Horas": 10.0 - offset
        })
    evaluation = predictor.train_from_labeled_runs(pd.DataFrame(rows))
    assert evaluation.split_strategy == "GroupShuffleSplit por run_id"
    assert predictor.is_loaded()
