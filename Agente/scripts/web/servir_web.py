"""Servidor estático local para la web generada por Quartz.

Escucha solo en 127.0.0.1; `tailscale serve` lo expone a la red Tailscale.
Quartz genera URL sin extensión (/Humano/x -> Humano/x.html), así que se resuelven aquí.
Uso: python3 servir_web.py [carpeta_public] [puerto]
"""
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit

ROOT = os.path.realpath(sys.argv[1] if len(sys.argv) > 1 else
                        os.path.expanduser("~/.local/share/docsmd-web/quartz/public"))
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8484


class Handler(SimpleHTTPRequestHandler):
    def send_head(self):
        parts = urlsplit(self.path)
        rel = unquote(parts.path).lstrip("/")
        full = os.path.realpath(os.path.join(ROOT, rel))
        if not full.startswith(ROOT):
            self.send_error(403)
            return None
        if not os.path.exists(full) and os.path.isfile(full + ".html"):
            self.path = "/" + rel + ".html" + ("?" + parts.query if parts.query else "")
        elif not os.path.exists(full) and not os.path.isdir(full):
            page = os.path.join(ROOT, "404.html")
            if os.path.isfile(page):
                with open(page, "rb") as f:
                    body = f.read()
                self.send_response(404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return None
        return super().send_head()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", PORT), partial(Handler, directory=ROOT))
    print(f"Sirviendo {ROOT} en http://127.0.0.1:{PORT}", flush=True)
    server.serve_forever()
