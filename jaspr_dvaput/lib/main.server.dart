library;

import 'package:jaspr/dom.dart';
import 'package:jaspr/server.dart';

import 'app.dart';
import 'brend.dart';
import 'main.server.options.dart';

void main() {
  Jaspr.initializeApp(options: defaultServerOptions);

  runApp(Document(
    lang: 'sr-Latn',
    head: [link(rel: 'stylesheet', href: '/fonts.css')],
    styles: brendStilovi,
    body: const App(),
  ));
}
