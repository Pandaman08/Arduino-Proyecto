"""Plataforma Streamlit de monitoreo y experimentación IoT.

Streamlit no abre el puerto serial: el puente independiente se encarga de
Arduino y esta interfaz consume MQTT o ejecuta una demostración explícita.
"""

import uuid
from datetime import datetime, timezone
from typing import Any, Optional
import os

import pandas as pd
import streamlit as st

from src.analysis import calculate_experiment_indicators, compare_experiments, statistical_tests
from src.analysis.reports import comparison_pdf, dataframe_csv, dataframe_excel, line_chart_png
from src.config import CRITICAL_GRAIN_OVERHEAT_THRESHOLD, MODEL_PATH
from src.hardware.serial_manager import generate_simulated_telemetry
from src.ml.model_manager import load_or_train_predictor
from src.ml.regional_drying import calculate_optimal_setpoint
from src.persistence import (
    ExperimentManager, ExperimentPhase, ExperimentStatus, GrainType,
    HistoryRepository, MeasurementOrigin, initialize_database,
)
from src.mqtt.config import load_dotenv
load_dotenv()
from src.mqtt.streamlit_adapter import StreamlitMqttConnection
from src.services.monitoring import TelemetryProcessor
from src.services.bridge_process import BridgeProcessManager
from src.ui import CUSTOM_CSS, render_footer, render_header
from src.ui.telemetry_charts import (
    build_temperature_chart,
    build_humidity_chart,
    build_telemetry_table,
)


