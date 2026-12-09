import 'package:jaspr/dom.dart';
import 'package:jaspr/jaspr.dart';
import 'package:restoran/restoran.dart';

class JelovnikStranica extends StatelessComponent {
  const JelovnikStranica({this.samo, super.key});

  final String? samo;

  @override
  Component build(BuildContext context) {
    final grupe = jelovnik.entries.where((grupa) => samo == null || grupa.key == samo);
    return main_([
      Document.head(
        meta: {'description': 'Jelovnik restorana: predjela, glavna jela i deserti.'},
        children: [
          meta(content: 'Jelovnik · Restoran', attributes: {'property': 'og:title'}),
          meta(content: 'website', attributes: {'property': 'og:type'}),
        ],
      ),
      h1([.text(samo ?? 'Jelovnik')]),
      nav([
        a(href: '/jelovnik', [.text('Ceo jelovnik')]),
        a(href: '/jelovnik/deserti', [.text('Deserti')]),
        a(href: '/termini', [.text('Slobodni termini')]),
      ]),
      for (final grupa in grupe) ...[
        h2([.text(grupa.key)]),
        ul([
          for (final jelo in grupa.value)
            li([
              strong([.text(jelo.naziv)]),
              .text(', ${jelo.opis} '),
              span(classes: 'cena', [.text('${jelo.cena} din')]),
            ]),
        ]),
      ],
    ]);
  }
}
