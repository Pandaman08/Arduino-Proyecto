"""Pruebas unitarias para los gráficos dinámicos y tabla diagnóstica de telemetría."""

import pandas as pd
from src.ui.telemetry_charts import (
    compute_dynamic_domain,
    prepare_chart_dataframe,
    build_temperature_chart,
    build_humidity_chart,
    build_telemetry_table,
)


def test_compute_dynamic_domain_avoids_flat_lines():
    # Serie de valores con variación mínima (0.1 °C)
    s = pd.Series([29.10, 29.15, 29.20])
    y_min, y_max = compute_dynamic_domain([s], min_padding=0.4)
    # Debe tener holgura para no ser plano ni partir de cero
    assert y_min < 29.10
    assert y_max > 29.20
    assert y_min > 20.0  # zero=False verificado


def test_prepare_chart_dataframe_formats_time_and_sequence():
    df = pd.DataFrame([
        {"timestamp": pd.to_datetime("2026-11-17T03:10:00Z"), "sequence": 10, "t_grano": 29.0},
        {"timestamp": pd.to_datetime("2026-11-17T03:10:02Z"), "sequence": 11, "t_grano": 29.1},
    ])
    prepared = prepare_chart_dataframe(df, max_points=10)
    assert len(prepared) == 2
    assert "time_label" in prepared.columns
    assert prepared["time_label"].iloc[0] == "03:10:00"
    assert prepared["sequence"].iloc[1] == 11


def test_build_temperature_chart_creates_layers_and_points():
    df = pd.DataFrame([
        {"timestamp": pd.to_datetime("2026-11-17T03:10:00Z"), "sequence": 1, "t_amb": 29.1, "t_grano": 29.0, "sp": 30.0},
        {"timestamp": pd.to_datetime("2026-11-17T03:10:02Z"), "sequence": 2, "t_amb": 29.2, "t_grano": 29.0, "sp": 30.0},
    ])
    chart = build_temperature_chart(df)
    assert chart is not None
    chart_dict = chart.to_dict()
    assert "layer" in chart_dict
    assert len(chart_dict["layer"]) == 3  # Ambiente, Grano, Setpoint


def test_build_humidity_chart_creates_valid_chart():
    df = pd.DataFrame([
        {"timestamp": pd.to_datetime("2026-11-17T03:10:00Z"), "sequence": 1, "hum": 73.1},
        {"timestamp": pd.to_datetime("2026-11-17T03:10:02Z"), "sequence": 2, "hum": 73.5},
    ])
    chart = build_humidity_chart(df)
    assert chart is not None
    chart_dict = chart.to_dict()
    assert chart_dict["mark"]["type"] == "line"
    assert chart_dict["mark"]["point"]["filled"] is True


def test_build_telemetry_table_formats_newest_on_top():
    df = pd.DataFrame([
        {"timestamp": pd.to_datetime("2026-11-17T03:10:00Z"), "sequence": 1, "t_amb": 29.1, "hum": 73.1, "t_grano": 29.0, "sp": 30.0, "modo": "MONITOREO", "vent": 0, "_is_authentic_physical": True},
        {"timestamp": pd.to_datetime("2026-11-17T03:10:02Z"), "sequence": 2, "t_amb": 29.2, "hum": 73.5, "t_grano": 29.1, "sp": 30.0, "modo": "MONITOREO", "vent": 150, "_is_authentic_physical": True},
    ])
    table = build_telemetry_table(df, limit=10)
    assert len(table) == 2
    # El más reciente (seq 2) debe estar arriba
    assert table["Secuencia"].iloc[0] == "#2"
    assert table["Secuencia"].iloc[1] == "#1"
    assert table["Temp. Grano"].iloc[0] == "29.10 °C"
    assert table["Ventilador"].iloc[0] == "150 PWM"
    assert "🟢" in table["Origen"].iloc[0]
