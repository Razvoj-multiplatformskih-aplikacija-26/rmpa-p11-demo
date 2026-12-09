# Demo: veb kao platforma

Materijal za predmet **Razvoj multiplatformskih aplikacija** (Softversko inženjerstvo, IV godina, Računarski fakultet). Prati Predavanje 11, „Veb kao platforma“.

Predavači: Luka Petrović (lpetrovic@raf.rs), Nikola Paunović (npaunovic@raf.rs).

Primer je jelovnik restorana i stranica sa slobodnim terminima. Isti jelovnik je napravljen dvaput: u Flutteru za veb, koji crta na platnu, i u Jaspr-u, koji pravi HTML na serveru.

- `packages/restoran/`: Dart paket bez Fluttera. Sadrži jelovnik, slobodne termine i njihov Bloc. Koriste ga i Flutter i Jaspr.
- `packages/design_tokens/`: boje, fontovi i razmaci kao obične vrednosti. Flutter od njih pravi `ThemeData`, a Jaspr CSS promenljive.
- `flutter_jelovnik/`: Flutter veb aplikacija sa adresama bez `#`. Ruta `/jelovnik` koristi obično dugme, a `/link/jelovnik` widget `Link` i `SelectionArea`.
- `jaspr_jelovnik/`: Jaspr 0.23.5 u režimu server. Ima jelovnik i stranicu `/termini` sa ostrvom (`@client`), u dve varijante: dugme bez forme (pitalica 2) i forma koja radi i pre hidratacije.
- `flutter_dart_html/` i `packages/jezik_pregledaca/`: paket koji uvozi `dart:html` (pitalica 3).
- `flutter_package_web/` i `packages/jezik_pregledaca_web/`: isti paket preko `package:web` i `dart:js_interop`.
- `jaspr_dvaput/`: kopija Jaspr aplikacije u kojoj ostrvo čita jezik pregledača. Tri varijante ostrva su u `varijante/`.
- `tool/`: skripte za merenje u Chrome-u kroz Chrome DevTools Protocol. `write_outputs.py` od logova pravi `outputs.md`.
- `outputs.md`: doslovni izlazi svih merenja. Pune verzije su u `logs/`, a snimci ekrana u `screens/`.

Potrebni su:
- Flutter 3.47 (Dart 3.13) i Jaspr CLI 0.23.5 (`dart pub global activate jaspr_cli 0.23.5`);
- za skripte u `tool/` Python 3 sa paketom `websocket-client` i Google Chrome. Putanja do Chrome-a je u `tool/cdp.py` i važi za macOS.

Merenja su rađena 9. 12. 2026 na macOS-u: Chrome 158 bez glave, Safari 27.0.1 i Firefox 160.

## Gradnja

```sh
cd jaspr_jelovnik
dart pub get
jaspr build
PORT=8801 ./build/jaspr/app
```

Server ostaje pokrenut na portu 8801. U drugom terminalu:

```sh
cd flutter_jelovnik
flutter pub get
flutter build web --release --no-web-resources-cdn
cp -R build/web ../build_js
flutter build web --release --no-web-resources-cdn --wasm
cp -R build/web ../build_wasm
cd ..
python3 tool/bez_blink.py
```

`bez_blink.py` pravi kopiju Wasm build-a u kojoj je Wasm isključen i za Chrome (`wasmAllowList: {blink: false}`).

## Demo 1: isti jelovnik, dva veba

```sh
python3 tool/jelovnik.py screens/jelovnik "$(mktemp -d)"
python3 tool/jelovnik.py screens/jelovnik "$(mktemp -d)" link
python3 tool/dom.py "$(mktemp -d)"
```

Skripta servira `build_js` na portu 8810 i obe stranice otvara u Chrome-u.

