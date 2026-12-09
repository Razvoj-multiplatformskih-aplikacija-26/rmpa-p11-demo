import json, os, sys, urllib.request

from cdp import Chrome, serve_spa

DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.abspath(sys.argv[1])
PROFILE = sys.argv[2]
JASPR = 'http://127.0.0.1:8801'
FLUTTER = 'http://127.0.0.1:8810'
META = 4
DOM_JS = "({elementi: document.querySelectorAll('*').length, canvas: document.querySelectorAll('canvas').length, flutterView: document.querySelectorAll('flutter-view').length, tekstSadrziPastrmka: document.body.innerText.includes('Pastrmka')})"
FIND_JS = "window.find('Pastrmka')"


def say(line):
    print(line, flush=True)


def otvori(url, cekaj):
    chrome = Chrome(PROFILE)
    chrome.call('Page.enable')
    chrome.call('Runtime.enable')
    chrome.call('Network.enable')
    chrome.call('Target.setDiscoverTargets', discover=True)
    chrome.send('Page.navigate', url=url)
    chrome.drain(cekaj)
    return chrome


def adrese(chrome):
    return [p['url'].replace('http://127.0.0.1:', ':') for p in chrome.pages()]


def ukljuci_semantiku(chrome):
    chrome.js("document.querySelector('flt-semantics-placeholder').click()")
    chrome.drain(1.5)


def polozaj_flutter(url, tekst):
    chrome = otvori(url, 5)
    ukljuci_semantiku(chrome)
    rect = chrome.js(f"""(() => {{
      const svi = [...document.querySelectorAll('flt-semantics, a')].filter(e => e.textContent.trim() === '{tekst}' || e.getAttribute('aria-label') === '{tekst}');
      const el = svi.sort((a, b) => a.getBoundingClientRect().y - b.getBoundingClientRect().y)[0];
      if (!el) return null;
      const r = el.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2];
    }})()""")
    chrome.close()
    return rect


def polozaj_dom(chrome, tekst):
    return chrome.js(f"""(() => {{
      const el = [...document.querySelectorAll('a')].find(e => e.textContent.trim() === '{tekst}');
      const r = el.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2];
    }})()""")


def klikovi(ime, url, cekaj, polozaj):
    for opis, dugme, modifikator in [('Cmd+klik', 'left', META), ('srednji taster', 'middle', 0), ('običan klik', 'left', 0)]:
        chrome = otvori(url, cekaj)
        x, y = polozaj(chrome)
        pre = adrese(chrome)
        chrome.mouse(x, y, button=dugme, modifiers=modifikator)
        chrome.drain(2.5)
        say(f'{ime} · {opis} na „Deserti“: kartica pre {pre} → posle {adrese(chrome)}; tekuća adresa {chrome.js("location.pathname")}')
        chrome.close()


def html(url):
    body = urllib.request.urlopen(url).read()
    return body


def sirovo(ime, url):
    body = html(url)
    tekst = body.decode()
    say(f'{ime} · prvi HTML odgovor: {len(body)} B; „Pastrmka“ u njemu: {"da" if "Pastrmka" in tekst else "ne"}')
    return tekst


def posle_izvrsavanja(ime, url, cekaj, flutter):
    chrome = otvori(url, cekaj)
    bajtovi = {}
    for event in chrome.events:
        if event['method'] == 'Network.responseReceived':
            bajtovi.setdefault(event['params']['requestId'], [event['params']['response']['url'], 0])
        if event['method'] == 'Network.loadingFinished' and event['params']['requestId'] in bajtovi:
            bajtovi[event['params']['requestId']][1] = event['params']['encodedDataLength']
    ukupno = sum(b for _, b in bajtovi.values())
    say(f'{ime} · preuzeto do kraja učitavanja: {len(bajtovi)} odgovora, {ukupno} B')
    for adresa, b in sorted(bajtovi.values(), key=lambda v: -v[1])[:6]:
        say(f'    {b:>9} B  {adresa.replace("http://127.0.0.1:", ":")}')
    dom = chrome.js(DOM_JS)
    say(f'{ime} · DOM: {json.dumps(dom, ensure_ascii=False)}')
    chrome.shot(os.path.join(OUT, f'{ime}-ekran.png'))
    nadjeno = chrome.js(FIND_JS)
    say(f'{ime} · Ctrl+F (window.find("Pastrmka")): {nadjeno}')
    chrome.js('getSelection().removeAllRanges()')
    chrome.mouse(640, 400)
    chrome.key('a', 'KeyA', 65, modifiers=META, commands=['selectAll'])
    izbor = chrome.js('getSelection().toString()')
    say(f'{ime} · Cmd+A: izabrano {len(izbor)} znakova; „Pastrmka“ u izboru: {"da" if "Pastrmka" in izbor else "ne"}')
    stablo(chrome, ime, 'pre uključivanja' if flutter else 'stranica')
    tab(chrome, ime)
    if flutter:
        chrome.call('Page.reload')
        chrome.drain(cekaj)
        ukljuci_semantiku(chrome)
        stablo(chrome, ime, 'posle „Enable accessibility“')
        nadjeno = chrome.js(FIND_JS)
        say(f'{ime} · posle uključivanja, Ctrl+F (window.find("Pastrmka")): {nadjeno}')
        tab(chrome, ime + ' (semantika uključena)')
    chrome.close()


