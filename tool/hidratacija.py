import json, os, subprocess, sys, time, urllib.request

from cdp import Chrome

APP = os.path.abspath(sys.argv[1])
PROFILE = sys.argv[2]
PORT = 8801
SITE = f'http://127.0.0.1:{PORT}'


def say(line):
    print(line, flush=True)


def server():
    process = subprocess.Popen([os.path.join(APP, 'build/jaspr/app')], cwd=APP, env={**os.environ, 'PORT': str(PORT)},
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        try:
            urllib.request.urlopen(SITE + '/termini')
            return process
        except Exception:
            time.sleep(0.1)
    raise RuntimeError('server ne odgovara')


PRE_SKRIPTI = """
document.addEventListener('readystatechange', () => {
  if (document.readyState !== 'interactive') return;
  const ostrvo = document.querySelector('#ostrvo');
  window.__pre = {
    stanje: document.readyState,
    skripta_izvrsena: typeof window.__dartDeferredLibraryLoader !== 'undefined',
    div: ostrvo,
    select: ostrvo.querySelector('select'),
    dugme: ostrvo.querySelector('button'),
    h2: ostrvo.querySelector('h2'),
    li: [...ostrvo.querySelectorAll('#termini li')],
    svi: new Set(document.querySelectorAll('main *')),
  };
  window.__zapisi = [];
  const opis = (n) => n.nodeType === 3 ? (n.textContent.trim() ? '#text „' + n.textContent + '“' : '#text (razmak)')
    : n.nodeType === 8 ? '#comment' : n.nodeName.toLowerCase() + (n.id ? '#' + n.id : '');
  new MutationObserver((lista) => {
    for (const z of lista) {
      window.__zapisi.push({tip: z.type, cilj: opis(z.target), atribut: z.attributeName,
        dodato: [...z.addedNodes].map(opis), uklonjeno: [...z.removedNodes].map(opis)});
    }
  }).observe(document.querySelector('main'), {subtree: true, childList: true, characterData: true, attributes: true});
});
"""

POSLE = """(() => {
  const ostrvo = document.querySelector('#ostrvo');
  const p = window.__pre;
  const li = [...ostrvo.querySelectorAll('#termini li')];
  return {
    pre_hidratacije: {readyState: p.stanje, li: p.li.length},
    isti_cvorovi: {
      div: ostrvo === p.div,
      select: ostrvo.querySelector('select') === p.select,
      dugme: ostrvo.querySelector('button') === p.dugme,
      h2: ostrvo.querySelector('h2') === p.h2,
      li: `${li.filter((e, i) => e === p.li[i]).length} od ${li.length}`,
    },
    elementi_u_main: {pre: p.svi.size, posle: document.querySelectorAll('main *').length,
      novih: [...document.querySelectorAll('main *')].filter((e) => !p.svi.has(e)).length},
  };
})()"""


def slusaoci(chrome, izraz):
    objekat = chrome.call('Runtime.evaluate', expression=izraz)['result']['objectId']
    lista = chrome.call('DOMDebugger.getEventListeners', objectId=objekat)['listeners']
    return sorted(l['type'] for l in lista)


def merenje(chrome, zadrzi_js):
    held = []
    chrome.handlers['Fetch.requestPaused'] = lambda p: held.append(p['requestId'])
    chrome.call('Page.enable')
    chrome.call('Runtime.enable')
    chrome.call('DOM.enable')
    chrome.call('Page.addScriptToEvaluateOnNewDocument', source=PRE_SKRIPTI)
    if zadrzi_js:
        chrome.call('Fetch.enable', patterns=[{'urlPattern': '*main.client.dart.js*', 'requestStage': 'Request'}])
    chrome.send('Page.navigate', url=SITE + '/termini')
    chrome.drain(3)
    say(json.dumps(chrome.js(POSLE), ensure_ascii=False))
    say(f"slušaoci na <button>: {slusaoci(chrome, 'window.__pre.dugme')}")
    say(f"slušaoci na <select>: {slusaoci(chrome, 'window.__pre.select')}")
    zapisi = chrome.js('window.__zapisi')
    say(f'zapisa MutationObserver-a od readyState „interactive“: {len(zapisi)}')
    vrste = {}
    for z in zapisi:
        if z['tip'] == 'characterData':
            k = 'izmenjen tekst ili komentar'
        elif z.get('uklonjeno') and all(u == '#text (razmak)' for u in z['uklonjeno']):
            k = 'uklonjen prazan tekst čvor (razmak iz HTML-a)'
        elif z.get('uklonjeno'):
            k = 'element skinut (pa vraćen isti)'
        else:
            k = 'element vraćen na mesto'
        vrste[k] = vrste.get(k, 0) + 1
    say(f'po vrsti: {json.dumps(vrste, ensure_ascii=False)}')
    for z in zapisi:
        say('  ' + json.dumps({k: v for k, v in z.items() if v not in (None, [])}, ensure_ascii=False))
    if zadrzi_js:
        say(f'zadržan main.client.dart.js: {len(held)} zahtev')


proces = server()
try:
    chrome = Chrome(PROFILE)
    say(f'--- /termini, hidratacija ostrva · {chrome.version}, headless, nov profil')
    merenje(chrome, False)
    chrome.close()
    chrome = Chrome(PROFILE)
    say(f'--- kontrola: /termini, main.client.dart.js zadržan (bez hidratacije) · {chrome.version}')
    merenje(chrome, True)
    chrome.close()
finally:
    proces.terminate()
    os.system('pkill -f remote-debugging-port=9341')
