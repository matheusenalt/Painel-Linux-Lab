import json
import unittest
from threading import Thread
from urllib.error import HTTPError
from urllib.request import urlopen

from app import Handler, ThreadingHTTPServer


class TestPanel(unittest.TestCase):
    def test_http_routes(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = Thread(target=server.serve_forever)
            thread.start()
            try:
                base = f"http://127.0.0.1:{server.server_port}"
                with urlopen(base + "/", timeout=2) as page:
                    self.assertIn("Painel Linux", page.read().decode())
                    self.assertEqual(page.headers["X-Content-Type-Options"], "nosniff")
                with urlopen(base + "/healthz", timeout=2) as probe:
                    self.assertEqual(json.load(probe), {"status": "ok"})
                with self.assertRaises(HTTPError) as error:
                    urlopen(base + "/outro", timeout=2)
                self.assertEqual(error.exception.code, 404)
            finally:
                server.shutdown()
                thread.join()
