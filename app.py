"""Painel estático com sondas HTTP para um ambiente de laboratório."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from os import environ

PANEL = """<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Painel Linux</title><main><h1>Painel Linux</h1>
<p>Serviço de demonstração em execução.</p>
<a href="/healthz">Consultar sonda de saúde</a></main></html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        content = {"/": ("text/html; charset=utf-8", PANEL),
                   "/healthz": ("application/json", '{"status":"ok"}')}.get(self.path)
        if not content:
            self.send_error(404)
            return
        media, body = content
        self.send_response(200)
        self.send_header("Content-Type", media)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body.encode())


if __name__ == "__main__":
    bind = "0.0.0.0" if environ.get("LAB_CONTAINER") == "1" else "127.0.0.1"
    ThreadingHTTPServer((bind, 8000), Handler).serve_forever()
