import http.server, os, sys

PODACI = os.path.abspath(sys.argv[1])
PORT = 8802


class Api(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = open(PODACI, 'rb').read()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


http.server.ThreadingHTTPServer(('127.0.0.1', PORT), Api).serve_forever()
