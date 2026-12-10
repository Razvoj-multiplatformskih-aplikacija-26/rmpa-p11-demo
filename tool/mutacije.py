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


POSMATRAJ = """(() => {
  const ostrvo = document.querySelector('#ostrvo');
  window.__h2 = ostrvo.querySelector('h2');
  window.__li = [...ostrvo.querySelectorAll('#termini li')];
  window.__zapisi = [];
  const opis = (n) => n.nodeType === 3 ? '#text „' + n.textContent + '“' : n.nodeName.toLowerCase() + (n.id ? '#' + n.id : '');
  new MutationObserver((lista) => {
    for (const z of lista) {
      window.__zapisi.push({
        tip: z.type,
        cilj: opis(z.target),
        roditelj: z.target.parentNode ? opis(z.target.parentNode) : null,
        staro: z.oldValue,
        atribut: z.attributeName,
        dodato: [...z.addedNodes].map(opis),
        uklonjeno: [...z.removedNodes].map(opis),
      });
    }
  }).observe(ostrvo, {subtree: true, childList: true, characterData: true, characterDataOldValue: true,
                      attributes: true, attributeOldValue: true});
  return {h2: window.__h2.textContent, li: window.__li.length};
})()"""

IZBOR = """(() => { const s = document.querySelector('select'); s.value = '4';
  s.dispatchEvent(new Event('change', {bubbles: true})); })()"""

DUGME = """(() => { const r = document.querySelector('#ostrvo button').getBoundingClientRect();
  return [r.x + r.width / 2, r.y + r.height / 2]; })()"""

POSLE = """(() => {
  const ostrvo = document.querySelector('#ostrvo');
  const h2 = ostrvo.querySelector('h2');
  const li = [...ostrvo.querySelectorAll('#termini li')];
  return {
    h2: h2.textContent,
    h2_isti_element: h2 === window.__h2,
    li: li.length,
    li_isti_elementi: li.filter((e, i) => e === window.__li[i]).length,
    zapisi: window.__zapisi,
  };
})()"""


def merenje(chrome, zadrzi_js):
    held = []
    chrome.handlers['Fetch.requestPaused'] = lambda p: held.append(p['requestId'])
    chrome.call('Page.enable')
    chrome.call('Runtime.enable')
    if zadrzi_js:
        chrome.call('Fetch.enable', patterns=[{'urlPattern': '*main.client.dart.js*', 'requestStage': 'Request'}])
    chrome.send('Page.navigate', url=SITE + '/termini')
    chrome.drain(3)
    say(f'pre klika: {json.dumps(chrome.js(POSMATRAJ), ensure_ascii=False)}')
    chrome.js(IZBOR)
    x, y = chrome.js(DUGME)
    chrome.mouse(x, y)
    chrome.drain(1.5)
    rezultat = chrome.js(POSLE)
    zapisi = rezultat.pop('zapisi')
    say(f'posle izbora 4 i klika: {json.dumps(rezultat, ensure_ascii=False)}')
    say(f'zapisa MutationObserver-a: {len(zapisi)}')
    for z in zapisi:
        say('  ' + json.dumps({k: v for k, v in z.items() if v not in (None, [])}, ensure_ascii=False))
    if zadrzi_js:
        say(f'zadržan JavaScript ostrva: {len(held)} zahtev')


proces = server()
try:
    chrome = Chrome(PROFILE)
    say(f'--- /termini, dugme bez forme, posle hidratacije · {chrome.version}, headless, nov profil')
    merenje(chrome, False)
    chrome.close()
    chrome = Chrome(PROFILE)
    say(f'--- kontrola: /termini, JavaScript ostrva zadržan (pre hidratacije) · {chrome.version}')
    merenje(chrome, True)
    chrome.close()
finally:
    proces.terminate()
    os.system('pkill -f remote-debugging-port=9341')
