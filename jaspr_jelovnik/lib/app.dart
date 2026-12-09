import 'package:jaspr/jaspr.dart';
import 'package:jaspr_router/jaspr_router.dart';

import 'pages/jelovnik_stranica.dart';
import 'pages/termini_stranica.dart';

class App extends StatelessComponent {
  const App({super.key});

  @override
  Component build(BuildContext context) {
    return Router(routes: [
      Route(path: '/jelovnik', title: 'Jelovnik · Restoran', builder: (context, state) => const JelovnikStranica()),
      Route(
        path: '/jelovnik/deserti',
        title: 'Deserti · Restoran',
        builder: (context, state) => const JelovnikStranica(samo: 'Deserti'),
      ),
      Route(
        path: '/termini',
        title: 'Slobodni termini · Restoran',
        builder: (context, state) => TerminiStranica(osobe: _osobe(state.queryParams), saFormom: false),
      ),
      Route(
        path: '/termini-forma',
        title: 'Slobodni termini · Restoran',
        builder: (context, state) => TerminiStranica(osobe: _osobe(state.queryParams), saFormom: true),
      ),
    ]);
  }

  static int _osobe(Map<String, String> query) => int.tryParse(query['osobe'] ?? '') ?? 2;
}
