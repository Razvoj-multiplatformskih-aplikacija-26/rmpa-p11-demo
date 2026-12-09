import os, sys

from cdp import Chrome, serve_spa

DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
PROFILE = sys.argv[1]
URL = 'http://127.0.0.1:8811/jelovnik'
PROBE = 'WebAssembly.validate(new Uint8Array([0,97,115,109,1,0,0,0,1,5,1,95,1,120,0]))'
RESURSI = "JSON.stringify(performance.getEntriesByType('resource').map(e => e.name.split('/').slice(3).join('/')).filter(n => /main\\.dart|canvaskit|skwasm/.test(n)))"
TEKST = 'JSON.stringify({engine: navigator.userAgent.match(/(Chrome|Firefox)\\/[0-9.]+/)[0], cilj: (_flutter.buildConfig.builds || []).map(b => b.compileTarget + "/" + b.renderer)})'


def say(line):
    print(line, flush=True)


def chrome():
    browser = Chrome(PROFILE)
    browser.call('Page.enable')
    browser.send('Page.navigate', url=URL)
    browser.drain(6)
    say(f'{browser.version}: WasmGC probni modul {browser.js(PROBE)}')
    say(f'    _flutter.buildConfig: {browser.js(TEKST)}')
    say(f'    učitano: {browser.js(RESURSI)}')
    browser.close()


serve_spa(os.path.join(DEMO, 'build_wasm'), 8811)
serve_spa(os.path.join(DEMO, 'build_wasm_bez_blink'), 8812)
try:
    chrome()
    browser = Chrome(PROFILE)
    browser.call('Page.enable')
    browser.call('Runtime.enable')
    browser.send('Page.navigate', url='http://127.0.0.1:8812/jelovnik')
    browser.drain(6)
    say('isti build, config: {wasmAllowList: {blink: false}, verboseBuildSelection: true}:')
    for event in browser.events:
        if event['method'] == 'Runtime.consoleAPICalled':
            say('    konzola: ' + ' '.join(str(a.get('value', '')) for a in event['params']['args']))
    say(f'    učitano: {browser.js(RESURSI)}')
    browser.close()
finally:
    os.system('pkill -f remote-debugging-port=9341')
