import os, shutil, subprocess, sys, time, urllib.request

from cdp import Chrome, serve_spa

DEMO = os.path.abspath(sys.argv[1])
PROFILE = sys.argv[2]
PODACI = os.path.join(DEMO, 'podaci')
BOT = 'Slackbot-LinkExpanding 1.0 (+https://api.slack.com/robots)'
JELA = ['Pastrmka sa blitvom', 'Pita sa višnjama']


def say(line):
    print(line, flush=True)


def cekaj(url):
    for _ in range(100):
        try:
            return urllib.request.urlopen(url).read()
        except Exception:
            time.sleep(0.1)
    raise RuntimeError(f'{url} ne odgovara')


def broj_ispisa(path):
    return sum(1 for line in open(path, encoding='utf-8') if line.strip() == 'build ostrva')


shutil.copy(os.path.join(PODACI, 'jelovnik_10h.json'), os.path.join(PODACI, 'jelovnik.json'))
api = subprocess.Popen([sys.executable, os.path.join(DEMO, 'tool/api_jelovnik.py'), os.path.join(PODACI, 'jelovnik.json')])
cekaj('http://127.0.0.1:8802/api/jelovnik')
ssr_log = os.path.join(PROFILE + '-ssr.log')
ssr = subprocess.Popen([os.path.join(DEMO, 'build_ssr/app')], cwd=os.path.join(DEMO, 'build_ssr'),
                       env={**os.environ, 'PORT': '8804'}, stdout=open(ssr_log, 'w'), stderr=subprocess.STDOUT)
serve_spa(os.path.join(DEMO, 'build_ssg'), 8803)
serve_spa(os.path.join(DEMO, 'build_csr'), 8805)
SAJTOVI = [('SSG', 'http://127.0.0.1:8803/'), ('SSR', 'http://127.0.0.1:8804/'), ('CSR', 'http://127.0.0.1:8805/')]
try:
    for _, url in SAJTOVI:
        cekaj(url)
    time.sleep(0.5)
    pre_bota = broj_ispisa(ssr_log)
    for mod, ime in (('static', 'rezimi_build_static.log'), ('server', 'rezimi_build_server.log')):
        log = open(os.path.join(DEMO, 'logs', ime), encoding='utf-8', errors='replace').read()
        say(f'jaspr build, mode {mod}: „✓ [SERVER] build ostrva“ {log.count("✓ [SERVER] build ostrva")}x')
    say('SSG i CSR: fajlove iz build_ssg i build_csr služi Python (http.server), bez Dart procesa; '
        'SSR: build_ssr/app')
    say(f'API u 10:05: {urllib.request.urlopen("http://127.0.0.1:8802/api/jelovnik").read().decode()}'.rstrip())
    say(f'--- bot za pregled linka: GET /, User-Agent „{BOT}“, bez JavaScript-a')
    for ime, url in SAJTOVI:
        html = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': BOT})).read()
        nalazi = ', '.join(f'„{j}“: {"ima" if j.encode() in html else "nema"}' for j in JELA)
        say(f'{ime}: {len(html)} B, {nalazi}')
    time.sleep(0.5)
    na_serveru = broj_ispisa(ssr_log)
    say(f'SSR server, zahtev bota: „build ostrva“ {na_serveru - pre_bota}x')
    for ime, url in SAJTOVI:
        for gost in (1, 2):
            chrome = Chrome(PROFILE)
            konzola = []
            chrome.handlers['Runtime.consoleAPICalled'] = (
                lambda p: konzola.append(' '.join(str(a.get('value', '')) for a in p['args'])))
            chrome.call('Page.enable')
            chrome.call('Runtime.enable')
            chrome.send('Page.navigate', url=url)
            chrome.drain(3)
            tekst = chrome.js("document.querySelector('ul') ? document.querySelector('ul').innerText : ''")
            nalazi = ', '.join(f'„{j}“: {"ima" if j in tekst else "nema"}' for j in JELA)
            ostrvo = '' if ime == 'CSR' else f'; konzola: „build ostrva“ {sum(1 for k in konzola if k == "build ostrva")}x'
            if gost == 1:
                say(f'--- gost u pregledaču ({ime}), {chrome.version}, headless, nov profil za svakog gosta')
            say(f'{ime}, gost {gost}: posle JavaScript-a {nalazi}{ostrvo}')
            chrome.close()
    time.sleep(0.5)
    say(f'SSR server, zahtevi dva gosta: „build ostrva“ {broj_ispisa(ssr_log) - na_serveru}x')
finally:
    ssr.terminate()
    api.terminate()
    os.system('pkill -f remote-debugging-port=9341')
