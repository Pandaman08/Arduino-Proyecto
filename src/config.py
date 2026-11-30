"""
Módulo de Configuración Global del Gateway IoT.
Centraliza constantes de hardware, límites físicos de sensores y rutas agnósticas al SO.
"""

from pathlib import Path
from typing import List

# ==============================================================================
# RUTAS DEL SISTEMA (Multiplataforma con Pathlib)
# ==============================================================================
BASE_DIR: Path = Path(__file__).resolve().parent.parent
DATA_DIR: Path = BASE_DIR / "data"
MODELS_DIR: Path = BASE_DIR / "models"
FIRMWARE_DIR: Path = BASE_DIR / "firmware"

# Asegurar existencia de directorios de almacenamiento
DATA_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)

DATASET_PATH: Path = DATA_DIR / "dataset_secado_cafe.csv"
MODEL_PATH: Path = MODELS_DIR / "modelo_secado.pkl"
EXPERIMENTS_DB_PATH: Path = DATA_DIR / "experimentos.db"

# ==============================================================================
# PARÁMETROS DE HARDWARE Y COMUNICACIÓN SERIAL
# ==============================================================================
BAUD_RATES: List[int] = [9600, 19200, 38400, 57600, 115200]
DEFAULT_BAUDRATE: int = 9600
SERIAL_TIMEOUT_SECONDS: float = 2.5
SERIAL_STABILIZATION_DELAY: float = 1.5

# ==============================================================================
# LÍMITES FÍSICOS DE SENSORES Y SEGURIDAD AGRONÓMICA
# ==============================================================================
TEMP_MIN_CELSIUS: float = -10.0
TEMP_MAX_CELSIUS: float = 80.0
HUM_MIN_PERCENT: float = 0.0
HUM_MAX_PERCENT: float = 100.0
TEMP_GRANO_MAX_CELSIUS: float = 85.0

# Umbral crítico: Temperaturas de grano superiores a 45°C dañan el embrión y degradan la taza
CRITICAL_GRAIN_OVERHEAT_THRESHOLD: float = 45.0

# ==============================================================================
# PARÁMETROS DEL MODELO DE MACHINE LEARNING (Dataset Zenodo 10.5281/zenodo.16729583)
# ==============================================================================
FEATURE_COLUMNS: List[str] = ['Metodo_Secado', 'Temp_Grano']
TARGET_COLUMN: str = 'Tiempo_Restante_Horas'
RF_N_ESTIMATORS: int = 100
RF_MAX_DEPTH: int = 12
RF_RANDOM_STATE: int = 42

# Métodos experimentales de secado (Alfaifi & Mohamed, 2025)
DRYING_METHODS: List[str] = ["Oven", "MW with Mixing", "MW without Mixing"]
DEFAULT_DRYING_METHOD: str = "Oven"
DATASET_CITATION: str = "Alfaifi & Mohamed (2025), DOI: 10.5281/zenodo.16729583"

# Capacidad del búfer histórico en memoria de la UI
HISTORY_MAX_ROWS: int = 60

# ==============================================================================
# PARÁMETROS DE CONTROL TÉRMICO Y TOLERANCIAS ARDUINO (PROTOTIPO DEMO EN VIVO)
# ==============================================================================
# Calibrado -15°C respecto a la escala agroindustrial real (38°C -> 23°C)
# para permitir demostración práctica inmediata a temperatura ambiente de aula/laboratorio
DEFAULT_IDEAL_TEMP: float = 23.0
TOLERANCIA_IDEAL_TEMP: float = 0.8  # ±0.8°C: Verde, Fan OFF
UMBRAL_CERCA_TEMP: float = 2.2      # <= 2.2°C: Amarillo, Fan 60%
                                   # > 2.2°C: Rojo, Fan 100%

# ==============================================================================
# LÍMITES AGRONÓMICOS DE TEMPERATURA DE SECADO (Estándares SCA y Cenicafé)
# ==============================================================================
# El secado de café de especialidad debe mantenerse entre 35°C y 40°C en masa de grano.
# Temperaturas superiores a 42-45°C dañan irreversiblemente el embrión y degradan la taza.
AGRONOMIC_MIN_SAFE_TEMP: float = 35.0
AGRONOMIC_MAX_SAFE_TEMP: float = 40.0
CRITICAL_GRAIN_OVERHEAT_THRESHOLD: float = 45.0
