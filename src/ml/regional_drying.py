"""
Módulo de Control Térmico Agronómico y Evaluación de Histéresis.
Gestiona la clasificación del lazo térmico cerrado y verifica los límites
seguros del secado de café según normas agronómicas (SCA / Cenicafé).
"""

from typing import Tuple
from ..config import (
    DEFAULT_IDEAL_TEMP,
    TOLERANCIA_IDEAL_TEMP,
    UMBRAL_CERCA_TEMP,
    CRITICAL_GRAIN_OVERHEAT_THRESHOLD,
    AGRONOMIC_MIN_SAFE_TEMP,
    AGRONOMIC_MAX_SAFE_TEMP,
)


def get_agronomic_safety_range() -> Tuple[float, float]:
    """Retorna el rango térmico agronómicamente seguro para masa de café (°C)."""
    return (AGRONOMIC_MIN_SAFE_TEMP, AGRONOMIC_MAX_SAFE_TEMP)


def calculate_optimal_setpoint(
    temp_amb: float,
    hum_amb: float,
    is_prototype_scale: bool = True
) -> float:
    """
    Calcula la consigna térmica óptima (Setpoint) según estándares SCA y psicrometría del aire:
    - Escala Prototipo (aula/laboratorio): 23.0 °C base (rango seguro 20.0°C a 25.0°C).
    - Escala Real (campo agroindustrial): 38.0 °C base (rango seguro 35.0°C a 40.0°C).
    Ajuste psicrométrico: a mayor humedad ambiental (>75%), eleva moderadamente la meta (+1.0°C)
    para favorecer la evaporación sin rebasar el límite biofísico de calidad.
    """
    base_temp = DEFAULT_IDEAL_TEMP if is_prototype_scale else 38.0
    if hum_amb > 75.0:
        ajuste = 1.0
    elif hum_amb < 50.0:
        ajuste = -1.0
    else:
        ajuste = 0.0

    max_limit = 25.0 if is_prototype_scale else AGRONOMIC_MAX_SAFE_TEMP
    min_limit = 20.0 if is_prototype_scale else AGRONOMIC_MIN_SAFE_TEMP
    return round(min(max(base_temp + ajuste, min_limit), max_limit), 1)


def is_grain_overheated(measured_temp: float) -> bool:
    """Indica si la temperatura del grano supera el umbral crítico letal (45°C)."""
    return measured_temp > CRITICAL_GRAIN_OVERHEAT_THRESHOLD


def evaluate_thermal_state(
    measured_temp: float,
    ideal_temp: float
) -> Tuple[str, str, int, str]:
    """
    Evalúa la proximidad de la temperatura medida respecto a la temperatura ideal
    y determina el estado de los indicadores luminosos y el ventilador.
    
    Retorna una tupla con:
        (estado_codigo, color_led, pwm_ventilador, etiqueta_ventilador)
        
    Valores posibles de color_led:
        - 'VERDE': Ideal alcanzada (|error| <= 0.8°C), Fan 0
        - 'AMARILLO': En camino (0.8°C < |error| <= 2.2°C), Fan 153 (60%)
        - 'ROJO': Falta mucho (|error| > 2.2°C), Fan 255 (100%)
    """
    error = round(abs(measured_temp - ideal_temp), 2)

    if error <= TOLERANCIA_IDEAL_TEMP:
        return (
            "IDEAL_ALCANZADA",
            "VERDE",
            0,
            "0% (Apagado - Meta alcanzada)"
        )
    elif error <= UMBRAL_CERCA_TEMP:
        return (
            "EN_CAMINO",
            "AMARILLO",
            153,
            "60% (PWM 153 - Estabilización)"
        )
    else:
        return (
            "FALTA_MUCHO",
            "ROJO",
            255,
            "100% (PWM 255 - Máxima convección)"
        )
