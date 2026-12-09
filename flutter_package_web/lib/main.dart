import 'dart:js_interop';

import 'package:flutter/material.dart';
import 'package:jezik_pregledaca_web/jezik_pregledaca_web.dart';

void main() {
  runApp(MaterialApp(home: Scaffold(body: Center(child: Text('Jezik pregledača: ${jezikPregledaca()} · ${stringify({'osobe': 4}.jsify())}')))));
}
