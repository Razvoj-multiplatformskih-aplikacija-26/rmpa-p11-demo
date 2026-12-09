import os, sys

from cdp import Chrome, serve_spa

DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PROFILE = sys.argv[1]
WALK = """(() => {
  const out = {elementi: 0, canvas: [], senke: [], tekstoviSaPastrmka: 0};
  const put = el => { const p = []; let e = el; while (e && e.nodeType === 1) { p.unshift(e.localName); e = e.parentNode && e.parentNode.host ? e.parentNode.host : e.parentElement; } return p.join(' > '); };
  const walk = root => {
    for (const el of root.querySelectorAll('*')) {
      out.elementi++;
      if (el.localName === 'canvas') out.canvas.push(put(el) + ' ' + el.width + '×' + el.height);
      if (el.shadowRoot) { out.senke.push(el.localName); walk(el.shadowRoot); }
    }
    for (const n of root.querySelectorAll('*')) for (const c of n.childNodes) if (c.nodeType === 3 && c.textContent.includes('Pastrmka')) out.tekstoviSaPastrmka++;
  };
  walk(document);
  return JSON.stringify(out);
})()"""


def say(line):
    print(line, flush=True)


serve_spa(os.path.join(DEMO, 'build_js'), 8810)
try:
    for ime, url in [('flutter', 'http://127.0.0.1:8810/jelovnik'), ('jaspr', 'http://127.0.0.1:8801/jelovnik')]:
        chrome = Chrome(PROFILE)
        chrome.call('Page.enable')
        chrome.send('Page.navigate', url=url)
        chrome.drain(6 if ime == 'flutter' else 2)
        say(f'{ime} · DOM sa senkama (shadow DOM): {chrome.js(WALK)}')
        chrome.close()
finally:
    os.system('pkill -f remote-debugging-port=9341')
