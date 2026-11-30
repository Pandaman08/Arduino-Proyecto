import 'package:flutter/material.dart';

import '../../core/config/app_config.dart';
import '../../core/theme/app_theme.dart';
import '../../data/models/command.dart';
import '../../data/repositories/secado_repository.dart';
import '../../shared/widgets.dart';

class ControlScreen extends StatefulWidget {
  final SecadoRepository repo;
  const ControlScreen(this.repo, {super.key});

  @override
  State<ControlScreen> createState() => _ControlScreenState();
}

class _ControlScreenState extends State<ControlScreen> {
  String mode = 'MONITOREO';
  double setpoint = 30.0;
  double pwm = 0.0;
  bool _confirming = false;

  @override
  void initState() {
    super.initState();
    final r = widget.repo.reading;
    if (r != null) {
      if (r.setpoint != null) setpoint = r.setpoint!;
      if (r.fan != null) pwm = r.fan!.toDouble();
      if (r.mode != null) mode = r.mode!;
    }
    if (widget.repo.canActivateControl && !widget.repo.controlEnabled) {
      widget.repo.activateControl(true);
    }
  }

  Future<void> apply(String command, {String? warning}) async {
    if (_confirming) return;
    if (!widget.repo.canSend(command)) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text(
            'Comando bloqueado por política de seguridad: verifica que el nodo (${widget.repo.node}) sea físico real, '
            'que MQTT y el puente estén en línea y que no haya alarma crítica.',
          ),
          backgroundColor: Colors.red.shade800,
        ),
      );
      return;
    }

    _confirming = true;
    final target = widget.repo.node;
    final accepted = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: Row(
          children: [
            const Icon(Icons.shield_outlined, color: AppTheme.coffee),
            const SizedBox(width: 8),
            const Text('Confirmar Ejecución'),
          ],
        ),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Comando serial a enviar: $command'),
            const SizedBox(height: 6),
            Text('Nodo de destino: $target'),
            if (warning != null) ...[
              const SizedBox(height: 10),
              Container(
                padding: const EdgeInsets.all(10),
                decoration: BoxDecoration(
                  color: const Color(0xFFFFF3CD),
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: const Color(0xFFFFEEBA)),
                ),
                child: Text(
                  warning,
                  style: const TextStyle(
                    fontSize: 12,
                    color: Color(0xFF856404),
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ),
            ],
            const SizedBox(height: 12),
            const Text(
              'Flujo seguro con correlación:\n'
              '1. Flutter envía request_id a MQTT.\n'
              '2. El puente Serial reenvía al Arduino Nano.\n'
              '3. El firmware aplica el cambio y responde ACK.\n'
              '4. La interfaz confirma visualmente tras el ACK real.',
              style: TextStyle(fontSize: 12, color: Colors.black54),
            ),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('Cancelar'),
          ),
          FilledButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('Confirmar y Enviar'),
          ),
        ],
      ),
    );
    _confirming = false;

    if (!mounted || accepted != true) return;

    try {
      if (widget.repo.node != target) {
        throw StateError('El nodo seleccionado cambió durante la confirmación');
      }
      widget.repo.send(command);
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Comando "$command" despachado. Esperando confirmación serial del Arduino...'),
          duration: const Duration(seconds: 3),
        ),
      );
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Error al despachar comando: $e'),
          backgroundColor: Colors.red.shade800,
        ),
      );
    }
  }

  Widget _commandButton(String label, String command, {String? warning, IconData? icon, bool isDestructive = false}) {
    final can = widget.repo.canSend(command);
    if (isDestructive) {
      return FilledButton.icon(
        style: FilledButton.styleFrom(
          backgroundColor: Colors.red.shade700,
          foregroundColor: Colors.white,
        ),
        onPressed: can ? () => apply(command, warning: warning) : null,
        icon: Icon(icon ?? Icons.stop_circle_outlined, size: 18),
        label: Text(label),
      );
    }
    return FilledButton.tonalIcon(
      onPressed: can ? () => apply(command, warning: warning) : null,
      icon: Icon(icon ?? Icons.send, size: 16),
      label: Text(label),
    );
  }

  @override
  Widget build(BuildContext context) {
    final repo = widget.repo;
    final r = repo.reading;
    final isPhysical = AppConfig.physicalNodes.contains(repo.node);
    final isMonitoreo = r?.mode == 'MONITOREO';
    final isControl = r?.mode == 'CONTROL';
    final isThermalAlarm = (r?.grain ?? 0) >= 45.0;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // Banner de estado de permisos y seguridad
        Container(
          padding: const EdgeInsets.all(16),
          margin: const EdgeInsets.only(bottom: 16),
          decoration: BoxDecoration(
            color: repo.controlEnabled ? const Color(0xFFE8F5E9) : const Color(0xFFFFF3E0),
            borderRadius: BorderRadius.circular(16),
            border: Border.all(
              color: repo.controlEnabled ? Colors.green.shade400 : Colors.orange.shade300,
            ),
          ),
          child: Row(
            children: [
              Icon(
                repo.controlEnabled ? Icons.lock_open : Icons.lock_outline,
                color: repo.controlEnabled ? Colors.green.shade800 : Colors.orange.shade900,
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      repo.controlEnabled
                          ? 'Control de Actuadores Habilitado (${repo.username.isEmpty ? "Operador" : repo.username})'
                          : 'Modo Solo Lectura (Control Bloqueado)',
                      style: TextStyle(
                        fontWeight: FontWeight.bold,
                        color: repo.controlEnabled ? Colors.green.shade900 : Colors.orange.shade900,
                      ),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      repo.controlEnabled
                          ? 'Comandos autorizados para el nodo físico real verificado (Arduino Nano).'
                          : (repo.canActivateControl
                              ? 'Toca el botón a la derecha para activar el control de actuadores.'
                              : 'Para enviar comandos, el nodo debe ser físico real verificado y MQTT estar conectado.'),
                      style: const TextStyle(fontSize: 12),
                    ),
                  ],
                ),
              ),
              if (repo.canActivateControl) ...[
                const SizedBox(width: 8),
                FilledButton.tonal(
                  onPressed: () => repo.activateControl(!repo.controlEnabled),
                  child: Text(repo.controlEnabled ? 'Desactivar' : 'Activar Control'),
                ),
              ],
            ],
          ),
        ),

        // Advertencia si no es un nodo físico
        if (!isPhysical)
          const Notice(
            '¡ATENCIÓN! El nodo seleccionado NO es un hardware físico verificado. '
            'Las órdenes de control están permanentemente deshabilitadas para nodos remotos y simulados por política de seguridad.',
            warning: true,
          ),

        // Advertencia de alarma crítica de temperatura
        if (isThermalAlarm)
          const Notice(
            '¡ALARMA CRÍTICA DE TEMPERATURA (≥ 45 °C)! El hardware del Arduino ha tomado el control de seguridad prioritario: '
            'ventilador al máximo (255) y LED rojo activo. Se bloquean los cambios manuales hasta enfriar el grano.',
            warning: true,
          ),

        // SECCIÓN 1: MODO OPERATIVO (MONITOREO VS CONTROL)
        Panel(
          title: '1. Modo Operativo del Secador',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Wrap(
                alignment: WrapAlignment.spaceBetween,
                crossAxisAlignment: WrapCrossAlignment.center,
                spacing: 8,
                runSpacing: 8,
                children: [
                  Text('Modo reportado: ${r?.mode ?? "Desconocido"}',
                      style: const TextStyle(fontWeight: FontWeight.bold)),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                    decoration: BoxDecoration(
                      color: isControl ? Colors.blue.shade100 : Colors.green.shade100,
                      borderRadius: BorderRadius.circular(10),
                    ),
                    child: Text(
                      isControl ? 'CONTROL AUTOMÁTICO' : 'MONITOREO MANUAL',
                      style: TextStyle(
                        fontSize: 11,
                        fontWeight: FontWeight.bold,
                        color: isControl ? Colors.blue.shade900 : Colors.green.shade900,
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 12),
              SegmentedButton<String>(
                segments: const [
                  ButtonSegment(
                    value: 'MONITOREO',
                    label: Text('MONITOREO'),
                    icon: Icon(Icons.visibility),
                  ),
                  ButtonSegment(
                    value: 'CONTROL',
                    label: Text('CONTROL'),
                    icon: Icon(Icons.auto_mode),
                  ),
                ],
                selected: {mode},
                onSelectionChanged: (val) => setState(() => mode = val.first),
              ),
              const SizedBox(height: 12),
              if (mode == 'CONTROL')
                Container(
                  padding: const EdgeInsets.all(10),
                  margin: const EdgeInsets.only(bottom: 12),
                  decoration: BoxDecoration(
                    color: const Color(0xFFE3F2FD),
                    borderRadius: BorderRadius.circular(10),
                  ),
                  child: const Text(
                    '⚠️ Aviso: En MODO:CONTROL, el Arduino ajusta automáticamente la ventilación '
                    'según el Setpoint térmico configurado. No se permiten comandos manuales de ventilador ni LEDs.',
                    style: TextStyle(fontSize: 12, color: Color(0xFF0D47A1)),
                  ),
                ),
              _commandButton(
                'Aplicar Modo: $mode',
                'MODO:$mode',
                icon: Icons.published_with_changes,
                warning: mode == 'CONTROL'
                    ? 'El Arduino pasará al lazo de control automático y activará actuadores según el setpoint térmico.'
                    : 'El Arduino pasará a modo monitoreo manual. Los actuadores solo responderán a comandos fijos.',
              ),
            ],
          ),
        ),

        // SECCIÓN 2: AJUSTE DE SETPOINT (CONSIGNA TÉRMICA)
        Panel(
          title: '2. Consigna Térmica (Setpoint: 10.0 a 50.0 °C)',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Wrap(
                alignment: WrapAlignment.spaceBetween,
                crossAxisAlignment: WrapCrossAlignment.center,
                spacing: 8,
                runSpacing: 6,
                children: [
                  Text(
                    '${setpoint.toStringAsFixed(1)} °C',
                    style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                          color: AppTheme.coffee,
                          fontWeight: FontWeight.bold,
                        ),
                  ),
                  Text(
                    'Confirmado: ${display(r?.setpoint, " °C")}',
                    style: const TextStyle(fontWeight: FontWeight.w600, color: Colors.black54),
                  ),
                ],
              ),
              Slider(
                value: setpoint,
                min: 10.0,
                max: 50.0,
                divisions: 80,
                label: '${setpoint.toStringAsFixed(1)} °C',
                onChanged: (val) => setState(() => setpoint = val),
              ),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  const Text('10.0 °C', style: TextStyle(fontSize: 12, color: Colors.black45)),
                  const Text('Óptimo Café: 30.0 - 38.0 °C', style: TextStyle(fontSize: 12, color: AppTheme.forest)),
                  const Text('50.0 °C', style: TextStyle(fontSize: 12, color: Colors.black45)),
                ],
              ),
              const SizedBox(height: 12),
              Wrap(
                spacing: 10,
                runSpacing: 10,
                children: [
                  _commandButton(
                    'Aplicar Manual: ${setpoint.toStringAsFixed(1)} °C',
                    'SP:${setpoint.toStringAsFixed(1)}',
                    icon: Icons.flag,
                  ),
                  FilledButton.tonalIcon(
                    onPressed: repo.canSend('SP:23.0')
                        ? () {
                            setState(() => setpoint = 23.0);
                            apply('SP:23.0');
                          }
                        : null,
                    icon: const Icon(Icons.auto_awesome, size: 16),
                    label: const Text('Consigna IA (23.0 °C)'),
                  ),
                  FilledButton.tonalIcon(
                    onPressed: repo.canSend('SP:30.0')
                        ? () {
                            setState(() => setpoint = 30.0);
                            apply('SP:30.0');
                          }
                        : null,
                    icon: const Icon(Icons.local_cafe, size: 16),
                    label: const Text('Óptimo Café (30.0 °C)'),
                  ),
                ],
              ),
            ],
          ),
        ),

        // SECCIÓN 3: CONTROL DE VENTILADOR PWM
        Panel(
          title: '3. Ventilador (PWM 0 a 255 · MOSFET)',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Wrap(
                alignment: WrapAlignment.spaceBetween,
                crossAxisAlignment: WrapCrossAlignment.center,
                spacing: 8,
                runSpacing: 6,
                children: [
                  Text(
                    '${pwm.round()} PWM (${(pwm / 255 * 100).round()}%)',
                    style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                          fontWeight: FontWeight.bold,
                        ),
                  ),
                  Text(
                    'Confirmado: ${r?.fan != null ? "${r!.fan} PWM" : "N/D"}',
                    style: const TextStyle(fontWeight: FontWeight.w600, color: Colors.black54),
                  ),
                ],
              ),
              Slider(
                value: pwm,
                min: 0,
                max: 255,
                divisions: 255,
                label: '${pwm.round()} PWM',
                onChanged: (isMonitoreo && !isThermalAlarm)
                    ? (val) => setState(() => pwm = val)
                    : null,
              ),
              if (!isMonitoreo)
                const Padding(
                  padding: EdgeInsets.only(bottom: 8),
                  child: Text(
                    'El ajuste manual de PWM solo está disponible en MODO:MONITOREO.',
                    style: TextStyle(fontSize: 12, color: Colors.orange),
                  ),
                ),
              Wrap(
                spacing: 10,
                runSpacing: 10,
                children: [
                  FilledButton.tonal(
                    onPressed: (isMonitoreo && !isThermalAlarm && repo.canSend('VENT:0'))
                        ? () {
                            setState(() => pwm = 0);
                            apply('VENT:0');
                          }
                        : null,
                    child: const Text('Apagar Ventilador (0%)'),
                  ),
                  FilledButton.tonal(
                    onPressed: (isMonitoreo && !isThermalAlarm && repo.canSend('VENT:153'))
                        ? () {
                            setState(() => pwm = 153);
                            apply('VENT:153');
                          }
                        : null,
                    child: const Text('Velocidad Media (60% PWM 153)'),
                  ),
                  FilledButton.tonal(
                    onPressed: (isMonitoreo && !isThermalAlarm && repo.canSend('VENT:255'))
                        ? () {
                            setState(() => pwm = 255);
                            apply('VENT:255');
                          }
                        : null,
                    child: const Text('Velocidad Máxima (100% PWM 255)'),
                  ),
                  _commandButton(
                    'Aplicar PWM: ${pwm.round()}',
                    'VENT:${pwm.round()}',
                    icon: Icons.air,
                  ),
                ],
              ),
            ],
          ),
        ),

        // SECCIÓN 4: CONTROL DE PANTALLA LCD I2C
        Panel(
          title: '4. Pantalla LCD I2C (Dirección 0x27)',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Text(
                'Control de la iluminación de fondo (Backlight) del módulo LCD 16x2.',
                style: TextStyle(fontSize: 12, color: Colors.black54),
              ),
              const SizedBox(height: 12),
              Wrap(
                spacing: 12,
                runSpacing: 12,
                children: [
                  _commandButton(
                    'Encender Backlight',
                    'LCD:ON',
                    icon: Icons.lightbulb_outlined,
                  ),
                  _commandButton(
                    'Apagar Backlight',
                    'LCD:OFF',
                    icon: Icons.lightbulb,
                  ),
                ],
              ),
            ],
          ),
        ),

        // SECCIÓN 5: CONTROL DE INDICADORES LED
        Panel(
          title: '5. Indicadores LED de Estado (D4 / D6 / D5)',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Text(
                'Prueba manual de los LEDs en MODO:MONITOREO. Si la temperatura del grano supera 45 °C, '
                'la protección de seguridad activa el LED rojo automáticamente.',
                style: TextStyle(fontSize: 12, color: Colors.black54),
              ),
              const SizedBox(height: 12),
              Wrap(
                spacing: 10,
                runSpacing: 10,
                children: [
                  FilledButton.tonalIcon(
                    style: FilledButton.styleFrom(
                      foregroundColor: Colors.green.shade800,
                    ),
                    onPressed: (isMonitoreo && !isThermalAlarm && repo.canSend('LED:VERDE'))
                        ? () => apply('LED:VERDE')
                        : null,
                    icon: const Icon(Icons.circle, color: Colors.green, size: 14),
                    label: const Text('LED Verde (D4)'),
                  ),
                  FilledButton.tonalIcon(
                    style: FilledButton.styleFrom(
                      foregroundColor: Colors.orange.shade800,
                    ),
                    onPressed: (isMonitoreo && !isThermalAlarm && repo.canSend('LED:AMARILLO'))
                        ? () => apply('LED:AMARILLO')
                        : null,
                    icon: const Icon(Icons.circle, color: Colors.amber, size: 14),
                    label: const Text('LED Amarillo (D6)'),
                  ),
                  FilledButton.tonalIcon(
                    style: FilledButton.styleFrom(
                      foregroundColor: Colors.red.shade800,
                    ),
                    onPressed: (isMonitoreo && !isThermalAlarm && repo.canSend('LED:ROJO'))
                        ? () => apply('LED:ROJO')
                        : null,
                    icon: const Icon(Icons.circle, color: Colors.red, size: 14),
                    label: const Text('LED Rojo (D5)'),
                  ),
                  FilledButton.tonal(
                    onPressed: (isMonitoreo && !isThermalAlarm && repo.canSend('LED:OFF'))
                        ? () => apply('LED:OFF')
                        : null,
                    child: const Text('Apagar LEDs'),
                  ),
                ],
              ),
            ],
          ),
        ),

        // SECCIÓN 6: PARADA SEGURA Y CONSULTA DE ESTADO
        Panel(
          title: '6. Parada Segura y Diagnóstico Serial',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              const Text(
                'PARAR desactiva la telemetría periódica y apaga todos los actuadores (salvo alarma térmica activa). '
                'ESTADO consulta la configuración actual al firmware.',
                style: TextStyle(fontSize: 12, color: Colors.black54),
              ),
              const SizedBox(height: 14),
              Wrap(
                spacing: 12,
                runSpacing: 12,
                children: [
                  _commandButton('Consultar ESTADO', 'ESTADO', icon: Icons.refresh),
                  _commandButton(
                    'PARADA SEGURA (PARAR)',
                    'PARAR',
                    icon: Icons.power_settings_new,
                    isDestructive: true,
                    warning: 'Esto desactivará la transmisión de telemetría y apagará todos los actuadores del Arduino.',
                  ),
                ],
              ),
            ],
          ),
        ),

        // Nota de seguridad sobre calefactor
        Container(
          padding: const EdgeInsets.all(12),
          margin: const EdgeInsets.only(bottom: 16),
          decoration: BoxDecoration(
            color: const Color(0xFFF1F5F0),
            borderRadius: BorderRadius.circular(12),
            border: Border.all(color: const Color(0xFFD0DDD0)),
          ),
          child: const Row(
            children: [
              Icon(Icons.shield, color: AppTheme.forest, size: 20),
              SizedBox(width: 10),
              Expanded(
                child: Text(
                  'Seguridad de Hardware: El relé de calefactor está deshabilitado permanentemente en el firmware '
                  '(ENABLE_HEATER=0). Esta aplicación no enviará ni simulará activación de resistencia térmica.',
                  style: TextStyle(fontSize: 11, color: Colors.black87),
                ),
              ),
            ],
          ),
        ),

        // SECCIÓN 7: SEGUIMIENTO CORRELACIONADO DE COMANDOS (TRANSACCIONES)
        Panel(
          title: '7. Trazabilidad de Comandos Correlacionados (Request ID)',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text(
                'Cada comando genera un identificador único (UUID). La confirmación visual solo se produce cuando '
                'el firmware del Arduino responde con un ACK que coincida exactamente con dicho ID.',
                style: TextStyle(fontSize: 12, color: Colors.black54),
              ),
              const SizedBox(height: 12),
              if (repo.commands.isEmpty)
                const Padding(
                  padding: EdgeInsets.symmetric(vertical: 12),
                  child: Center(
                    child: Text(
                      'No se han enviado comandos en esta sesión.',
                      style: TextStyle(color: Colors.black38),
                    ),
                  ),
                ),
              for (final c in repo.commands.take(15))
                _buildCommandTrackingCard(c),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildCommandTrackingCard(CommandRecord c) {
    final IconData statusIcon;
    final Color statusColor;
    switch (c.stage) {
      case CommandStage.pending:
        statusIcon = Icons.hourglass_empty;
        statusColor = Colors.grey.shade700;
        break;
      case CommandStage.confirmed:
        statusIcon = Icons.check_circle;
        statusColor = Colors.green.shade700;
        break;
      case CommandStage.bridgeAccepted:
        statusIcon = Icons.forward;
        statusColor = Colors.blue.shade700;
        break;
      case CommandStage.published:
        statusIcon = Icons.hourglass_top;
        statusColor = Colors.orange.shade700;
        break;
      case CommandStage.rejected:
        statusIcon = Icons.cancel;
        statusColor = Colors.red.shade700;
        break;
      case CommandStage.timeout:
        statusIcon = Icons.timer_off;
        statusColor = Colors.red.shade900;
        break;
      case CommandStage.error:
        statusIcon = Icons.error_outline;
        statusColor = Colors.red.shade800;
        break;
    }

    return Container(
      margin: const EdgeInsets.only(bottom: 8),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: const Color(0xFFE4E4D9)),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(statusIcon, color: statusColor, size: 22),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Text(
                      c.command,
                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 14),
                    ),
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                      decoration: BoxDecoration(
                        color: statusColor.withValues(alpha: 0.12),
                        borderRadius: BorderRadius.circular(8),
                      ),
                      child: Text(
                        c.stage.label,
                        style: TextStyle(
                          color: statusColor,
                          fontSize: 11,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 4),
                Text(
                  'Nodo: ${c.node} · ${localTime(c.created)}',
                  style: const TextStyle(fontSize: 11, color: Colors.black54),
                ),
                Text(
                  c.detail,
                  style: TextStyle(fontSize: 11, color: statusColor, fontWeight: FontWeight.w500),
                ),
                Text(
                  'UUID: ${c.id}',
                  style: const TextStyle(fontSize: 10, color: Colors.black38, fontFamily: 'monospace'),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
