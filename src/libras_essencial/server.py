"""Servidor local do ARA 158 (só 127.0.0.1, só biblioteca padrão)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import buscar, demo, soletrar
from .web import pagina

PORTA = 1580


def _handler():
    class H(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _json(self, obj, status=200):
            corpo = json.dumps(obj, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def do_GET(self):
            if self.path == "/api/health":
                self._json({"ok": True, "agente": "ara158", "porta": PORTA})
            elif self.path == "/api/demo":
                self._json(demo())
            elif self.path in ("/", "/index.html"):
                corpo = pagina().encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(corpo)))
                self.end_headers()
                self.wfile.write(corpo)
            else:
                self._json({"erro": "rota não encontrada"}, 404)

        def do_POST(self):
            try:
                dados = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            except (ValueError, TypeError):
                return self._json({"erro": "JSON inválido"}, 400)
            if self.path == "/api/buscar":
                self._json({"resultados": buscar(str(dados.get("termo", "")))})
            elif self.path == "/api/soletrar":
                self._json({"letras": soletrar(str(dados.get("palavra", "")))})
            else:
                self._json({"erro": "rota não encontrada"}, 404)

    return H


def criar_servidor(porta: int = PORTA) -> ThreadingHTTPServer:
    return ThreadingHTTPServer(("127.0.0.1", porta), _handler())


def serve(porta: int = PORTA) -> None:
    servidor = criar_servidor(porta)
    print(f"ARA 158 · Libras Essencial em http://127.0.0.1:{porta} (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
