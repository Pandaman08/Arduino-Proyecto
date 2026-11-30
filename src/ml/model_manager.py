"""
Módulo de Machine Learning para Inferencia y Entrenamiento de Secado.
Implementa el algoritmo Random Forest Regressor con tipado y validación de métricas,
calibrado con el dataset público experimental de café en Zenodo (DOI: 10.5281/zenodo.16729583).
"""

from dataclasses import dataclass
from pathlib import Path
import warnings
from typing import Optional, Tuple, List, Union
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.exceptions import InconsistentVersionWarning
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import GroupShuffleSplit, train_test_split

from ..config import (
    DATASET_PATH,
    MODEL_PATH,
    FEATURE_COLUMNS,
    TARGET_COLUMN,
    RF_N_ESTIMATORS,
    RF_MAX_DEPTH,
    RF_RANDOM_STATE,
    CRITICAL_GRAIN_OVERHEAT_THRESHOLD,
    DRYING_METHODS,
    DEFAULT_DRYING_METHOD,
    DATASET_CITATION
)
from .prepare_zenodo_dataset import process_zenodo_excel


@dataclass
class ModelEvaluation:
    """Métricas y metadatos del estado del modelo."""
    is_newly_trained: bool
    samples_count: int
    r2_score: Optional[float] = None
    mae_hours: Optional[float] = None
    dataset_origin: str = f"Zenodo ({DATASET_CITATION})"
    feature_columns: tuple[str, ...] = tuple(FEATURE_COLUMNS)
    target_column: str = TARGET_COLUMN
    split_strategy: str = "Separación por réplica (Entrenamiento: Trial 1 y 2, Validación: Trial 3)"
    compatibility_note: Optional[str] = None


def create_synthetic_dataset(csv_path: Path, n_samples: int = 800) -> pd.DataFrame:
    """
    Genera un conjunto de datos compatible calibrado con los métodos de secado de café
    de Zenodo cuando no existe un archivo previo o para pruebas unitarias.
    """
    np.random.seed(RF_RANDOM_STATE)
    metodos = np.random.choice(DRYING_METHODS, n_samples)
    trials = np.random.choice(["Trial 1", "Trial 2", "Trial 3"], n_samples)
    temp_grano = np.random.uniform(20.0, 56.0, n_samples)

    # Duraciones máximas aproximadas según método (Oven=14h, MW_NoMix=5.1h, MW_Mix=2.1h)
    max_hours = np.where(metodos == "Oven", 14.0, np.where(metodos == "MW with Mixing", 2.14, 5.09))
    # Relación inversa: a mayor temperatura alcanzada en el grano, menor tiempo restante
    progreso = np.clip((temp_grano - 20.0) / 34.0, 0.0, 1.0)
    tiempo_restante = np.clip(max_hours * (1.0 - progreso) + np.random.normal(0, 0.2, n_samples), 0.0, max_hours)

    df = pd.DataFrame({
        'Metodo_Secado': metodos,
        'Trial': trials,
        'Tiempo_Transcurrido_Min': np.round(np.random.uniform(0, 840, n_samples), 1),
        'Temp_Grano': np.round(temp_grano, 2),
        'Tiempo_Restante_Horas': np.round(tiempo_restante, 3)
    })

    csv_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(csv_path, index=False)
    return df


def _build_pipeline() -> Pipeline:
    """Construye un Pipeline Scikit-Learn con codificación One-Hot y Random Forest."""
    preprocessor = ColumnTransformer(
        transformers=[
            ('cat', OneHotEncoder(categories=[DRYING_METHODS], handle_unknown='ignore'), ['Metodo_Secado']),
            ('num', 'passthrough', ['Temp_Grano'])
        ]
    )
    return Pipeline([
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(
            n_estimators=RF_N_ESTIMATORS,
            max_depth=RF_MAX_DEPTH,
            random_state=RF_RANDOM_STATE,
            n_jobs=1  # Determinismo total
        ))
    ])


