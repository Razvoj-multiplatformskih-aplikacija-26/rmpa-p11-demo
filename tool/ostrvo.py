import json, os, sys, time

from cdp import Chrome

SITE = 'http://127.0.0.1:8801'
OUT = os.path.abspath(sys.argv[1])
PROFILE = sys.argv[2]


def say(line):
    print(line, flush=True)


def stanje(chrome):
    return chrome.js("""({
      naslov: document.querySelector('#ostrvo h2').textContent,
      termini: [...document.querySelectorAll('#termini li')].length,
      izbor: document.querySelector('select').value,
      adresa: location.pathname + location.search,
    })""")


def izaberi(chrome, n):
    chrome.js(f"(() => {{ const s = document.querySelector('select'); s.value = '{n}'; s.dispatchEvent(new Event('change', {{bubbles: true}})); }})()")


def dugme(chrome):
    return chrome.js("""(() => { const r = document.querySelector('#ostrvo button').getBoundingClientRect();
      return [r.x + r.width / 2, r.y + r.height / 2]; })()""")


def merenje(putanja, ime):
    chrome = Chrome(PROFILE)
    say(f'--- {putanja} · {chrome.version}, headless, nov profil')
    held = []
    chrome.handlers['Fetch.requestPaused'] = lambda p: held.append(p['requestId'])
    chrome.call('Page.enable')
    chrome.call('Runtime.enable')
    chrome.call('Fetch.enable', patterns=[{'urlPattern': '*main.client.dart.js*', 'requestStage': 'Request'}])
    start = time.time()
    chrome.send('Page.navigate', url=SITE + putanja)
    chrome.drain(2)
    say(f'zadržan JavaScript ostrva: {len(held)} zahtev (main.client.dart.js)')
    say(f'pre klika: {json.dumps(stanje(chrome), ensure_ascii=False)}')
    izaberi(chrome, 4)
    x, y = dugme(chrome)
    chrome.mouse(x, y)
    chrome.drain(2)
    say(f'posle izbora 4 i klika, JavaScript i dalje zadržan: {json.dumps(stanje(chrome), ensure_ascii=False)}')
    chrome.shot(os.path.join(OUT, f'{ime}-1-pre-hidratacije.png'))
    for request_id in held:
        try:
            chrome.call('Fetch.continueRequest', requestId=request_id)
        except RuntimeError:
            say('zadržan zahtev više ne postoji: stranica je u međuvremenu zamenjena novom')
    chrome.call('Fetch.disable')
    chrome.drain(3)
    say(f'JavaScript pušten, 3 s kasnije: {json.dumps(stanje(chrome), ensure_ascii=False)}')
    chrome.shot(os.path.join(OUT, f'{ime}-2-posle-hidratacije.png'))
    x, y = dugme(chrome)
    chrome.mouse(x, y)
    chrome.drain(1.5)
    say(f'klik posle hidratacije, bez novog izbora: {json.dumps(stanje(chrome), ensure_ascii=False)}')
    izaberi(chrome, 6)
    x, y = dugme(chrome)
    chrome.mouse(x, y)
    chrome.drain(1.5)
    say(f'izbor 6 i klik posle hidratacije: {json.dumps(stanje(chrome), ensure_ascii=False)}')
    chrome.shot(os.path.join(OUT, f'{ime}-3-klik-posle-hidratacije.png'))
    chrome.close()


try:
    merenje('/termini', 'ostrvo-dugme')
    merenje('/termini-forma', 'ostrvo-forma')
finally:
    os.system('pkill -f remote-debugging-port=9341')
