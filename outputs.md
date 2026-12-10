# P11 · izlazi demoa i pitalica

Mereno 9. i 10. 12. 2026 na macOS-u 27.0.1: Flutter 3.47.6 (Dart 3.13.5), Jaspr 0.23.5, Chrome 158.0.8127.108 bez glave. Serveri su lokalni i bez kompresije (Jaspr `build/jaspr/app`, Python server koji za nepoznatu putanju vraća `index.html`).

## Demo 1 · isti jelovnik, dva veba (`tool/jelovnik.py`)

```
jaspr · prvi HTML odgovor: 2454 B; „Pastrmka“ u njemu: da
flutter · prvi HTML odgovor: 1546 B; „Pastrmka“ u njemu: ne
kontrola: Jaspr <a href> · Cmd+klik na „Deserti“: kartica pre [':8801/jelovnik'] → posle [':8801/jelovnik/deserti', ':8801/jelovnik']; tekuća adresa /jelovnik
kontrola: Jaspr <a href> · srednji taster na „Deserti“: kartica pre [':8801/jelovnik'] → posle [':8801/jelovnik/deserti', ':8801/jelovnik']; tekuća adresa /jelovnik
kontrola: Jaspr <a href> · običan klik na „Deserti“: kartica pre [':8801/jelovnik'] → posle [':8801/jelovnik/deserti']; tekuća adresa /jelovnik/deserti
flutter dugme: položaj dugmeta iz semantike [522.7019653320312, 95]
flutter dugme · Cmd+klik na „Deserti“: kartica pre [':8810/jelovnik'] → posle [':8810/jelovnik/deserti']; tekuća adresa /jelovnik/deserti
flutter dugme · srednji taster na „Deserti“: kartica pre [':8810/jelovnik'] → posle [':8810/jelovnik']; tekuća adresa /jelovnik
flutter dugme · običan klik na „Deserti“: kartica pre [':8810/jelovnik'] → posle [':8810/jelovnik/deserti']; tekuća adresa /jelovnik/deserti
flutter Link: položaj dugmeta iz semantike [522.7019653320312, 95]
flutter Link · Cmd+klik na „Deserti“: kartica pre [':8810/link/jelovnik'] → posle [':8810/link/jelovnik/deserti', ':8810/link/jelovnik']; tekuća adresa /link/jelovnik
flutter Link · srednji taster na „Deserti“: kartica pre [':8810/link/jelovnik'] → posle [':8810/link/jelovnik/deserti', ':8810/link/jelovnik']; tekuća adresa /link/jelovnik
flutter Link · običan klik na „Deserti“: kartica pre [':8810/link/jelovnik'] → posle [':8810/link/jelovnik/deserti']; tekuća adresa /link/jelovnik/deserti
jaspr · preuzeto do kraja učitavanja: 7 odgovora, 528123 B
       211191 B  :8801/fonts/Inter-SemiBold.ttf
       205289 B  :8801/fonts/Inter-Regular.ttf
        56572 B  :8801/fonts/Fraunces72pt-SemiBold.ttf
        49773 B  :8801/main.client.dart.js
         2691 B  :8801/jelovnik
         1984 B  :8801/favicon.ico
jaspr · DOM: {"elementi": 46, "canvas": 0, "flutterView": 0, "tekstSadrziPastrmka": true}
jaspr · Ctrl+F (window.find("Pastrmka")): True
jaspr · Cmd+A: izabrano 435 znakova; „Pastrmka“ u izboru: da
jaspr · stablo pristupačnosti (stranica): 94 čvorova koji se ne preskaču
    RootWebArea: Jelovnik · Restoran
    heading: Jelovnik
    heading: Predjela
    heading: Glavna jela
    heading: Deserti
    link: Ceo jelovnik
    link: Deserti
    link: Slobodni termini
    ListMarker: • 
    ListMarker: • 
    ListMarker: • 
    ListMarker: • 
    ListMarker: • 
    ListMarker: • 
    čvor sa „Pastrmka“: da
jaspr · Tab ×4: a „Ceo jelovnik“ → a „Deserti“ → a „Slobodni termini“ → body „Jelovnik
      
        Ceo je“
flutter · preuzeto do kraja učitavanja: 20 odgovora, 10224696 B
      5429003 B  :8810/canvaskit/chromium/canvaskit.wasm
      2317216 B  :8810/main.dart.js
       420616 B  :8810/assets/assets/fonts/Inter-Bold.ttf
       419932 B  :8810/assets/assets/fonts/Inter-SemiBold.ttf
       417488 B  :8810/assets/assets/fonts/Inter-Medium.ttf
       411828 B  :8810/assets/assets/fonts/Inter-Regular.ttf
flutter · DOM: {"elementi": 28, "canvas": 0, "flutterView": 1, "tekstSadrziPastrmka": false}
flutter · Ctrl+F (window.find("Pastrmka")): False
flutter · Cmd+A: izabrano 0 znakova; „Pastrmka“ u izboru: ne
flutter · stablo pristupačnosti (pre uključivanja): 7 čvorova koji se ne preskaču
    RootWebArea: Jelovnik · Restoran
    button: Enable accessibility
    čvor sa „Pastrmka“: ne
flutter · Tab ×4: flt-semantics-placeholder „Enable accessibility“ → flutter-view „flutter-view flt-scene-host { “ → flutter-view „flutter-view flt-scene-host { “ → flutter-view „flutter-view flt-scene-host { “
flutter · stablo pristupačnosti (posle „Enable accessibility“): 56 čvorova koji se ne preskaču
    RootWebArea: Jelovnik · Restoran
    button: Ceo jelovnik
    button: Deserti
    čvor sa „Pastrmka“: da
flutter · posle uključivanja, Ctrl+F (window.find("Pastrmka")): True
flutter (semantika uključena) · Tab ×4: flt-semantics „Ceo jelovnik“ → flt-semantics „Deserti“ → flt-semantics „Ceo jelovnik“ → flt-semantics „Deserti“
```

