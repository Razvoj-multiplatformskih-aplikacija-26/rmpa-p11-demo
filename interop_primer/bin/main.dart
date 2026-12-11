import 'dart:js_interop';

import 'package:web/web.dart' as web;

@JS('JSON.stringify')
external JSString stringify(JSAny? value);

void main() {
  final jezik = web.window.navigator.language;
  web.document.body!.textContent = 'Jezik: $jezik';
  print(stringify({'jezik': jezik}.jsify()).toDart);
}
