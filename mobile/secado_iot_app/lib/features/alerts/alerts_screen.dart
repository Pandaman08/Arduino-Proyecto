import 'package:flutter/material.dart';

import '../../core/theme/app_theme.dart';
import '../../data/repositories/secado_repository.dart';
import '../../shared/widgets.dart';

class ExperimentRecord {
  final String id;
  final String runCode;
  final String grainType;
  final String batchId;
  final double initialWeight;
  final double initialMoisture;
  final double thermalSetpoint;
  final DateTime startedAt;
  DateTime? finishedAt;
  double? finalWeight;
  double? finalMoisture;
  String observations;
  String status;

  ExperimentRecord({
    required this.id,
    required this.runCode,
    required this.grainType,
    required this.batchId,
    required this.initialWeight,
    required this.initialMoisture,
    required this.thermalSetpoint,
    required this.startedAt,
    this.finishedAt,
    this.finalWeight,
    this.finalMoisture,
    this.observations = '',
    this.status = 'EJECUTANDO',
  });
}

class AlertsScreen extends StatefulWidget {
  final SecadoRepository repo;
  const AlertsScreen(this.repo, {super.key});

  @override
  State<AlertsScreen> createState() => _AlertsScreenState();
}

class _AlertsScreenState extends State<AlertsScreen> {
  int _selectedTab = 0; // 0: Experimentos, 1: Alertas y Eventos

  // Estado del experimento actual
  ExperimentRecord? _activeExperiment;

  // Formulario nuevo experimento
  final _runCodeCtrl = TextEditingController(text: 'EXP-LOTE-001');
  final _batchCtrl = TextEditingController(text: 'LOTE-CAFE-A1');
  final _weightCtrl = TextEditingController(text: '500.0');
  final _moistureCtrl = TextEditingController(text: '52.0');
  final _spCtrl = TextEditingController(text: '30.0');
  final _obsCtrl = TextEditingController();
  String _selectedGrain = 'Café Pergamino';

  // Formulario finalizar experimento
  final _finalWeightCtrl = TextEditingController(text: '425.0');
  final _finalMoistureCtrl = TextEditingController(text: '11.5');
  final _finalObsCtrl = TextEditingController();

  // Historial de experimentos guardados
  final List<ExperimentRecord> _history = [
    ExperimentRecord(
      id: 'EXP-0001',
      runCode: 'EXP-LOTE-001',
      grainType: 'Café Pergamino',
      batchId: 'LOTE-CAFE-A1',
      initialWeight: 500.0,
      initialMoisture: 52.0,
      thermalSetpoint: 30.0,
      startedAt: DateTime.now().subtract(const Duration(hours: 14)),
      finishedAt: DateTime.now().subtract(const Duration(minutes: 15)),
      finalWeight: 420.0,
      finalMoisture: 11.2,
      observations: 'Secado óptimo completado sin defectos térmicos.',
      status: 'FINALIZADO',
    ),
  ];

  @override
  void dispose() {
    _runCodeCtrl.dispose();
    _batchCtrl.dispose();
    _weightCtrl.dispose();
    _moistureCtrl.dispose();
    _spCtrl.dispose();
    _obsCtrl.dispose();
    _finalWeightCtrl.dispose();
    _finalMoistureCtrl.dispose();
    _finalObsCtrl.dispose();
    super.dispose();
  }

