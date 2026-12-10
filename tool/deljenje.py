import os, re, sys

ROOT = os.path.abspath(sys.argv[1])

DELOVI = [
    ('zajedničko', 'packages/restoran/lib'),
    ('zajedničko', 'packages/design_tokens/lib'),
    ('Flutter', 'flutter_jelovnik/lib'),
    ('Jaspr', 'jaspr_jelovnik/lib'),
]

IZLAZI = [
    ('Flutter veb, dart2js', 'build_js/main.dart.js'),
    ('Flutter veb, dart2wasm', 'build_wasm/main.dart.wasm'),
    ('Jaspr server, AOT', 'jaspr_jelovnik/build/jaspr/app'),
    ('Jaspr ostrvo, dart2js', 'jaspr_jelovnik/build/jaspr/web/main.client.dart.js_1.part.js'),
]

TEKSTOVI = ['Pastrmka', '18:00']


def linije(path):
    n = 0
    for line in open(path, encoding='utf-8'):
        s = line.strip()
        if s and not s.startswith('//'):
            n += 1
    return n


ukupno = {}
print('Neprazne linije bez komentara; generisani *.options.dart se ne broje.')
for grupa, folder in DELOVI:
    zbir = 0
    for dirpath, _, files in os.walk(os.path.join(ROOT, folder)):
        for f in sorted(files):
            if f.endswith('.dart') and not f.endswith('.options.dart'):
                p = os.path.join(dirpath, f)
                n = linije(p)
                zbir += n
                print(f'  {os.path.relpath(p, ROOT)}: {n}')
    print(f'{folder}: {zbir}')
    ukupno[folder] = zbir

zajednicko = ukupno['packages/restoran/lib'] + ukupno['packages/design_tokens/lib']
for ime, folder in [('Flutter', 'flutter_jelovnik/lib'), ('Jaspr', 'jaspr_jelovnik/lib')]:
    svoje = ukupno[folder]
    print(f'{ime}: zajedničko {zajednicko}, svoje {svoje}, udeo zajedničkog {100 * zajednicko / (zajednicko + svoje):.0f} %')

print()
print('Tekst iz paketa restoran u izlazu prevodioca (Pastrmka iz jelovnik.dart, 18:00 iz slobodni_termini.dart):')
for ime, rel in IZLAZI:
    data = open(os.path.join(ROOT, rel), 'rb').read()
    nalazi = ', '.join(f'{t}: {"ima" if t.encode() in data else "nema"}' for t in TEKSTOVI)
    print(f'  {ime} ({rel}, {len(data)} B): {nalazi}')