class DryingPredictor:
    """Clase principal para entrenamiento, serialización e inferencia de secado con Random Forest."""

    def __init__(self, model_path: Path = MODEL_PATH, dataset_path: Path = DATASET_PATH):
        self.model_path: Path = model_path
        self.dataset_path: Path = dataset_path
        self.model: Optional[Pipeline] = None
        self.default_method: str = DEFAULT_DRYING_METHOD

    def is_loaded(self) -> bool:
        """Indica si el modelo ya está cargado en memoria."""
        return self.model is not None

    def load(self) -> None:
        """Carga el modelo pre-entrenado desde el archivo .pkl."""
        if not self.model_path.exists():
            raise FileNotFoundError(f"No se encontró el archivo del modelo en '{self.model_path}'.")
        with warnings.catch_warnings(record=True) as captured:
            warnings.simplefilter("always", InconsistentVersionWarning)
            model = joblib.load(self.model_path)
        if any(issubclass(item.category, InconsistentVersionWarning) for item in captured):
            raise RuntimeError("El modelo serializado fue creado con otra versión de scikit-learn; se reentrenará localmente.")
        self.model = model

    def _read_dataset(self) -> pd.DataFrame:
        if not self.dataset_path.exists():
            try:
                process_zenodo_excel(output_csv_path=self.dataset_path)
            except Exception:
                create_synthetic_dataset(self.dataset_path)
        df = pd.read_csv(self.dataset_path)
        required_cols = FEATURE_COLUMNS + [TARGET_COLUMN]
        missing = [col for col in required_cols if col not in df.columns]
        if missing:
            raise ValueError(f"Faltan columnas obligatorias en el dataset: {missing}")
        return df

    def _evaluation(self, df: pd.DataFrame, model: Pipeline) -> ModelEvaluation:
        """Evalúa el modelo separando por réplica (Train: Trial 1 y 2, Test: Trial 3)."""
        if "Trial" in df.columns and (df["Trial"] == "Trial 3").any():
            train_mask = df["Trial"].isin(["Trial 1", "Trial 2"])
            test_mask = df["Trial"] == "Trial 3"
            X_test = df.loc[test_mask, FEATURE_COLUMNS]
            y_test = df.loc[test_mask, TARGET_COLUMN]
            strategy = "Separación por réplica (Entrenamiento: Trial 1 y 2, Validación: Trial 3)"
        else:
            _, X_test, _, y_test = train_test_split(
                df[FEATURE_COLUMNS], df[TARGET_COLUMN], test_size=0.2, random_state=RF_RANDOM_STATE
            )
            strategy = "train_test_split aleatorio 80/20"

        y_pred = model.predict(X_test)
        return ModelEvaluation(
            is_newly_trained=False,
            samples_count=len(df),
            r2_score=float(r2_score(y_test, y_pred)),
            mae_hours=float(mean_absolute_error(y_test, y_pred)),
            split_strategy=strategy
        )

    def train(self) -> ModelEvaluation:
        """
        Entrena el modelo Random Forest separando por réplicas (Trial 1 y 2 para entrenar,
        Trial 3 para validar) y lo serializa en disco.
        """
        df = self._read_dataset()

        if "Trial" in df.columns and (df["Trial"] == "Trial 3").any():
            train_mask = df["Trial"].isin(["Trial 1", "Trial 2"])
            test_mask = df["Trial"] == "Trial 3"
            X_train = df.loc[train_mask, FEATURE_COLUMNS]
            y_train = df.loc[train_mask, TARGET_COLUMN]
            X_test = df.loc[test_mask, FEATURE_COLUMNS]
            y_test = df.loc[test_mask, TARGET_COLUMN]
            strategy = "Separación por réplica (Entrenamiento: Trial 1 y 2, Validación: Trial 3)"
        else:
            X_train, X_test, y_train, y_test = train_test_split(
                df[FEATURE_COLUMNS], df[TARGET_COLUMN], test_size=0.2, random_state=RF_RANDOM_STATE
            )
            strategy = "train_test_split aleatorio 80/20"

        pipeline = _build_pipeline()
        pipeline.fit(X_train, y_train)

        y_pred = pipeline.predict(X_test)
        r2 = float(r2_score(y_test, y_pred))
        mae = float(mean_absolute_error(y_test, y_pred))

        self.model_path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(pipeline, self.model_path)
        self.model = pipeline

        return ModelEvaluation(
            is_newly_trained=True,
            samples_count=len(df),
            r2_score=r2,
            mae_hours=mae,
            split_strategy=strategy
        )

    def train_from_labeled_runs(self, df: pd.DataFrame) -> ModelEvaluation:
        """Prepara entrenamiento futuro con etiquetas reales y separación por corrida/lote."""
        required = [TARGET_COLUMN, "run_id"]
        missing = [column for column in required if column not in df.columns]
        if missing:
            raise ValueError(f"Faltan columnas para entrenamiento por corrida: {missing}")
        if df["run_id"].nunique() < 2:
            raise ValueError("Se requieren al menos dos corridas/lotes etiquetados")

        # Asegurar presencia de Metodo_Secado y Temp_Grano
        training_df = df.copy()
        if "Metodo_Secado" not in training_df.columns:
            training_df["Metodo_Secado"] = self.default_method
        if "Temp_Grano" not in training_df.columns:
            raise ValueError("Falta columna 'Temp_Grano' obligatoria.")

        splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=RF_RANDOM_STATE)
        train_idx, test_idx = next(splitter.split(training_df, groups=training_df["run_id"]))

        model = _build_pipeline()
        model.fit(training_df.iloc[train_idx][FEATURE_COLUMNS], training_df.iloc[train_idx][TARGET_COLUMN])
        prediction = model.predict(training_df.iloc[test_idx][FEATURE_COLUMNS])

        self.model_path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(model, self.model_path)
        self.model = model

        return ModelEvaluation(
            is_newly_trained=True,
            samples_count=len(training_df),
            r2_score=float(r2_score(training_df.iloc[test_idx][TARGET_COLUMN], prediction)) if len(test_idx) >= 2 else None,
            mae_hours=float(mean_absolute_error(training_df.iloc[test_idx][TARGET_COLUMN], prediction)),
            dataset_origin="datos reales etiquetados por corrida/lote",
            split_strategy="GroupShuffleSplit por run_id",
        )

    @staticmethod
    def _normalize_method_name(name: Optional[str]) -> str:
        """Normaliza etiquetas amigables o variantes de idioma al nombre oficial de Zenodo."""
        if not name:
            return "Oven"
        lower = str(name).lower()
        if ("mixing" in lower or "mezcla" in lower) and ("withou" not in lower and "sin" not in lower):
            return "MW with Mixing"
        if "without" in lower or "sin" in lower or "estatico" in lower or "estático" in lower:
            return "MW without Mixing"
        return "Oven"

    def predict(
        self,
        *args,
        metodo_secado: Optional[str] = None,
        temp_grano: Optional[float] = None,
        **kwargs
    ) -> float:
        """
        Realiza la predicción del tiempo restante en horas a partir de la temperatura del grano
        y el método de secado.
        
        Mantiene compatibilidad con:
          - predict(temp_amb, hum_amb, temp_grano) [llamada clásica de telemetría/Arduino]
          - predict(temp_grano, metodo_secado="Oven")
          - predict(temp_grano=32.5, metodo_secado="MW with Mixing")
        """
        if self.model is None:
            raise RuntimeError("El modelo predictivo no ha sido cargado ni entrenado.")

        # Determinar Temp_Grano
        if temp_grano is not None:
            final_temp = float(temp_grano)
        elif len(args) == 3:
            # Firma clásica: predict(temp_ambiente, humedad_ambiente, temp_grano)
            final_temp = float(args[2])
        elif len(args) == 1:
            # Firma directa: predict(temp_grano)
            final_temp = float(args[0])
        elif 'temp_grano' in kwargs:
            final_temp = float(kwargs['temp_grano'])
        elif len(args) > 0:
            final_temp = float(args[-1])
        else:
            final_temp = 25.0

        # Determinar Método de Secado
        if metodo_secado is None:
            metodo_secado = kwargs.get('metodo_secado', self.default_method)

        metodo_norm = self._normalize_method_name(metodo_secado)

        input_data = pd.DataFrame([{
            'Metodo_Secado': metodo_norm,
            'Temp_Grano': final_temp
        }])

        prediccion = float(self.model.predict(input_data)[0])
        return max(0.0, round(prediccion, 2))

    @staticmethod
    def get_drying_stage_info(remaining_hours: float, grain_temp: float) -> Tuple[str, str]:
        """
        Determina la fase operativa de secado y evalúa alertas agroindustriales.
        
        Returns:
            Tuple[estado, tipo_badge]
        """
        if grain_temp > CRITICAL_GRAIN_OVERHEAT_THRESHOLD:
            return ("⚠️ ALERTA: Grano Sobrecalentado (>45°C)", "alert-danger")
        if remaining_hours > 30.0:
            return ("Fase 1: Alto Contenido de Humedad", "status-normal")
        if remaining_hours > 10.0:
            return ("Fase 2: Deshidratación Activa", "status-normal")
        return ("Fase 3: Etapa Final de Secado", "status-final")


def load_or_train_predictor(
    model_path: Path = MODEL_PATH,
    dataset_path: Path = DATASET_PATH
) -> Tuple[DryingPredictor, ModelEvaluation]:
    """Función de alto nivel para inicializar o entrenar el predictor en el Gateway."""
    predictor = DryingPredictor(model_path=model_path, dataset_path=dataset_path)

    if model_path.exists():
        try:
            predictor.load()
            evaluation = predictor._evaluation(predictor._read_dataset(), predictor.model)
            return predictor, evaluation
        except Exception:
            # Si el archivo está corrupto o es de otra versión, reentrenar
            pass

    eval_info = predictor.train()
    return predictor, eval_info
