// dart format off
// ignore_for_file: type=lint

// GENERATED FILE, DO NOT MODIFY
// Generated with jaspr_builder

import 'package:jaspr/server.dart';
import 'package:jaspr_jelovnik/components/izbor_termina.dart' as _izbor_termina;

/// Default [ServerOptions] for use with your Jaspr project.
///
/// Use this to initialize Jaspr **before** calling [runApp].
///
/// Example:
/// ```dart
/// import 'main.server.options.dart';
///
/// void main() {
///   Jaspr.initializeApp(
///     options: defaultServerOptions,
///   );
///
///   runApp(...);
/// }
/// ```
ServerOptions get defaultServerOptions => ServerOptions(
  clientId: 'main.client.dart.js',
  clients: {
    _izbor_termina.IzborTermina: ClientTarget<_izbor_termina.IzborTermina>(
      'izbor_termina',
      params: __izbor_terminaIzborTermina,
    ),
  },
);

Map<String, Object?> __izbor_terminaIzborTermina(
  _izbor_termina.IzborTermina c,
) => {'osobe': c.osobe, 'saFormom': c.saFormom};
