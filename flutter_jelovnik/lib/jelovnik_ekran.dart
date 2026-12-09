import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';
import 'package:restoran/restoran.dart';
import 'package:url_launcher/link.dart';

class JelovnikEkran extends StatelessWidget {
  const JelovnikEkran({this.samo, this.saLinkom = false, super.key});

  final String? samo;
  final bool saLinkom;

  @override
  Widget build(BuildContext context) {
    final tekst = Theme.of(context).textTheme;
    final grupe = jelovnik.entries.where((grupa) => samo == null || grupa.key == samo);
    final prefiks = saLinkom ? '/link' : '';
    final sadrzaj = ListView(
      padding: const EdgeInsets.all(24),
      children: [
        Text(samo ?? 'Jelovnik', style: tekst.displaySmall),
        const SizedBox(height: 12),
        Wrap(
          spacing: 8,
          children: [
            _Navigacija('Ceo jelovnik', '$prefiks/jelovnik', saLinkom: saLinkom),
            _Navigacija('Deserti', '$prefiks/jelovnik/deserti', saLinkom: saLinkom),
          ],
        ),
        for (final grupa in grupe) ...[
          const SizedBox(height: 24),
          Text(grupa.key, style: tekst.headlineSmall),
          for (final jelo in grupa.value)
            ListTile(
              contentPadding: EdgeInsets.zero,
              title: Text(jelo.naziv),
              subtitle: Text(jelo.opis),
              trailing: Text('${jelo.cena} din'),
            ),
        ],
      ],
    );
    return Scaffold(
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 640),
          child: saLinkom ? SelectionArea(child: sadrzaj) : sadrzaj,
        ),
      ),
    );
  }
}

class _Navigacija extends StatelessWidget {
  const _Navigacija(this.naziv, this.putanja, {required this.saLinkom});

  final String naziv;
  final String putanja;
  final bool saLinkom;

  @override
  Widget build(BuildContext context) {
    if (!saLinkom) {
      return FilledButton.tonal(onPressed: () => context.go(putanja), child: Text(naziv));
    }
    return Link(
      uri: Uri.parse(putanja),
      builder: (context, otvori) => FilledButton.tonal(onPressed: otvori, child: Text(naziv)),
    );
  }
}