## Demo 1 · `Link`, `SelectionArea` i Cmd+A (`tool/jelovnik.py … link`)

```
flutter Link: položaj dugmeta iz semantike [522.7019653320312, 95]
flutter Link · Cmd+klik na „Deserti“: kartica pre [':8810/link/jelovnik'] → posle [':8810/link/jelovnik/deserti', ':8810/link/jelovnik']; tekuća adresa /link/jelovnik
flutter Link · srednji taster na „Deserti“: kartica pre [':8810/link/jelovnik'] → posle [':8810/link/jelovnik/deserti', ':8810/link/jelovnik']; tekuća adresa /link/jelovnik
flutter Link · običan klik na „Deserti“: kartica pre [':8810/link/jelovnik'] → posle [':8810/link/jelovnik/deserti']; tekuća adresa /link/jelovnik/deserti
jaspr · Cmd+A: izabrano 435 znakova; „Pastrmka“ u izboru: da
flutter · Cmd+A: izabrano 0 znakova; „Pastrmka“ u izboru: ne
flutter SelectionArea · Cmd+A: izabrano 0 znakova; „Pastrmka“ u izboru: ne
```

## Demo 1 · platno u shadow DOM-u (`tool/dom.py`)

```
flutter · DOM sa senkama (shadow DOM): {"elementi":33,"canvas":["html > body > flutter-view > flt-glass-pane > flt-scene-host > flt-scene > flt-canvas-container > canvas 1280×713"],"senke":["flt-glass-pane"],"tekstoviSaPastrmka":0}
jaspr · DOM sa senkama (shadow DOM): {"elementi":46,"canvas":[],"senke":[],"tekstoviSaPastrmka":1}
```

## Demo 2 · ostrvo pre i posle hidratacije (`tool/ostrvo.py`)