| Merenje | Jaspr | Flutter |
|---|---|---|
| prvi HTML odgovor | 2 454 B, sadrži „Pastrmka“ | 1 546 B, ne sadrži |
| `canvas` u DOM-u | 0 | 1 (u shadow DOM-u) |
| Ctrl+F („Pastrmka“) | nalazi | ne nalazi |
| Cmd+A | 435 znakova | 0 |
| Cmd+klik na „Deserti“ | nova kartica | ista kartica |
| preuzeto do kraja učitavanja | 7 odgovora, 528 123 B | 20 odgovora, 10 224 696 B |
| stablo pristupačnosti | 94 čvora | 7, a 56 posle „Enable accessibility“ |

Sa widget-om `Link` Cmd+klik otvara novu karticu.

## Demo 2: ostrvo pre i posle hidratacije

```sh
python3 tool/ostrvo.py screens/ostrvo "$(mktemp -d)"
```

Skripta zadrži `main.client.dart.js` (`Fetch.requestPaused`), izabere 4 osobe i klikne „Prikaži termine“. Skriptu pusti 2 s posle klika, a stranicu ponovo pročita 3 s kasnije.
- **Dugme bez forme:** klik pre hidratacije se izgubi. Stranica i dalje prikazuje termine za 2 osobe, a posle hidratacije `select` pokazuje 4.
- **Forma:** pregledač pošalje `GET /termini-forma?osobe=4`, pa server vrati termine za 4 osobe.

## Demo 3: jedan Wasm build, tri pregledača

```sh
python3 tool/wasm.py "$(mktemp -d)"
CEKAJ=40 python3 tool/pregledac.py open -a Safari
CEKAJ=40 python3 tool/pregledac.py open -a Firefox
```

`pregledac.py` servira `build_wasm` na portu 8813 i beleži koje fajlove pregledač traži.

| Pregledač | Učitano | Izvršava se |
|---|---|---|
| Chrome 158 | `main.dart.wasm`, `main.dart.mjs`, `skwasm.wasm` | Wasm |
| Safari 27.0.1 | `main.dart.js`, `canvaskit.wasm` | JavaScript |
| Firefox 160 | `main.dart.js`, `canvaskit.wasm` | JavaScript |
| Chrome 158, `blink: false` | `main.dart.js`, `canvaskit.wasm` | JavaScript |

U Flutteru 3.47.6 `flutter_bootstrap.js` podrazumevano ima `wasmAllowList` `{blink: true, gecko: false, webkit: false}`.

## Pitalica 3: `dart:html` i `--wasm`

```sh
cd flutter_dart_html
flutter build web --release --wasm
flutter build web --release
cd ../flutter_package_web
flutter build web --release --wasm
```

- Sa `--wasm` build padne: „Dart library 'dart:html' is not available on this platform.“
- Bez `--wasm` build prođe, uz upozorenje iz probnog Wasm prevođenja.
- Isti paket preko `package:web` prolazi i sa `--wasm`.

## Isti kôd na VM-u i u pregledaču

Jaspr ostrvo se izvršava dvaput: na serveru (Dart VM) pravi HTML, a u pregledaču se hidrira. U sve tri varijante ostrvo u `build()` čita `web.window.navigator.language`.

```sh
cd jaspr_dvaput
dart pub get
cp varijante/izbor_termina_a.dart lib/components/izbor_termina.dart
jaspr build
PORT=8802 ./build/jaspr/app
curl -i http://127.0.0.1:8802/termini
```

Za varijante `b` i `c` kopira se odgovarajući fajl, pa se build i server pokrenu ponovo.

| Varijanta | Uvoz | `jaspr build` | `GET /termini` |
|---|---|---|---|
| `a` | `package:web` | server se ne prevede: „Dart library 'dart:js_interop' is not available on this platform.“ | — |
| `b` | `package:universal_web`, bez provere | prolazi | HTTP 500: „Cannot use web or js_interop apis on native platforms.“ |
| `c` | `universal_web` i `kIsWeb` | prolazi | HTTP 200, „Jezik: nepoznat“; posle hidratacije u Chrome-u „Jezik: en-GB“ |

`package:universal_web` je uslovni izvoz: u pregledaču daje `package:web`, a na VM-u praznu implementaciju čiji svaki poziv baca `UnsupportedError`.
