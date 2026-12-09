import 'package:bloc/bloc.dart';

import 'slobodni_termini.dart';

final class BrojOsobaIzabran {
  const BrojOsobaIzabran(this.osobe);

  final int osobe;
}

final class TerminiStanje {
  const TerminiStanje(this.osobe, this.termini);

  TerminiStanje.za(int osobe) : this(osobe, slobodniTermini(osobe));

  final int osobe;
  final List<Termin> termini;
}

final class TerminiBloc extends Bloc<BrojOsobaIzabran, TerminiStanje> {
  TerminiBloc(int osobe) : super(TerminiStanje.za(osobe)) {
    on<BrojOsobaIzabran>((event, emit) => emit(TerminiStanje.za(event.osobe)));
  }
}
