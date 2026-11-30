import 'package:mqtt_client/mqtt_browser_client.dart';
import 'package:mqtt_client/mqtt_client.dart';

MqttClient createMqttClient(
  String endpoint,
  String clientId,
  int port,
) {
  return MqttBrowserClient.withPort(
    endpoint,
    clientId,
    port,
    maxConnectionAttempts: 1,
  )
    ..websocketProtocols = const ['mqtt'];
}