```
--- /termini · Chrome/158.0.8127.108, headless, nov profil
zadržan JavaScript ostrva: 1 zahtev (main.client.dart.js)
pre klika: {"naslov": "Za 2 osobe", "termini": 7, "izbor": "2", "adresa": "/termini"}
posle izbora 4 i klika, JavaScript i dalje zadržan: {"naslov": "Za 2 osobe", "termini": 7, "izbor": "4", "adresa": "/termini"}
JavaScript pušten, 3 s kasnije: {"naslov": "Za 2 osobe", "termini": 7, "izbor": "4", "adresa": "/termini"}
klik posle hidratacije, bez novog izbora: {"naslov": "Za 2 osobe", "termini": 7, "izbor": "4", "adresa": "/termini"}
izbor 6 i klik posle hidratacije: {"naslov": "Za 6 osoba", "termini": 2, "izbor": "6", "adresa": "/termini"}
--- /termini-forma · Chrome/158.0.8127.108, headless, nov profil
zadržan JavaScript ostrva: 1 zahtev (main.client.dart.js)
pre klika: {"naslov": "Za 2 osobe", "termini": 7, "izbor": "2", "adresa": "/termini-forma"}
posle izbora 4 i klika, JavaScript i dalje zadržan: {"naslov": "Za 4 osobe", "termini": 5, "izbor": "4", "adresa": "/termini-forma?osobe=4"}
zadržan zahtev više ne postoji: stranica je u međuvremenu zamenjena novom
JavaScript pušten, 3 s kasnije: {"naslov": "Za 4 osobe", "termini": 5, "izbor": "4", "adresa": "/termini-forma?osobe=4"}
klik posle hidratacije, bez novog izbora: {"naslov": "Za 4 osobe", "termini": 5, "izbor": "4", "adresa": "/termini-forma?osobe=4"}
izbor 6 i klik posle hidratacije: {"naslov": "Za 6 osoba", "termini": 2, "izbor": "6", "adresa": "/termini-forma?osobe=4"}
```

## Demo 3 · Wasm build u Chrome-u i povratak na JavaScript (`tool/wasm.py`)

```
Chrome/158.0.8127.108: WasmGC probni modul True
    _flutter.buildConfig: {"engine":"Chrome/158.0.0.0","cilj":["dart2wasm/skwasm","dart2js/canvaskit"]}
    učitano: ["canvaskit/skwasm.wasm","canvaskit/skwasm.js","main.dart.mjs","main.dart.wasm"]
isti build, config: {wasmAllowList: {blink: false}, verboseBuildSelection: true}:
    konzola: Flutter Web: build dart2wasm/skwasm was skipped: Skwasm is disabled by your wasmAllowList configuration for browser engine "blink".
    konzola: Injecting <script> tag. Using callback.
    učitano: ["canvaskit/chromium/canvaskit.wasm","canvaskit/chromium/canvaskit.js","main.dart.js"]
C={blink:!0,gecko:!1,webkit:!1,unknown:!1}
```

## Demo 3 · isti Wasm build u Safariju i Firefox-u, bez konfiguracije (`tool/pregledac.py`, server beleži zahteve)

```
--- Safari 27.0.1
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.0.1 Safari/605.1.15
    /jelovnik
    /canvaskit/canvaskit.wasm
    /canvaskit/canvaskit.js
    /main.dart.js
--- Firefox 160.0 (pri prvom pokretanju se sam ažurirao sa 157.0.1; mereno na build-u pre promene naslova u „Restoran“, flutter_bootstrap.js isti)
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:160.0) Gecko/20100101 Firefox/160.0
    /jelovnik
    /canvaskit/canvaskit.js
    /main.dart.js
    /canvaskit/canvaskit.wasm
--- Chrome: vidi wasm.txt
```

## Isti kôd na VM-u i u pregledaču · Jaspr ostrvo čita jezik pregledača (`jaspr_dvaput`, tri varijante)

