"""Local HTTP server: 127.0.0.1 only, standard library."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import analyze, demo
from .web import PAGE
PORT = 15580
class Handler(BaseHTTPRequestHandler):
    def _send(self, code, ctype, body):
        raw = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)
    def do_GET(self):
        if self.path == "/":
            self._send(200, "text/html", PAGE)
        elif self.path == "/api/health":
            self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1558", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, "application/json", json.dumps(demo()))
        else:
            self._send(404, "application/json", json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/assembly":
            self._send(404, "application/json", json.dumps({"error": "not found"})); return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
            self._send(200, "application/json", json.dumps(analyze(data)))
        except Exception as e:
            self._send(400, "application/json", json.dumps({"error": str(e)}))
    def log_message(self, *args):
        pass
def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)
def serve():
    print(f"ara1558 on http://127.0.0.1:{PORT}")
    make_server().serve_forever()
