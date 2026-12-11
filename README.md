# Demo: veb kao platforma

Materijal za predmet **Razvoj multiplatformskih aplikacija** (Softversko inženjerstvo, IV godina, Računarski fakultet). Prati Predavanje 11, „Veb kao platforma“.

Predavači: Luka Petrović (lpetrovic@raf.rs), Nikola Paunović (npaunovic@raf.rs).

Primer je jelovnik restorana i stranica sa slobodnim terminima. Isti jelovnik je napravljen dvaput: u Flutteru za veb, koji crta na platnu, i u Jaspr-u, koji pravi HTML na serveru.

- `packages/restoran/`: Dart paket bez Fluttera. Sadrži jelovnik, slobodne termine i njihov Bloc. Koriste ga i Flutter i Jaspr.
- `packages/design_tokens/`: boje, fontovi i razmaci kao obične vrednosti. Flutter od njih pravi `ThemeData`, a Jaspr CSS promenljive.
- `flutter_jelovnik/`: Flutter veb aplikacija sa adresama bez `#`. Ruta `/jelovnik` koristi obično dugme, a `/link/jelovnik` widget `Link` i `SelectionArea`.
- `jaspr_jelovnik/`: Jaspr 0.23.5 u režimu server. Ima jelovnik i stranicu `/termini` sa ostrvom (`@client`), u dve varijante: dugme bez forme i forma koja radi i pre hidratacije.
- `flutter_dart_html/` i `packages/jezik_pregledaca/`: paket koji uvozi `dart:html`.
- `flutter_package_web/` i `packages/jezik_pregledaca_web/`: isti paket preko `package:web` i `dart:js_interop`.
- `jaspr_dvaput/`: kopija Jaspr aplikacije u kojoj ostrvo čita jezik pregledača. Varijante ostrva su u `varijante/`: `a`–`c` za uvoz API-ja pregledača, `d` za parametar domenskog tipa.
- `jaspr_rezimi/` i `jaspr_rezimi_client/`: ista stranica jelovnika, koja jela čita iz API-ja (`tool/api_jelovnik.py`, podaci u `podaci/`), napravljena kao SSG, SSR i CSR (pitalice 2 i 3). Ostrvo `Ocena` ispisuje „build ostrva“ pri svakom pozivu `build`.
- `wasm_primer/`: WebAssembly modul od 44 B napisan ručno (`napravi.py`, tekstualni oblik u `saberi.wat`) i `pokreni.mjs`, koji ga pokrene u Node-u i proveri modul sa greškom.
- `interop_primer/`: jedan poziv API-ja pregledača kroz `package:web` i jedan kroz `@JS`, za poređenje izlaza dart2js i dart2wasm.
- `tool/`: skripte za merenje u Chrome-u kroz Chrome DevTools Protocol. `write_outputs.py` od logova pravi `outputs.md`.
- `outputs.md`: doslovni izlazi svih merenja. Pune verzije su u `logs/`, a snimci ekrana u `screens/`.

Potrebni su:
- Flutter 3.47 (Dart 3.13) i Jaspr CLI 0.23.5 (`dart pub global activate jaspr_cli 0.23.5`);
- za skripte u `tool/` Python 3 sa paketom `websocket-client` i Google Chrome. Putanja do Chrome-a je u `tool/cdp.py` i važi za macOS.