```
Jaspr 0.23.5, jaspr build; ostrvo IzborTermina u build() čita web.window.navigator.language

A · import package:web/web.dart
  korak „Compiling server executable“: web-1.1.1/lib/src/dom/accelerometer.dart:16:8: Error: Dart library 'dart:js_interop' is not available on this platform.
  grešaka u ispisu: 7497
  Error: AOT compilation failed
  izlazni kôd: 254

B · import package:universal_web/web.dart, bez provere
  build: izlazni kôd: 0
  curl /termini: HTTP 500 · curl /jelovnik: HTTP 200
  u HTML-u na mestu ostrva: Error on building component: Unsupported operation: Cannot use web or js_interop apis on native platforms.
  server: Error while building IzborTermina:
  server: Unsupported operation: Cannot use web or js_interop apis on native platforms.
  server: #1      window (package:universal_web/src/dom/html.dart:14589)

C · universal_web i kIsWeb ? web.window.navigator.language : 'nepoznat'
  build: izlazni kôd: 0
  curl /termini: HTTP 200 · <p id="jezik">Jezik: nepoznat</p>
  Chrome 158 posle hidratacije: <p id="jezik">Jezik: en-GB</p>
```

## Pitalica 2 · `flutter build web --release --wasm` sa paketom koji uvozi `dart:html`

```
../packages/jezik_pregledaca/lib/jezik_pregledaca.dart:1:8: Error: Dart library 'dart:html' is not available on this platform.
import 'dart:html';
       ^
Context: The unavailable library 'dart:html' is imported through these packages:
    main.dart => package:flutter_dart_html => package:jezik_pregledaca => dart:html
Detailed import paths for (some of) the these imports:
    main.dart => package:flutter_dart_html/main.dart => package:jezik_pregledaca/jezik_pregledaca.dart => dart:html
../packages/jezik_pregledaca/lib/jezik_pregledaca.dart:3:29: Error: Undefined name 'window'.
String jezikPregledaca() => window.navigator.language;
                            ^^^^^^
Error: Failed to compile application for the Web.
izlazni kôd: 1
```

## Pitalica 2 · `flutter build web --release` (bez `--wasm`), isti paket

```
Wasm dry run findings:
Found incompatibilities with WebAssembly.
package:jezik_pregledaca/jezik_pregledaca.dart 1:1 - dart:html unsupported (0)
Consider addressing these issues to enable wasm builds. See docs for more info: https://docs.flutter.dev/platform-integration/web/wasm
✓ Built build/web
izlazni kôd: 0
```

## Ispravka pitalice 2 · isti paket preko `package:web` i `dart:js_interop`, `flutter build web --release --wasm`

```
✓ Built build/web
izlazni kôd: 0
```

## Flutter jelovnik · `flutter build web --release --no-web-resources-cdn`

```
Wasm dry run succeeded. Consider building and testing your application with the `--wasm` flag. See docs for more info: https://docs.flutter.dev/platform-integration/web/wasm
✓ Built build/web
```

## Jaspr iznutra · šta ostrvo menja u DOM-u posle klika (`tool/mutacije.py`, MutationObserver)

```
--- /termini, dugme bez forme, posle hidratacije · Chrome/158.0.8127.108, headless, nov profil
pre klika: {"h2": "Za 2 osobe", "li": 7}
posle izbora 4 i klika: {"h2": "Za 4 osobe", "h2_isti_element": true, "li": 5, "li_isti_elementi": 5}
zapisa MutationObserver-a: 10
  {"tip": "attributes", "cilj": "option", "roditelj": "select", "staro": "", "atribut": "selected"}
  {"tip": "attributes", "cilj": "option", "roditelj": "select", "atribut": "selected"}
  {"tip": "characterData", "cilj": "#text „Za 4 osobe“", "roditelj": "h2", "staro": "Za 2 osobe"}
  {"tip": "characterData", "cilj": "#text „18:00 · sto 7“", "roditelj": "li", "staro": "18:00 · sto 3"}
  {"tip": "characterData", "cilj": "#text „19:30 · sto 9“", "roditelj": "li", "staro": "18:00 · sto 7"}
  {"tip": "characterData", "cilj": "#text „20:00 · sto 7“", "roditelj": "li", "staro": "19:30 · sto 2"}
  {"tip": "characterData", "cilj": "#text „21:00 · sto 5“", "roditelj": "li", "staro": "19:30 · sto 9"}
  {"tip": "characterData", "cilj": "#text „21:00 · sto 9“", "roditelj": "li", "staro": "20:00 · sto 7"}
  {"tip": "childList", "cilj": "ul#termini", "roditelj": "div#ostrvo", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "roditelj": "div#ostrvo", "uklonjeno": ["li"]}
--- kontrola: /termini, JavaScript ostrva zadržan (pre hidratacije) · Chrome/158.0.8127.108
pre klika: {"h2": "Za 2 osobe", "li": 7}
posle izbora 4 i klika: {"h2": "Za 2 osobe", "h2_isti_element": true, "li": 7, "li_isti_elementi": 7}
zapisa MutationObserver-a: 0
zadržan JavaScript ostrva: 1 zahtev
```

