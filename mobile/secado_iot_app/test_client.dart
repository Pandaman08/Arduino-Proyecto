import 'package:mqtt_client/mqtt_client.dart';
import 'package:mqtt_client/mqtt_server_client.dart';

Future<void> main() async {
  print('Testing MqttServerClient to wss://cafes.duckdns.org/mqtt...');
  final client = MqttServerClient.withPort(
    'wss://cafes.duckdns.org/mqtt',
    'test-cli-12345',
    443,
    maxConnectionAttempts: 1,
  )
    ..useWebSocket = true
    ..websocketProtocols = ['mqtt']
    ..keepAlivePeriod = 60
    ..setProtocolV311()
    ..logging(on: true);

  client.connectionMessage =
      MqttConnectMessage().withClientIdentifier('test-cli-12345').startClean();

  try {
    final status = await client.connect();
    print('Connect status: ${status?.state}');
    if (status?.state == MqttConnectionState.connected) {
      print('SUCCESSFULLY CONNECTED!');
      client.subscribe('secado/secador_01/telemetria', MqttQos.atLeastOnce);
      client.updates?.listen((batch) {
        for (final m in batch) {
          final pub = m.payload as MqttPublishMessage;
          final str = MqttPublishPayload.bytesToStringAsString(pub.payload.message);
          print('RECV [${m.topic}]: $str');
        }
      });
      await Future<void>.delayed(const Duration(seconds: 4));
    }
  } catch (e, st) {
    print('ERROR: $e\n$st');
  } finally {
    client.disconnect();
    print('Disconnected.');
  }
}
