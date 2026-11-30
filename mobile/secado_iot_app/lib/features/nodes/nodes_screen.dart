import 'package:flutter/material.dart';

import '../../core/config/app_config.dart';
import '../../core/theme/app_theme.dart';
import '../../data/repositories/secado_repository.dart';
import '../../shared/widgets.dart';

class NodesScreen extends StatelessWidget {
  final SecadoRepository repo;
  const NodesScreen(this.repo, {super.key});

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        // Encabezado de arquitectura
        Container(
          padding: const EdgeInsets.all(20),
          margin: const EdgeInsets.only(bottom: 20),
          decoration: BoxDecoration(
            color: AppTheme.coffee,
            borderRadius: BorderRadius.circular(20),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Row(
                children: [
                  Icon(Icons.hub_outlined, color: Color(0xFFD6C69B)),
                  SizedBox(width: 10),
                  Text(
                    'GESTIÓN DE TOPOLOGÍA IoT',
                    style: TextStyle(
                      color: Color(0xFFD6C69B),
                      letterSpacing: 1.5,
                      fontWeight: FontWeight.bold,
                      fontSize: 12,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 12),
              const Text(
                'Nodos y Dispositivos de Secado',
                style: TextStyle(
                  color: Colors.white,
                  fontSize: 22,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 6),
              const Text(
                'Validación estricta de hardware físico. Las órdenes de control solo se permiten sobre nodos con evidencia de conexión física y puente serial operativo.',
                style: TextStyle(color: Color(0xFFE4E4D9), fontSize: 13),
              ),
              const SizedBox(height: 14),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: [
                  Chip(
                    avatar: const Icon(Icons.check_circle, size: 16, color: Colors.green),
                    label: Text(
                      'Físico Verificado: ${repo.isNodePhysicalVerified("secador_01") ? "Activo (secador_01)" : "Esperando telemetría"}',
                      style: const TextStyle(fontSize: 12),
                    ),
                  ),
                  Chip(
                    avatar: const Icon(Icons.cloud_outlined, size: 16, color: Colors.blue),
                    label: Text(
                      'Remotos EMQX: ${AppConfig.remoteNodes.length}',
                      style: const TextStyle(fontSize: 12),
                    ),
                  ),
                  Chip(
                    avatar: const Icon(Icons.science_outlined, size: 16, color: Colors.purple),
                    label: Text(
                      'Simulados: ${AppConfig.simulatedNodes.length}',
                      style: const TextStyle(fontSize: 12),
                    ),
                  ),
                ],
              ),
            ],
          ),
        ),

        // SECCIÓN 1: NODOS FÍSICOS VERIFICADOS
        Row(
          children: [
            const Icon(Icons.memory, color: AppTheme.forest),
            const SizedBox(width: 8),
            Expanded(
              child: Text(
                'Nodos Físicos Verificados (Hardware Real)',
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.bold,
                      color: AppTheme.forest,
                    ),
              ),
            ),
          ],
        ),
        const SizedBox(height: 8),
        for (final nodeId in AppConfig.physicalNodes)
          _buildPhysicalNodeCard(context, nodeId),

        const SizedBox(height: 20),

        // SECCIÓN 2: NODOS REMOTOS EN BROKER
        Row(
          children: [
            const Icon(Icons.cloud, color: Colors.blueGrey),
            const SizedBox(width: 8),
            Expanded(
              child: Text(
                'Nodos Remotos en Broker EMQX (Sin Hardware Local)',
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.bold,
                      color: Colors.blueGrey,
                    ),
              ),
            ),
          ],
        ),
        const SizedBox(height: 4),
        const Text(
          'Estos nodos transmiten en el broker remoto. Por seguridad, la app no permite enviar órdenes de control hacia dispositivos remotos no verificados.',
          style: TextStyle(color: Colors.black54, fontSize: 12),
        ),
        const SizedBox(height: 8),
        for (final nodeId in AppConfig.remoteNodes)
          _buildRemoteNodeCard(context, nodeId),

        const SizedBox(height: 20),

