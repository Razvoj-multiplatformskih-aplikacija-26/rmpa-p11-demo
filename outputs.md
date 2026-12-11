# P11 · izlazi demoa i pitalica

Mereno 9.–11. 12. 2026 na macOS-u 27.0.1: Flutter 3.47.6 (Dart 3.13.5), Jaspr 0.23.5, Chrome 158.0.8127.108 bez glave (11. 12.: Chrome 159.0.8154.59), Node 22.16. Serveri su lokalni: Jaspr `build/jaspr/app` šalje statičke fajlove kroz gzip (`shelf_gzip`), Python server koji za nepoznatu putanju vraća `index.html` šalje bez kompresije. Zbog toga je zbir „preuzeto“ u Demo 1 kod Jaspr-a komprimovan; poređenje bez kompresije je u `prenos.txt` i na slajdu 9.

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

## Demo 1 · preneti i raspakovani bajtovi, 11. 12. (`tool/prenos.py`)

```
jaspr · 7 odgovora · preneto 528123 B · raspakovano 1090714 B
       419744 B raspakovano     211191 B preneto   gzip  :8801/fonts/Inter-SemiBold.ttf
       411640 B raspakovano     205289 B preneto   gzip  :8801/fonts/Inter-Regular.ttf
       149203 B raspakovano      49773 B preneto   gzip  :8801/main.client.dart.js
       105824 B raspakovano      56572 B preneto   gzip  :8801/fonts/Fraunces72pt-SemiBold.ttf
         2454 B raspakovano       2691 B preneto      -  :8801/jelovnik
         1558 B raspakovano       1984 B preneto   gzip  :8801/favicon.ico
          291 B raspakovano        623 B preneto      -  :8801/fonts.css
flutter · 20 odgovora · preneto 10224696 B · raspakovano 10220904 B
      5428806 B raspakovano    5429003 B preneto      -  :8810/canvaskit/chromium/canvaskit.wasm
      2317020 B raspakovano    2317216 B preneto      -  :8810/main.dart.js
       420428 B raspakovano     420616 B preneto      -  :8810/assets/assets/fonts/Inter-Bold.ttf
       419744 B raspakovano     419932 B preneto      -  :8810/assets/assets/fonts/Inter-SemiBold.ttf
       417300 B raspakovano     417488 B preneto      -  :8810/assets/assets/fonts/Inter-Medium.ttf
       411640 B raspakovano     411828 B preneto      -  :8810/assets/assets/fonts/Inter-Regular.ttf
       171676 B raspakovano     171864 B preneto      -  :8810/assets/fonts/fallback/Roboto-Regular.ttf
       109196 B raspakovano     109384 B preneto      -  :8810/assets/assets/fonts/Fraunces72pt-SemiBoldItalic.ttf
       105824 B raspakovano     106012 B preneto      -  :8810/assets/assets/fonts/Fraunces72pt-SemiBold.ttf
       104316 B raspakovano     104504 B preneto      -  :8810/assets/assets/fonts/Fraunces72pt-Italic.ttf
       102392 B raspakovano     102580 B preneto      -  :8810/assets/assets/fonts/Fraunces72pt-Bold.ttf
        95960 B raspakovano      96147 B preneto      -  :8810/assets/assets/fonts/Fraunces72pt-Regular.ttf
        86226 B raspakovano      86420 B preneto      -  :8810/canvaskit/chromium/canvaskit.js
        13203 B raspakovano      13397 B preneto      -  :8810/flutter_bootstrap.js
         7736 B raspakovano       7922 B preneto      -  :8810/assets/fonts/MaterialIcons-Regular.otf
         5292 B raspakovano       5479 B preneto      -  :8810/icons/Icon-192.png
         1546 B raspakovano       1733 B preneto      -  :8810/jelovnik
          928 B raspakovano       1121 B preneto      -  :8810/manifest.json
          917 B raspakovano       1103 B preneto      -  :8810/favicon.png
          754 B raspakovano        947 B preneto      -  :8810/assets/FontManifest.json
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

## Ostrvo pre i posle hidratacije, varijante sa formom i bez nje (`tool/ostrvo.py`)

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

## Wasm build u Chrome-u i povratak na JavaScript (`tool/wasm.py`)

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

## Isti Wasm build u Safariju i Firefox-u, bez konfiguracije (`tool/pregledac.py`, server beleži zahteve)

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

## `dart:html` i Wasm · `flutter build web --release --wasm` sa paketom koji uvozi `dart:html`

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

## `dart:html` i Wasm · `flutter build web --release` (bez `--wasm`), isti paket

```
Wasm dry run findings:
Found incompatibilities with WebAssembly.
package:jezik_pregledaca/jezik_pregledaca.dart 1:1 - dart:html unsupported (0)
Consider addressing these issues to enable wasm builds. See docs for more info: https://docs.flutter.dev/platform-integration/web/wasm
✓ Built build/web
izlazni kôd: 0
```

## `dart:html` i Wasm, ispravka · isti paket preko `package:web` i `dart:js_interop`, `flutter build web --release --wasm`

```
✓ Built build/web
izlazni kôd: 0
```

## Flutter jelovnik · `flutter build web --release --no-web-resources-cdn`

```
Wasm dry run succeeded. Consider building and testing your application with the `--wasm` flag. See docs for more info: https://docs.flutter.dev/platform-integration/web/wasm
✓ Built build/web
```

## Ostrvo · šta se menja u DOM-u posle klika (`tool/mutacije.py`, MutationObserver)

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

## Pitalice 2 i 3 · ista stranica jelovnika kao SSG, SSR i CSR; API promenjen posle build-a (`tool/rezimi.py`)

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

## Pitalica 3 · `jaspr build` u statičkom režimu, API u stanju od 9:00 (`tool/rezimi_build.sh`)

```
Building jaspr for static rendering mode.
✓ Completed building web assets.
Preparing static rendering...
Generating routes...
(1/1) Generating route "/" ...
✓ [SERVER] build ostrva
Completed building project to /build/jaspr.
```

## WebAssembly · ručno napisan modul od 44 B, provera i uvozi Flutter-ovog `main.dart.wasm` (`wasm_primer`, Node 22.16)

```
izvozi: [{"name":"saberi","kind":"function"}]
uvozi: []
saberi(2, 3) = 5
validate(saberi_los.wasm) = false
CompileError: WebAssembly.compile(): Compiling function #0 failed: not enough arguments on the stack for i32.add (need 2, got 1) @+40
main.dart.wasm: 2244909 B, uvoza 5397, izvoza 12
uvozi po modulu: {"_/function":507,"skwasm/function":192,"Math/function":8,"skwasmWrapper/function":1,"wasm:js-string/function":9,"/global":4678,"WebAssembly/tag":1,"ffi/memory":1}
primeri uvoza: _.B, _.C, _.D, _.E
```

## JS interop · jedan poziv kroz `package:web` i `@JS`, prevedeno sa dart2js i dart2wasm (`interop_primer`)

```
$ dart compile wasm bin/main.dart -o out/main.wasm   (Dart 3.13.5, web 1.1.1)
out/main.wasm 41191 B, out/main.mjs 10643 B
uvozi u out/main.mjs za pozive iz bin/main.dart:
      M: x0 => globalThis.JSON.stringify(x0),
      cB: (x0,x1) => { x0.textContent = x1 },
      dB: x0 => x0.body,
      fB: x0 => x0.language,
      gB: x0 => x0.navigator,