## Deljenje koda · linije po paketu i tekst iz `restoran` u izlazu svakog prevodioca (`tool/deljenje.py`)

```
Neprazne linije bez komentara; generisani *.options.dart se ne broje.
  packages/restoran/lib/restoran.dart: 3
  packages/restoran/lib/src/jelovnik.dart: 21
  packages/restoran/lib/src/slobodni_termini.dart: 21
  packages/restoran/lib/src/termini_bloc.dart: 17
packages/restoran/lib: 62
  packages/design_tokens/lib/design_tokens.dart: 4
  packages/design_tokens/lib/src/colors.dart: 190
  packages/design_tokens/lib/src/motion.dart: 6
  packages/design_tokens/lib/src/spacing.dart: 26
  packages/design_tokens/lib/src/typography.dart: 65
packages/design_tokens/lib: 291
  flutter_jelovnik/lib/jelovnik_ekran.dart: 64
  flutter_jelovnik/lib/main.dart: 34
  flutter_jelovnik/lib/tema/status_colors.dart: 74
  flutter_jelovnik/lib/tema/theme.dart: 159
flutter_jelovnik/lib: 331
  jaspr_jelovnik/lib/app.dart: 29
  jaspr_jelovnik/lib/brend.dart: 36
  jaspr_jelovnik/lib/main.client.dart: 7
  jaspr_jelovnik/lib/main.server.dart: 15
  jaspr_jelovnik/lib/components/izbor_termina.dart: 71
  jaspr_jelovnik/lib/pages/jelovnik_stranica.dart: 37
  jaspr_jelovnik/lib/pages/termini_stranica.dart: 16
jaspr_jelovnik/lib: 211
Flutter: zajedničko 353, svoje 331, udeo zajedničkog 52 %
Jaspr: zajedničko 353, svoje 211, udeo zajedničkog 63 %

Tekst iz paketa restoran u izlazu prevodioca (Pastrmka iz jelovnik.dart, 18:00 iz slobodni_termini.dart):
  Flutter veb, dart2js (build_js/main.dart.js, 2317020 B): Pastrmka: ima, 18:00: nema
  Flutter veb, dart2wasm (build_wasm/main.dart.wasm, 2244909 B): Pastrmka: ima, 18:00: nema
  Jaspr server, AOT (jaspr_jelovnik/build/jaspr/app, 7684640 B): Pastrmka: ima, 18:00: ima
  Jaspr ostrvo, dart2js (jaspr_jelovnik/build/jaspr/web/main.client.dart.js_1.part.js, 25529 B): Pastrmka: nema, 18:00: ima
```

## Deljenje koda · isti test domena i TerminiBloc-a na četiri mete (`packages/restoran`, `dart test`)

