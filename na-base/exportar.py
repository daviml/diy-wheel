"""Tira do 3D da base (../../diy-dd/viewer/index.html) as peças usadas aqui e grava em modelos/: base.glb (parada), rotor.glb
(motor, disco e ímã do encoder, que giram com o volante), lotse.glb e medidas.json. Rodar de novo só se o 3D da base mudar.

Uso: python3 na-base/exportar.py  e abrir http://127.0.0.1:8771/ no navegador; a página avisa quando terminar e o script sai sozinho."""
import http.server, os, threading
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.normpath(os.path.join(AQUI, '..', '..', 'diy-dd', 'viewer')); OUT = os.path.join(AQUI, 'modelos')
NOMES = ('base.glb', 'rotor.glb', 'lotse.glb', 'medidas.json'); feitos = set()
EXTRA = '''
    window.montar = montar;
    window.__exporta = async () => {
      const { GLTFExporter } = await import('three/addons/exporters/GLTFExporter.js'); const g = G(), ex = new GLTFExporter();
      const junta = (ids, dz = 0, pivo = false) => { const s = new THREE.Group(); for (const id of ids) { const p = parte(id).grupo, o = (pivo ? p.userData.pivo : p).clone(true); if (pivo) o.position.set(0, 0, dz); o.name = id; s.add(o); }
        s.traverse(o => { o.userData = {}; o.visible = true; }); return s; };
      const envia = (n, b) => fetch('/salva/' + n, { method: 'PUT', body: b });
      const glb = async (n, s) => envia(n, await ex.parseAsync(s, { binary: true, maxTextureSize: 512 }));
      await glb('base.glb', junta(['mesa', 'base', 'calco', 'mancais', 'caixa', 'ventoinha', 'ventTeto', 'eixo', 'encSensor', 'odesc', 'resistor', 'lm2596', 'grampos', 'fusos']));
      await glb('rotor.glb', junta(['motor', 'cubo', 'encGira'], 0, true));
      await glb('lotse.glb', junta(['volante'], -g.zMontVol, true));
      await envia('medidas.json', JSON.stringify({ yEixo: g.yEixo, zDisco: g.zFaceCubo, zFaceMotor: g.zFaceMotor, zTrasMotor: g.zTrasMotor, rMotor: g.rMotor, imaAlt: P.enc.suporteEsp, imaDiam: P.enc.suporteDiam,
        discoDiam: P.cubo.diametro, circuloMotor: P.motor.circulo70, lotse: { circulo: P.volante.furacao, chapa: P.volante.chapaEsp, diametro: P.volante.diametro } }));
      document.title = 'EXPORTADO'; };
    setTimeout(() => window.__exporta().catch(e => { document.title = 'ERRO ' + e.message; console.error(e); }), 1500);
'''
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=BASE, **k)
    def log_message(s, *a): pass
    def do_GET(s):
        if s.path.split('?')[0] not in ('/', '/index.html'): return super().do_GET()
        t = open(os.path.join(BASE, 'index.html'), encoding='utf-8').read(); alvo = '    window.montar = montar;\n'; assert t.count(alvo) == 1
        b = t.replace(alvo, EXTRA).encode(); s.send_response(200); s.send_header('Content-Type', 'text/html; charset=utf-8'); s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_PUT(s):
        n = os.path.basename(s.path)
        if n not in NOMES: return s.send_error(404)
        b = s.rfile.read(int(s.headers['Content-Length'])); open(os.path.join(OUT, n), 'wb').write(b); s.send_response(204); s.end_headers(); print(f'{n}: {len(b) / 1024:.0f} kB', flush=True); feitos.add(n)
        if feitos == set(NOMES): threading.Timer(0.5, s.server.shutdown).start()
os.makedirs(OUT, exist_ok=True); print('Abra http://127.0.0.1:8771/', flush=True); http.server.ThreadingHTTPServer(('127.0.0.1', 8771), H).serve_forever()
