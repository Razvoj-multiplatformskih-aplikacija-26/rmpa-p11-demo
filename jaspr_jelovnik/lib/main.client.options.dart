// dart format off
// ignore_for_file: type=lint

// GENERATED FILE, DO NOT MODIFY
// Generated with jaspr_builder

import 'package:jaspr/client.dart';

import 'package:jaspr_jelovnik/components/izbor_termina.dart'
    deferred as _izbor_termina;

/// Default [ClientOptions] for use with your Jaspr project.
///
/// Use this to initialize Jaspr **before** calling [runApp].
///
/// Example:
/// ```dart
/// import 'main.client.options.dart';
///
/// void main() {
///   Jaspr.initializeApp(
///     options: defaultClientOptions,
///   );
///
///   runApp(...);
/// }
/// ```
ClientOptions get defaultClientOptions => ClientOptions(
  clients: {
    'izbor_termina': ClientLoader(
      (p) => _izbor_termina.IzborTermina(
        osobe: p['osobe'] as int,
        saFormom: p['saFormom'] as bool,
      ),
      loader: _izbor_termina.loadLibrary,
    ),
  },
);
