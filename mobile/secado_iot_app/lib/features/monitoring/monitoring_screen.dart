import 'package:flutter/material.dart';

import '../../core/config/app_config.dart';
import '../../core/theme/app_theme.dart';
import '../../data/repositories/secado_repository.dart';
import '../../shared/widgets.dart';

class MonitoringScreen extends StatelessWidget {
  final SecadoRepository repo;
  const MonitoringScreen(this.repo, {super.key});

  @override
  Widget build(BuildContext context) {
    final rows = repo.history;
    final isPhysical = AppConfig.physicalNodes.contains(repo.node);
    final isVerifiedPhysical = repo.isNodePhysicalVerified(repo.node);

    // Detección de saltos o reinicios de secuencia
    String? sequenceAnomaly;
    if (rows.length >= 2) {
      for (var i = 1; i < rows.length; i++) {
        final prevSeq = rows[i - 1].sequence;
        final currSeq = rows[i].sequence;
        if (prevSeq != null && currSeq != null) {
          if (currSeq < prevSeq) {
            sequenceAnomaly =
                'Reinicio de secuencia detectado (#$prevSeq -> #$currSeq): posible reinicio del microcontrolador.';
          } else if (currSeq > prevSeq + 1) {
            sequenceAnomaly =
                'Salto de secuencia detectado (#$prevSeq -> #$currSeq): se perdieron ${currSeq - prevSeq - 1} muestras seriales.';
          }
        }
      }
    }

    final interval = rows.length < 2
        ? null
        : rows.last.timestamp
                .difference(rows[rows.length - 2].timestamp)
                .inMilliseconds /
            1000;

    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // Barra superior con selector de nodo y filtro estricto
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
          margin: const EdgeInsets.only(bottom: 16),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: const Color(0xFFE4E4D9)),
          ),
          child: Row(
            children: [
              const Icon(Icons.filter_list, color: AppTheme.forest),
              const SizedBox(width: 10),
              const Text(
                'Filtrar por Nodo:',
                style: TextStyle(fontWeight: FontWeight.bold),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: DropdownButtonHideUnderline(
                  child: DropdownButton<String>(
                    value: repo.node,
                    isExpanded: true,
                    items: AppConfig.nodes.map((n) {
                      final isPhys = AppConfig.physicalNodes.contains(n);
                      final isRem = AppConfig.remoteNodes.contains(n);
                      final prefix = isPhys
                          ? '🟢 '
                          : isRem
                              ? '☁️ '
                              : '🧪 ';
                      return DropdownMenuItem(
                        value: n,
                        child: Text('$prefix$n (${repo.historyOf(n).length} pts)'),
                      );
                    }).toList(),
                    onChanged: (n) {
                      if (n != null) repo.selectNode(n);
                    },
                  ),
                ),
              ),
              const SizedBox(width: 8),
              IconButton(
                tooltip: 'Limpiar historial de este nodo',
                icon: const Icon(Icons.delete_sweep_outlined, color: Colors.grey),
                onPressed: rows.isEmpty ? null : () => repo.clearHistory(repo.node),
              ),
            ],
          ),
        ),

        // Badge de verificación del nodo seleccionado
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
          margin: const EdgeInsets.only(bottom: 16),
          decoration: BoxDecoration(
            color: isVerifiedPhysical
                ? const Color(0xFFE8F5E9)
                : isPhysical
                    ? const Color(0xFFFFF8E1)
                    : const Color(0xFFEDE7F6),
            borderRadius: BorderRadius.circular(12),
            border: Border.all(
              color: isVerifiedPhysical
                  ? Colors.green.shade300
                  : isPhysical
                      ? Colors.orange.shade300
                      : Colors.purple.shade200,
            ),
          ),
          child: Row(
            children: [
              Icon(
                isVerifiedPhysical
                    ? Icons.verified
                    : isPhysical
                        ? Icons.info_outline
                        : Icons.cloud_done_outlined,
                size: 18,
                color: isVerifiedPhysical
                    ? Colors.green.shade800
                    : isPhysical
                        ? Colors.orange.shade900
                        : Colors.purple.shade800,
              ),
              const SizedBox(width: 8),
              Expanded(
                child: Text(
                  isVerifiedPhysical
                      ? 'Nodo Físico Verificado (${repo.node}): Telemetría auténtica recibida de COM4.'
                      : isPhysical
                          ? 'Nodo Físico (${repo.node}): Sin telemetría física reciente del puente.'
                          : 'Nodo Remoto / Sintético (${repo.node}): Telemetría aislada sin interferencia.',
                  style: TextStyle(
                    fontSize: 12,
                    fontWeight: FontWeight.w600,
                    color: isVerifiedPhysical
                        ? Colors.green.shade900
                        : isPhysical
                            ? Colors.orange.shade900
                            : Colors.purple.shade900,
                  ),
                ),
              ),
            ],
          ),
        ),

        // Alerta de discontinuidad / anomalía de secuencia
        if (sequenceAnomaly != null)
          Notice(sequenceAnomaly, warning: true),

        if (!repo.connected)
          const Notice(
            'MQTT desconectado. Las gráficas muestran las muestras históricas en memoria.',
            warning: true,
          ),

        if (rows.isEmpty)
          const Panel(
            title: 'Esperando telemetría',
            child: Padding(
              padding: EdgeInsets.symmetric(vertical: 24),
              child: Center(
                child: Column(
                  children: [
                    Icon(Icons.show_chart, size: 48, color: Colors.black26),
                    SizedBox(height: 12),
                    Text(
                      'Sin datos para graficar en este nodo.',
                      style: TextStyle(color: Colors.black54),
                    ),
                    Text(
                      'Inicia el puente Python o espera tramas MQTT.',
                      style: TextStyle(color: Colors.black38, fontSize: 12),
                    ),
                  ],
                ),
              ),
            ),
          ),

        if (rows.isNotEmpty) ...[
          // GRÁFICA 1: TEMPERATURAS (GRANO VS AMBIENTE VS SETPOINT)
          Panel(
            title: 'Temperaturas (°C) · Grano, Ambiente y Consigna',
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                TimeChart(
                  rows: rows,
                  values: [
                    (t) => t.grain,
                    (t) => t.ambient,
                    (t) => t.setpoint,
                  ],
                  colors: const [
                    Color(0xFFD32F2F), // Grano (Rojo intenso)
                    Color(0xFF1976D2), // Ambiente (Azul)
                    Color(0xFFFFA000), // Consigna (Ámbar)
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
              ],
            ),
          ),

          // GRÁFICA 2: HUMEDAD RELATIVA (%)
          Panel(
            title: 'Humedad Relativa (%) · Sensor DHT',
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                TimeChart(
                  rows: rows,
                  values: [(t) => t.humidity],
                  colors: const [Color(0xFF00796B)], // Teal
                  labels: const ['Humedad'],
                  unit: '%',
                ),
                const SizedBox(height: 8),
                const Center(
                  child: ChartLegend(color: Color(0xFF00796B), label: 'Humedad Relativa (%)'),
                ),
              ],
            ),
          ),

          // TABLA CON LAS ÚLTIMAS 10 LECTURAS REALES
          Panel(
            title: 'Últimas 10 Lecturas Registradas (${repo.node})',
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Text(
                  'Datos ordenados del más reciente al más antiguo. Actualización automática en tiempo real.',
                  style: TextStyle(fontSize: 12, color: Colors.black54),
                ),
                const SizedBox(height: 12),
                SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: DataTable(
                    columnSpacing: 18,
                    headingRowHeight: 38,
                    dataRowMinHeight: 36,
                    dataRowMaxHeight: 38,
                    headingTextStyle: const TextStyle(
                      fontWeight: FontWeight.bold,
                      fontSize: 12,
                      color: AppTheme.coffee,
                    ),
                    columns: const [
                      DataColumn(label: Text('Hora Local')),
                      DataColumn(label: Text('Sec.')),
                      DataColumn(label: Text('T. Grano')),
                      DataColumn(label: Text('T. Amb.')),
                      DataColumn(label: Text('Humedad')),
                      DataColumn(label: Text('Consigna')),
                      DataColumn(label: Text('Modo')),
                      DataColumn(label: Text('Vent. PWM')),
                    ],
                    rows: rows.reversed.take(10).map((t) {
                      final isCrit = t.grain >= 45.0;
                      return DataRow(
                        color: WidgetStateProperty.resolveWith(
                          (states) => isCrit ? const Color(0xFFFFEBEE) : null,
                        ),
                        cells: [
                          DataCell(Text(
                            localTime(t.timestamp).split(' ').last,
                            style: const TextStyle(fontSize: 12, fontFamily: 'monospace'),
                          )),
                          DataCell(Text(
                            t.sequence != null ? '#${t.sequence}' : '—',
                            style: const TextStyle(fontSize: 12, fontWeight: FontWeight.bold),
                          )),
                          DataCell(Text(
                            '${t.grain.toStringAsFixed(2)} °C',
                            style: TextStyle(
                              fontSize: 12,
                              fontWeight: FontWeight.bold,
                              color: isCrit ? Colors.red.shade900 : Colors.red.shade700,
                            ),
                          )),
                          DataCell(Text(
                            '${t.ambient.toStringAsFixed(2)} °C',
                            style: TextStyle(fontSize: 12, color: Colors.blue.shade800),
                          )),
                          DataCell(Text(
                            '${t.humidity.toStringAsFixed(1)} %',
                            style: TextStyle(fontSize: 12, color: Colors.teal.shade800),
                          )),
                          DataCell(Text(
                            t.setpoint != null ? '${t.setpoint!.toStringAsFixed(1)} °C' : '—',
                            style: const TextStyle(fontSize: 12),
                          )),
                          DataCell(Text(
                            t.mode ?? '—',
                            style: const TextStyle(fontSize: 12),
                          )),
                          DataCell(Text(
                            t.fan != null ? '${t.fan} PWM' : '—',
                            style: const TextStyle(fontSize: 12),
                          )),
                        ],
                      );
                    }).toList(),
                  ),
                ),
              ],
            ),
          ),
        ],

        // Panel de estadísticas de ventana
        Panel(
          title: 'Resumen de Telemetría en Memoria',
          child: Column(
            children: [
              detailRow('Nodo activo en pantalla', repo.node),
              detailRow('Total de muestras en memoria', '${rows.length} lecturas'),
              detailRow('Intervalo entre muestras', display(interval, ' s')),
              detailRow('Primera lectura', localTime(rows.firstOrNull?.timestamp)),
              detailRow('Última lectura', localTime(rows.lastOrNull?.timestamp)),
              detailRow('Estado de actividad', repo.fresh ? 'Activo en tiempo real' : 'Sin datos recientes'),
            ],
          ),
        ),
      ],
    );
  }
}
