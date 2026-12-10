import 'package:jaspr/dom.dart';
import 'package:jaspr/jaspr.dart';

import 'api.dart';

class JelovnikStranica extends StatefulComponent {
  const JelovnikStranica({super.key});

  @override
  State<JelovnikStranica> createState() => _JelovnikStranicaState();
}

class _JelovnikStranicaState extends State<JelovnikStranica> {
  List<String> _jela = [];

  @override
  void initState() {
    super.initState();
    procitajJelovnik().then((jela) => setState(() => _jela = jela));
  }

  @override
  Component build(BuildContext context) => main_([
    h1([.text('Jelovnik')]),
    ul([for (final jelo in _jela) li([.text(jelo)])]),
  ]);
}
