import 'package:mqtt_client/mqtt_client.dart';

MqttClient createMqttClient(
  String endpoint,
  String clientId,
  int port,
) {
  throw UnsupportedError('No platform MQTT client available for this target');
}
