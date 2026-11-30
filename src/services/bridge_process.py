"""Control no bloqueante del proceso externo Serial ↔ MQTT desde Streamlit."""

import os
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Optional


class BridgeProcessManager:
    def __init__(self):
        self.process: Optional[subprocess.Popen] = None
        self.port: Optional[str] = None
        self.node_id: Optional[str] = None
        self.last_error: Optional[str] = None
        self._log_file = None

    @property
    def running(self) -> bool:
        return self.process is not None and self.process.poll() is None

    def start(self, port: str, node_id: str, baudrate: int = 9600) -> bool:
        if self.running:
            return True
        self.last_error = None
        port = port.strip()
        m = re.match(r"^COM0*(\d+)$", port, re.IGNORECASE)
        if os.name == "nt" and m:
            port = f"COM{m.group(1)}"
            is_windows_com = True
        else:
            is_windows_com = False
        if not is_windows_com and not Path(port).exists():
            self.last_error = f"el puerto serial no existe o no es accesible: {port}"
            return False

        project_root = Path(__file__).resolve().parents[2]
        virtualenv_python = project_root / ".venv" / "bin" / "python"
        if not virtualenv_python.exists():
            virtualenv_python = project_root / ".venv" / "Scripts" / "python.exe"
        interpreter = str(virtualenv_python) if virtualenv_python.exists() else sys.executable

        command = [
            interpreter, "-m", "src.mqtt.bridge_cli",
            "--port", port, "--baudrate", str(baudrate), "--node-id", node_id,
        ]

        # Redirigir stdout y stderr a un archivo en disco (logs/bridge.log).
        # Esto previene el bloqueo por agotamiento del búfer anónimo de 4KB en Windows,
        # permitiendo que el puente transmita sin límite de tiempo ni de muestras.
        log_dir = project_root / "logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        log_path = log_dir / "bridge.log"
        pid_file = log_dir / "bridge.pid"

        # Limpiar cualquier proceso puente huérfano de sesiones previas
        if pid_file.exists():
            try:
                old_pid = int(pid_file.read_text(encoding="utf-8").strip())
                if old_pid != os.getpid():
                    if os.name == "nt":
                        subprocess.run(["taskkill", "/F", "/PID", str(old_pid)], capture_output=True, timeout=2)
                    else:
                        os.kill(old_pid, 9)
            except Exception:
                pass
            try:
                pid_file.unlink(missing_ok=True)
            except Exception:
                pass

        if self._log_file is not None:
            try:
                self._log_file.close()
            except Exception:
                pass
            self._log_file = None

        try:
            self._log_file = open(log_path, "a", encoding="utf-8")
            self.process = subprocess.Popen(
                command,
                cwd=project_root,
                env=os.environ.copy(),
                stdin=subprocess.DEVNULL,
                stdout=self._log_file,
                stderr=self._log_file,
                start_new_session=True,
            )
        except OSError as error:
            if self._log_file:
                try:
                    self._log_file.close()
                except Exception:
                    pass
                self._log_file = None
            self.process = None
            self.last_error = str(error)
            return False

        time.sleep(0.6)
        if self.process.poll() is not None:
            detail = ""
            try:
                if log_path.exists():
                    lines = log_path.read_text(encoding="utf-8", errors="ignore").splitlines()
                    recent = lines[-5:] if len(lines) >= 5 else lines
                    detail = ": " + " | ".join(l.strip() for l in recent if l.strip())
            except Exception:
                pass
            if not detail:
                detail = f" (código {self.process.returncode})"
            self.last_error = f"el proceso terminó al iniciar{detail}"
            self.stop()
            return False

        try:
            pid_file.write_text(str(self.process.pid), encoding="utf-8")
        except Exception:
            pass

        self.port, self.node_id = port, node_id
        return True

    def stop(self) -> None:
        project_root = Path(__file__).resolve().parents[2]
        pid_file = project_root / "logs" / "bridge.pid"
        try:
            pid_file.unlink(missing_ok=True)
        except Exception:
            pass
        if self.process is not None:
            if self.process.poll() is None:
                self.process.terminate()
                try:
                    self.process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    self.process.kill()
            self.process = None
        if self._log_file is not None:
            try:
                self._log_file.close()
            except Exception:
                pass
            self._log_file = None

    def status(self) -> str:
        if self.running:
            return f"activo · {self.node_id} · {self.port}"
        if self.last_error:
            return f"error: {self.last_error}"
        return "detenido"
