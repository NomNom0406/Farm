#!/usr/bin/env python3
"""
Proxy cục bộ để exploit_ui.html gọi qua, né CORS.
Chạy: python proxy.py
Lắng nghe tại http://127.0.0.1:8899
"""

import json
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

LISTEN_HOST = "127.0.0.1"
LISTEN_PORT = 8899
REQUEST_TIMEOUT = 15


class ProxyHandler(BaseHTTPRequestHandler):
    def _send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")

    def do_OPTIONS(self):
        self.send_response(204)
        self._send_cors_headers()
        self.end_headers()

    def do_POST(self):
        if self.path != "/proxy":
            self.send_response(404)
            self._send_cors_headers()
            self.end_headers()
            return

        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw)
        except Exception as e:
            self._reply_json(400, {"error": f"invalid json: {e}"})
            return

        target_url = payload.get("url")
        method = (payload.get("method") or "GET").upper()
        headers = payload.get("headers") or {}
        body = payload.get("body")

        if not target_url:
            self._reply_json(400, {"error": "missing url"})
            return

        data = None
        if body is not None:
            data = body.encode("utf-8") if isinstance(body, str) else body

        req = urllib.request.Request(target_url, data=data, method=method)
        for k, v in headers.items():
            req.add_header(k, v)

        set_cookie_list = []
        try:
            with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
                status = resp.status
                text = resp.read().decode("utf-8", errors="replace")
                set_cookie_list = resp.headers.get_all("Set-Cookie") or []
        except urllib.error.HTTPError as e:
            status = e.code
            text = e.read().decode("utf-8", errors="replace")
            set_cookie_list = e.headers.get_all("Set-Cookie") or []
        except Exception as e:
            self._reply_json(502, {"error": f"request failed: {e}"})
            return

        self._reply_json(200, {"status": status, "body": text, "set_cookie": set_cookie_list})

    def do_GET(self):
        self.send_response(404)
        self._send_cors_headers()
        self.end_headers()

    def _reply_json(self, http_status, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(http_status)
        self._send_cors_headers()
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass  # tắt log rác ra console


def main():
    server = ThreadingHTTPServer((LISTEN_HOST, LISTEN_PORT), ProxyHandler)
    print(f"Proxy đang chạy tại http://{LISTEN_HOST}:{LISTEN_PORT}/proxy")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()