$ dart compile js -O2 bin/main.dart -o out/main.js
out/main.js 58741 B
A.bn(A.bn(t.window).navigator).language
```

## Ostrvo · HTML sa servera, `GET /termini` (`jaspr_jelovnik`, režim server)

```
<!DOCTYPE html>
<html lang="sr-Latn">
  <head>
    <base href="/"/>
    <meta charset="utf-8"/>
    <style>
      :root { --raf-navy: #14233b; --raf-blue: #2e6bb8; --raf-pale-blue: #e3ecf7; --raf-slate: #63707f; --raf-ink: #26313f; } body { margin: 0; color: var(--raf-ink); font-family: 'Inter', sans-serif; line-height: 1.5; } main { max-width: 40rem; padding: 1.5rem; margin-left: auto; margin-right: auto; } h1, h2 { color: var(--raf-navy); font-family: 'Fraunces', serif; font-weight: 600; } nav a { color: var(--raf-blue); margin-right: 1rem; } .cena { color: var(--raf-slate); } button { padding: 0.6rem 1.2rem; border: unset; border-radius: 0.75rem; cursor: pointer; color: white; font-size: 1rem; background-color: var(--raf-navy); } select { padding: 0.4rem; font-size: 1rem; }
    </style>
    <link href="/fonts.css" rel="stylesheet"/>
    <!--$-->
    <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
    <title>Slobodni termini · Restoran</title>
    <!--/-->
    <script src="main.client.dart.js" defer></script>
  </head>
  <body>
    <main>
      <h1>Slobodni termini</h1>
      <p>Petak, 11. decembar. Izaberite broj osoba.</p>
      <!--@izbor_termina data={"osobe":2,"saFormom":false}-->
      <div id="ostrvo">
        <div>
          <label>
            Broj osoba <select name="osobe"><option value="2" selected>2</option><option value="4">4</option><option value="6">6</option></select>
          </label>
           
          <button type="button">Prikaži termine</button>
        </div>
        <h2>Za 2 osobe</h2>
        <ul id="termini">
          <li>18:00 · sto 3</li>
          <li>18:00 · sto 7</li>
          <li>19:30 · sto 2</li>
          <li>19:30 · sto 9</li>
          <li>20:00 · sto 7</li>
          <li>21:00 · sto 5</li>
          <li>21:00 · sto 9</li>
        </ul>
      </div>
      <!--/@izbor_termina-->
    </main>
  </body>
</html>
```

## Hidratacija · isti čvorovi, slušaoci i MutationObserver na /termini (`tool/hidratacija.py`, Chrome 159)

```
--- /termini, hidratacija ostrva · Chrome/159.0.8154.59, headless, nov profil
{"pre_hidratacije": {"readyState": "interactive", "li": 7}, "isti_cvorovi": {"div": true, "select": true, "dugme": true, "h2": true, "li": "7 od 7"}, "elementi_u_main": {"pre": 19, "posle": 19, "novih": 0}}
slušaoci na <button>: ['click']
slušaoci na <select>: ['change']
zapisa MutationObserver-a od readyState „interactive“: 46
po vrsti: {"izmenjen tekst ili komentar": 3, "element skinut (pa vraćen isti)": 13, "element vraćen na mesto": 13, "uklonjen prazan tekst čvor (razmak iz HTML-a)": 17}
  {"tip": "characterData", "cilj": "#comment"}
  {"tip": "characterData", "cilj": "#text „Broj osoba “"}
  {"tip": "childList", "cilj": "div", "uklonjeno": ["label"]}
  {"tip": "childList", "cilj": "div", "dodato": ["label"]}
  {"tip": "childList", "cilj": "label", "uklonjeno": ["#text (razmak)"]}
  {"tip": "characterData", "cilj": "#text (razmak)"}
  {"tip": "childList", "cilj": "div", "uklonjeno": ["button"]}
  {"tip": "childList", "cilj": "div", "dodato": ["button"]}
  {"tip": "childList", "cilj": "div#ostrvo", "uklonjeno": ["div"]}
  {"tip": "childList", "cilj": "div#ostrvo", "dodato": ["div"]}
  {"tip": "childList", "cilj": "div", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "div", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "div#ostrvo", "uklonjeno": ["h2"]}
  {"tip": "childList", "cilj": "div#ostrvo", "dodato": ["h2"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "dodato": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "dodato": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "dodato": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "dodato": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "dodato": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "dodato": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["li"]}
  {"tip": "childList", "cilj": "ul#termini", "dodato": ["li"]}
  {"tip": "childList", "cilj": "div#ostrvo", "uklonjeno": ["ul#termini"]}
  {"tip": "childList", "cilj": "div#ostrvo", "dodato": ["ul#termini"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "ul#termini", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "main", "uklonjeno": ["div#ostrvo"]}
  {"tip": "childList", "cilj": "main", "dodato": ["div#ostrvo"]}
  {"tip": "childList", "cilj": "div#ostrvo", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "div#ostrvo", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "div#ostrvo", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "div#ostrvo", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "main", "uklonjeno": ["#text (razmak)"]}
  {"tip": "childList", "cilj": "main", "uklonjeno": ["#text (razmak)"]}
--- kontrola: /termini, main.client.dart.js zadržan (bez hidratacije) · Chrome/159.0.8154.59
{"pre_hidratacije": {"readyState": "interactive", "li": 7}, "isti_cvorovi": {"div": true, "select": true, "dugme": true, "h2": true, "li": "7 od 7"}, "elementi_u_main": {"pre": 19, "posle": 19, "novih": 0}}
slušaoci na <button>: []
slušaoci na <select>: []
zapisa MutationObserver-a od readyState „interactive“: 0
po vrsti: {}
zadržan main.client.dart.js: 1 zahtev
```

## Struktura projekta · koji tekst stranice i ostrva završi u kom izlazu `jaspr build` (`jaspr_jelovnik`)

```
$ jaspr build (mode: server), Jaspr 0.23.5; broj pojavljivanja teksta u svakom izlazu
build/jaspr/app 7684640 B · web/main.client.dart.js 149203 B · web/main.client.dart.js_1.part.js 25529 B
Slobodni termini       (stranica, h1)                               app:2  main.client.dart.js:0  part:0
Izaberite broj osoba   (stranica, p)                                app:1  main.client.dart.js:0  part:0
jelovnik/deserti       (stranica jelovnika, link)                   app:1  main.client.dart.js:0  part:0
Broj osoba             (ostrvo IzborTermina, label)                 app:1  main.client.dart.js:0  part:1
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
