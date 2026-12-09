import functools, http.server, os, subprocess, sys, threading, time

DEMO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
WEB = os.path.join(DEMO, 'build_wasm')
SEEN = []


class Logging(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        path = self.path.split('?')[0]
        SEEN.append((path, self.headers.get('User-Agent', '')))
        if not os.path.exists(os.path.join(WEB, path.lstrip('/'))) or path == '/':
            self.path = '/index.html'
        super().do_GET()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


server = http.server.ThreadingHTTPServer(('127.0.0.1', 8813), functools.partial(Logging, directory=WEB))
threading.Thread(target=server.serve_forever, daemon=True).start()
command = sys.argv[1:]
process = subprocess.Popen(command + ['http://127.0.0.1:8813/jelovnik'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
time.sleep(int(os.environ.get("CEKAJ", "15")))
process.terminate()
try:
    output = process.communicate(timeout=10)[0]
except subprocess.TimeoutExpired:
    process.kill()
    output = process.communicate()[0]
if not SEEN:
    print('nijedan zahtev; izlaz pregledača:', output[-600:])
agents = sorted({ua for _, ua in SEEN})
for ua in agents:
    print('User-Agent:', ua)
for path, _ in SEEN:
    if any(k in path for k in ('main.dart', 'canvaskit', 'skwasm', 'jelovnik')):
        print('   ', path)
server.shutdown()
