"""Puente independiente Arduino Nano (USB/Serial) ↔ MQTT."""

from dataclasses import dataclass
from collections import deque
from datetime import datetime, timezone
import json
import logging
import re
from threading import Event, RLock
from time import monotonic
from uuid import uuid4
from typing import Optional

import serial

from ..hardware.serial_manager import SerialManager, parse_telemetry_frame
from ..persistence.experiments import ExperimentManager
from ..persistence.measurements import MeasurementRepository
from ..persistence.models import Event as ExperimentEvent, Measurement, MeasurementOrigin
from .client import MqttClient, MqttConnectionError
from .messages import TelemetryPayload, utc_timestamp
from .topics import MqttTopics

logger = logging.getLogger(__name__)


def _utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class BridgeStatus:
    serial_connected: bool
    mqtt_connected: bool
    node_id: str
    sequence: int
    last_error: Optional[str] = None


class SerialMqttBridge:
    """Servicio sin dependencia de Streamlit; solo persiste si recibe un experimento explícito."""

    ALLOWED_COMMANDS = {
        "V", "A", "R", "1", "2", "0", "I", "P", "PARAR", "ESTADO",
        "LCD:ON", "LCD:OFF",
        "LED:VERDE", "LED:AMARILLO", "LED:ROJO", "LED:OFF",
    }

    def __init__(
        self,
        serial_manager: SerialManager,
        mqtt_client: MqttClient,
        node_id: str,
        measurement_repository: Optional[MeasurementRepository] = None,
        experiment_manager: Optional[ExperimentManager] = None,
        experiment_id: Optional[int] = None,
        simulated: bool = False,
    ):
        self.serial_manager = serial_manager
        self.mqtt_client = mqtt_client
        self.node_id = node_id
        self.topics = MqttTopics(node_id)
        self.measurement_repository = measurement_repository
        self.experiment_manager = experiment_manager
        self.experiment_id = experiment_id
        self.simulated = simulated
        self.sequence = 0
        self.last_error: Optional[str] = None
        self._stop_event = Event()
        self._recent_request_ids = deque(maxlen=256)
        self._requests = {}
        self._command_lock = RLock()

    def _activate_telemetry(self) -> None:
        """Envía MODO:MONITOREO al Arduino Nano para activar la transmisión de tramas TEL."""
        if hasattr(self.serial_manager, "is_open") and self.serial_manager.is_open():
            logger.info("Activando telemetría física en Arduino Nano [%s]: enviando MODO:MONITOREO", self.node_id)
            try:
                self.serial_manager.send_command("MODO:MONITOREO")
            except Exception as error:
                logger.warning("No fue posible enviar comando de inicialización MODO:MONITOREO: %s", error)

    def start(self, connect_serial: bool = True, wait_timeout: float = 8.0) -> BridgeStatus:
        if self.simulated:
            raise ValueError("El puente físico no puede marcarse como simulado; use VirtualNodePublisher")
        if connect_serial:
            self.serial_manager.connect()
            self._activate_telemetry()
        self.mqtt_client.subscribe(self.topics.command, self._on_command, qos=1)
        self.mqtt_client.start(wait_timeout=wait_timeout)
        self.publish_state("online")
        return self.status

    def stop(self) -> None:
        self._stop_event.set()
        try:
            self.publish_state("offline")
        except Exception:
            pass
        self.mqtt_client.stop()
        self.serial_manager.close()

    @property
    def status(self) -> BridgeStatus:
        return BridgeStatus(self.serial_manager.is_open(), self.mqtt_client.is_connected, self.node_id, self.sequence, self.last_error)

    def run_once(self) -> Optional[TelemetryPayload]:
        """Lee y publica como máximo una trama CSV válida."""
        if not self.serial_manager.is_open():
            raise serial.SerialException("El puerto serie no está abierto")
        raw_line = self.serial_manager.read_line()
        if not raw_line:
            return None
        if raw_line.startswith("ACK"):
            logger.info("Serial ACK [%s]: %s", self.node_id, raw_line)
            self._publish_serial_ack(raw_line)
            return None
        if raw_line.startswith("ERR"):
            logger.warning("Serial ERR [%s]: %s", self.node_id, raw_line)
            self._publish_serial_ack(raw_line, accepted=False)
            return None
        if raw_line.startswith("SISTEMA"):
            logger.info("Arduino %s listo (%s). Activando telemetría MODO:MONITOREO...", self.node_id, raw_line)
            self.publish_state("ready")
            self._activate_telemetry()
            return None
        if raw_line.startswith("ESTADO"):
            logger.info("Arduino ESTADO [%s]: %s", self.node_id, raw_line)
            self.publish_state(raw_line)
            return None
        frame = parse_telemetry_frame(raw_line)
        if frame is None:
            return None
        if frame.sequence is not None:
            self.sequence = max(self.sequence, frame.sequence)
        else:
            self.sequence += 1
        payload = TelemetryPayload.from_reading(
            self.node_id, self.sequence, frame.reading, simulado=False,
            sp=frame.setpoint, foco=frame.heater_state,
            vent=frame.fan_pwm, modo=frame.mode,
            source="bridge",
        )
        # Primero se conserva localmente: una caída de Internet no debe perder la medición.
        self._persist(payload)
        logger.info(
            "Serial RX [%s] seq=%d | T_amb=%.2f°C, Hum=%.2f%%, T_grano=%.2f°C | sp=%s, modo=%s, vent=%s",
            self.node_id, self.sequence, frame.reading.temp_ambiente,
            frame.reading.humedad_ambiente, frame.reading.temp_grano,
            frame.setpoint, frame.mode, frame.fan_pwm
        )
        self.mqtt_client.publish(self.topics.telemetry, payload.to_json(), qos=1)
        return payload

    def run_forever(self, stop_event: Optional[Event] = None, reconnect_delay: float = 5.0) -> None:
        """Bucle del servicio con tolerancia a desconexión USB; no debe ejecutarse dentro de Streamlit."""
        stop_event = stop_event or self._stop_event
        while not stop_event.is_set():
            try:
                if not self.mqtt_client.is_connected:
                    self.mqtt_client.start()
                if not self.serial_manager.is_open():
                    self.serial_manager.connect()
                    self._activate_telemetry()
                self.run_once()
            except (serial.SerialException, OSError, MqttConnectionError) as error:
                self.last_error = str(error)
                logger.error("Puente %s: %s", self.node_id, error)
                self._record_event("error_puente", str(error))
                self.serial_manager.close()
                stop_event.wait(reconnect_delay)
            except ValueError as error:
                # Una trama inválida no detiene el servicio ni se publica ni se persiste.
                self.last_error = str(error)
                logger.warning("Trama serial descartada: %s", error)
                self._record_event("lectura_invalida", str(error))

    def publish_state(self, state: str) -> None:
        payload = {"node_id": self.node_id, "timestamp": utc_timestamp(), "estado": state, "simulado": False, "version": "1.0"}
        self.mqtt_client.publish(self.topics.state, json.dumps(payload, separators=(",", ":")), qos=1, retain=True)

    def _on_command(self, topic: str, raw_payload: bytes, qos: int, retain: bool) -> None:
        """Acepta texto de firmware o JSON {command: ...}; nunca ejecuta comandos no autorizados."""
        request_id = None
        command = ""
        wire_id = None
        try:
            if retain:
                self._publish_ack("", False, "comando retenido rechazado", None)
                return
            if topic != self.topics.command or len(raw_payload) > 1024:
                self._publish_ack("", False, "tópico o tamaño inválido", None)
                return
            decoded = raw_payload.decode("utf-8").strip()
            request_id = None
            if decoded.startswith("{"):
                command_payload = json.loads(decoded)
                command = command_payload.get("command", "")
                request_id = command_payload.get("request_id")
            else:
                command = decoded
            if not isinstance(command, str):
                raise ValueError("command debe ser texto")
            if request_id is not None:
                if not isinstance(request_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", request_id):
                    raise ValueError("request_id inválido")
                if request_id in self._recent_request_ids:
                    self._publish_ack(command, False, "request_id duplicado; no se reenvía", request_id)
                    return
            upper_command = command.upper()
            allowed = (
                upper_command in self.ALLOWED_COMMANDS
                or upper_command in {"MODO:MONITOREO", "MODO:CONTROL", "MODO:ANTES", "MODO:DESPUES", "MODO:DESPUÉS"}
                or (bool(re.fullmatch(r"(?:SP|T):\d{1,2}(?:\.\d+)?", upper_command))
                    and 10 <= float(upper_command.split(":")[1]) <= 50)
                or (bool(re.fullmatch(r"VENT:\d{1,3}", upper_command))
                    and 0 <= int(upper_command.split(":")[1]) <= 255)
                or (upper_command.startswith("D:") and command.isprintable())
            )
            if not allowed or len(command) > 40:
                self._publish_ack(command, False, "comando no autorizado", request_id)
                return
            if not self.serial_manager.is_open():
                self._publish_ack(command, False, "Arduino desconectado", request_id)
                return
            if request_id is not None:
                with self._command_lock:
                    if request_id in self._recent_request_ids:
                        self._publish_ack(command, False, "request_id duplicado; no se reenvía", request_id)
                        return
                    self._recent_request_ids.append(request_id)
                    # Wire IDs are bounded, unique per process/session, independent of
                    # the caller's ID length. Never correlate by serial response order.
                    wire_id = uuid4().hex
                    if len(self._requests) >= 256:
                        self._requests.pop(next(iter(self._requests)))
                    self._requests[wire_id] = (request_id, command, monotonic())
                    self.serial_manager.send_command(f"REQ,{wire_id},{command}")
            else:
                with self._command_lock:
                    self.serial_manager.send_command(command)
            self._publish_ack(command, True, "comando enviado al Arduino", request_id)
        except (UnicodeDecodeError, json.JSONDecodeError, TypeError, ValueError) as error:
            self._publish_ack("", False, f"payload inválido: {error}", None)
        except (serial.SerialException, OSError) as error:
            if wire_id is not None:
                with self._command_lock:
                    self._requests.pop(wire_id, None)
            self._publish_ack(command, False, "error serial; resultado desconocido, no se reenvía", request_id)
            self.serial_manager.close()

    def _publish_ack(self, command: str, accepted: bool, message: str, request_id: Optional[str]) -> None:
        payload = {"node_id": self.node_id, "timestamp": utc_timestamp(), "command": command, "accepted": accepted, "message": message, "simulado": False, "version": "1.1", "source": "bridge", "correlated": False, "phase": "forwarded" if accepted else "rejected"}
        if request_id is not None:
            payload["request_id"] = request_id
        try:
            self.mqtt_client.publish(self.topics.ack, json.dumps(payload, separators=(",", ":")), qos=1)
        except MqttConnectionError as error:
            logger.error("No se pudo publicar ACK: %s", error)
        self._record_event("comando", message)

    def _publish_serial_ack(self, raw_line: str, accepted: bool = True) -> None:
        """Reenvía la confirmación textual real del firmware, sin inferir actuadores."""
        payload = {
            "node_id": self.node_id,
            "timestamp": utc_timestamp(),
            "accepted": accepted,
            "message": raw_line,
            "simulado": False,
            "version": "1.1",
            "source": "firmware",
            "correlated": False,
        }
        match = re.fullmatch(r"(ACK|ERR):([^\r\n|]+)\|request_id=([A-Za-z0-9_-]{1,36})", raw_line)
        if match:
            with self._command_lock:
                request = self._requests.pop(match[3], None)
            if request is not None and monotonic() - request[2] <= 30:
                payload.update(request_id=request[0], command=request[1], correlated=True,
                               phase="applied" if accepted else "rejected")
            payload["message"] = f"{match[1]}:{match[2]}"
        try:
            self.mqtt_client.publish(self.topics.ack, json.dumps(payload, separators=(",", ":")), qos=1)
        except MqttConnectionError as error:
            logger.error("No se pudo publicar ACK del firmware: %s", error)

    def _persist(self, payload: TelemetryPayload) -> None:
        if self.measurement_repository is None or self.experiment_id is None:
            return
        inserted = self.measurement_repository.record(Measurement(
            experiment_id=self.experiment_id,
            timestamp_utc=payload.timestamp_utc,
            node_id=payload.node_id,
            sequence_number=payload.sequence,
            ambient_temperature_c=payload.t_amb,
            ambient_humidity_percent=payload.hum,
            grain_temperature_c=payload.t_grano,
            setpoint_c=payload.sp,
            focus_state=payload.foco,
            fan_pwm=payload.vent,
            origin=MeasurementOrigin.REAL,
            quality="valida",
        ))
        if not inserted:
            logger.info("Medición duplicada ignorada: %s/%s", payload.node_id, payload.sequence)

    def _record_event(self, event_type: str, description: str) -> None:
        if self.experiment_manager is not None and self.experiment_id is not None:
            try:
                self.experiment_manager.record_event(ExperimentEvent(
                    experiment_id=self.experiment_id,
                    event_type=event_type,
                    description=description,
                ))
            except Exception:
                logger.exception("No se pudo registrar el evento de puente")
