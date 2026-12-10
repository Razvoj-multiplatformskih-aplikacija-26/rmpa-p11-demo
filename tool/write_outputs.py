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
    ('Demo 1 · `Link`, `SelectionArea` i Cmd+A (`tool/jelovnik.py … link`)', log('jelovnik-link.txt')),
    ('Demo 1 · platno u shadow DOM-u (`tool/dom.py`)', log('dom.txt')),
    ('Demo 2 · ostrvo pre i posle hidratacije (`tool/ostrvo.py`)', log('ostrvo.txt')),
    ('Demo 3 · Wasm build u Chrome-u i povratak na JavaScript (`tool/wasm.py`)', log('wasm.txt')),
    ('Demo 3 · isti Wasm build u Safariju i Firefox-u, bez konfiguracije (`tool/pregledac.py`, server beleži zahteve)', log('pregledaci.txt')),
    ('Isti kôd na VM-u i u pregledaču · Jaspr ostrvo čita jezik pregledača (`jaspr_dvaput`, tri varijante)', log('dvaput.txt')),
    ('Pitalica 2 · `flutter build web --release --wasm` sa paketom koji uvozi `dart:html`',
     build_log('dart_html_wasm.log', ['Error', 'error', 'import', 'dart:html', 'main.dart =>', 'izlazni', 'window', '^'])),
    ('Pitalica 2 · `flutter build web --release` (bez `--wasm`), isti paket',
     build_log('dart_html_js.log', ['Wasm dry run', 'incompatibilities', 'dart:html', 'Consider', 'Built', 'izlazni'])),
    ('Ispravka pitalice 2 · isti paket preko `package:web` i `dart:js_interop`, `flutter build web --release --wasm`',
     build_log('package_web_wasm.log', ['Built', 'izlazni', 'Error', 'error'])),
    ('Flutter jelovnik · `flutter build web --release --no-web-resources-cdn`',
     build_log('flutter_build_js.log', ['Wasm dry run', 'Built'])),
    ('Jaspr iznutra · šta ostrvo menja u DOM-u posle klika (`tool/mutacije.py`, MutationObserver)', log('mutacije.txt')),
    ('Deljenje koda · linije po paketu i tekst iz `restoran` u izlazu svakog prevodioca (`tool/deljenje.py`)',
     log('deljenje.txt')),
    ('Deljenje koda · isti test domena i TerminiBloc-a na četiri mete (`packages/restoran`, `dart test`)',
     log('test_cetiri_mete.txt')),
    ('Pitalice 3 i 5 · ista stranica jelovnika kao SSG, SSR i CSR; API promenjen posle build-a (`tool/rezimi.py`)',
     log('rezimi.txt')),
    ('Pitalica 5 · `jaspr build` u statičkom režimu, API u stanju od 9:00 (`tool/rezimi_build.sh`)',
     spinner_log('rezimi_build_static.log', ['Building jaspr', 'Preparing static', 'Generating route', '✓ [SERVER]',
                                             'Completed building'])),
    ('Stanje preko granice · `@client` sa parametrom `TerminiStanje` (`jaspr_dvaput`, varijanta d), `jaspr build`',
     spinner_log('dvaput_d_parametar.log', ['Building jaspr', '[ERROR]', 'Failed to build', 'izlazni'])),
    ('Stanje preko granice · ista varijanta, `dart run build_runner build` (puna poruka)',
     log('dvaput_d_build_runner.log')),
]

out = ['# P11 · izlazi demoa i pitalica', '',
       'Mereno 9. i 10. 12. 2026 na macOS-u 27.0.1: Flutter 3.47.6 (Dart 3.13.5), Jaspr 0.23.5, Chrome 158.0.8127.108 bez glave. '
       'Serveri su lokalni i bez kompresije (Jaspr `build/jaspr/app`, Python server koji za nepoznatu putanju vraća `index.html`).', '']
for title, body in sections:
    out += [f'## {title}', '', '```', body, '```', '']
open(os.path.join(DEMO, 'outputs.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('outputs.md', sum(len(b.splitlines()) for _, b in sections), 'redova')