Merenja su rađena 9.–11. 12. 2026 na macOS-u: Chrome 158 i 159 bez glave, Safari 27.0.1, Firefox 160 i Node 22.16.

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
python3 tool/prenos.py "$(mktemp -d)"
```

Skripta servira `build_js` na portu 8810 i obe stranice otvara u Chrome-u.

| Merenje | Jaspr | Flutter |
|---|---|---|
| prvi HTML odgovor | 2 454 B, sadrži „Pastrmka“ | 1 546 B, ne sadrži |
| `canvas` u DOM-u | 0 | 1 (u shadow DOM-u) |
| Ctrl+F („Pastrmka“) | nalazi | ne nalazi |
| Cmd+A | 435 znakova | 0 |
| Cmd+klik na „Deserti“ | nova kartica | ista kartica |
| preuzeto, bez kompresije (`tool/prenos.py`) | 7 odgovora, 1 090 714 B | 20 odgovora, 10 220 904 B |
| preneto mrežom | 528 123 B (fontovi i JS kroz gzip) | 10 224 696 B (bez kompresije) |
| stablo pristupačnosti | 94 čvora | 7, a 56 posle „Enable accessibility“ |

Sa widget-om `Link` Cmd+klik otvara novu karticu. Jaspr server statičke fajlove šalje kroz gzip (`shelf_gzip`), a Python server bez kompresije, pa se porede raspakovani bajtovi.

## Ostrvo pre i posle hidratacije

```sh
python3 tool/ostrvo.py screens/ostrvo "$(mktemp -d)"
```

Skripta zadrži `main.client.dart.js` (`Fetch.requestPaused`), izabere 4 osobe i klikne „Prikaži termine“. Skriptu pusti 2 s posle klika, a stranicu ponovo pročita 3 s kasnije.
- **Dugme bez forme:** klik pre hidratacije se izgubi. Stranica i dalje prikazuje termine za 2 osobe, a posle hidratacije `select` pokazuje 4.
- **Forma:** pregledač pošalje `GET /termini-forma?osobe=4`, pa server vrati termine za 4 osobe.

## Šta ostrvo menja u DOM-u

```sh
python3 tool/mutacije.py jaspr_jelovnik "$(mktemp -d)"
```

Skripta sama pokreće server na portu 8801, pa server iz koraka „Gradnja“ treba prvo zaustaviti. Na `/termini` posle hidratacije uključi `MutationObserver` nad `#ostrvo`, izabere 4 osobe i klikne. Kontrola ponovi isto sa zadržanim `main.client.dart.js`.

| | Posle hidratacije | Kontrola, pre hidratacije |
|---|---|---|
| zapisa `MutationObserver`-a | 10 | 0 |
| `<h2>` | isti element, tekst „Za 2 osobe“ → „Za 4 osobe“ | „Za 2 osobe“ |
| `<li>` | od 7 ostaje 5, svih 5 su isti elementi sa novim tekstom; 2 uklonjena | 7 |
| novi elementi | 0 | 0 |

Jaspr zadrži element kada se tip i ključ komponente ne promene, a DOM čvoru menja samo tekst ili atribut koji se razlikuje.

## Jedan Wasm build, tri pregledača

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

## `dart:html` i `--wasm`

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

## Pitalice 2 i 3: SSG, SSR i CSR

```sh
tool/rezimi_build.sh
python3 tool/rezimi.py . "$(mktemp -d)/profil"
```

`rezimi_build.sh` pokrene API sa jelovnikom od 9:00 i napravi tri build-a: `build_ssg` (`jaspr_rezimi`, `mode: static`), `build_ssr` (`mode: server`) i `build_csr` (`jaspr_rezimi_client`, `mode: client`). `rezimi.py` zatim doda „Pita sa višnjama“ u API, pokrene sva tri sajta i meri šta dobija bot bez JavaScript-a i šta vide dva gosta u Chrome-u.

| Verzija | HTML koji bot dobije | „Pita sa višnjama“ za bota | „build ostrva“ |
|---|---|---|---|
| SSG | 529 B, jela iz 9:00 | nema | 1x pri `jaspr build`, 1x u pregledaču svakog gosta |
| SSR | 555 B, jela iz 10:05 | ima | 1x na serveru po zahtevu, 1x u pregledaču svakog gosta |
| CSR | 178 B, bez jela | nema; gost sa JavaScript-om je vidi | (bez ostrva) |

## WebAssembly: modul od 44 B

```sh
cd wasm_primer
python3 napravi.py
node pokreni.mjs
```

`napravi.py` zapiše `saberi.wasm` (funkcija `saberi`: `local.get`, `local.get`, `i32.add`) i `saberi_los.wasm`, kojem nedostaje drugi `local.get`. `pokreni.mjs` pozove `saberi(2, 3)` i dobije 5. Za drugi modul `WebAssembly.validate` vrati `false`, a `WebAssembly.compile` baci „not enough arguments on the stack for i32.add (need 2, got 1)“. Na kraju prebroji uvoze Flutter-ovog `build_wasm/main.dart.wasm` (iz koraka „Gradnja“): 507 JavaScript funkcija iz `main.dart.mjs`.

## JS interop: šta prevodilac napravi od `package:web`

```sh
cd interop_primer
dart pub get
dart compile wasm bin/main.dart -o out/main.wasm
dart compile js -O2 bin/main.dart -o out/main.js
```

