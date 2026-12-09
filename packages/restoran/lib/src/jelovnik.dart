final class Jelo {
  const Jelo(this.naziv, this.opis, this.cena);

  final String naziv;
  final String opis;
  final int cena;
}

const jelovnik = {
  'Predjela': [
    Jelo('Domaći sir i kajmak', 'sa projom i pečenom paprikom', 690),
    Jelo('Čorba od paradajza', 'sa bosiljkom', 450),
  ],
  'Glavna jela': [
    Jelo('Pastrmka sa blitvom', 'pečena na žaru, krompir sa peršunom', 1450),
    Jelo('Rižoto sa pečurkama', 'vrganji i parmezan', 1190),
    Jelo('Teleći obrazi', 'u crnom vinu, pire od celera', 1590),
  ],
  'Deserti': [
    Jelo('Tufahija', 'jabuka punjena orasima', 420),
    Jelo('Palačinke sa orasima', 'i čokoladnim prelivom', 390),
  ],
};
