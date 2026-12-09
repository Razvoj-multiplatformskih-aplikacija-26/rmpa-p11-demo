import base64, functools, http.server, json, os, shutil, subprocess, threading, time, urllib.request

import websocket

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


class _SpaHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_head(self):
        path = self.translate_path(self.path.split('?')[0])
        if not os.path.exists(path):
            self.path = '/index.html'
        return super().send_head()


def serve_spa(directory, port):
    handler = functools.partial(_SpaHandler, directory=directory)
    server = http.server.ThreadingHTTPServer(('127.0.0.1', port), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


class Chrome:
    def __init__(self, profile, port=9341, width=1280, height=800):
        self.profile = profile
        shutil.rmtree(profile, ignore_errors=True)
        self.process = subprocess.Popen([
            CHROME, '--headless=new', f'--remote-debugging-port={port}', f'--user-data-dir={profile}',
            f'--window-size={width},{height}', '--no-first-run', '--no-default-browser-check', 'about:blank',
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                targets = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list'))
                page = next(t for t in targets if t['type'] == 'page')
                break
            except Exception:
                time.sleep(0.1)
        self.version = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/version'))['Browser']
        self.ws = websocket.create_connection(page['webSocketDebuggerUrl'], suppress_origin=True)
        self.counter = 0
        self.events = []
        self.handlers = {}

    def _dispatch(self, message):
        if 'method' in message:
            self.events.append(message)
            handler = self.handlers.get(message['method'])
            if handler:
                handler(message['params'])

    def call(self, method, **params):
        self.counter += 1
        my_id = self.counter
        self.ws.send(json.dumps({'id': my_id, 'method': method, 'params': params}))
        while True:
            message = json.loads(self.ws.recv())
            if message.get('id') == my_id:
                if 'error' in message:
                    raise RuntimeError(f'{method}: {message["error"]}')
                return message.get('result', {})
            self._dispatch(message)

    def send(self, method, **params):
        self.counter += 1
        self.ws.send(json.dumps({'id': self.counter, 'method': method, 'params': params}))

    def drain(self, seconds):
        self.ws.settimeout(0.1)
        end = time.time() + seconds
        while time.time() < end:
            try:
                message = json.loads(self.ws.recv())
                self._dispatch(message)
            except websocket.WebSocketTimeoutException:
                pass
        self.ws.settimeout(None)

    def js(self, expression):
        result = self.call('Runtime.evaluate', expression=expression, awaitPromise=True, returnByValue=True)
        if 'exceptionDetails' in result:
            raise RuntimeError(result['exceptionDetails'].get('text'))
        return result.get('result', {}).get('value')

    def mouse(self, x, y, button='left', modifiers=0):
        self.call('Input.dispatchMouseEvent', type='mouseMoved', x=x, y=y, modifiers=modifiers)
        for kind in ('mousePressed', 'mouseReleased'):
            self.call('Input.dispatchMouseEvent', type=kind, x=x, y=y, button=button, clickCount=1,
                      modifiers=modifiers)

    def key(self, key, code, key_code, modifiers=0, text=None, commands=None):
        down = dict(type='keyDown', key=key, code=code, windowsVirtualKeyCode=key_code, modifiers=modifiers)
        if text:
            down['text'] = text
        if commands:
            down['commands'] = commands
        self.call('Input.dispatchKeyEvent', **down)
        self.call('Input.dispatchKeyEvent', type='keyUp', key=key, code=code, windowsVirtualKeyCode=key_code,
                  modifiers=modifiers)

    def shot(self, path):
        data = self.call('Page.captureScreenshot', format='png')['data']
        open(path, 'wb').write(base64.b64decode(data))

    def pages(self):
        return [t for t in self.call('Target.getTargets')['targetInfos'] if t['type'] == 'page']

    def close(self):
        self.ws.close()
        self.process.terminate()
        self.process.wait()
        shutil.rmtree(self.profile, ignore_errors=True)
