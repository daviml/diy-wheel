# Visor dos 3 volantes. Rode: python3 comparativo-volantes/visor/server.py  e abra http://localhost:8767 (vai para /visor/)
# Serve a pasta comparativo-volantes inteira (o visor lê ../audi-dtm/files) e aceita PUT em
# /visor/modelos/<nome>.glb, usado para receber uma nova exportação do viewer do AMR (ver README).
import http.server, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def end_headers(s):
        s.send_header('Access-Control-Allow-Origin', '*'); s.send_header('Access-Control-Allow-Methods', 'GET, PUT, OPTIONS')
        s.send_header('Access-Control-Allow-Headers', '*'); s.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_GET(s):
        if s.path == '/': s.send_response(302); s.send_header('Location', '/visor/'); s.end_headers(); return
        super().do_GET()
    def do_OPTIONS(s): s.send_response(204); s.end_headers()
    def do_PUT(s):
        name = os.path.basename(s.path)
        if not (s.path.startswith('/visor/modelos/') and name.endswith('.glb')): s.send_response(400); s.end_headers(); return
        data = s.rfile.read(int(s.headers['Content-Length']))
        open(os.path.join(ROOT, 'visor', 'modelos', name), 'wb').write(data)
        s.send_response(200); s.end_headers(); s.wfile.write(b'ok')
print('Visor em http://localhost:8767/visor/')
http.server.ThreadingHTTPServer(('127.0.0.1', 8767), H).serve_forever()
