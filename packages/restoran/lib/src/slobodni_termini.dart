final class Termin {
  const Termin(this.vreme, this.sto, this.mesta);

  final String vreme;
  final int sto;
  final int mesta;

  @override
  String toString() => '$vreme · sto $sto';
}

const _petak = [
  Termin('18:00', 3, 2),
  Termin('18:00', 7, 4),
  Termin('19:30', 2, 2),
  Termin('19:30', 9, 6),
  Termin('20:00', 7, 4),
  Termin('21:00', 5, 4),
  Termin('21:00', 9, 6),
];

List<Termin> slobodniTermini(int osobe) => [
  for (final termin in _petak)
    if (termin.mesta >= osobe) termin,
];
