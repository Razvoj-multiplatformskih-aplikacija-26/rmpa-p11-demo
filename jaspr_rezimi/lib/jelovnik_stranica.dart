import 'package:jaspr/dom.dart';
import 'package:jaspr/server.dart';

import 'api.dart';
import 'ocena.dart';

class JelovnikStranica extends AsyncStatelessComponent {
  const JelovnikStranica({super.key});

  @override
  Future<Component> build(BuildContext context) async {
    final jela = await procitajJelovnik();
    return main_([
      h1([.text('Jelovnik')]),
      ul([for (final jelo in jela) li([.text(jelo)])]),
      const Ocena(),
    ]);
  }
}
