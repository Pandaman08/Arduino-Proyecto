"""
Módulo de visualización avanzada para telemetría IoT en tiempo real.
Genera gráficos interactivos Altair con escalado dinámico de alta resolución,
marcadores por muestra y tablas de diagnóstico.
"""

from typing import Optional, Tuple
import altair as alt
import pandas as pd


def compute_dynamic_domain(
    series_list: list[pd.Series],
    min_padding: float = 0.5,
    padding_ratio: float = 0.15,
    hard_min: Optional[float] = None,
    hard_max: Optional[float] = None,
) -> Tuple[float, float]:
    """Calcula un dominio Y ajustado dinámicamente con holgura para evitar líneas planas."""
    all_values = []
    for s in series_list:
        if s is not None and not s.empty:
            valid = s.dropna()
            if not valid.empty:
                all_values.extend(valid.tolist())

    if not all_values:
        return (0.0, 100.0)

    val_min = float(min(all_values))
    val_max = float(max(all_values))
    diff = val_max - val_min
    padding = max(min_padding, diff * padding_ratio)

    y_min = val_min - padding
    y_max = val_max + padding

    if hard_min is not None:
        y_min = max(hard_min, y_min)
    if hard_max is not None:
        y_max = min(hard_max, y_max)

    return (round(y_min, 2), round(y_max, 2))


def prepare_chart_dataframe(df: pd.DataFrame, max_points: int = 60) -> pd.DataFrame:
    """Prepara y recorta los datos más recientes para graficar con etiquetas legibles."""
    if df.empty:
        return pd.DataFrame()

    chart_df = df.tail(max_points).copy()
    if "timestamp" in chart_df.columns:
        if pd.api.types.is_datetime64_any_dtype(chart_df["timestamp"]):
            chart_df["time_label"] = chart_df["timestamp"].dt.strftime("%H:%M:%S")
        else:
            chart_df["time_label"] = chart_df["timestamp"].astype(str).str.slice(-9, -1)
    else:
        chart_df["time_label"] = [str(i) for i in range(len(chart_df))]

    if "sequence" not in chart_df.columns:
        chart_df["sequence"] = chart_df.get("seq", range(1, len(chart_df) + 1))

    return chart_df


def build_temperature_chart(df: pd.DataFrame, max_points: int = 60) -> Optional[alt.Chart]:
    """
    Construye un gráfico Altair de alta resolución para temperaturas (°C).
    Escala el eje Y según la variación real (zero=False), dibuja puntos en cada muestra
    y aplica colores diferenciados de alto contraste.
    """
    data = prepare_chart_dataframe(df, max_points)
    if data.empty or "t_grano" not in data.columns:
        return None

    series = [data["t_grano"]]
    if "t_amb" in data.columns:
        series.append(data["t_amb"])
    if "sp" in data.columns and data["sp"].notna().any():
        series.append(data["sp"])

    y_min, y_max = compute_dynamic_domain(series, min_padding=0.4, padding_ratio=0.15)
    y_scale = alt.Scale(domain=[y_min, y_max], zero=False)
    x_enc = alt.X("time_label:N", title="Hora de lectura (UTC)", axis=alt.Axis(labelAngle=-30))

    # 1. Línea Temp. Grano (Naranja/Ámbar, destacada con puntos rellenos)
    line_grano = alt.Chart(data).mark_line(
        point=alt.OverlayMarkDef(size=60, filled=True, color="#ea580c"),
        strokeWidth=2.8,
        color="#ea580c"
    ).encode(
        x=x_enc,
        y=alt.Y("t_grano:Q", title="Temperatura (°C)", scale=y_scale),
        tooltip=[
            alt.Tooltip("sequence:Q", title="Secuencia"),
            alt.Tooltip("time_label:N", title="Hora"),
            alt.Tooltip("t_grano:Q", title="Grano (°C)", format=".2f"),
            alt.Tooltip("t_amb:Q", title="Ambiente (°C)", format=".2f"),
        ]
    )

    layers = [line_grano]

    # 2. Línea Temp. Ambiente (Azul tecnológico con puntos)
    if "t_amb" in data.columns:
        line_amb = alt.Chart(data).mark_line(
            point=alt.OverlayMarkDef(size=45, filled=True, color="#0284c7"),
            strokeWidth=2.0,
            color="#0284c7"
        ).encode(
            x=x_enc,
            y=alt.Y("t_amb:Q", scale=y_scale),
            tooltip=[
                alt.Tooltip("sequence:Q", title="Secuencia"),
                alt.Tooltip("time_label:N", title="Hora"),
                alt.Tooltip("t_amb:Q", title="Ambiente (°C)", format=".2f"),
            ]
        )
        layers.insert(0, line_amb)

    # 3. Línea de Setpoint (Rojo segmentado)
    if "sp" in data.columns and data["sp"].notna().any():
        line_sp = alt.Chart(data).mark_line(
            strokeDash=[6, 4],
            strokeWidth=1.8,
            color="#dc2626"
        ).encode(
            x=x_enc,
            y=alt.Y("sp:Q", scale=y_scale),
            tooltip=[
                alt.Tooltip("sp:Q", title="Setpoint (°C)", format=".2f"),
            ]
        )
        layers.append(line_sp)

    chart = alt.layer(*layers).properties(
        title=alt.TitleParams(
            text="Temperaturas: Grano (Naranja) vs Ambiente (Azul) vs Consigna (Rojo)",
            subtitle=f"Rango dinámico: {y_min:.2f} °C a {y_max:.2f} °C · Puntos = muestras físicas reales",
            fontSize=13,
            subtitleFontSize=11,
            subtitleColor="#64748b"
        ),
        height=280
    ).interactive()

    return chart


