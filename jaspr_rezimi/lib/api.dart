import 'dart:convert';

import 'package:http/http.dart' as http;

const apiJelovnik = 'http://127.0.0.1:8802/api/jelovnik';

Future<List<String>> procitajJelovnik() async {
  final odgovor = await http.get(Uri.parse(apiJelovnik));
  return (jsonDecode(odgovor.body) as List).cast<String>();
}
