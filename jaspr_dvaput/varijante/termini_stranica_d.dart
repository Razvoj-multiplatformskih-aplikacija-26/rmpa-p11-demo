import 'package:jaspr/dom.dart';
import 'package:jaspr/jaspr.dart';
import 'package:restoran/restoran.dart';

import '../components/izbor_termina.dart';

class TerminiStranica extends StatelessComponent {
  const TerminiStranica({required this.osobe, required this.saFormom, super.key});

  final int osobe;
  final bool saFormom;

  @override
  Component build(BuildContext context) {
    return main_([
      h1([.text('Slobodni termini')]),
      p([.text('Petak, 11. decembar. Izaberite broj osoba.')]),
      IzborTermina(pocetno: TerminiStanje.za(osobe), saFormom: saFormom),
    ]);
  }
}
