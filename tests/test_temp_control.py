"""
Pruebas Unitarias para el Control de Temperatura y Evaluación Agronómica del Grano.
Valida límites bioseguros (SCA / Cenicafé), semáforo térmico y modulación de ventilador.
"""

import pytest
from src.ml.regional_drying import (
    evaluate_thermal_state,
    get_agronomic_safety_range,
    is_grain_overheated,
    calculate_optimal_setpoint,
)
from src.config import (
    DEFAULT_IDEAL_TEMP,
    TOLERANCIA_IDEAL_TEMP,
    UMBRAL_CERCA_TEMP,
    CRITICAL_GRAIN_OVERHEAT_THRESHOLD,
    AGRONOMIC_MIN_SAFE_TEMP,
    AGRONOMIC_MAX_SAFE_TEMP,
)


def test_agronomic_safety_range():
    """Valida que los límites agronómicos respeten la ventana biosegura (35°C a 40°C)."""
    min_temp, max_temp = get_agronomic_safety_range()
    assert min_temp == 35.0
    assert max_temp == 40.0
    assert min_temp == AGRONOMIC_MIN_SAFE_TEMP
    assert max_temp == AGRONOMIC_MAX_SAFE_TEMP


def test_is_grain_overheated_critical_threshold():
    """Valida la detección del umbral crítico letal (45°C)."""
    assert not is_grain_overheated(38.0)
    assert not is_grain_overheated(40.0)
    assert not is_grain_overheated(45.0)
    assert is_grain_overheated(45.1)
    assert is_grain_overheated(50.0)


def test_evaluate_thermal_state_green_target_reached():
    """Valida el encendido de LED Verde y apagado de ventilador cuando se alcanza la temperatura ideal (±0.8°C)."""
    ideal = 23.0  # Escala prototipo para demostración en vivo
    
    # Exactamente en la ideal o dentro de la tolerancia de ±0.8°C (22.2°C a 23.8°C)
    for temp in [23.0, 23.5, 22.3, 23.8, 22.2]:
        state, led, pwm, label = evaluate_thermal_state(measured_temp=temp, ideal_temp=ideal)
        assert state == "IDEAL_ALCANZADA"
        assert led == "VERDE"
        assert pwm == 0  # Ventilador apagado
        assert "Apagado" in label


def test_evaluate_thermal_state_yellow_on_the_way():
    """Valida LED Amarillo y ventilador a 60% (PWM 153) cuando está en camino (0.8°C a 2.2°C)."""
    ideal = 23.0
    
    # Temperaturas a distancia intermedia (23.9°C a 25.2°C o 20.8°C a 22.1°C)
    for temp in [23.9, 24.5, 25.2, 22.1, 21.0]:
        state, led, pwm, label = evaluate_thermal_state(measured_temp=temp, ideal_temp=ideal)
        assert state == "EN_CAMINO"
        assert led == "AMARILLO"
        assert pwm == 153  # ~60% PWM
        assert "60%" in label


def test_evaluate_thermal_state_red_far_from_target():
    """Valida LED Rojo y ventilador a 100% (PWM 255) cuando falta mucho o hay desviación (> 2.2°C)."""
    ideal = 23.0
    
    # Temperaturas lejanas (> 25.2°C o < 20.8°C)
    for temp in [25.5, 27.0, 30.0, 20.0, 15.0]:
        state, led, pwm, label = evaluate_thermal_state(measured_temp=temp, ideal_temp=ideal)
        assert state == "FALTA_MUCHO"
        assert led == "ROJO"
        assert pwm == 255  # 100% PWM
        assert "100%" in label


def test_calculate_optimal_setpoint():
    """Valida el cálculo de consigna según psicrometría y límites SCA."""
    # Escala prototipo (~23°C base)
    assert calculate_optimal_setpoint(24.0, 60.0, is_prototype_scale=True) == 23.0
    assert calculate_optimal_setpoint(24.0, 80.0, is_prototype_scale=True) == 24.0  # Alta humedad: +1°C
    assert calculate_optimal_setpoint(24.0, 40.0, is_prototype_scale=True) == 22.0  # Baja humedad: -1°C

    # Escala real agroindustrial (38°C base, límites 35°C a 40°C)
    assert calculate_optimal_setpoint(28.0, 60.0, is_prototype_scale=False) == 38.0
    assert calculate_optimal_setpoint(28.0, 85.0, is_prototype_scale=False) == 39.0
    assert calculate_optimal_setpoint(28.0, 35.0, is_prototype_scale=False) == 37.0


