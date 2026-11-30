import 'package:flutter_secure_storage/flutter_secure_storage.dart';

class Credentials {
  final String username, password;
  const Credentials(this.username, this.password);
  bool get complete => username.isNotEmpty && password.isNotEmpty;
}

abstract interface class CredentialStore {
  Future<Credentials> read();
  Future<void> save(Credentials credentials);
  Future<void> clear();
}

class SecureCredentialStore implements CredentialStore {
  final FlutterSecureStorage _storage = const FlutterSecureStorage(
    aOptions: AndroidOptions(encryptedSharedPreferences: true),
  );
  Credentials _memoryFallback = const Credentials('', '');

  @override
  Future<Credentials> read() async {
    try {
      final user = await _storage.read(key: 'mqtt_user') ?? _memoryFallback.username;
      final pass = await _storage.read(key: 'mqtt_password') ?? _memoryFallback.password;
      return Credentials(user, pass);
    } catch (_) {
      return _memoryFallback;
    }
  }

  @override
  Future<void> save(Credentials credentials) async {
    _memoryFallback = credentials;
    try {
      await _storage.write(key: 'mqtt_user', value: credentials.username);
      await _storage.write(key: 'mqtt_password', value: credentials.password);
    } catch (_) {}
  }

  @override
  Future<void> clear() async {
    _memoryFallback = const Credentials('', '');
    try {
      await _storage.deleteAll();
    } catch (_) {}
  }
}
