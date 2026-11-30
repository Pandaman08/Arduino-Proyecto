import 'package:flutter/material.dart';

import '../../core/config/app_config.dart';
import '../../core/theme/app_theme.dart';
import '../../data/repositories/secado_repository.dart';
import '../../shared/widgets.dart';

class DashboardScreen extends StatelessWidget {
  final SecadoRepository repo;
  const DashboardScreen(this.repo, {super.key});

  @override
  Widget build(BuildContext context) {
    final r = repo.reading;
    final history = repo.historyOf(repo.node);
    final isPhysical = AppConfig.physicalNodes.contains(repo.node);
    final isVerifiedPhysical = repo.isNodePhysicalVerified(repo.node);

    // Origen de datos visual
    final String originLabel;
    final Color originColor;
    final IconData originIcon;
    if (r == null) {
      originLabel = 'Sin datos disponibles';
      originColor = Colors.grey;
      originIcon = Icons.hourglass_empty;
    } else if (r.simulated) {
      originLabel = 'Simulación (Datos Sintéticos)';
      originColor = Colors.purple;
      originIcon = Icons.science_outlined;
    } else if (isVerifiedPhysical) {
      originLabel = 'Físico Real (Arduino Nano - COM4)';
      originColor = Colors.green.shade800;
      originIcon = Icons.check_circle;
    } else if (isPhysical) {
      originLabel = 'Físico (Sin confirmación de puente local)';
      originColor = Colors.orange.shade800;
      originIcon = Icons.warning_amber_rounded;
    } else {
      originLabel = 'Nodo Remoto EMQX (No verificado)';
      originColor = Colors.blueGrey;
      originIcon = Icons.cloud_outlined;
    }

    final isThermalAlarm = (r?.grain ?? 0) >= 45.0;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // 1. BANNER PRINCIPAL DE ESTADO (Idéntico al banner verde de Streamlit)
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
          margin: const EdgeInsets.only(bottom: 16),
          decoration: BoxDecoration(
            color: isVerifiedPhysical
                ? const Color(0xFF14532D) // Verde oscuro Streamlit
                : r?.simulated == true
                    ? const Color(0xFF581C87)
                    : const Color(0xFF1E293B),
            borderRadius: BorderRadius.circular(16),
            border: Border.all(
              color: isVerifiedPhysical
                  ? const Color(0xFF22C55E)
                  : r?.simulated == true
                      ? Colors.purpleAccent
                      : Colors.blueGrey,
              width: 1.5,
            ),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Icon(
                    Icons.circle,
                    size: 14,
                    color: isVerifiedPhysical
                        ? const Color(0xFF4ADE80)
                        : r?.simulated == true
                            ? Colors.purpleAccent
                            : Colors.orangeAccent,
                  ),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      isVerifiedPhysical
                          ? 'ARDUINO NANO FÍSICO CONECTADO Y TRANSMITIENDO EN VIVO'
                          : r?.simulated == true
                              ? 'SIMULACIÓN ACTIVA · DATOS GENERADOS'
                              : 'MODO: MONITOREO REMOTO · ESPERANDO SEÑAL',
                      style: const TextStyle(
                        color: Colors.white,
                        fontWeight: FontWeight.bold,
                        fontSize: 13,
                        letterSpacing: 0.5,
                      ),
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Flexible(
                    child: Text(
                      'Nodo: ${repo.node} · Secuencia: ${r?.sequence != null ? "#${r!.sequence}" : "Sin secuencia"} · Modo: ${r?.mode ?? "MONITOREO"} · Ventilador: ${r?.fan ?? 0} PWM',
                      style: TextStyle(
                        color: Colors.white.withValues(alpha: 0.9),
                        fontSize: 12,
                        fontWeight: FontWeight.w500,
                      ),
                    ),
                  ),
                  Text(
                    'Hora: ${localTime(r?.timestamp).split(' ').last} UTC',
                    style: TextStyle(
                      color: Colors.white.withValues(alpha: 0.75),
                      fontSize: 11,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              Wrap(
                spacing: 8,
                runSpacing: 6,
                children: [
                  Chip(
                    visualDensity: VisualDensity.compact,
                    backgroundColor: originColor.withValues(alpha: 0.25),
                    avatar: Icon(originIcon, size: 14, color: Colors.white),
                    label: Text(
                      originLabel,
                      style: const TextStyle(color: Colors.white, fontSize: 11),
                    ),
                  ),
                  Chip(
                    visualDensity: VisualDensity.compact,
                    backgroundColor: Colors.white.withValues(alpha: 0.15),
                    label: Text(
                      repo.fresh ? 'Actividad: En tiempo real' : 'Actividad: Desactualizado (>15s)',
                      style: const TextStyle(color: Colors.white, fontSize: 11),
                    ),
                  ),
                  Chip(
                    visualDensity: VisualDensity.compact,
                    backgroundColor: Colors.white.withValues(alpha: 0.15),
                    label: Text(
                      'Canal: COM4 → EMQX (WSS/TLS)',
                      style: const TextStyle(color: Colors.white, fontSize: 11),
                    ),
                  ),
                ],
              ),
            ],
          ),
        ),

        // Avisos de estado crítico o advertencias
        if (r == null)
          const Notice(
            'Sin mediciones disponibles. Esperando telemetría del nodo en el broker MQTT.',
          ),
        if (r != null && !repo.fresh)
          const Notice(
            'Telemetría desactualizada: no se reciben tramas recientes en COM4/MQTT. Los valores corresponden a la última muestra retenida.',
            warning: true,
          ),
        if (isThermalAlarm)
          const Notice(
            '¡ALARMA CRÍTICA DE TEMPERATURA! El grano supera los 45.0 °C. El hardware activa automáticamente ventilador al 100% y LED rojo para prevenir daño térmico.',
            warning: true,
          ),

        // 2. FILA DE INDICADORES DE CONECTIVIDAD DEL SISTEMA (Como en Streamlit)
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
          margin: const EdgeInsets.only(bottom: 18),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: const Color(0xFFE4E4D9)),
          ),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceAround,
            children: [
              _statusItem(
                context,
                title: 'EMQX',
                value: repo.connected ? 'Conectado' : 'Desconectado',
                color: repo.connected ? Colors.green.shade700 : Colors.red.shade700,
                icon: Icons.cloud_done,
              ),
              _divider(),
              _statusItem(
                context,
                title: 'Puente Python',
                value: repo.fresh ? 'Activo' : 'En espera',
                color: repo.fresh ? Colors.green.shade700 : Colors.orange.shade700,
                icon: Icons.sync_alt,
              ),
              _divider(),
              _statusItem(
                context,
                title: 'Arduino Nano',
                value: r != null ? 'Telemetría recibida' : 'Sin datos',
                color: r != null ? Colors.green.shade700 : Colors.grey,
                icon: Icons.memory,
              ),
              _divider(),
              _statusItem(
                context,
                title: 'Nodo activo',
                value: repo.node,
                color: AppTheme.coffee,
                icon: Icons.tag,
              ),
            ],
          ),
        ),

        // 3. TARJETAS DE MEDICIÓN PRINCIPALES (Temp Ambiente, Humedad, Temp Grano, Consigna)
        LayoutBuilder(
          builder: (context, box) {
            final double cardWidth;
            if (box.maxWidth > 900) {
              cardWidth = (box.maxWidth - 36) / 4;
            } else if (box.maxWidth > 550) {
              cardWidth = (box.maxWidth - 16) / 2;
            } else {
              cardWidth = box.maxWidth;
            }

            return Wrap(
              spacing: 12,
              runSpacing: 12,
              children: [
                // 1. Temp Ambiente
                SizedBox(
                  width: cardWidth,
                  child: Metric(
                    'Temp. ambiente',
                    r == null ? 'Sin datos' : display(r.ambient, ' °C'),
                    Icons.thermostat_outlined,
                  ),
                ),

                // 2. Humedad Ambiente
                SizedBox(
                  width: cardWidth,
                  child: Metric(
                    'Humedad ambiente',
                    r == null ? 'Sin datos' : display(r.humidity, ' %'),
                    Icons.water_drop_outlined,
                  ),
                ),

                // 3. Temp Grano
                SizedBox(
                  width: cardWidth,
                  child: Metric(
                    'Temp. grano',
                    r == null ? 'Sin datos' : display(r.grain, ' °C'),
                    Icons.grain,
                    critical: isThermalAlarm,
                  ),
                ),

                // 4. Setpoint (Consigna)
                SizedBox(
                  width: cardWidth,
                  child: Metric(
                    'Setpoint (Consigna)',
                    r == null ? 'Sin datos' : display(r.setpoint, ' °C'),
                    Icons.flag_outlined,
                  ),
                ),
              ],
            );
          },
        ),

        const SizedBox(height: 12),

        // 4. TARJETAS SECUNDARIAS (Ventilador PWM y Predicción Restante con IA)
        LayoutBuilder(
          builder: (context, box) {
            final double cardWidth = box.maxWidth > 550 ? (box.maxWidth - 12) / 2 : box.maxWidth;
            return Wrap(
              spacing: 12,
              runSpacing: 12,
              children: [
                // Ventilador
                SizedBox(
                  width: cardWidth,
                  child: Metric(
                    'Ventilador',
                    r == null ? 'Sin datos' : '${r.fan ?? 0} PWM',
                    Icons.air,
                  ),
                ),

                // Predicción Restante IA
                SizedBox(
                  width: cardWidth,
                  child: Metric(
                    'Predicción restante',
                    r == null ? 'Sin datos' : repo.dryingPrediction,
                    Icons.psychology,
                  ),
                ),
              ],
            );
          },
        ),

        // Explicación de la curva del modelo de IA (Como en Streamlit)
        Padding(
          padding: const EdgeInsets.only(top: 8, bottom: 18),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Icon(Icons.info_outline, size: 16, color: Colors.blueGrey),
              const SizedBox(width: 8),
              Expanded(
                child: Text(
                  'Estimación calculada con el método: Horno Convectivo (Oven). '
                  '(El horno tarda ~14 h y varía según temperatura ambiente; el microondas tarda ~2 h).',
                  style: TextStyle(fontSize: 12, color: Colors.blueGrey.shade700, fontStyle: FontStyle.italic),
                ),
              ),
            ],
          ),
        ),

        // 5. GRÁFICAS DE TELEMETRÍA EN TIEMPO REAL (Idénticas a Streamlit)
        Panel(
          title: 'Telemetría en Tiempo Real (Alta Resolución) · ${history.length} pts',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              if (history.isEmpty)
                const Padding(
                  padding: EdgeInsets.symmetric(vertical: 24),
                  child: Center(
                    child: Text(
                      'Sin datos históricos aún para graficar.',
                      style: TextStyle(color: Colors.black45),
                    ),
                  ),
                )
              else ...[
                // Gráfica de Temperaturas
                const Text(
                  'Temperaturas: Grano (Rojo) vs Ambiente (Azul) vs Consigna (Ámbar)',
                  style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600),
                ),
                const SizedBox(height: 8),
                TimeChart(
                  rows: history,
                  values: [
                    (t) => t.grain,
                    (t) => t.ambient,
                    (t) => t.setpoint,
                  ],
                  colors: const [
                    Color(0xFFD32F2F), // Grano
                    Color(0xFF1976D2), // Ambiente
                    Color(0xFFFFA000), // Consigna
                  ],
                  labels: const ['T. Grano', 'T. Ambiente', 'Consigna'],
                  unit: '°C',
                ),
                const SizedBox(height: 10),
                const Wrap(
                  spacing: 16,
                  runSpacing: 6,
                  alignment: WrapAlignment.center,
                  children: [
                    ChartLegend(color: Color(0xFFD32F2F), label: 'T. Grano (DS18B20)'),
                    ChartLegend(color: Color(0xFF1976D2), label: 'T. Ambiente (DHT)'),
                    ChartLegend(color: Color(0xFFFFA000), label: 'Consigna (Setpoint)'),
                  ],
                ),
                const SizedBox(height: 20),

                // Gráfica de Humedad
                const Text(
                  'Humedad Relativa (%) · Sensor DHT',
                  style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600),
                ),
                const SizedBox(height: 8),
                TimeChart(
                  rows: history,
                  values: [(t) => t.humidity],
                  colors: const [Color(0xFF00796B)],
                  labels: const ['Humedad'],
                  unit: '%',
                ),
                const SizedBox(height: 6),
                const Center(
                  child: ChartLegend(color: Color(0xFF00796B), label: 'Humedad Relativa (%)'),
                ),
              ],
            ],
          ),
        ),

        // 6. PANEL DE TRAZABILIDAD Y DIAGNÓSTICO
        Panel(
          title: 'Trazabilidad y Diagnóstico de la Medición',
          child: Column(
            children: [
              detailRow('Identificador de Nodo', repo.node),
              detailRow('Origen Verificado', originLabel),
              detailRow('Número de Secuencia Serial', r?.sequence != null ? '#${r!.sequence}' : 'No disponible'),
              detailRow('Marca de Tiempo (Hora Local)', localTime(r?.timestamp)),
              detailRow('Marca de Tiempo (UTC)', r?.timestamp.toIso8601String() ?? 'No disponible'),
              detailRow('Estado del Puente Python', repo.nodeStates[repo.node] ?? 'No reportado'),
              detailRow('Modo del Firmware', r?.mode ?? 'MONITOREO'),
              detailRow('Versión de Protocolo', r?.version ?? '1.0'),
            ],
          ),
        ),
      ],
    );
  }

  Widget _statusItem(
    BuildContext context, {
    required String title,
    required String value,
    required Color color,
    required IconData icon,
  }) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(icon, size: 14, color: color),
            const SizedBox(width: 4),
            Text(
              title,
              style: const TextStyle(fontSize: 11, color: Colors.black54, fontWeight: FontWeight.w600),
            ),
          ],
        ),
        const SizedBox(height: 4),
        Text(
          value,
          style: TextStyle(
            fontSize: 13,
            fontWeight: FontWeight.bold,
            color: color,
          ),
        ),
      ],
    );
  }

  Widget _divider() {
    return Container(
      height: 28,
      width: 1,
      color: const Color(0xFFE4E4D9),
    );
  }
}
