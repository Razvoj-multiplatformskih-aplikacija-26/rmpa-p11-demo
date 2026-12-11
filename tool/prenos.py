import os, sys

from cdp import Chrome, serve_spa

DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PROFILE = sys.argv[1]
STRANICE = [('jaspr', 'http://127.0.0.1:8801/jelovnik', 4), ('flutter', 'http://127.0.0.1:8810/jelovnik', 8)]


def izmeri(ime, url, cekaj):
    chrome = Chrome(PROFILE)
    chrome.call('Network.enable')
    chrome.call('Network.setCacheDisabled', cacheDisabled=True)
    chrome.send('Page.navigate', url=url)
    chrome.drain(cekaj)
    odgovori = {}
    for event in chrome.events:
        p = event.get('params', {})
        if event['method'] == 'Network.responseReceived':
            kodiranje = {k.lower(): v for k, v in p['response']['headers'].items()}.get('content-encoding', '-')
            odgovori.setdefault(p['requestId'], {'url': p['response']['url'], 'kod': kodiranje, 'preneto': 0, 'telo': 0})
        if event['method'] == 'Network.dataReceived' and p['requestId'] in odgovori:
            odgovori[p['requestId']]['telo'] += p['dataLength']
        if event['method'] == 'Network.loadingFinished' and p['requestId'] in odgovori:
            odgovori[p['requestId']]['preneto'] = p['encodedDataLength']
    chrome.close()
    preneto = sum(o['preneto'] for o in odgovori.values())
    telo = sum(o['telo'] for o in odgovori.values())
    print(f'{ime} · {len(odgovori)} odgovora · preneto {preneto} B · raspakovano {telo} B', flush=True)
    for o in sorted(odgovori.values(), key=lambda v: -v['telo']):
        print(f'    {o["telo"]:>9} B raspakovano  {o["preneto"]:>9} B preneto  {o["kod"]:>5}  '
              f'{o["url"].replace("http://127.0.0.1:", ":")}', flush=True)


if __name__ == '__main__':
    serve_spa(os.path.join(DEMO, 'build_js'), 8810)
    for ime, url, cekaj in STRANICE:
        izmeri(ime, url, cekaj)
