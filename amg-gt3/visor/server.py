# Visor do AMG GT3. Rode: python3 amg-gt3/visor/server.py  e abra http://localhost:8768/amg-gt3/visor/
# Serve a raiz do repo diy-wheel (o visor lê amg-gt3/malha e amg-gt3/modelos).
import http.server, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def end_headers(s): s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_GET(s):
        if s.path == '/': s.send_response(302); s.send_header('Location', '/amg-gt3/visor/'); s.end_headers(); return
        super().do_GET()
print('Visor em http://localhost:8768/amg-gt3/visor/')
http.server.ThreadingHTTPServer(('127.0.0.1', 8768), H).serve_forever()
