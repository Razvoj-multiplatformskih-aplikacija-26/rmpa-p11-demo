import os
import re

DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LOGS = os.path.join(DEMO, 'logs')


def log(name):
    return open(os.path.join(LOGS, name), encoding='utf-8').read().rstrip()


def build_log(name, keep):
    lines = log(name).splitlines()
    return '\n'.join(l for l in lines if any(k in l for k in keep) and 'Command:' not in l)


def spinner_log(name, keep):
    seen = []
    for line in log(name).splitlines():
        for part in re.split(r'[⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏✗]\s*', line):
            part = re.sub(r'\s*\(\d+(\.\d+)?m?s\)$', '', part.strip())
            if part and any(k in part for k in keep) and part not in seen:
                seen.append(part)
    return '\n'.join(seen)


sections = [
    ('Demo 1 · isti jelovnik, dva veba (`tool/jelovnik.py`)', log('jelovnik.txt')),
    ('Demo 1 · preneti i raspakovani bajtovi, 11. 12. (`tool/prenos.py`)', log('prenos.txt')),
    ('Demo 1 · `Link`, `SelectionArea` i Cmd+A (`tool/jelovnik.py … link`)', log('jelovnik-link.txt')),
    ('Demo 1 · platno u shadow DOM-u (`tool/dom.py`)', log('dom.txt')),
    ('Ostrvo pre i posle hidratacije, varijante sa formom i bez nje (`tool/ostrvo.py`)', log('ostrvo.txt')),
    ('Wasm build u Chrome-u i povratak na JavaScript (`tool/wasm.py`)', log('wasm.txt')),
    ('Isti Wasm build u Safariju i Firefox-u, bez konfiguracije (`tool/pregledac.py`, server beleži zahteve)', log('pregledaci.txt')),
    ('Isti kôd na VM-u i u pregledaču · Jaspr ostrvo čita jezik pregledača (`jaspr_dvaput`, tri varijante)', log('dvaput.txt')),
    ('`dart:html` i Wasm · `flutter build web --release --wasm` sa paketom koji uvozi `dart:html`',
     build_log('dart_html_wasm.log', ['Error', 'error', 'import', 'dart:html', 'main.dart =>', 'izlazni', 'window', '^'])),
    ('`dart:html` i Wasm · `flutter build web --release` (bez `--wasm`), isti paket',
     build_log('dart_html_js.log', ['Wasm dry run', 'incompatibilities', 'dart:html', 'Consider', 'Built', 'izlazni'])),
    ('`dart:html` i Wasm, ispravka · isti paket preko `package:web` i `dart:js_interop`, `flutter build web --release --wasm`',
     build_log('package_web_wasm.log', ['Built', 'izlazni', 'Error', 'error'])),
    ('Flutter jelovnik · `flutter build web --release --no-web-resources-cdn`',
     build_log('flutter_build_js.log', ['Wasm dry run', 'Built'])),
    ('Ostrvo · šta se menja u DOM-u posle klika (`tool/mutacije.py`, MutationObserver)', log('mutacije.txt')),
    ('Deljenje koda · linije po paketu i tekst iz `restoran` u izlazu svakog prevodioca (`tool/deljenje.py`)',
     log('deljenje.txt')),
    ('Deljenje koda · isti test domena i TerminiBloc-a na četiri mete (`packages/restoran`, `dart test`)',
     log('test_cetiri_mete.txt')),
    ('Pitalice 2 i 3 · ista stranica jelovnika kao SSG, SSR i CSR; API promenjen posle build-a (`tool/rezimi.py`)',
     log('rezimi.txt')),
    ('Pitalica 3 · `jaspr build` u statičkom režimu, API u stanju od 9:00 (`tool/rezimi_build.sh`)',
     spinner_log('rezimi_build_static.log', ['Building jaspr', 'Preparing static', 'Generating route', '✓ [SERVER]',
                                             'Completed building'])),
    ('WebAssembly · ručno napisan modul od 44 B, provera i uvozi Flutter-ovog `main.dart.wasm` (`wasm_primer`, Node 22.16)',
     log('wasm_primer.txt')),
    ('JS interop · jedan poziv kroz `package:web` i `@JS`, prevedeno sa dart2js i dart2wasm (`interop_primer`)',
     log('interop_primer.txt')),
    ('Ostrvo · HTML sa servera, `GET /termini` (`jaspr_jelovnik`, režim server)', log('termini.html')),
    ('Hidratacija · isti čvorovi, slušaoci i MutationObserver na /termini (`tool/hidratacija.py`, Chrome 159)',
     log('hidratacija.txt')),
    ('Struktura projekta · koji tekst stranice i ostrva završi u kom izlazu `jaspr build` (`jaspr_jelovnik`)',
     log('gde_je_tekst.txt')),
    ('Stanje preko granice · `@client` sa parametrom `TerminiStanje` (`jaspr_dvaput`, varijanta d), `jaspr build`',
     spinner_log('dvaput_d_parametar.log', ['Building jaspr', '[ERROR]', 'Failed to build', 'izlazni'])),
    ('Stanje preko granice · ista varijanta, `dart run build_runner build` (puna poruka)',
     log('dvaput_d_build_runner.log')),
]

out = ['# P11 · izlazi demoa i pitalica', '',
       'Mereno 9.–11. 12. 2026 na macOS-u 27.0.1: Flutter 3.47.6 (Dart 3.13.5), Jaspr 0.23.5, Chrome 158.0.8127.108 bez glave '
       '(11. 12.: Chrome 159.0.8154.59), Node 22.16. '
       'Serveri su lokalni: Jaspr `build/jaspr/app` šalje statičke fajlove kroz gzip (`shelf_gzip`), Python server koji za '
       'nepoznatu putanju vraća `index.html` šalje bez kompresije. Zbog toga je zbir „preuzeto“ u Demo 1 kod Jaspr-a komprimovan; '
       'poređenje bez kompresije je u `prenos.txt` i na slajdu 9.', '']
for title, body in sections:
    out += [f'## {title}', '', '```', body, '```', '']
open(os.path.join(DEMO, 'outputs.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('outputs.md', sum(len(b.splitlines()) for _, b in sections), 'redova')