def build_humidity_chart(df: pd.DataFrame, max_points: int = 60) -> Optional[alt.Chart]:
    """Construye un gráfico Altair de alta resolución para Humedad Ambiental (%)."""
    data = prepare_chart_dataframe(df, max_points)
    if data.empty or "hum" not in data.columns:
        return None

    y_min, y_max = compute_dynamic_domain(
        [data["hum"]], min_padding=1.5, padding_ratio=0.20, hard_min=0.0, hard_max=100.0
    )
    y_scale = alt.Scale(domain=[y_min, y_max], zero=False)
    x_enc = alt.X("time_label:N", title="Hora de lectura (UTC)", axis=alt.Axis(labelAngle=-30))

    line_hum = alt.Chart(data).mark_line(
        point=alt.OverlayMarkDef(size=55, filled=True, color="#059669"),
        strokeWidth=2.4,
        color="#059669"
    ).encode(
        x=x_enc,
        y=alt.Y("hum:Q", title="Humedad Relativa (%)", scale=y_scale),
        tooltip=[
            alt.Tooltip("sequence:Q", title="Secuencia"),
            alt.Tooltip("time_label:N", title="Hora"),
            alt.Tooltip("hum:Q", title="Humedad (%)", format=".1f"),
        ]
    ).properties(
        title=alt.TitleParams(
            text="Humedad Ambiental (%) - Sensor DHT",
            subtitle=f"Rango dinámico: {y_min:.1f} % a {y_max:.1f} % · Sensor DHT22",
            fontSize=13,
            subtitleFontSize=11,
            subtitleColor="#64748b"
        ),
        height=280
    ).interactive()

    return line_hum


def build_telemetry_table(df: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    """Formatea las últimas N lecturas en orden inverso para visualización clara."""
    if df.empty:
        return pd.DataFrame()

    recent = df.tail(limit).copy()
    rows = []

    for _, row in recent.iloc[::-1].iterrows():
        ts = row.get("timestamp")
        if isinstance(ts, pd.Timestamp):
            hora_str = ts.strftime("%H:%M:%S")
        elif isinstance(ts, str):
            hora_str = ts.split("T")[-1].replace("Z", "")[:8]
        else:
            hora_str = str(ts)

        seq = row.get("sequence", row.get("seq", "—"))
        t_amb = f"{float(row['t_amb']):.2f} °C" if pd.notna(row.get("t_amb")) else "—"
        hum = f"{float(row['hum']):.1f} %" if pd.notna(row.get("hum")) else "—"
        t_grano = f"{float(row['t_grano']):.2f} °C" if pd.notna(row.get("t_grano")) else "—"

        sp_val = row.get("sp", row.get("t_ideal"))
        sp = f"{float(sp_val):.1f} °C" if pd.notna(sp_val) else "—"

        modo = str(row.get("modo", "—")).upper()

        vent_val = row.get("vent", row.get("ventilador_pwm"))
        vent = f"{int(vent_val)} PWM" if pd.notna(vent_val) else "0 PWM"

        origen = "🟢 Físico (Nano)" if row.get("_is_authentic_physical") else ("🟡 Simulado" if row.get("simulado") else "⚠️ Remoto")

        rows.append({
            "Secuencia": f"#{seq}",
            "Hora (UTC)": hora_str,
            "Temp. Grano": t_grano,
            "Temp. Ambiente": t_amb,
            "Humedad": hum,
            "Setpoint": sp,
            "Modo": modo,
            "Ventilador": vent,
            "Origen": origen,
        })

    return pd.DataFrame(rows)