st.set_page_config(page_title="Secado IoT | Café y Cacao", page_icon="☕", layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


@st.cache_resource(show_spinner="Inicializando base de datos...")
def get_database():
    return initialize_database(recover_interrupted=True)


@st.cache_resource(show_spinner="Cargando Random Forest...")
def get_predictor():
    return load_or_train_predictor()


@st.cache_resource(show_spinner="Preparando consumidor MQTT...")
def get_mqtt():
    return StreamlitMqttConnection()


@st.cache_resource(show_spinner=False)
def get_bridge_manager():
    return BridgeProcessManager()


database = get_database()
manager = ExperimentManager(database)
history_repo = HistoryRepository(database)
predictor, model_eval = get_predictor()
mqtt_connection = get_mqtt()
mqtt_subscriber, mqtt_status = mqtt_connection.get()
bridge_manager = get_bridge_manager()
processor = TelemetryProcessor(predictor)


def init_state() -> None:
    defaults: dict[str, Any] = {
        "page": "Dashboard general", "demo_mode": False, "selected_node": os.getenv("MQTT_NODE_ID", "secador_01"),
        "telemetry": [], "last_ack": None, "last_state": None, "last_error": None,
        "invalid_messages": 0, "pending_command": None, "sim_sequence": 0,
        "sim_grain": 28.5, "current_experiment_id": None, "command_log": [],
        "model_eval": model_eval, "prototype_scale": True,
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def poll_mqtt() -> None:
    if mqtt_subscriber is None:
        return
    for message in mqtt_subscriber.poll():
        topic = message.pop("_topic", "")
        if topic.endswith("/ack"):
            st.session_state.last_ack = message
            st.session_state.command_log.append({"timestamp": message.get("timestamp", utc_now()), **message})
            pending = st.session_state.pending_command
            if (pending and message.get("accepted") is False and not message.get("_retained")
                    and pending.get("request_id") == message.get("request_id")
                    and pending.get("node_id") == message.get("node_id")
                    and pending.get("command") == message.get("command")):
                st.session_state.last_error = "Comando rechazado; la corrida no cambia de estado."
                st.session_state.pending_command = None
                continue
            if (pending and message.get("accepted") is True
                    and message.get("source") == "firmware" and message.get("correlated") is True
                    and message.get("phase") == "applied" and not message.get("_retained")
                    and pending.get("request_id") == message.get("request_id")
                    and pending.get("node_id") == message.get("node_id")
                    and pending.get("command") == message.get("command")):
                if pending["action"] == "start":
                    try:
                        manager.start(pending["experiment_id"])
                        st.session_state.current_experiment_id = pending["experiment_id"]
                    except (KeyError, ValueError) as error:
                        st.session_state.last_error = str(error)
                elif pending["action"] == "pause":
                    try:
                        manager.pause(pending["experiment_id"])
                    except (KeyError, ValueError) as error:
                        st.session_state.last_error = str(error)
                elif pending["action"] == "resume":
                    try:
                        manager.resume(pending["experiment_id"])
                    except (KeyError, ValueError) as error:
                        st.session_state.last_error = str(error)
                st.session_state.pending_command = None
        elif topic.endswith("/estado"):
            st.session_state.last_state = message
        elif topic.endswith("/telemetria"):
            message["_received_at"] = utc_now()
            # Identificar telemetría física auténtica del microcontrolador:
            # - No está marcada como simulada
            # - Secuencia incremental válida (> 0)
            # - Modo operativo del firmware ('MONITOREO' o 'CONTROL')
            # Los mensajes sintéticos del simulador remoto en EMQX no tienen secuencia ni modo.
            is_authentic = (
                not message.get("simulado", False)
                and int(message.get("sequence", 0) or 0) > 0
                and str(message.get("modo", "")).upper() in {"MONITOREO", "CONTROL"}
            )
            message["_is_authentic_physical"] = is_authentic
            if not is_authentic and not message.get("simulado", False):
                message["_external_synthetic"] = True
                physical_node = os.getenv("MQTT_NODE_ID", "secador_01")
                if message.get("node_id") == physical_node:
                    # Descartar paquetes remotos sintéticos no firmados que coincidan con el nodo físico local
                    continue
            st.session_state.telemetry.append(message)
            st.session_state.telemetry = st.session_state.telemetry[-300:]
    pending = st.session_state.pending_command
    if pending and pending.get("created_at"):
        created = datetime.fromisoformat(pending["created_at"].replace("Z", "+00:00"))
        if (datetime.now(timezone.utc) - created).total_seconds() >= 15:
            st.session_state.last_error = "Sin confirmación correlacionada del Arduino; resultado desconocido."
            st.session_state.pending_command = None


def publish_command(command: str, action: Optional[str] = None, experiment_id: Optional[int] = None) -> bool:
    if mqtt_subscriber is None or not mqtt_subscriber.is_connected:
        st.warning("MQTT no está conectado. Activa MQTT_STREAMLIT_ENABLED y verifica EMQX.")
        return False
    request_id = uuid.uuid4().hex[:12]
    try:
        mqtt_subscriber.publish_command(st.session_state.selected_node, command, request_id)
    except Exception as error:
        st.session_state.last_error = str(error)
        st.error(f"No se pudo enviar el comando: {error}")
        return False
    st.session_state.pending_command = {"request_id": request_id, "node_id": st.session_state.selected_node, "command": command, "action": action, "experiment_id": experiment_id, "created_at": utc_now()}
    return True


def demo_reading() -> None:
    current = st.session_state.telemetry[-1] if st.session_state.telemetry else None
    previous = float(current.get("t_grano", st.session_state.sim_grain)) if current else st.session_state.sim_grain
    reading = generate_simulated_telemetry(23.0, previous)
    st.session_state.sim_sequence += 1
    st.session_state.sim_grain = reading.temp_grano
    payload = {
        "node_id": "sim1", "timestamp": utc_now(), "sequence": st.session_state.sim_sequence,
        "t_amb": reading.temp_ambiente, "hum": reading.humedad_ambiente,
        "t_grano": reading.temp_grano, "sp": 23.0, "modo": "MONITOREO",
        "simulado": True, "version": "1.0",
    }
    st.session_state.telemetry.append(payload)
    st.session_state.telemetry = st.session_state.telemetry[-300:]


def current_frame() -> Optional[dict]:
    node = st.session_state.selected_node
    is_physical = not node.startswith("sim")
    candidates = [item for item in st.session_state.telemetry if item.get("node_id") == node]
    if not candidates:
        return None
    if is_physical:
        # Para el nodo físico, solo aceptar lecturas auténticas del hardware local
        authentic = [item for item in candidates if item.get("_is_authentic_physical", False)]
        return authentic[-1] if authentic else None
    return candidates[-1]


def frame_df() -> pd.DataFrame:
    node = st.session_state.selected_node
    is_physical = not node.startswith("sim")
    if is_physical:
        rows = [
            item for item in st.session_state.telemetry
            if item.get("node_id") == node and item.get("_is_authentic_physical", False) and "t_grano" in item
        ]
    else:
        rows = [
            item for item in st.session_state.telemetry
            if item.get("node_id") == node and "t_grano" in item
        ]
    if not rows:
        return pd.DataFrame()
    df = pd.DataFrame(rows)
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
    return df.sort_values("timestamp")


def metric_value(value: Any, suffix: str = "") -> str:
    return "No disponible" if value is None else f"{value}{suffix}"


def render_sidebar() -> None:
    st.sidebar.title("☕ Secado IoT")
    st.sidebar.caption("Plataforma de monitoreo experimental")
    st.sidebar.radio("Sección", [
        "Dashboard general", "Gestión de experimentos", "Control de hardware", "IA y diagnóstico",
    ], key="page")
    st.sidebar.divider()
    
    physical_node = os.getenv("MQTT_NODE_ID", "secador_01")
    node_list = [
        physical_node,
        "sim1", "sim2", "sim3", "sim4",
        "secador_02", "secador_03", "secador_04", "secador_05",
    ]
    seen = set()
    node_options = [x for x in node_list if not (x in seen or seen.add(x))]

    configured_port = os.getenv("SERIAL_PORT", "COM5" if os.name == "nt" else "/dev/ttyUSB0")

    def format_node_label(node: str) -> str:
        if node == physical_node:
            active_port = bridge_manager.port or configured_port
            return f"🟢 {node} (Físico {active_port})"
        if node.startswith("sim"):
            return f"🟡 {node} (Simulado local)"
        return f"📡 {node} (Remoto EMQX)"

    st.sidebar.selectbox("Nodo", node_options, key="selected_node", format_func=format_node_label)
    default_port = configured_port
    st.sidebar.text_input("Puerto serial del puente", value=default_port, key="bridge_port")
    st.sidebar.number_input("Baudios", min_value=1200, max_value=115200, value=9600, step=1200, key="bridge_baudrate")
    st.sidebar.checkbox("Modo demostración (datos simulados)", key="demo_mode")
    mqtt_online = bool(mqtt_subscriber and mqtt_subscriber.is_connected)
    st.sidebar.markdown(f"**EMQX:** {'🟢 Conectado' if mqtt_online else '🔴 No disponible'}")
    st.sidebar.caption(mqtt_status)
    if st.sidebar.button("Reconectar EMQX", help="Recarga .env y vuelve a conectar sin reiniciar Streamlit."):
        with st.spinner("Conectando con EMQX..."):
            mqtt_connection.get(force=True)
        st.rerun()
    st.sidebar.markdown(f"**Puente Serial/MQTT:** {bridge_manager.status()}")
    if bridge_manager.running:
        if st.sidebar.button("⏹ Detener puente", use_container_width=True):
            bridge_manager.stop()
            st.rerun()
    else:
        if st.sidebar.button("▶ Iniciar puente", type="primary", use_container_width=True):
            selected_node = st.session_state.selected_node
            if selected_node.startswith("sim"):
                st.sidebar.error("Selecciona un nodo físico para iniciar el puente serial.")
            elif bridge_manager.start(st.session_state.bridge_port, selected_node, int(st.session_state.bridge_baudrate)):
                st.sidebar.success("Puente iniciado")
            else:
                st.sidebar.error(f"No se pudo iniciar el puente: {bridge_manager.last_error}")
            st.rerun()
    st.sidebar.divider()
    st.sidebar.toggle("🔄 Refresco automático (2s)", value=True, key="live_auto_refresh", help="Actualiza las gráficas y métricas cada 2 segundos sin recargar la página.")
    st.sidebar.markdown(f"**Telemetría en memoria:** `{len(st.session_state.telemetry)} muestras`")
    st.sidebar.divider()
    st.sidebar.markdown("**Método de secado (ML):**")
    st.sidebar.selectbox(
        "Método de secado",
        options=["Horno Convectivo (Oven)", "Microondas con Mezclado (MW with Mixing)", "Microondas sin Mezclado (MW without Mixing)"],
        index=0,
        key="selected_drying_method",
        help="Calibrado con dataset público Zenodo 10.5281/zenodo.16729583 (Alfaifi & Mohamed, 2025)"
    )
    st.sidebar.caption("Dataset: Alfaifi & Mohamed (2025), DOI: 10.5281/zenodo.16729583")
    if st.sidebar.button("🗑️ Limpiar historial visual", use_container_width=True, help="Elimina las lecturas en memoria de Streamlit para reiniciar las gráficas."):
        st.session_state.telemetry = []
        st.rerun()
    if st.sidebar.button("Actualizar", width="stretch"):
        st.rerun()


def render_dashboard() -> None:
    st.header("Dashboard general")
    if st.session_state.demo_mode:
        if st.button("▶ Generar lectura simulada", type="primary"):
            demo_reading()
            st.rerun()
        st.info("Modo demostración activo: los datos están etiquetados como simulados y no son mediciones experimentales reales.")

    render_live_telemetry_section()


@st.fragment(run_every=2)
def render_live_telemetry_section() -> None:
    poll_mqtt()

    auto_refresh_on = st.session_state.get("live_auto_refresh", True)
    if not auto_refresh_on:
        st.warning("⏸️ **Refresco automático pausado en la barra lateral.** Activa el interruptor '🔄 Refresco automático (2s)' o pulsa 'Actualizar' para recibir las mediciones en vivo.")

    frame = current_frame()
    has_real_telemetry = bool(frame and frame.get("_is_authentic_physical", False))

    if frame:
        active_channel = bridge_manager.port or os.getenv("SERIAL_PORT", "COM5" if os.name == "nt" else "/dev/ttyUSB0")
        if frame.get("_is_authentic_physical"):
            st.markdown(f"""
            <div style="background: linear-gradient(90deg, #14532d 0%, #166534 100%); border-left: 6px solid #22c55e; border-radius: 8px; padding: 12px 18px; color: white; margin-bottom: 16px;">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                    <div>
                        <span style="font-weight: 700; font-size: 1.05rem; letter-spacing: 0.5px;">🟢 ARDUINO NANO FÍSICO CONECTADO Y TRANSMITIENDO EN VIVO</span>
                        <div style="font-size: 0.88rem; color: #bbf7d0; margin-top: 4px;">
                            Nodo: <b>{frame.get('node_id')}</b> · Secuencia: <b>#{frame.get('sequence')}</b> · Modo: <b>{frame.get('modo')}</b> · Ventilador: <b>{frame.get('vent')} PWM</b>
                        </div>
                    </div>
                    <div style="text-align: right; font-size: 0.82rem; color: #86efac;">
                        Hora de recepción: <b>{frame.get('timestamp', utc_now())[-9:-1] if 'T' in str(frame.get('timestamp')) else frame.get('timestamp')} UTC</b><br>
                        Canal: <b>{active_channel} ➔ EMQX (WSS/TLS)</b>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        elif frame.get("simulado"):
            st.markdown("""
            <div style="background: linear-gradient(90deg, #713f12 0%, #854d0e 100%); border-left: 6px solid #eab308; border-radius: 8px; padding: 10px 16px; color: white; margin-bottom: 14px;">
                <b>🟡 TELEMETRÍA SIMULADA LOCAL</b> · Datos sintéticos generados para demostración.
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="background: linear-gradient(90deg, #7f1d1d 0%, #991b1b 100%); border-left: 6px solid #ef4444; border-radius: 8px; padding: 10px 16px; color: white; margin-bottom: 14px;">
                <b>⚠️ TRANSMISIÓN EXTERNA REMOTA DETECTADA</b> · Este nodo no cuenta con firma del Arduino físico local.
            </div>
            """, unsafe_allow_html=True)

    cols = st.columns(4)
    cols[0].metric("EMQX", "Conectado" if mqtt_subscriber and mqtt_subscriber.is_connected else "No disponible")
    cols[1].metric("Puente Python", "Activo" if bridge_manager.running else "Detenido")
    cols[2].metric("Arduino Nano", "Telemetría recibida" if has_real_telemetry else ("Dato no verificado" if frame else "No disponible"))
    cols[3].metric("Nodo activo", st.session_state.selected_node)

    cols = st.columns(4)
    cols[0].metric("Temp. ambiente", metric_value(frame.get("t_amb") if frame else None, " °C"))
    cols[1].metric("Humedad ambiente", metric_value(frame.get("hum") if frame else None, " %"))
    cols[2].metric("Temp. grano", metric_value(frame.get("t_grano") if frame else None, " °C"))
    cols[3].metric("Setpoint (Consigna)", metric_value(frame.get("sp") if frame else None, " °C"))

    active = None
    if st.session_state.current_experiment_id:
        try:
            active = manager.get_experiment(st.session_state.current_experiment_id)
        except KeyError:
            active = None
    if active:
        st.caption(f"Corrida actual: **{active.run_code}** | Grano: {active.grain_type} | Fase: {active.phase.upper()} | Estado: {active.status}")

    predicted = None
    if frame:
        try:
            metodo_sel = st.session_state.get("selected_drying_method", "Oven")
            predicted = predictor.predict(
                float(frame["t_amb"]), float(frame["hum"]), float(frame["t_grano"]),
                metodo_secado=metodo_sel
            )
        except (KeyError, TypeError, ValueError, RuntimeError):
            predicted = None

    elapsed = None
    if active and active.started_at_utc:
        try:
            elapsed = (datetime.now(timezone.utc) - datetime.fromisoformat(active.started_at_utc.replace("Z", "+00:00"))).total_seconds() / 3600
        except ValueError:
            elapsed = None

    metodo_sel = st.session_state.get("selected_drying_method", "Horno Convectivo (Oven)")
    cols = st.columns(2)
    cols[0].metric("Ventilador", metric_value(frame.get("vent") if frame else None, " PWM"))
    cols[1].metric("Predicción restante", metric_value(round(predicted, 2) if predicted is not None else None, " h"), help=f"Estimado según perfil de {metodo_sel}. Cambia el método en la barra lateral.")
    if frame:
        st.caption(f"ℹ️ Estimación calculada con el método: **{metodo_sel}**. *(El horno tarda ~14 h y varía poco a temperatura ambiente; el microondas tarda ~2 h y responde de inmediato)*.")

    if frame:
        if frame.get("t_grano", 0) > CRITICAL_GRAIN_OVERHEAT_THRESHOLD:
            st.error("Alerta: temperatura del grano por encima del límite crítico.")
    else:
        active_port_display = bridge_manager.port or os.getenv("SERIAL_PORT", "COM5" if os.name == "nt" else "/dev/ttyUSB0")
        st.info(f"No hay telemetría disponible para el nodo seleccionado. Inicia el puente en {active_port_display} si aún no está activo.")

    df = frame_df()
    if not df.empty:
        st.markdown("---")
        h_col1, h_col2, h_col3 = st.columns([3, 1.5, 1])
        h_col1.subheader("📈 Telemetría en Tiempo Real (Alta Resolución)")
        window = h_col2.selectbox(
            "Ventana visible",
            [20, 40, 60, 100, 200],
            index=2,
            format_func=lambda x: f"Últimas {x} lecturas",
            key="telemetry_window_size"
        )
        h_col3.metric("Muestras del nodo", f"{len(df)} pts")

        col_chart1, col_chart2 = st.columns(2)
        temp_chart = build_temperature_chart(df, max_points=window)
        if temp_chart:
            col_chart1.altair_chart(temp_chart, use_container_width=True)

        hum_chart = build_humidity_chart(df, max_points=window)
        if hum_chart:
            col_chart2.altair_chart(hum_chart, use_container_width=True)

        st.subheader("📋 Registro de las Últimas 10 Mediciones Físicas")
        tbl = build_telemetry_table(df, limit=10)
        if not tbl.empty:
            st.dataframe(tbl, use_container_width=True, hide_index=True)


def render_experiments() -> None:
    st.header("📝 Gestión y Registro de Experimentos")
    st.caption("Bitácora de lotes y ensayos de secado. (El control de actuadores, ventilador y consignas se realiza exclusivamente en 'Control de hardware').")

    experiments = manager.list_experiments()
    active_exp = None
    if st.session_state.current_experiment_id:
        try:
            active_exp = manager.get_experiment(st.session_state.current_experiment_id)
            if active_exp.status != ExperimentStatus.EJECUTANDO.value:
                active_exp = None
        except KeyError:
            active_exp = None

    # Si hay un experimento en curso, mostrar tarjeta de seguimiento y finalizar
    if active_exp:
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, #1e3a8a 0%, #172554 100%); border-left: 6px solid #3b82f6; border-radius: 8px; padding: 14px 20px; color: white; margin-bottom: 20px;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <span style="font-size: 1.15rem; font-weight: 700; letter-spacing: 0.5px;">⏱️ EXPERIMENTO EN CURSO: {active_exp.run_code}</span>
                    <div style="margin-top: 6px; font-size: 0.9rem; color: #bfdbfe;">
                        Grano: <b>{active_exp.grain_type.upper()}</b> · Lote: <b>{active_exp.batch_id or 'Sin lote'}</b> · Consigna: <b>{active_exp.thermal_reference_c:.1f} °C</b><br>
                        Peso inicial: <b>{active_exp.initial_weight_g or 0} g</b> · Humedad inicial: <b>{active_exp.initial_moisture_percent or 0}%</b>
                    </div>
                </div>
                <div style="text-align: right; font-size: 0.85rem; color: #93c5fd;">
                    Inicio (UTC): <b>{active_exp.started_at_utc}</b>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("⏹️ Finalizar Experimento en Curso", expanded=True):
            st.write("Ingresa los datos finales al concluir el ensayo de secado:")
            fin_c1, fin_c2 = st.columns(2)
            default_fin_w = float(active_exp.initial_weight_g or 400.0) * 0.85
            fin_w = fin_c1.number_input("Peso final obtenido (g)", min_value=0.0, value=float(round(default_fin_w, 1)), step=1.0)
            fin_m = fin_c2.number_input("Humedad final obtenida (%)", min_value=0.0, max_value=100.0, value=11.5, step=0.1)
            fin_obs = st.text_input("Observaciones finales (opcional)", placeholder="Secado completado con grano uniforme...")

            if st.button("⏹️ Confirmar y Finalizar Experimento", type="primary", use_container_width=True):
                manager.finish(active_exp.id, final_weight_g=fin_w, final_moisture_percent=fin_m, observations=fin_obs)
                st.session_state.current_experiment_id = None
                st.success(f"Experimento '{active_exp.run_code}' finalizado y archivado con éxito en el registro.")
                st.rerun()

    else:
        # Formulario para registrar e iniciar nuevo experimento
        with st.expander("➕ Registrar Nuevo Experimento", expanded=True):
            with st.form("nuevo_experimento_form"):
                st.subheader("Datos de la Muestra")
                f_col1, f_col2, f_col3 = st.columns(3)
                default_code = f"EXP-{datetime.now(timezone.utc).strftime('%m%d-%H%M')}"
                run_code = f_col1.text_input("Código de corrida / Ensayo", value=default_code)
                grain = f_col2.selectbox("Tipo de grano", [GrainType.CAFE.value, GrainType.CACAO.value], format_func=lambda x: "Café" if x == "cafe" else "Cacao")
                batch = f_col3.text_input("Lote / Finca / Variedad", placeholder="Ej: Lote 1 - Caturra")

                f_col4, f_col5, f_col6 = st.columns(3)
                weight = f_col4.number_input("Peso inicial (g)", min_value=0.0, value=500.0, step=10.0)
                moisture = f_col5.number_input("Humedad inicial (%)", min_value=0.0, max_value=100.0, value=45.0, step=0.5)
                reference = f_col6.number_input("Consigna de temperatura objetivo (°C)", min_value=10.0, max_value=50.0, value=30.0, step=0.5)

                observations = st.text_input("Observaciones / Notas iniciales", placeholder="Condiciones del grano, secado con recirculación...")

                sub_c1, sub_c2 = st.columns(2)
                crear_solo = sub_c1.form_submit_button("📝 Guardar como Preparado", use_container_width=True)
                crear_iniciar = sub_c2.form_submit_button("▶ Guardar e Iniciar Ahora", type="primary", use_container_width=True)

            if crear_solo or crear_iniciar:
                try:
                    exp = manager.create_experiment(
                        grain_type=grain,
                        phase=ExperimentPhase.DESPUES.value,
                        origin=MeasurementOrigin.REAL.value,
                        thermal_reference_c=reference,
                        run_code=run_code or default_code,
                        batch_id=batch or None,
                        initial_weight_g=weight,
                        initial_moisture_percent=moisture,
                        observations=observations or None,
                    )
                    if crear_iniciar:
                        manager.start(exp.id)
                        st.session_state.current_experiment_id = exp.id
                        st.success(f"Experimento '{exp.run_code}' registrado e iniciado correctamente.")
                    else:
                        st.success(f"Experimento '{exp.run_code}' registrado en estado preparado.")
                    st.rerun()
                except Exception as error:
                    st.error(f"Error al registrar experimento: {error}")

        # Si hay experimentos preparados que no se han iniciado, dar la opción de iniciarlos
        preparados = [e for e in experiments if e.status == ExperimentStatus.PREPARADO.value]
        if preparados:
            with st.expander(f"📋 Iniciar Experimento Preparado ({len(preparados)} pendientes)", expanded=False):
                prep_options = {f"#{e.id} · {e.run_code} · {e.grain_type.upper()} ({e.initial_weight_g or 0}g)": e for e in preparados}
                sel_prep = prep_options[st.selectbox("Selecciona la corrida preparada:", list(prep_options.keys()))]
                if st.button(f"▶ Iniciar #{sel_prep.run_code}", type="primary", use_container_width=True):
                    manager.start(sel_prep.id)
                    st.session_state.current_experiment_id = sel_prep.id
                    st.success(f"Experimento '{sel_prep.run_code}' iniciado.")
                    st.rerun()

    # Tabla histórica de experimentos registrados
    st.markdown("---")
    st.subheader("📋 Registro Histórico de Experimentos")
    experiments = manager.list_experiments()
    if not experiments:
        st.info("Aún no hay experimentos registrados en la base de datos.")
    else:
        table_rows = []
        for e in experiments:
            duration_h = None
            if e.started_at_utc and e.ended_at_utc:
                try:
                    t_start = datetime.fromisoformat(e.started_at_utc.replace("Z", "+00:00"))
                    t_end = datetime.fromisoformat(e.ended_at_utc.replace("Z", "+00:00"))
                    duration_h = round((t_end - t_start).total_seconds() / 3600.0, 2)
                except Exception:
                    duration_h = None

            mass_loss = None
            if e.initial_weight_g and e.final_weight_g and e.initial_weight_g > 0:
                mass_loss = round(((e.initial_weight_g - e.final_weight_g) / e.initial_weight_g) * 100.0, 1)

            table_rows.append({
                "Código": e.run_code,
                "Grano": e.grain_type.upper(),
                "Lote / Finca": e.batch_id or "—",
                "Estado": e.status.upper(),
                "Fecha Inicio (UTC)": e.started_at_utc[:19].replace("T", " ") if e.started_at_utc else "—",
                "Fecha Fin (UTC)": e.ended_at_utc[:19].replace("T", " ") if e.ended_at_utc else ("En curso" if e.status == "ejecutando" else "—"),
                "Duración (h)": f"{duration_h} h" if duration_h is not None else ("En curso" if e.status == "ejecutando" else "—"),
                "Consigna (°C)": f"{e.thermal_reference_c:.1f} °C" if e.thermal_reference_c else "—",
                "Peso Inicial (g)": f"{e.initial_weight_g:.1f} g" if e.initial_weight_g else "—",
                "Peso Final (g)": f"{e.final_weight_g:.1f} g" if e.final_weight_g else "—",
                "Pérdida Masa (%)": f"{mass_loss}%" if mass_loss is not None else "—",
                "Hum. Inicial (%)": f"{e.initial_moisture_percent:.1f}%" if e.initial_moisture_percent else "—",
                "Hum. Final (%)": f"{e.final_moisture_percent:.1f}%" if e.final_moisture_percent else "—",
                "Notas / Observaciones": e.observations or "—",
            })

        df_exp = pd.DataFrame(table_rows)
        st.dataframe(df_exp, use_container_width=True, hide_index=True)
        st.download_button(
            "📥 Descargar Registro de Experimentos (CSV)",
            df_exp.to_csv(index=False).encode("utf-8"),
            "registro_experimentos_secado.csv",
            "text/csv",
            use_container_width=True
        )


def render_hardware() -> None:
    st.header("🎛️ Control de Componentes y Hardware")
    frame = current_frame()
    online = mqtt_subscriber is not None and mqtt_subscriber.is_connected
    if not online:
        st.warning("⚠️ EMQX / Puente no disponible. Para enviar órdenes físicas al Arduino, inicia el puente serial en la barra lateral.")
    
    st.caption("Envío de órdenes directas por USB/COM5 al Arduino Nano (Lazo en tiempo real).")

    # Módulo 1: Control de Modo Operativo y Consigna (Setpoint)
    with st.expander("🎯 Modo de Operación y Consigna Térmica", expanded=True):
        col_m1, col_m2 = st.columns(2)
        current_mode = frame.get("modo", "MONITOREO") if frame else "MONITOREO"
        mode = col_m1.selectbox("Modo del Firmware", ["MONITOREO", "CONTROL"], 
                               index=0 if current_mode == "MONITOREO" else 1,
                               help="MONITOREO: los actuadores no cambian solos. CONTROL: el Arduino regula automáticamente el ventilador para mantener el Setpoint.")
        setpoint = col_m2.number_input("Consigna de Temperatura (°C)", min_value=10.0, max_value=50.0, 
                                        value=float(frame.get("sp", 38.0) if frame else 38.0), step=0.5,
                                        help="Rango seguro agronómico: 35.0 °C a 40.0 °C en café de especialidad.")
        
        t_amb_actual = float(frame.get("t_amb", 24.0) if frame else 24.0)
        hum_actual = float(frame.get("hum", 65.0) if frame else 65.0)
        is_proto = col_m1.checkbox("Escala de demostración (Aula/Prototipo ~23°C)", value=st.session_state.get("prototype_scale", True), key="proto_scale_cb")
        st.session_state.prototype_scale = is_proto
        sug_setpoint = calculate_optimal_setpoint(t_amb_actual, hum_actual, is_prototype_scale=is_proto)

        c_btn1, c_btn2, c_btn3 = st.columns(3)
        if c_btn1.button("🔄 Aplicar Modo", use_container_width=True, disabled=not online):
            publish_command(f"MODO:{mode}")
        if c_btn2.button("🎯 Aplicar Manual", use_container_width=True, disabled=not online):
            publish_command(f"SP:{setpoint:.1f}")
        if c_btn3.button(f"✨ Consigna IA ({sug_setpoint:.1f} °C)", type="primary", use_container_width=True, disabled=not online, help=f"Calculada según psicrometría del DHT22 ({hum_actual:.0f}% HR) y límites agronómicos SCA."):
            publish_command(f"SP:{sug_setpoint:.1f}")

    # Módulo 2: Control del Ventilador (PWM D9)
    with st.expander("🌀 Control del Ventilador (Pin D9)", expanded=True):
        st.write("Control directo de velocidad del ventilador:")
        f_col1, f_col2, f_col3 = st.columns(3)
        if f_col1.button("⏹️ Apagar Ventilador (0%)", use_container_width=True, disabled=not online):
            publish_command("VENT:0")
        if f_col2.button("⚡ Velocidad Media (60% PWM 153)", use_container_width=True, disabled=not online):
            publish_command("VENT:153")
        if f_col3.button("🌪️ Velocidad Máxima (100% PWM 255)", use_container_width=True, disabled=not online):
            publish_command("VENT:255")
        
        current_vent = int(frame.get("vent", 0) or 0) if frame else 0
        pwm = st.slider("Ajuste fino PWM manual (0 a 255)", 0, 255, current_vent)
        if st.button("Aplicar valor de PWM manual", disabled=not online or mode == "CONTROL"):
            publish_command(f"VENT:{pwm}")
        if mode == "CONTROL":
            st.caption("ℹ️ En modo CONTROL, el PWM lo ajusta automáticamente el Arduino según el setpoint.")

    # Módulo 3: Pantalla LCD (I2C 0x27)
    with st.expander("📺 Pantalla LCD I2C", expanded=True):
        l_col1, l_col2 = st.columns(2)
        if l_col1.button("☀️ Encender Luz de Fondo (LCD ON)", use_container_width=True, disabled=not online):
            publish_command("LCD:ON")
        if l_col2.button("🌙 Apagar Luz de Fondo (LCD OFF)", use_container_width=True, disabled=not online):
            publish_command("LCD:OFF")
        
        lcd_text = st.text_input("Enviar texto a la pantalla LCD (máx 16 caracteres):", max_chars=16, placeholder="Secando Cafe...")
        if st.button("Enviar texto al LCD", disabled=not online or not lcd_text.strip()):
            publish_command(f"D:{lcd_text.strip()[:16]}")

    # Módulo 4: Luces Indicadoras LED (Pines D4, D5, D6)
    with st.expander("💡 Indicadores LED (Semáforo Térmico)", expanded=True):
        st.write("Control manual de LEDs:")
        led_col1, led_col2, led_col3, led_col4 = st.columns(4)
        if led_col1.button("🟢 Prender LED Verde", use_container_width=True, disabled=not online):
            publish_command("LED:VERDE")
        if led_col2.button("🟡 Prender LED Amarillo", use_container_width=True, disabled=not online):
            publish_command("LED:AMARILLO")
        if led_col3.button("🔴 Prender LED Rojo", use_container_width=True, disabled=not online):
            publish_command("LED:ROJO")
        if led_col4.button("⚫ Apagar Todos los LEDs", use_container_width=True, disabled=not online):
            publish_command("LED:OFF")

    # Módulo 5: Parada de Seguridad / Emergencia
    st.markdown("---")
    if st.button("🛑 PARADA DE EMERGENCIA (Apagar todo el hardware)", type="secondary", use_container_width=True, disabled=not online):
        publish_command("PARAR")

    if st.session_state.pending_command: 
        st.info(f"⏳ Esperando confirmación de la orden: `{st.session_state.pending_command['command']}`...")
    if st.session_state.last_ack: 
        st.success(f"Última respuesta de Arduino: {st.session_state.last_ack.get('message', 'OK')}")

    st.subheader("Estado actual reportado por Arduino")
    st.json(frame or {"estado": "Sin telemetría reciente"})
    
    st.subheader("Registro de comandos enviados")
    st.dataframe(pd.DataFrame(st.session_state.command_log).tail(20), width="stretch")


def render_history() -> None:
    st.header("Historial de experimentos")
    experiments = manager.list_experiments()
    grain = st.selectbox("Grano", ["Todos", GrainType.CAFE.value, GrainType.CACAO.value])
    phase = st.selectbox("Fase", ["Todos", ExperimentPhase.ANTES.value, ExperimentPhase.DESPUES.value])
    origin = st.selectbox("Origen", ["Todos", MeasurementOrigin.REAL.value, MeasurementOrigin.SIMULADO.value])
    devices = ["Todos"] + history_repo.devices()
    device = st.selectbox("Dispositivo", devices)
    batch = st.text_input("Lote", placeholder="Todos los lotes")
    d1, d2 = st.columns(2)
    date_from = d1.date_input("Fecha desde", value=None)
    date_to = d2.date_input("Fecha hasta", value=None)
    rows = history_repo.measurements(
        grain_type=grain, phase=phase, origin=origin, node_id=device, batch_id=batch,
        date_from=date_from.isoformat() if date_from else None,
        date_to=date_to.isoformat() if date_to else None,
    )
    if not rows:
        st.info("No hay registros para los filtros seleccionados."); return
    df = pd.DataFrame(rows)
    st.dataframe(df, width="stretch")
    st.download_button("Descargar mediciones CSV", df.to_csv(index=False).encode("utf-8"), "mediciones.csv", "text/csv")
    if experiments:
        experiment_id = st.selectbox("Consultar eventos de corrida", [row.id for row in experiments])
        st.dataframe(pd.DataFrame(manager.list_events(experiment_id)), width="stretch")


def render_comparison() -> None:
    st.header("Comparación ANTES / DESPUÉS")
    experiments = manager.list_experiments()
    include_simulated = st.checkbox("Incluir demostraciones simuladas", value=False)
    if not include_simulated:
        experiments = [item for item in experiments if item.origin == MeasurementOrigin.REAL.value]
    antes = [item for item in experiments if item.phase == ExperimentPhase.ANTES.value]
    despues = [item for item in experiments if item.phase == ExperimentPhase.DESPUES.value]
    if not antes or not despues:
        st.info("Selecciona corridas ANTES y DESPUÉS cuando existan datos suficientes. Los datos simulados no se incluyen por defecto."); return
    a = st.selectbox("Corrida ANTES", antes, format_func=lambda x: f"{x.run_code} · {x.origin}")
    d = st.selectbox("Corrida DESPUÉS", despues, format_func=lambda x: f"{x.run_code} · {x.origin}")
    if a.grain_type != d.grain_type or a.thermal_reference_c != d.thermal_reference_c or a.completion_criterion != d.completion_criterion:
        st.error("Las corridas no tienen criterios equivalentes, grano común o referencia térmica común; no se calcula la comparación.")
        return
    all_summaries = []
    for experiment in experiments:
        all_summaries.append({"run_code": experiment.run_code, "grain_type": experiment.grain_type, "batch_id": experiment.batch_id, "pair_id": experiment.pair_id, "phase": experiment.phase, "origin": experiment.origin, "date": experiment.created_at_utc, "status": experiment.status, **calculate_experiment_indicators(experiment, history_repo.measurements(experiment_id=experiment.id))})
    all_summary_df = pd.DataFrame(all_summaries)
    st.subheader("Resumen de corridas")
    st.dataframe(all_summary_df, width="stretch")
    selected = [a, d]
    summaries = []
    measurement_rows = []
    for experiment in selected:
        measurements = history_repo.measurements(experiment_id=experiment.id)
        measurement_rows.extend(measurements)
        indicator = calculate_experiment_indicators(experiment, measurements)
        summaries.append({"run_code": experiment.run_code, "grain_type": experiment.grain_type, "batch_id": experiment.batch_id, "pair_id": experiment.pair_id, "phase": experiment.phase, "origin": experiment.origin, "date": experiment.created_at_utc, "status": experiment.status, **indicator})
    summary_df = pd.DataFrame(summaries)
    display_columns = ["run_code", "grain_type", "batch_id", "phase", "origin", "date", "duration_hours", "thermal_mae_c", "time_in_range_percent", "mass_loss_percent", "ambient_humidity_mean_percent", "grain_temperature_mean_c", "energy_kwh", "status"]
    st.subheader("Indicadores por corrida")
    st.dataframe(summary_df[[column for column in display_columns if column in summary_df]], width="stretch")
    metrics = ["duration_hours", "thermal_mae_c", "time_in_range_percent", "mass_loss_percent", "ambient_humidity_mean_percent", "grain_temperature_mean_c", "energy_kwh"]
    paired = bool(a.pair_id and d.pair_id and a.pair_id == d.pair_id)
    st.caption(f"Diseño detectado: **{'pareado por pair_id' if paired else 'independiente'}**. El orden de filas no se utiliza para emparejar.")
    comparisons = [compare_experiments(summaries, metric, paired=paired) for metric in metrics]
    comparison_df = pd.DataFrame([{"indicador": item["metric"], "n_antes": item["before"]["n"], "media_antes": item["before"]["mean"], "mediana_antes": item["before"]["median"], "desv_antes": item["before"]["std"], "n_despues": item["after"]["n"], "media_despues": item["after"]["mean"], "mediana_despues": item["after"]["median"], "desv_despues": item["after"]["std"], "diferencia": item["difference"], "cambio_pct": item["percent_change"], "direccion": item["direction"]} for item in comparisons])
    st.subheader("Comparación descriptiva")
    st.dataframe(comparison_df, width="stretch")
    test_rows = []
    for metric in metrics:
        before_values = [row[metric] for row in summaries if row["phase"] == "antes" and row.get(metric) is not None]
        after_values = [row[metric] for row in summaries if row["phase"] == "despues" and row.get(metric) is not None]
        result = statistical_tests(before_values, after_values, paired=paired)
        test_rows.append({"indicador": metric, "prueba": result.get("test") or "No disponible", "p_valor": result.get("p_value"), "shapiro_p": (result.get("shapiro") or {}).get("p_value"), "wilcoxon_p": (result.get("wilcoxon") or {}).get("p_value"), "limitación": result.get("limitation") or ""})
    tests_df = pd.DataFrame(test_rows)
    st.subheader("Pruebas estadísticas")
    st.dataframe(tests_df, width="stretch")
    st.download_button("Descargar tabla estadística CSV", dataframe_csv(tests_df), "pruebas_estadisticas.csv", "text/csv")
    st.caption("Las pruebas se reportan como apoyo inferencial. No se afirma mejora solo por un p-valor; deben evaluarse magnitud, dirección, supuestos y relevancia práctica.")
    if measurement_rows:
        df = pd.DataFrame(measurement_rows)
        chart = df.pivot_table(index="timestamp_utc", columns="run_code", values="grain_temperature_c", aggfunc="mean")
        st.subheader("Evolución de temperatura del grano")
        st.line_chart(chart)
        try:
            st.download_button("Descargar gráfico de temperatura del grano", line_chart_png(chart, "Temperatura del grano"), "temperatura_grano.png", "image/png")
        except (ImportError, ModuleNotFoundError):
            st.caption("Exportación PNG no disponible: falta matplotlib")
        ambient = df.pivot_table(index="timestamp_utc", columns="run_code", values="ambient_temperature_c", aggfunc="mean")
        st.subheader("Evolución de temperatura ambiental")
        st.line_chart(ambient)
        target = df.pivot_table(index="timestamp_utc", columns="run_code", values="reference_temperature_c", aggfunc="mean")
        if not target.empty:
            st.subheader("Referencia térmica vs. temperatura real")
            st.line_chart(pd.concat({"grano": chart, "referencia": target}, axis=1))
    c1, c2, c3 = st.columns(3)
    c1.download_button("CSV de indicadores", dataframe_csv(summary_df), "resumen_corridas.csv", "text/csv")
    try:
        excel = dataframe_excel(summary_df, "indicadores")
        c2.download_button("Excel de indicadores", excel, "resumen_corridas.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    except (ImportError, ModuleNotFoundError):
        c2.caption("Excel no disponible: falta openpyxl")
    try:
        pdf = comparison_pdf("Informe ANTES / DESPUÉS", summary_df, tests_df, a.grain_type, "simulado" if include_simulated else "real")
        c3.download_button("Informe PDF", pdf, "informe_experimental.pdf", "application/pdf")
    except (ImportError, ModuleNotFoundError):
        c3.caption("PDF no disponible: falta reportlab")


def render_diagnostics() -> None:
    st.header("🧠 Inteligencia Artificial y Diagnóstico")
    current_eval = st.session_state.get("model_eval", model_eval)

    col_h1, col_h2 = st.columns([3, 1])
    with col_h1:
        st.write("Modelo Random Forest Regressor para inferencia de cinética de secado (Zenodo DOI: 10.5281/zenodo.16729583).")
    with col_h2:
        if st.button("🔄 Reentrenar Modelo ML", type="primary", use_container_width=True, help="Reentrena el Random Forest con el dataset experimental de Zenodo (3,828 registros)"):
            with st.spinner("Reentrenando 100 árboles de decisión con dataset de Zenodo..."):
                try:
                    new_eval = predictor.train()
                    st.session_state.model_eval = new_eval
                    current_eval = new_eval
                    st.success(f"¡Modelo reentrenado con éxito! Evaluado en Trial 3: R² = {new_eval.r2_score:.3f}, MAE = {new_eval.mae_hours:.2f} h")
                except Exception as err:
                    st.error(f"Error al reentrenar: {err}")

    c1, c2, c3 = st.columns(3)
    c1.metric("Modelo", "Random Forest Regressor")
    c2.metric("Variable Predicha", "Tiempo restante (h)")
    c3.metric("Registros de Entrenamiento", f"{current_eval.samples_count:,}" if current_eval.samples_count else "No disponible")

    m1, m2, m3 = st.columns(3)
    m1.metric("Coeficiente R²", f"{current_eval.r2_score:.3f}" if current_eval.r2_score is not None else "No disponible", help="Proporción de varianza explicada por el modelo")
    m2.metric("Error MAE", f"{current_eval.mae_hours:.2f} h" if current_eval.mae_hours is not None else "No disponible", help="Margen medio de error en horas")
    m3.metric("Estrategia de Partición", "Réplicas independientes (Trial 3)", help="Sin data leakage entre ensayos")

    st.write({
        "archivo_modelo": str(MODEL_PATH),
        "variables_entrada": list(current_eval.feature_columns),
        "variable_objetivo": current_eval.target_column,
        "origen_dataset": current_eval.dataset_origin,
        "MAE_horas": current_eval.mae_hours or "No disponible",
        "R2_score": current_eval.r2_score or "No disponible",
        "estrategia_division": current_eval.split_strategy
    })
    st.success("🔬 **Dataset público:** Alfaifi & Mohamed (2025). *Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics*. DOI: [10.5281/zenodo.16729583](https://doi.org/10.5281/zenodo.16729583)")

    st.subheader("🧪 Simulador de Inferencia Rápida")
    st.caption("Prueba la predicción del modelo en tiempo real para cualquier temperatura de grano:")
    sim_col1, sim_col2, sim_col3 = st.columns(3)
    sim_temp = sim_col1.number_input("Temp. Grano (°C)", min_value=15.0, max_value=60.0, value=35.0, step=0.5)
    sim_metodo = sim_col2.selectbox("Método de Secado", ["Oven", "MW with Mixing", "MW without Mixing"])
    sim_pred = predictor.predict(temp_grano=sim_temp, metodo_secado=sim_metodo)
    sim_col3.metric("Tiempo Restante Estimado", f"{sim_pred:.2f} h")

    st.subheader("Comunicación y sensores")
    st.write({"EMQX": "conectado" if mqtt_subscriber and mqtt_subscriber.is_connected else "No disponible", "último ACK": st.session_state.last_ack or "No disponible", "último estado": st.session_state.last_state or "No disponible", "errores": st.session_state.last_error or "No disponible", "mensajes inválidos": st.session_state.invalid_messages})


init_state()
poll_mqtt()
render_sidebar()
render_header()
if st.session_state.page == "Dashboard general": render_dashboard()
elif st.session_state.page == "Gestión de experimentos": render_experiments()
elif st.session_state.page == "Control de hardware": render_hardware()
elif st.session_state.page == "Historial": render_history()
elif st.session_state.page == "Comparación ANTES/DESPUÉS": render_comparison()
else: render_diagnostics()
render_footer(len(st.session_state.telemetry), st.session_state.invalid_messages)