        // SECCIÓN 3: NODOS SIMULADOS
        Row(
          children: [
            const Icon(Icons.biotech, color: Colors.brown),
            const SizedBox(width: 8),
            Expanded(
              child: Text(
                'Nodos Virtuales Simulados (Pruebas Sintéticas)',
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                      fontWeight: FontWeight.bold,
                      color: Colors.brown,
                    ),
              ),
            ),
          ],
        ),
        const SizedBox(height: 8),
        for (final nodeId in AppConfig.simulatedNodes)
          _buildSimulatedNodeCard(context, nodeId),

        const SizedBox(height: 20),

        // SECCIÓN 4: INFORMACIÓN DE ESCALABILIDAD MULTI-ARDUINO
        Panel(
          title: 'Arquitectura Multi-Arduino Lista para Producción',
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text(
                'El sistema está preparado para agregar múltiples secadores físicos en simultáneo:\n'
                '1. Conectar cada Arduino Nano a un puerto USB independiente (COM4, COM5, COM6, etc.).\n'
                '2. Iniciar una instancia del puente Serial/MQTT por cada nodo con su respectivo ID (ej. secador_02, secador_03).\n'
                '3. El broker EMQX enrutará las tramas a los tópicos "secado/<node_id>/telemetria" y la app Flutter los detectará de forma aislada.\n'
                '4. La asignación de credenciales ACL en EMQX garantiza que ningún operador controle un nodo sin autorización previa.',
                style: TextStyle(fontSize: 13, height: 1.4),
              ),
              const SizedBox(height: 10),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: const Color(0xFFF1F5F0),
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(color: const Color(0xFFD0DDD0)),
                ),
                child: const Row(
                  children: [
                    Icon(Icons.security, color: AppTheme.forest, size: 20),
                    SizedBox(width: 10),
                    Expanded(
                      child: Text(
                        'Aislamiento de seguridad activo: Los datos de un nodo nunca alteran el estado ni el historial de otro nodo.',
                        style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600),
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildPhysicalNodeCard(BuildContext context, String nodeId) {
    final reading = repo.readingOf(nodeId);
    final isSelected = repo.node == nodeId;
    final isVerified = repo.isNodePhysicalVerified(nodeId);
    final isFresh = repo.isFresh(nodeId);
    final bridgeState = repo.nodeStates[nodeId] ?? 'Estado no reportado';

    return Card(
      elevation: 0,
      margin: const EdgeInsets.only(bottom: 12),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(18),
        side: BorderSide(
          color: isSelected ? AppTheme.forest : const Color(0xFFE4E4D9),
          width: isSelected ? 2 : 1,
        ),
      ),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  padding: const EdgeInsets.all(10),
                  decoration: BoxDecoration(
                    color: isVerified
                        ? Colors.green.shade50
                        : const Color(0xFFF5F5F0),
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Icon(
                    Icons.developer_board,
                    color: isVerified ? Colors.green.shade700 : Colors.grey,
                  ),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          Text(
                            nodeId,
                            style: const TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                          const SizedBox(width: 8),
                          if (isSelected)
                            Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 8,
                                vertical: 2,
                              ),
                              decoration: BoxDecoration(
                                color: AppTheme.forest,
                                borderRadius: BorderRadius.circular(8),
                              ),
                              child: const Text(
                                'SELECCIONADO',
                                style: TextStyle(
                                  color: Colors.white,
                                  fontSize: 10,
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                            ),
                        ],
                      ),
                      const SizedBox(height: 2),
                      Text(
                        isVerified
                            ? '🟢 Hardware Físico Real Activo (Arduino Nano / COM4)'
                            : isFresh
                                ? '🟡 Telemetría detectada pero sin confirmación de puente'
                                : '⚪ Sin telemetría física reciente',
                        style: TextStyle(
                          fontSize: 12,
                          color: isVerified ? Colors.green.shade800 : Colors.grey.shade700,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const Divider(height: 24),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                _miniMetric('T. Grano', display(reading?.grain, ' °C')),
                _miniMetric('T. Amb.', display(reading?.ambient, ' °C')),
                _miniMetric('Humedad', display(reading?.humidity, ' %')),
                _miniMetric('Modo', reading?.mode ?? 'N/D'),
                _miniMetric('Secuencia', reading?.sequence?.toString() ?? '0'),
              ],
            ),
            const SizedBox(height: 12),
            Row(
              children: [
                Expanded(
                  child: Text(
                    'Puente: $bridgeState · Última lectura: ${localTime(reading?.timestamp)}',
                    style: const TextStyle(fontSize: 11, color: Colors.black54),
                  ),
                ),
                FilledButton.tonal(
                  onPressed: isSelected ? null : () => repo.selectNode(nodeId),
                  child: Text(isSelected ? 'En Uso' : 'Seleccionar'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildRemoteNodeCard(BuildContext context, String nodeId) {
    final reading = repo.readingOf(nodeId);
    final isSelected = repo.node == nodeId;
    final isFresh = repo.isFresh(nodeId);

    return Card(
      elevation: 0,
      margin: const EdgeInsets.only(bottom: 12),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: BorderSide(
          color: isSelected ? Colors.blueGrey : const Color(0xFFE4E4D9),
          width: isSelected ? 2 : 1,
        ),
      ),
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Container(
                  padding: const EdgeInsets.all(10),
                  decoration: BoxDecoration(
                    color: Colors.blueGrey.shade50,
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: const Icon(Icons.cloud_outlined, color: Colors.blueGrey),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        children: [
                          Text(
                            nodeId,
                            style: const TextStyle(
                              fontSize: 16,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                          const SizedBox(width: 8),
                          Container(
                            padding: const EdgeInsets.symmetric(
                              horizontal: 6,
                              vertical: 2,
                            ),
                            decoration: BoxDecoration(
                              color: const Color(0xFFFFF3CD),
                              borderRadius: BorderRadius.circular(6),
                            ),
                            child: const Text(
                              'REMOTO EMQX · CONTROL BLOQUEADO',
                              style: TextStyle(
                                color: Color(0xFF856404),
                                fontSize: 9,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 2),
                      Text(
                        isFresh
                            ? 'Publicando en broker remoto (Solo Lectura)'
                            : 'Sin actividad reciente en broker',
                        style: const TextStyle(fontSize: 11, color: Colors.black54),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            if (reading != null) ...[
              const Divider(height: 20),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  _miniMetric('T. Grano', display(reading.grain, ' °C')),
                  _miniMetric('T. Amb.', display(reading.ambient, ' °C')),
                  _miniMetric('Humedad', display(reading.humidity, ' %')),
                  _miniMetric('Modo', reading.mode ?? 'N/D'),
                  _miniMetric('Secuencia', reading.sequence?.toString() ?? '0'),
                ],
              ),
            ],
            const SizedBox(height: 10),
            Row(
              children: [
                const Expanded(
                  child: Text(
                    'Seguridad: Dispositivo no conectado físicamente a este gateway.',
                    style: TextStyle(fontSize: 11, color: Colors.deepOrange),
                  ),
                ),
                OutlinedButton(
                  onPressed: isSelected ? null : () => repo.selectNode(nodeId),
                  child: Text(isSelected ? 'Monitoreando' : 'Ver Datos'),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildSimulatedNodeCard(BuildContext context, String nodeId) {
    final reading = repo.readingOf(nodeId);
    final isSelected = repo.node == nodeId;

    return Card(
      elevation: 0,
      margin: const EdgeInsets.only(bottom: 10),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(16),
        side: const BorderSide(color: Color(0xFFE4E4D9)),
      ),
      child: Padding(
        padding: const EdgeInsets.all(14),
        child: Row(
          children: [
            const Icon(Icons.code, color: Colors.purple, size: 24),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    nodeId,
                    style: const TextStyle(fontWeight: FontWeight.bold),
                  ),
                  Text(
                    reading != null
                        ? 'Simulación activa: ${reading.grain} °C | ${reading.humidity} %'
                        : 'Simulador inactivo',
                    style: const TextStyle(fontSize: 11, color: Colors.black54),
                  ),
                ],
              ),
            ),
            OutlinedButton(
              onPressed: isSelected ? null : () => repo.selectNode(nodeId),
              child: Text(isSelected ? 'Seleccionado' : 'Observar'),
            ),
          ],
        ),
      ),
    );
  }

  Widget _miniMetric(String label, String value) {
    return Column(
      children: [
        Text(
          value,
          style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 13),
        ),
        const SizedBox(height: 2),
        Text(
          label,
          style: const TextStyle(fontSize: 10, color: Colors.black54),
        ),
      ],
    );
  }
}
