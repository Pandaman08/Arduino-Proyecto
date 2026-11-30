import 'dart:convert';
import 'package:secado_iot_app/data/mqtt/mqtt_transport.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:secado_iot_app/main.dart';
import 'package:secado_iot_app/data/repositories/secado_repository.dart';

import 'fakes.dart';

void main() {
  testWidgets('dashboard sin datos y navegación por seis pantallas', (
    tester,
  ) async {
    final repo = SecadoRepository(FakeTransport(), MemoryCredentials());
    await tester.pumpWidget(SecadoApp(repository: repo));
    expect(find.textContaining('Sin datos'), findsWidgets);
    for (final label in [
      'Nodos',
      'Monitoreo',
      'Control',
      'Alertas',
      'Ajustes',
      'Inicio',
    ]) {
      await tester.tap(find.widgetWithText(NavigationDestination, label));
      await tester.pumpAndSettle();
      expect(tester.takeException(), isNull);
    }
    await tester.pumpWidget(const SizedBox());
  });
  testWidgets('mediciones y simulación visibles', (tester) async {
    final repo = SecadoRepository(FakeTransport(), MemoryCredentials());
    await repo.connect();
    repo.selectNode('sim1');
    repo.receive(frame(DateTime.now().toUtc(), node: 'sim1'));
    await tester.pumpWidget(SecadoApp(repository: repo));
    expect(find.textContaining('Simulación'), findsWidgets);
    expect(find.text('28.5 °C'), findsOneWidget);
    await tester.tap(find.widgetWithText(NavigationDestination, 'Control'));
    await tester.pumpAndSettle();
    expect(
      find.textContaining('físico verificado'),
      findsWidgets,
    );
    await tester.pumpWidget(const SizedBox());
  });
  testWidgets('alerta crítica local visible', (tester) async {
    final repo = SecadoRepository(FakeTransport(), MemoryCredentials());
    await repo.connect();
    repo.receive(WireMessage('secado/secador_01/telemetria',
        jsonEncode(telemetry(DateTime.now().toUtc())..['t_grano'] = 46)));
    await tester.pumpWidget(SecadoApp(repository: repo));
    expect(find.textContaining('ALARMA CRÍTICA DE TEMPERATURA'),
        findsWidgets);
    await tester.pumpWidget(const SizedBox());
  });
  testWidgets('error MQTT visible y control en solo lectura', (tester) async {
    final wire = FakeTransport()..failure = StateError('credencial de prueba');
    final repo = SecadoRepository(wire, MemoryCredentials());
    await repo.connect();
    await tester.pumpWidget(SecadoApp(repository: repo));
    expect(find.textContaining('Desconectado'), findsWidgets);
    await tester.tap(find.widgetWithText(NavigationDestination, 'Control'));
    await tester.pumpAndSettle();
    expect(find.textContaining('Modo Solo Lectura'), findsWidgets);
    await tester.pumpWidget(const SizedBox());
  });
  testWidgets('E2E: secuencia=10 físico real actualiza dashboard y persiste entre pantallas', (
    tester,
  ) async {
    final repo = SecadoRepository(FakeTransport(), MemoryCredentials());
    await repo.connect();
    repo.selectNode('secador_01');

    await tester.pumpWidget(SecadoApp(repository: repo));
    // Inicialmente sin datos
    expect(find.textContaining('Sin datos'), findsWidgets);

    // Llega trama física con sequence=10 desde gateway Python
    final now = DateTime.now().toUtc();
    final physicalPayload = jsonEncode({
      'node_id': 'secador_01',
      'id': 'secador_01',
      'timestamp': now.toIso8601String(),
      'sequence': 10,
      't_amb': 29.1,
      'hum': 73.1,
      't_grano': 29.0,
      'simulado': false,
      'version': '1.0',
      'sp': 30.0,
      'vent': 0,
      'modo': 'MONITOREO',
      'source': 'bridge',
    });
    repo.receive(WireMessage('secado/secador_01/telemetria', physicalPayload));
    await tester.pumpAndSettle();

    // Comprobar que el dashboard muestra las mediciones exactas
    expect(find.text('29.1 °C'), findsOneWidget);
    expect(find.text('73.1 %'), findsOneWidget);
    expect(find.text('29.0 °C'), findsOneWidget);
    expect(find.text('#10'), findsOneWidget);
    expect(find.textContaining('Físico Real (Arduino Nano - COM4)'), findsWidgets);
    expect(find.textContaining('En tiempo real'), findsWidgets);

    // Llega mensaje sintético del simulador externo (sin sequence ni modo)
    final syntheticPayload = jsonEncode({
      'id': 'secador_01',
      'ts': now.toIso8601String(),
      't_amb': 38.05,
      'hum': 50.0,
      't_grano': 37.83,
    });
    repo.receive(WireMessage('secado/secador_01/telemetria', syntheticPayload));
    await tester.pumpAndSettle();

    // Los valores físicos reales se mantienen intactos (el sintético se descarta)
    expect(find.text('29.1 °C'), findsOneWidget);
    expect(find.text('#10'), findsOneWidget);

    // Navegar a Monitoreo y verificar que muestra el historial del nodo verificado
    await tester.tap(find.widgetWithText(NavigationDestination, 'Monitoreo'));
    await tester.pumpAndSettle();
    expect(find.textContaining('Nodo Físico Verificado'), findsWidgets);
    expect(find.text('#10'), findsWidgets);
    expect(find.text('29.10 °C'), findsOneWidget);

    await tester.tap(find.widgetWithText(NavigationDestination, 'Nodos'));
    await tester.pumpAndSettle();
    expect(find.textContaining('secador_01'), findsWidgets);

    await tester.tap(find.widgetWithText(NavigationDestination, 'Inicio'));
    await tester.pumpAndSettle();
    expect(find.text('29.1 °C'), findsOneWidget);
    expect(find.text('#10'), findsOneWidget);

    await tester.pumpWidget(const SizedBox());
  });
}