`web.window.navigator.language` u `out/main.js` postaje `….navigator).language`. U `out/main.mjs` za Wasm modul postaje uvoz `gB: x0 => x0.navigator` i `fB: x0 => x0.language`, a `@JS('JSON.stringify')` postaje `M: x0 => globalThis.JSON.stringify(x0)`.

## Hidratacija: isti čvorovi i slušaoci

```sh
python3 tool/hidratacija.py jaspr_jelovnik "$(mktemp -d)"
```

Skripta pre nego što se izvrši JavaScript (`readyState` „interactive“) zapamti DOM čvorove ostrva na `/termini`, a posle hidratacije ih uporedi i pročita slušaoce događaja (`DOMDebugger.getEventListeners`). Kontrola ponovi isto sa zadržanim `main.client.dart.js`.

| | Posle hidratacije | Kontrola |
|---|---|---|
| elementi u `<main>` | 19 pre i 19 posle, novih 0 | 19 i 19 |
| isti čvorovi | `div`, `select`, `button`, `h2`, 7 od 7 `li` | isti |
| slušaoci | `button`: `click`, `select`: `change` | nema |
| `MutationObserver` | 17 uklonjenih praznih tekst čvorova, 2 izmenjena teksta i 1 komentar, 13 elemenata skinuto i vraćeno na isto mesto | 0 zapisa |

U `logs/gde_je_tekst.txt` je koji tekst završi u kom izlazu `jaspr build`: tekst stranice samo u `build/jaspr/app`, tekst ostrva i u odloženom delu `main.client.dart.js_1.part.js`.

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

## Stanje preko granice

```sh
cd jaspr_dvaput
cp varijante/izbor_termina_d.dart lib/components/izbor_termina.dart
cp varijante/termini_stranica_d.dart lib/pages/termini_stranica.dart
jaspr build
dart run build_runner build --delete-conflicting-outputs
git checkout -- lib
```

U varijanti `d` ostrvo dobija ceo `TerminiStanje` umesto broja osoba. Oba build-a padnu sa izlaznim kodom 1: „@client components only support parameters of primitive serializable types or types that define @decoder and @encoder methods. Failing parameter: [{required TerminiStanje pocetno}] in IzborTermina.new()“.

U originalu `jaspr_builder` generiše oba kraja prelaza: `lib/main.server.options.dart` pretvara ostrvo u mapu `{'osobe': c.osobe, 'saFormom': c.saFormom}`, koju server upiše kao JSON u HTML, a `lib/main.client.options.dart` iz te mape ponovo pravi `IzborTermina`.

## Deljenje koda

```sh
python3 tool/deljenje.py .
```

Potrebni su `build_js`, `build_wasm` i `jaspr build` iz koraka „Gradnja“. Skripta broji neprazne linije bez komentara po paketu i proverava da li izlaz svakog prevodioca sadrži tekst iz paketa `restoran`: „Pastrmka“ (jelovnik) i „18:00“ (slobodni termini).

| | Linija |
|---|---|
| `packages/restoran` (domen) | 62 |
| `packages/design_tokens` | 291 |
| `flutter_jelovnik` | 331 |
| `jaspr_jelovnik` | 211 |

Isti test domena (`packages/restoran/test/termini_test.dart`, pravilo termina i `TerminiBloc`) prolazi na četiri mete, svaki put „+2: All tests passed!“ (`logs/test_cetiri_mete.txt`):

```sh
cd packages/restoran
dart test -p vm
dart test -p vm -c exe
dart test -p chrome
dart test -p chrome -c dart2wasm
```

Skripta `deljenje.py` ispisuje i udeo zajedničkog koda po klijentu (52 % i 63 %), ali on računa ceo paket `restoran`, iako Flutter jelovnik ne koristi slobodne termine; najveći zajednički deo su tokeni.

| Izlaz | Prevodilac | „Pastrmka“ | „18:00“ |
|---|---|---|---|
| `build_js/main.dart.js` | dart2js | ima | nema |
| `build_wasm/main.dart.wasm` | dart2wasm | ima | nema |
| `jaspr_jelovnik/build/jaspr/app` | AOT | ima | ima |
| `jaspr_jelovnik/build/jaspr/web/main.client.dart.js_1.part.js` | dart2js, odložen deo | nema | ima |
