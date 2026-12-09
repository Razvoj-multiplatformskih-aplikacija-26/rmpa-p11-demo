import 'dart:js_interop';

import 'package:web/web.dart' as web;

String jezikPregledaca() => web.window.navigator.language;

@JS('JSON.stringify')
external String stringify(JSAny? value);