  void _startExperiment() {
    final code = _runCodeCtrl.text.trim();
    if (code.isEmpty) return;

    setState(() {
      _activeExperiment = ExperimentRecord(
        id: 'EXP-${DateTime.now().millisecondsSinceEpoch.toString().substring(7)}',
        runCode: code,
        grainType: _selectedGrain,
        batchId: _batchCtrl.text.trim(),
        initialWeight: double.tryParse(_weightCtrl.text) ?? 500.0,
        initialMoisture: double.tryParse(_moistureCtrl.text) ?? 50.0,
        thermalSetpoint: double.tryParse(_spCtrl.text) ?? 30.0,
        startedAt: DateTime.now(),
        observations: _obsCtrl.text.trim(),
        status: 'EJECUTANDO',
      );
      _finalWeightCtrl.text = (_activeExperiment!.initialWeight * 0.85).toStringAsFixed(1);
    });

    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text('Experimento "$code" iniciado y registrado en bitácora.'),
        backgroundColor: Colors.green.shade800,
      ),
    );
  }

  void _finishExperiment() {
    if (_activeExperiment == null) return;

    final finished = _activeExperiment!;
    finished.finishedAt = DateTime.now();
    finished.finalWeight = double.tryParse(_finalWeightCtrl.text) ?? (finished.initialWeight * 0.85);
    finished.finalMoisture = double.tryParse(_finalMoistureCtrl.text) ?? 11.5;
    finished.observations = _finalObsCtrl.text.trim().isNotEmpty ? _finalObsCtrl.text.trim() : finished.observations;
    finished.status = 'FINALIZADO';

    setState(() {
      _history.insert(0, finished);
      _activeExperiment = null;
    });

    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: Text('Experimento "${finished.runCode}" archivado en la tabla de resultados.'),
        backgroundColor: Colors.blue.shade800,
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // Selector de Pestaña: Gestión de Experimentos vs Alertas
        Container(
          margin: const EdgeInsets.only(bottom: 16),
          child: SegmentedButton<int>(
            segments: const [
              ButtonSegment(
                value: 0,
                icon: Icon(Icons.science_outlined),
                label: Text('Gestión de Experimentos'),
              ),
              ButtonSegment(
                value: 1,
                icon: Icon(Icons.notifications_outlined),
                label: Text('Alertas y Eventos'),
              ),
            ],
            selected: {_selectedTab},
            onSelectionChanged: (val) => setState(() => _selectedTab = val.first),
          ),
        ),

        if (_selectedTab == 0) _buildExperimentsView() else _buildAlertsView(),
      ],
    );
  }

  Widget _buildExperimentsView() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // Banner explicativo (Igual que Streamlit)
        const Notice(
          'Bitácora de lotes y ensayos de secado. (El control de actuadores, ventilador y consignas se gestiona en "Control de Hardware").',
        ),

        // Caso 1: Experimento en curso
        if (_activeExperiment != null) ...[
          Container(
            padding: const EdgeInsets.all(18),
            margin: const EdgeInsets.only(bottom: 16),
            decoration: BoxDecoration(
              gradient: const LinearGradient(
                colors: [Color(0xFF1E3A8A), Color(0xFF172554)],
              ),
              borderRadius: BorderRadius.circular(16),
              border: Border.all(color: const Color(0xFF3B82F6), width: 1.5),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Text(
                      '⏱️ EXPERIMENTO EN CURSO: ${_activeExperiment!.runCode}',
                      style: const TextStyle(
                        color: Colors.white,
                        fontWeight: FontWeight.bold,
                        fontSize: 15,
                      ),
                    ),
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                      decoration: BoxDecoration(
                        color: Colors.blue.shade600,
                        borderRadius: BorderRadius.circular(8),
                      ),
                      child: const Text(
                        'EJECUTANDO',
                        style: TextStyle(color: Colors.white, fontSize: 11, fontWeight: FontWeight.bold),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                Text(
                  'Grano: ${_activeExperiment!.grainType} · Lote: ${_activeExperiment!.batchId} · Consigna: ${_activeExperiment!.thermalSetpoint.toStringAsFixed(1)} °C',
                  style: const TextStyle(color: Color(0xFFBFDBFE), fontSize: 13),
                ),
                const SizedBox(height: 4),
                Text(
                  'Peso inicial: ${_activeExperiment!.initialWeight} g · Humedad inicial: ${_activeExperiment!.initialMoisture}%',
                  style: const TextStyle(color: Color(0xFFBFDBFE), fontSize: 13),
                ),
                const SizedBox(height: 4),
                Text(
                  'Inicio: ${localTime(_activeExperiment!.startedAt)}',
                  style: const TextStyle(color: Color(0xFF93C5FD), fontSize: 12),
                ),
              ],
            ),
          ),

          // Tarjeta para finalizar experimento
          Panel(
            title: '⏹️ Finalizar Experimento en Curso',
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                const Text(
                  'Ingresa las mediciones finales al concluir el ensayo de secado:',
                  style: TextStyle(fontSize: 13, color: Colors.black54),
                ),
                const SizedBox(height: 12),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _finalWeightCtrl,
                        keyboardType: TextInputType.number,
                        decoration: const InputDecoration(
                          labelText: 'Peso final (g)',
                          border: OutlineInputBorder(),
                        ),
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: TextField(
                        controller: _finalMoistureCtrl,
                        keyboardType: TextInputType.number,
                        decoration: const InputDecoration(
                          labelText: 'Humedad final (%)',
                          border: OutlineInputBorder(),
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _finalObsCtrl,
                  decoration: const InputDecoration(
                    labelText: 'Observaciones finales (opcional)',
                    border: OutlineInputBorder(),
                    hintText: 'Grano uniforme, sin fermentaciones...',
                  ),
                ),
                const SizedBox(height: 16),
                FilledButton.icon(
                  style: FilledButton.styleFrom(
                    backgroundColor: Colors.red.shade700,
                    padding: const EdgeInsets.symmetric(vertical: 14),
                  ),
                  onPressed: _finishExperiment,
                  icon: const Icon(Icons.stop_circle),
                  label: const Text('Confirmar y Finalizar Experimento'),
                ),
              ],
            ),
          ),
        ] else ...[
          // Caso 2: Formulario para registrar nuevo experimento
          Panel(
            title: '➕ Registrar Nuevo Experimento',
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                TextField(
                  controller: _runCodeCtrl,
                  decoration: const InputDecoration(
                    labelText: 'Código / Nombre del Experimento',
                    border: OutlineInputBorder(),
                  ),
                ),
                const SizedBox(height: 12),
                Row(
                  children: [
                    Expanded(
                      child: DropdownButtonFormField<String>(
                        value: _selectedGrain,
                        decoration: const InputDecoration(
                          labelText: 'Tipo de Grano',
                          border: OutlineInputBorder(),
                        ),
                        items: const [
                          DropdownMenuItem(value: 'Café Pergamino', child: Text('Café Pergamino')),
                          DropdownMenuItem(value: 'Café Cereza', child: Text('Café Cereza')),
                          DropdownMenuItem(value: 'Cacao Criollo', child: Text('Cacao Criollo')),
                          DropdownMenuItem(value: 'Cacao Trinitario', child: Text('Cacao Trinitario')),
                        ],
                        onChanged: (val) {
                          if (val != null) setState(() => _selectedGrain = val);
                        },
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: TextField(
                        controller: _batchCtrl,
                        decoration: const InputDecoration(
                          labelText: 'Identificador de Lote',
                          border: OutlineInputBorder(),
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _weightCtrl,
                        keyboardType: TextInputType.number,
                        decoration: const InputDecoration(
                          labelText: 'Peso Inicial (g)',
                          border: OutlineInputBorder(),
                        ),
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: TextField(
                        controller: _moistureCtrl,
                        keyboardType: TextInputType.number,
                        decoration: const InputDecoration(
                          labelText: 'Humedad Inicial (%)',
                          border: OutlineInputBorder(),
                        ),
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: TextField(
                        controller: _spCtrl,
                        keyboardType: TextInputType.number,
                        decoration: const InputDecoration(
                          labelText: 'Consigna (°C)',
                          border: OutlineInputBorder(),
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _obsCtrl,
                  decoration: const InputDecoration(
                    labelText: 'Observaciones iniciales (opcional)',
                    border: OutlineInputBorder(),
                  ),
                ),
                const SizedBox(height: 16),
                FilledButton.icon(
                  style: FilledButton.styleFrom(
                    backgroundColor: AppTheme.forest,
                    padding: const EdgeInsets.symmetric(vertical: 14),
                  ),
                  onPressed: _startExperiment,
                  icon: const Icon(Icons.play_arrow),
                  label: const Text('Iniciar Experimento'),
                ),
              ],
            ),
          ),
        ],

        const SizedBox(height: 12),

        // TABLA HISTÓRICA DE EXPERIMENTOS REGISTRADOS (Como pidió el usuario en Streamlit)
        Panel(
          title: 'Historial de Experimentos Registrados (${_history.length})',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              if (_history.isEmpty)
                const Center(
                  child: Padding(
                    padding: EdgeInsets.all(16),
                    child: Text('No hay experimentos finalizados en el registro.'),
                  ),
                )
              else
                SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: DataTable(
                    columns: const [
                      DataColumn(label: Text('Código')),
                      DataColumn(label: Text('Grano')),
                      DataColumn(label: Text('Inicio')),
                      DataColumn(label: Text('Fin')),
                      DataColumn(label: Text('P. Inicial')),
                      DataColumn(label: Text('P. Final')),
                      DataColumn(label: Text('Consigna')),
                      DataColumn(label: Text('Estado')),
                    ],
                    rows: _history.map((exp) {
                      return DataRow(
                        cells: [
                          DataCell(Text(exp.runCode, style: const TextStyle(fontWeight: FontWeight.bold))),
                          DataCell(Text(exp.grainType)),
                          DataCell(Text(localTime(exp.startedAt).split(' ').last)),
                          DataCell(Text(exp.finishedAt != null ? localTime(exp.finishedAt).split(' ').last : '-')),
                          DataCell(Text('${exp.initialWeight} g')),
                          DataCell(Text(exp.finalWeight != null ? '${exp.finalWeight} g' : '-')),
                          DataCell(Text('${exp.thermalSetpoint.toStringAsFixed(1)} °C')),
                          DataCell(
                            Container(
                              padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                              decoration: BoxDecoration(
                                color: exp.status == 'FINALIZADO' ? Colors.green.shade100 : Colors.blue.shade100,
                                borderRadius: BorderRadius.circular(6),
                              ),
                              child: Text(
                                exp.status,
                                style: TextStyle(
                                  color: exp.status == 'FINALIZADO' ? Colors.green.shade900 : Colors.blue.shade900,
                                  fontSize: 11,
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                            ),
                          ),
                        ],
                      );
                    }).toList(),
                  ),
                ),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildAlertsView() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const Notice(
          'Eventos locales de esta sesión · máximo 200. Las alertas de mediciones se calculan en el teléfono. No hay notificaciones en segundo plano.',
        ),
        Panel(
          title: 'Alertas y eventos',
          child: Column(
            children: [
              if (widget.repo.events.isEmpty) const Text('Sin eventos registrados.'),
              for (final event in widget.repo.events)
                ListTile(
                  contentPadding: EdgeInsets.zero,
                  leading: Icon(
                    event.critical ? Icons.warning_amber_rounded : Icons.info_outline,
                    color: event.critical ? Colors.deepOrange : Colors.green.shade800,
                  ),
                  title: Text(event.message),
                  subtitle: Text('${event.source} · ${localTime(event.time)}'),
                ),
            ],
          ),
        ),
      ],
    );
  }
}