```
$ dart test -p vm
00:00 +0: loading test/termini_test.dart
00:00 +0: test/termini_test.dart: za šest osoba ostaju samo stolovi sa šest mesta
00:00 +1: test/termini_test.dart: Bloc prelazi na termine za izabran broj osoba
00:00 +2: All tests passed!

$ dart test -p chrome
00:00 +0: loading test/termini_test.dart
Compiled 12,055,792 input bytes (6,626,414 characters source) to 1,153,383 characters JavaScript in 1.31 seconds

00:00 +0: test/termini_test.dart: za šest osoba ostaju samo stolovi sa šest mesta
00:00 +1: test/termini_test.dart: Bloc prelazi na termine za izabran broj osoba
00:00 +2: All tests passed!

$ dart test -p chrome -c dart2wasm
00:00 +0: [Chrome, Dart2Wasm] loading test/termini_test.dart
Generated wasm module '$TMPDIR/dart_test_XaYN60/test_TPgo13/termini_test.dart.browser_test.dart.wasm', and JS init file '$TMPDIR/dart_test_XaYN60/test_TPgo13/termini_test.dart.browser_test.dart.mjs'.

00:00 +0: [Chrome, Dart2Wasm] test/termini_test.dart: za šest osoba ostaju samo stolovi sa šest mesta
00:00 +1: [Chrome, Dart2Wasm] test/termini_test.dart: Bloc prelazi na termine za izabran broj osoba
00:00 +2: All tests passed!

$ dart test -p vm -c exe
00:00 +0: [VM, Exe] loading test/termini_test.dart
00:00 +0: [VM, Exe] test/termini_test.dart: za šest osoba ostaju samo stolovi sa šest mesta
00:00 +1: [VM, Exe] test/termini_test.dart: Bloc prelazi na termine za izabran broj osoba
00:00 +2: All tests passed!
```

## Pitalice 3 i 5 · ista stranica jelovnika kao SSG, SSR i CSR; API promenjen posle build-a (`tool/rezimi.py`)

```
jaspr build, mode static: „✓ [SERVER] build ostrva“ 1x
jaspr build, mode server: „✓ [SERVER] build ostrva“ 0x
SSG i CSR: fajlove iz build_ssg i build_csr služi Python (http.server), bez Dart procesa; SSR: build_ssr/app
API u 10:05: ["Pastrmka sa blitvom", "Teleća čorba", "Palačinke", "Pita sa višnjama"]
--- bot za pregled linka: GET /, User-Agent „Slackbot-LinkExpanding 1.0 (+https://api.slack.com/robots)“, bez JavaScript-a
SSG: 529 B, „Pastrmka sa blitvom“: ima, „Pita sa višnjama“: nema
SSR: 555 B, „Pastrmka sa blitvom“: ima, „Pita sa višnjama“: ima
CSR: 178 B, „Pastrmka sa blitvom“: nema, „Pita sa višnjama“: nema
SSR server, zahtev bota: „build ostrva“ 1x
```

## Pitalica 5 · `jaspr build` u statičkom režimu, API u stanju od 9:00 (`tool/rezimi_build.sh`)

```
Building jaspr for static rendering mode.
✓ Completed building web assets.
Preparing static rendering...
Generating routes...
(1/1) Generating route "/" ...
✓ [SERVER] build ostrva
Completed building project to /build/jaspr.
```

## Stanje preko granice · `@client` sa parametrom `TerminiStanje` (`jaspr_dvaput`, varijanta d), `jaspr build`

```
Building jaspr for server rendering mode.
[BUILDER] [ERROR] jaspr_builder:client_module on lib/components/i...
[BUILDER] [ERROR] @client components only support parameters of p...
[BUILDER] Failed to build with build_runner/aot in 3s; wrote 15 o...
[BUILDER] Failed to build with build_runner/aot in 3s; wrote 15 outputs.
[ERROR] FailureType: 1
izlazni kôd: 1
```

## Stanje preko granice · ista varijanta, `dart run build_runner build` (puna poruka)

```
E jaspr_builder:client_module on lib/components/izbor_termina.dart:
  @client components only support parameters of primitive serializable types or types that define @decoder and @encoder methods. Failing parameter: [{required TerminiStanje pocetno}] in IzborTermina.new()
  0s jaspr_builder:client_module on 2350 inputs: 12 skipped, 2338 no-op
  0s jaspr_builder:clients_bundle on 73 inputs: 73 no-op
  0s jaspr_builder:server_options on 1 input; lib/main.server.dart
build_runner izlazni kôd: 1
```