def stablo(chrome, ime, kada):
    chrome.call('Accessibility.enable')
    cvorovi = chrome.call('Accessibility.getFullAXTree')['nodes']
    vidljivi = [n for n in cvorovi if not n.get('ignored')]
    imena = [(n.get('role', {}).get('value'), n.get('name', {}).get('value', '')) for n in vidljivi]
    zanimljivi = [(r, i) for r, i in imena if i and r not in ('StaticText', 'InlineTextBox')]
    say(f'{ime} · stablo pristupačnosti ({kada}): {len(vidljivi)} čvorova koji se ne preskaču')
    for r, i in zanimljivi[:14]:
        say(f'    {r}: {i[:70]}')
    say(f'    čvor sa „Pastrmka“: {"da" if any("Pastrmka" in i for _, i in imena) else "ne"}')


def tab(chrome, ime):
    chrome.call('Runtime.evaluate', expression='document.activeElement && document.activeElement.blur()')
    koraci = []
    for _ in range(4):
        chrome.key('Tab', 'Tab', 9)
        chrome.drain(0.3)
        koraci.append(chrome.js("""(() => { const e = document.activeElement; if (!e) return 'ništa';
          const t = (e.getAttribute('aria-label') || e.textContent || '').trim().slice(0, 30);
          return e.tagName.toLowerCase() + (t ? ' „' + t + '“' : ''); })()"""))
    say(f'{ime} · Tab ×4: {" → ".join(koraci)}')


def sve():
    serve_spa(os.path.join(DEMO, 'build_js'), 8810)
    sirovo('jaspr', JASPR + '/jelovnik')
    sirovo('flutter', FLUTTER + '/jelovnik')
    klikovi('kontrola: Jaspr <a href>', JASPR + '/jelovnik', 1.5, lambda c: polozaj_dom(c, 'Deserti'))
    for ime, putanja in [('flutter dugme', '/jelovnik'), ('flutter Link', '/link/jelovnik')]:
        rect = polozaj_flutter(FLUTTER + putanja, 'Deserti')
        say(f'{ime}: položaj dugmeta iz semantike {rect}')
        klikovi(ime, FLUTTER + putanja, 5, lambda c, r=rect: r)
    posle_izvrsavanja('jaspr', JASPR + '/jelovnik', 2, False)
    posle_izvrsavanja('flutter', FLUTTER + '/jelovnik', 5, True)


if __name__ == '__main__':
    try:
        if len(sys.argv) > 3 and sys.argv[3] == 'link':
            serve_spa(os.path.join(DEMO, 'build_js'), 8810)
            rect = polozaj_flutter(FLUTTER + '/link/jelovnik', 'Deserti')
            say(f'flutter Link: položaj dugmeta iz semantike {rect}')
            klikovi('flutter Link', FLUTTER + '/link/jelovnik', 5, lambda c: rect)
            for ime, url, cekaj in [('jaspr', JASPR + '/jelovnik', 2), ('flutter', FLUTTER + '/jelovnik', 5), ('flutter SelectionArea', FLUTTER + '/link/jelovnik', 5)]:
                chrome = otvori(url, cekaj)
                chrome.mouse(640, 400)
                chrome.key('a', 'KeyA', 65, modifiers=META, commands=['selectAll'])
                izbor = chrome.js('getSelection().toString()')
                say(f'{ime} · Cmd+A: izabrano {len(izbor)} znakova; „Pastrmka“ u izboru: {"da" if "Pastrmka" in izbor else "ne"}')
                chrome.close()
        else:
            sve()
    finally:
        os.system('pkill -f remote-debugging-port=9341')
