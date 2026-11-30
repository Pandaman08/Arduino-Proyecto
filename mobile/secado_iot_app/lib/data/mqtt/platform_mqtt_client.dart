import 'package:mqtt_client/mqtt_client.dart';

import 'platform_mqtt_client_stub.dart'
    if (dart.library.js_interop) 'platform_mqtt_client_web.dart'
    if (dart.library.html) 'platform_mqtt_client_web.dart'
    if (dart.library.io) 'platform_mqtt_client_io.dart';

MqttClient createPlatformMqttClient(
  String endpoint,
  String clientId,
  int port,
) =>
    createMqttClient(endpoint, clientId, port);
