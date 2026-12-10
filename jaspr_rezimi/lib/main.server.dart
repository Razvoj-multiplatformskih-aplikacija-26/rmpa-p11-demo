library;

import 'package:jaspr/server.dart';

import 'jelovnik_stranica.dart';
import 'main.server.options.dart';

void main() {
  Jaspr.initializeApp(options: defaultServerOptions);

  runApp(Document(
    lang: 'sr-Latn',
    title: 'Jelovnik',
    body: const JelovnikStranica(),
  ));
}
