import 'package:flutter/material.dart';
import 'package:flutter_web_plugins/url_strategy.dart';
import 'package:go_router/go_router.dart';

import 'jelovnik_ekran.dart';
import 'tema/theme.dart';

void main() {
  usePathUrlStrategy();
  runApp(const JelovnikApp());
}

final _ruter = GoRouter(
  initialLocation: '/jelovnik',
  routes: [
    GoRoute(path: '/', redirect: (context, state) => '/jelovnik'),
    GoRoute(path: '/jelovnik', builder: (context, state) => const JelovnikEkran()),
    GoRoute(path: '/jelovnik/deserti', builder: (context, state) => const JelovnikEkran(samo: 'Deserti')),
    GoRoute(path: '/link/jelovnik', builder: (context, state) => const JelovnikEkran(saLinkom: true)),
    GoRoute(
      path: '/link/jelovnik/deserti',
      builder: (context, state) => const JelovnikEkran(samo: 'Deserti', saLinkom: true),
    ),
  ],
);

class JelovnikApp extends StatelessWidget {
  const JelovnikApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp.router(
      title: 'Jelovnik · Restoran',
      theme: RafTheme.light(),
      routerConfig: _ruter,
      debugShowCheckedModeBanner: false,
    );
  }
}
