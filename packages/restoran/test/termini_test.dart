import 'package:restoran/restoran.dart';
import 'package:test/test.dart';

void main() {
  test('za šest osoba ostaju samo stolovi sa šest mesta', () {
    expect(slobodniTermini(6).map((t) => '$t'), ['19:30 · sto 9', '21:00 · sto 9']);
  });

  test('Bloc prelazi na termine za izabran broj osoba', () async {
    final bloc = TerminiBloc(2);
    bloc.add(const BrojOsobaIzabran(4));
    final stanje = await bloc.stream.first;
    expect(stanje.osobe, 4);
    expect(stanje.termini.map((t) => '$t'), ['18:00 · sto 7', '19:30 · sto 9', '20:00 · sto 7', '21:00 · sto 5', '21:00 · sto 9']);
    await bloc.close();
  });
}
