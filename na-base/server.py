# Volantes na base. Rode: python3 na-base/server.py  e abra http://localhost:8769/na-base/   (serve a raiz do repo diy-wheel)
import http.server, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_GET(s):
        if s.path == '/': s.send_response(302); s.send_header('Location', '/na-base/'); s.end_headers(); return
        super().do_GET()
print('Visor em http://localhost:8769/na-base/'); http.server.ThreadingHTTPServer(('127.0.0.1', 8769), H).serve_forever()
