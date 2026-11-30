import 'package:mqtt_client/mqtt_client.dart';
import 'package:mqtt_client/mqtt_server_client.dart';

MqttClient createMqttClient(
  String endpoint,
  String clientId,
  int port,
) {
  return MqttServerClient.withPort(
    endpoint,
    clientId,
    port,
    maxConnectionAttempts: 1,
  )
    ..useWebSocket = true
    ..websocketProtocols = const ['mqtt']
    ..connectionTimeout = 10000;
}
