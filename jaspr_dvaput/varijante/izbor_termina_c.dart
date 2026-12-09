import 'dart:async';

import 'package:jaspr/dom.dart';
import 'package:jaspr/jaspr.dart';
import 'package:restoran/restoran.dart';
import 'package:universal_web/web.dart' as web;

@client
class IzborTermina extends StatefulComponent {
  const IzborTermina({required this.osobe, required this.saFormom, super.key});

  final int osobe;
  final bool saFormom;

  @override
  State<IzborTermina> createState() => _IzborTerminaState();
}

class _IzborTerminaState extends State<IzborTermina> {
  late final TerminiBloc _bloc = TerminiBloc(component.osobe);
  late final StreamSubscription<TerminiStanje> _pretplata;
  late int _izabrano = component.osobe;

  @override
  void initState() {
    super.initState();
    _pretplata = _bloc.stream.listen((_) => setState(() {}));
  }

  @override
  void dispose() {
    _pretplata.cancel();
    _bloc.close();
    super.dispose();
  }

  void _prikazi() => _bloc.add(BrojOsobaIzabran(_izabrano));

  @override
  Component build(BuildContext context) {
    final stanje = _bloc.state;
    final jezik = kIsWeb ? web.window.navigator.language : 'nepoznat';
    final kontrole = [
      label([
        .text('Broj osoba '),
        select(
          name: 'osobe',
          onChange: (izbor) => _izabrano = int.parse(izbor.first),
          [
            for (final n in [2, 4, 6]) option(value: '$n', selected: n == _izabrano, [.text('$n')]),
          ],
        ),
      ]),
      Component.text(' '),
      if (component.saFormom)
        button(type: ButtonType.submit, [.text('Prikaži termine')])
      else
        button(type: ButtonType.button, onClick: _prikazi, [.text('Prikaži termine')]),
    ];
    return div(id: 'ostrvo', [
      if (component.saFormom)
        form(
          action: '/termini-forma',
          method: FormMethod.get,
          events: {
            'submit': (web.Event event) {
              event.preventDefault();
              _prikazi();
            },
          },
          kontrole,
        )
      else
        div(kontrole),
      p(id: 'jezik', [.text('Jezik: $jezik')]),
      h2([.text('Za ${stanje.osobe} ${stanje.osobe < 5 ? 'osobe' : 'osoba'}')]),
      ul(id: 'termini', [
        for (final termin in stanje.termini) li([.text('$termin')]),
      ]),
    ]);
  }
}
