"""Peças novas do AMG GT3 (chapa, punhos, cubo, parafusos do cubo) e arquivos de corte, no referencial da montagem
do autor (o mesmo de amg-gt3/malha/amg.bin: X = direita, Y = cima, Z = para o piloto, mm).

Rode:  ~/.venvs/cad/bin/python amg-gt3/gerar.py

09/12/2026 — cubo original (Hub v1 + placa traseira + 4 × M5 × 70) sai; a chapa vai direto no cubo curto do Vectra
(Lowv 01: Ø82 × 54, frente 6 × M5 em Ø64, base 6 × Ø70).
09/12/2026 (noite) — chapa de 4 mm, lisa (sem o chanfro fresado do autor), feita a partir do DXF do autor:
- modelos/chapa.stl e cortar/chapa_4mm.dxf (+ gabarito PDF 1:1): contorno e recortes dos dedos do autor;
  6 × Ø5,5 em Ø70 (parafusos do motor; até 28/12/2026 eram Ø64, do cubo); 4 × Ø4,5 escareados (2 M4 de cada borboleta, na vertical, a 16 mm);
  10 × Ø16,3 (botão de metal de 16 mm, botao.py; o autor: Ø13,6); 6 × Ø6 dos punhos — os 4 dos cantos do autor e 2 NOVOS no
  meio da pegada, onde os punhos têm furo e a chapa do autor não tinha. Os 2 Ø6 do autor que ficavam tapados pelos
  punhos, sem parafuso, foram fechados.
- punhos (modelos/punhos/ na posição de montagem, imprimir/ já na posição de imprimir em Z = 0, com o lábio na mesa e a
  curva externa para cima): os 4 STL do autor com o lábio rebaixado. Os lábios do autor somam 5,82 mm: fechavam um no
  outro antes de apertar a chapa (4,5 no autor, 4 aqui). Agora cada lábio tem 1,90 mm: os punhos apertam a chapa de
  4 mm e sobra 0,2 mm entre os lábios.
- cortar/pa_3mm.dxf (+ gabarito): pá 488 do autor com o lado curto trocado pelo espelho do longo (28/12/2026): 101 mm, 2 iguais.
- 28/12/2026: o cubo do Vectra saiu. O volante vai em 6 espaçadores sextavados M5 × 50 (espacadores.stl), rosqueados nos parafusos do motor, e os 6 furos
  da chapa passaram de Ø64 (cubo) para Ø70 (motor). cubo_vectra.stl e cubo_capa.stl continuam sendo gerados só como guardado.
"""
import json, os, sys
import numpy as np, trimesh, shapely, ezdxf
from ezdxf import path as dxfpath
from shapely import affinity
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
import manifold3d as mf
import botao as BT

AQUI = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(AQUI, 'malha')
ORIG = os.path.join(AQUI, 'originais')
OUT = os.path.join(AQUI, 'modelos'); os.makedirs(OUT, exist_ok=True)
OUT_P = os.path.join(OUT, 'punhos'); os.makedirs(OUT_P, exist_ok=True)
IMP = os.path.join(AQUI, 'imprimir'); os.makedirs(IMP, exist_ok=True)
CORTE = os.path.join(AQUI, 'cortar'); os.makedirs(CORTE, exist_ok=True)

meta = json.load(open(os.path.join(MOD, 'amg.json'))); BIN = open(os.path.join(MOD, 'amg.bin'), 'rb').read()
def malha(i):
    p = meta[i]
    P = np.frombuffer(BIN, np.float32, p['p'][1], p['p'][0]).reshape(-1, 3)
    I = np.frombuffer(BIN, np.uint32, p['i'][1], p['i'][0]).reshape(-1, 3)
    return trimesh.Trimesh(P, I, process=False)

# ───────────────────────── decisões (mude aqui) ─────────────────────────
ESP = 4.0                                  # espessura da chapa (o autor: 4,5)
C = np.array([-151.10, -16.76])            # centro do cubo na chapa (centro dos 4 furos do cubo antigo, Ø70)
Z_TRAS = 2.104; Z_FRENTE = Z_TRAS + ESP    # a face de trás fica onde estava (cubo e borboletas encostam nela)
FURACAO_VOL, FURACAO_BASE = 64.0, 70.0     # cubo do Vectra: lado do volante / lado da base
CIRCULO = 70.0                             # furos da chapa = círculo dos parafusos do motor (medido pelo Davi em 28/12/2026)
ESPAC_L, ESPAC_AF, PARAF_L = 50.0, 8.0, 12.0   # espaçador sextavado M5 fêmea-fêmea com rosca passante; parafuso da frente M5 × 12
ANG = [np.radians(90 + 60 * k) for k in range(6)]          # um furo às 12h (como no Lotse/diy-dd)
ANG_BASE = [a + np.radians(30) for a in ANG]               # A MEDIR: defasagem dos 6 × 70 da base
FURO_M5 = 5.5
CALCO_DY, FURO_M4, CAB_M4 = 8.0, 4.5, 8.2  # 2 M4 de cada borboleta na vertical, a ±8 (CALCO_DY do borboleta.py); boca do escareado de 90°
FURO_BOTAO = BT.FURO                       # botão de metal de 16 mm (botao.py); o autor: Ø13,6; até 29/12/2026: Ø12,3
# quanto cada botão anda (para fora, para cima) para a porca de 16 mm não bater na base da borboleta nem no punho
BOTAO_DESL = {(109.95, 64.87): (-.15, .13), (77.07, 38.81): (.03, 2.19), (83.48, 16.31): (-.28, 0), (78.21, -8.43): (1.39, -1.37), (68.29, -31.38): (0, 0)}
FURO_PUNHO = 6.0                           # M5 dos punhos (igual ao autor)
LABIO = 1.90                               # altura do lábio de cada punho a partir da face que assenta na chapa (autor: 2,90 e 2,92)
PA_CORDA = 15.5                            # igual ao borboleta.py: ligação lisa das duas metades da pá, do lado de fora
PA_ESP, PA_FURO = 3.0, 3.5                 # pá: alumínio de 3 mm, 2 × Ø3,5 escareados para M3 cabeça chata

# ---- cubo do Vectra real: Lowv 01 (fotos e medidas do anúncio, 09/12/2026) ----
DIAM, COMP = 82.0, 54.0
NUC_R = 39.0           # núcleo de alumínio; a capa vai de 39 a 41
ABERT_R = 28.5         # recorte da face (A MEDIR): círculo base
RESS_R, RESS_L = 25.0, 13.0   # ressaltos sob cada furo (parede dos M5): até r 25, 13 mm de largura
RASGO_R, RASGO_L = 34.0, 9.0  # rasgos entre furos: até r 34, 9 mm de largura
FACE_E = 8.0           # profundidade da rosca M5 na face (A MEDIR)
FUNDO_E = 8.0          # fundo do lado da base (A MEDIR)
FUNDO_FURO_R = 28.0    # furo do meio no fundo (lado da base)

def mf_de(tm): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))
def tm_de(m): g = m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts))
def cil(r, z0, z1, x=0, y=0, n=48): return mf.Manifold.cylinder(z1 - z0, r, r, n).translate((x, y, z0))
def secao(tm, z):
    s = tm.section([0, 0, 1], [0, 0, z])
    return unary_union(s.to_2D(to_2D=np.eye(4))[0].polygons_full) if s is not None else Polygon()
def furos_de(g, dmax=12.0):
    """Furos redondos pequenos de uma seção: (x, y, Ø)."""
    out = []
    for p in (g.geoms if hasattr(g, 'geoms') else [g]):
        for r in p.interiors:
            q = Polygon(r); d = 2 * np.sqrt(q.area / np.pi)
            if d < dmax: out.append((q.centroid.x, q.centroid.y, d))
    return out

# ───────────────────────── punhos ─────────────────────────
PUNHOS = {  # chave: (arquivo do autor, lado, frente?)
    'punho_dir_tras': ('Right Grip Back.stl', 'dir', False), 'punho_dir_frente': ('Right Grip Front.stl', 'dir', True),
    'punho_esq_tras': ('Left Grip Back.stl', 'esq', False), 'punho_esq_frente': ('Left Grip Front.stl', 'esq', True),
}
CANTOS = {'dir': [(-38.22, -89.47), (-16.42, 17.59)], 'esq': [(-263.89, -89.47), (-285.68, 17.59)]}   # Ø6 dos cantos na chapa do autor (baixo, cima)

def gera_punhos():
    """Rebaixa o lábio dos 4 punhos do autor e acha a posição de cada um na montagem (pelos furos dos cantos).
    Devolve {chave: dict(imp=sólido na posição do autor, mont=sólido na montagem, meio=(x, y) do furo do meio, ...)}."""
    R = {}
    for k, (arq, lado, frente) in PUNHOS.items():
        tm = trimesh.load(os.path.join(ORIG, arq)); tm.merge_vertices(); m = mf_de(tm)
        assert m.status() == mf.Error.NoError and m.volume() > 0, arq
        z0, z1 = tm.bounds[:, 2]; b = tm.bounds
        # assento = degrau onde a seção salta do lábio (≈ 1 750 mm²) para o corpo (≈ 5 300 mm²)
        zs = np.arange(z0 + 0.02, z1, 0.01)
        if frente:   # lábio em baixo (z0), assento acima dele
            za = next(z for z in zs if secao(tm, z).area > 4000); labio0 = za - z0; corte = za - LABIO
            caixa = mf.Manifold.cube((400, 400, corte - z0 + 1)).translate((b[0, 0] - 100, b[0, 1] - 100, z0 - 1))
        else:        # lábio em cima (z1), assento abaixo dele
            za = next(z for z in zs[::-1] if secao(tm, z).area > 4000); labio0 = z1 - za; corte = za + LABIO
            caixa = mf.Manifold.cube((400, 400, z1 - corte + 1)).translate((b[0, 0] - 100, b[0, 1] - 100, corte))
        zv = tm.vertices[:, 2]; zv = zv[np.abs(zv - za) < 0.03]; vals, cnt = np.unique(np.round(zv, 4), return_counts=True); za = float(vals[np.argmax(cnt)])   # cota exata da face de assento
        novo = m - caixa
        assert len(novo.decompose()) == 1 and novo.status() == mf.Error.NoError, k
        # furos Ø6 (M5): baixo, meio, cima → translação até os furos dos cantos da chapa
        f = sorted(furos_de(secao(tm, za - 1.5 if not frente else za + 1.5), 7.0), key=lambda q: q[1])
        assert len(f) == 3 and all(abs(q[2] - 6.0) < 0.05 for q in f), (k, f)
        (bx, by, _), (mx, my, _), (cx, cy, _) = f
        alvo = np.array(CANTOS[lado]); t = (alvo - np.array([(bx, by), (cx, cy)])).mean(axis=0)
        res = np.abs(np.array([(bx, by), (cx, cy)]) + t - alvo).max()
        assert res < 0.06, (k, res)
        tz = (Z_FRENTE if frente else Z_TRAS) - za                    # o assento encosta na face da chapa
        imp = novo if frente else novo.rotate([180, 0, 0])            # impressão: lábio na mesa (Z = 0) e curva externa + rebaixos para cima
        bi = tm_de(imp).bounds; imp = imp.translate((-(bi[0, 0] + bi[1, 0]) / 2, -(bi[0, 1] + bi[1, 1]) / 2, -bi[0, 2]))
        R[k] = dict(imp=imp, mont=novo.translate((t[0], t[1], tz)), meio=(mx + t[0], my + t[1]), cantos=[(bx + t[0], by + t[1]), (cx + t[0], cy + t[1])],
                    labio_autor=float(labio0), lado=lado, frente=frente, res=float(res), vol=novo.volume(), vol_autor=m.volume(), t=(t[0], t[1], tz))
    return R

# ───────────────────────── chapa ─────────────────────────
def dxf_autor():
    """Contorno, recortes e círculos do DXF do autor, já no referencial da malha (o DXF é a mesma chapa vista por trás: x trocado)."""
    ms = ezdxf.readfile(os.path.join(ORIG, 'Turn GT GT3 Front Plate.dxf')).modelspace()
    spl, circ = [], []
    for e in ms:
        if e.dxftype() == 'SPLINE':
            spl.append((e, np.array([(-p.x, p.y) for p in dxfpath.make_path(e).flattening(0.002)])))
        elif e.dxftype() == 'CIRCLE':
            c = e.ocs().to_wcs(e.dxf.center); circ.append((-c.x, c.y, 2 * e.dxf.radius))
    abertas = [s for s in spl if np.linalg.norm(s[1][0] - s[1][-1]) > 0.01]; fechadas = [s for s in spl if np.linalg.norm(s[1][0] - s[1][-1]) <= 0.01]
    assert len(abertas) == 2 and len(fechadas) == 4 and len(circ) == 24, (len(abertas), len(fechadas), len(circ))
    a, b = abertas
    assert np.linalg.norm(a[1][-1] - b[1][0]) < 0.01 and np.linalg.norm(b[1][-1] - a[1][0]) < 0.01
    fora = Polygon(np.vstack([a[1], b[1][1:-1]])); dedos = [Polygon(s[1]) for s in fechadas]
    return spl, fora, dedos, circ

def furos_chapa(punhos):
    """Lista de furos da chapa nova: (x, y, Ø, tipo)."""
    _, _, _, circ = dxf_autor()
    F = []
    for a in ANG: F.append((C[0] + CIRCULO / 2 * np.cos(a), C[1] + CIRCULO / 2 * np.sin(a), FURO_M5, 'motor'))
    ant = np.array([malha(k).bounds.mean(axis=0)[:2] for k in (52, 53, 54, 55)])          # M4 × 35 do autor: centros dos furos antigos
    for c in (ant[:2].mean(axis=0), ant[2:].mean(axis=0)):
        for s in (-1, 1): F.append((c[0], c[1] + s * CALCO_DY, FURO_M4, 'borboleta'))
    bot = [c for c in circ if abs(c[2] - 13.6) < 0.05]; assert len(bot) == 10
    for x, y, _ in bot:
        u, v = x - C[0], y - C[1]; k = min(BOTAO_DESL, key=lambda b: np.hypot(b[0] - abs(u), b[1] - v)); assert np.hypot(k[0] - abs(u), k[1] - v) < 0.1
        F.append((x + np.sign(u) * BOTAO_DESL[k][0], y + BOTAO_DESL[k][1], FURO_BOTAO, 'botao'))
    seis = [c for c in circ if abs(c[2] - 6.0) < 0.05]; assert len(seis) == 6
    cantos = [c for c in seis if min(np.hypot(c[0] - x, c[1] - y) for l in CANTOS.values() for x, y in l) < 0.05]
    assert len(cantos) == 4, 'os 4 Ø6 dos cantos'                                         # os outros 2 (tapados pelos punhos) não entram
    for x, y, _ in cantos: F.append((x, y, FURO_PUNHO, 'punho'))
    for lado in ('dir', 'esq'):
        tr, fr = punhos[f'punho_{lado}_tras']['meio'], punhos[f'punho_{lado}_frente']['meio']
        assert np.hypot(tr[0] - fr[0], tr[1] - fr[1]) < 0.05, (lado, tr, fr)             # frente e trás pedem o furo no mesmo lugar
        F.append(((tr[0] + fr[0]) / 2, (tr[1] + fr[1]) / 2, FURO_PUNHO, 'punho (novo)'))
    return F

def perfil_chapa(F):
    _, fora, dedos, _ = dxf_autor()
    q = Polygon(fora.exterior, [d.exterior for d in dedos])
    assert q.is_valid
    for x, y, d, _ in F: q = q.difference(Point(x, y).buffer(d / 2, 48))
    assert q.geom_type == 'Polygon' and len(q.interiors) == 4 + len(F), len(q.interiors)
    return q

def gera_chapa(F):
    q = perfil_chapa(F)
    cs = mf.CrossSection([np.asarray(q.exterior.coords[:-1])] + [np.asarray(i.coords[:-1]) for i in q.interiors], mf.FillRule.EvenOdd)
    s = mf.Manifold.extrude(cs, ESP).translate((0, 0, Z_TRAS))
    h = (CAB_M4 - FURO_M4) / 2                                   # escareado de 90° pela frente
    for x, y, d, tipo in F:
        if tipo == 'borboleta': s = s - mf.Manifold.cylinder(h + 0.01, FURO_M4 / 2, CAB_M4 / 2 + 0.01, 64).translate((x, y, Z_FRENTE - h))
    return s

def grava_dxf_chapa(F):
    """DXF de corte: curvas do autor (splines de verdade) + círculos novos. Origem no centro do cubo, visto pela FRENTE."""
    spl, _, _, _ = dxf_autor()
    doc = ezdxf.new('R2010'); doc.units = ezdxf.units.MM; doc.layers.add('CORTE', color=7); ms = doc.modelspace()
    for e, v in spl:
        cp = [(-p[0] - C[0], p[1] - C[1], 0) for p in e.control_points]
        if cp:
            s = ms.add_spline(dxfattribs={'layer': 'CORTE', 'degree': e.dxf.degree}); s.control_points = cp; s.knots = list(e.knots)
            if len(e.weights): s.weights = list(e.weights)
        else: ms.add_lwpolyline([(x - C[0], y - C[1]) for x, y in v], dxfattribs={'layer': 'CORTE'})
    for x, y, d, _ in F: ms.add_circle((x - C[0], y - C[1]), d / 2, dxfattribs={'layer': 'CORTE'})
    arq = os.path.join(CORTE, 'chapa_4mm.dxf'); doc.saveas(arq)
    return arq

def confere_dxf_chapa(arq, F, chapa_tm):
    """Relê o DXF gravado e compara com a seção do STL."""
    ms = ezdxf.readfile(arq).modelspace(); aneis = []; circ = []
    for e in ms:
        if e.dxftype() == 'SPLINE': aneis.append(np.array([(p.x, p.y) for p in dxfpath.make_path(e).flattening(0.002)]))
        elif e.dxftype() == 'CIRCLE': circ.append((e.dxf.center.x, e.dxf.center.y, 2 * e.dxf.radius))
    ab = [a for a in aneis if np.linalg.norm(a[0] - a[-1]) > 0.01]; fe = [a for a in aneis if np.linalg.norm(a[0] - a[-1]) <= 0.01]
    ext = Polygon(np.vstack([ab[0], ab[1][1:-1]])) if np.linalg.norm(ab[0][-1] - ab[1][0]) < 0.01 else Polygon(np.vstack([ab[0], ab[1][::-1][1:-1]]))
    q = Polygon(ext.exterior, [Polygon(a).exterior for a in fe])
    for x, y, d in circ: q = q.difference(Point(x, y).buffer(d / 2, 48))
    s = affinity.translate(secao(chapa_tm, Z_TRAS + 1.0), -C[0], -C[1])
    return len(circ), q.area, s.area, q.symmetric_difference(s).area

# ───────────────────────── pá (do STEP do autor) ─────────────────────────
def perfil_pa():
    """Contorno e furos da pá 488 espelhada (peça plana de 3 mm): a metade longa do autor e o espelho dela. As duas pás são iguais.
    28/12/2026: os furos saíam 1,75 mm fora (era lido o centro da face do furo, não o eixo)."""
    from build123d import import_step, GeomType
    p = import_step(os.path.join(ORIG, '488 Shifter Paddle Right.step'))
    face = max((f for f in p.faces() if f.geom_type == GeomType.PLANE), key=lambda f: f.area)      # face inteira (a outra tem o chanfro da borda)
    assert abs(abs(face.normal_at(face.center()).Z) - 1) < 1e-6
    trechos = []
    for e in face.outer_wire().edges():
        n = max(8, int(e.length / 0.02)); trechos.append(np.array([[v.X, v.Y] for v in (e.position_at(t) for t in np.linspace(0, 1, n + 1))]))
    anel = list(trechos.pop(0))
    while trechos:
        fim = anel[-1]; k, inv = min(((i, r) for i in range(len(trechos)) for r in (False, True)), key=lambda kr: np.linalg.norm((trechos[kr[0]][-1] if kr[1] else trechos[kr[0]][0]) - fim))
        t = trechos.pop(k); t = t[::-1] if inv else t
        assert np.linalg.norm(t[0] - fim) < 1e-3; anel.extend(t[1:])
    anel = np.array(anel[:-1])
    furos = sorted({(round(f.axis_of_rotation.position.X, 3), round(f.axis_of_rotation.position.Y, 3)) for f in p.faces() if f.geom_type == GeomType.CYLINDER and abs(f.radius - 1.75) < 0.01})
    assert len(furos) == 2 and abs(p.bounding_box().size.Z - PA_ESP) < 0.01
    q = Polygon(anel); (x0, y0, x1, y1), xm = q.bounds, (furos[0][0] + furos[1][0]) / 2; assert abs(furos[0][1] - furos[1][1]) < 1e-3
    longa = q.intersection(shapely.box(xm, y0 - 1, x1 + 1, y1 + 1) if x1 - xm > xm - x0 else shapely.box(x0 - 1, y0 - 1, xm, y1 + 1))
    q = longa.union(affinity.scale(longa, -1, 1, origin=(xm, 0))).buffer(1e-4)
    q = q.union(q.intersection(shapely.box(xm - 200, y0 + PA_CORDA, xm + 200, y1 + 1)).convex_hull); assert q.geom_type == 'Polygon' and not q.interiors
    anel = np.asarray(q.exterior.coords)[:-1]; o = anel.min(axis=0)
    return anel - o, [(x - o[0], y - o[1], PA_FURO) for x, y in furos]

def confere_pa(anel, furos):
    """Compara o DXF da pá com a pá do 3D (modelos/borboleta/pa_dir.stl, do borboleta.py): contorno e furos no mesmo lugar."""
    t = trimesh.load(os.path.join(OUT, 'borboleta', 'pa_dir.stl')); t.merge_vertices(); n = t.facets_normal[np.argmax(t.facets_area)]; n = n * np.sign(n[2])
    u = np.array([n[2], 0, -n[0]]); M = np.eye(4); M[0, :3], M[1, :3], M[2, :3] = [0, 1, 0], u, n; t.apply_transform(M)
    s = secao(t, t.bounds[0, 2] + 0.9); b = s.bounds; s = affinity.translate(s, -b[0], -b[1]); q = Polygon(anel)
    for x, y, d in furos: q = q.difference(Point(x, y).buffer(d / 2, 48))
    return s.symmetric_difference(q).area, min(Polygon(anel).exterior.distance(Point(x, y)) for x, y, _ in furos)

def grava_dxf_pa(anel, furos):
    doc = ezdxf.new('R2010'); doc.units = ezdxf.units.MM; doc.layers.add('CORTE', color=7); ms = doc.modelspace()
    ms.add_lwpolyline([tuple(p) for p in anel], close=True, dxfattribs={'layer': 'CORTE'})
    for x, y, d in furos: ms.add_circle((x, y), d / 2, dxfattribs={'layer': 'CORTE'})
    arq = os.path.join(CORTE, 'pa_3mm.dxf'); doc.saveas(arq); return arq

# ───────────────────────── gabaritos 1:1 em PDF ─────────────────────────
def gabaritos(q, F, anel_pa, furos_pa):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_pdf import PdfPages
    COR = {'motor': '#c0392b', 'borboleta': '#1f6fb2', 'botao': '#222222', 'punho': '#2e8b57', 'punho (novo)': '#2e8b57'}
    NOME = {'motor': 'Ø5,5', 'borboleta': 'Ø4,5 esc.', 'botao': 'Ø16,3', 'punho': 'Ø6', 'punho (novo)': 'Ø6 novo'}
    qc = affinity.translate(q, -C[0], -C[1])
    def pagina(pdf, W, H, x0, y0, titulo, desenha):
        fig = plt.figure(figsize=(W / 25.4, H / 25.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(x0, x0 + W); ax.set_ylim(y0, y0 + H); ax.axis('off')
        desenha(ax)
        rx, ry = x0 + 12, y0 + 10                                 # régua de conferência
        ax.plot([rx, rx + 100], [ry, ry], 'k', lw=0.4)
        for i in range(0, 101, 10): ax.plot([rx + i, rx + i], [ry, ry + (3 if i % 50 == 0 else 1.5)], 'k', lw=0.4)
        ax.text(rx + 102, ry, '100 mm — meça antes de usar (imprimir em 100 %, sem "ajustar à página")', fontsize=6, va='center')
        ax.text(x0 + 12, y0 + H - 10, titulo, fontsize=8, va='top')
        pdf.savefig(fig); plt.close(fig)
    def chapa(ax):
        ax.plot(*qc.exterior.xy, 'k', lw=0.35)
        for r in list(qc.interiors)[:4]: ax.plot(*r.xy, 'k', lw=0.35)
        for x, y, d, tipo in F:
            x, y = x - C[0], y - C[1]; c = COR[tipo]
            ax.add_patch(plt.Circle((x, y), d / 2, fill=False, ec=c, lw=0.35))
            ax.plot([x - 2, x + 2], [y, y], c, lw=0.25); ax.plot([x, x], [y - 2, y + 2], c, lw=0.25)
            ax.text(x, y - d / 2 - 1.2, NOME[tipo], fontsize=4.5, ha='center', va='top', color=c)
        ax.plot([-6, 6], [0, 0], 'k', lw=0.25); ax.plot([0, 0], [-6, 6], 'k', lw=0.25); ax.add_patch(plt.Circle((0, 0), CIRCULO / 2, fill=False, ec='#c0392b', lw=0.2, ls=':'))
    leg = f'AMG GT3 — chapa frontal {ESP:g} mm, vista pela FRENTE (lado do piloto). 6 × Ø5,5 em Ø70 (motor) · 4 × Ø4,5 escareados pela frente até Ø8,2 (M4 cabeça chata) · 10 × Ø16,3 (botões) · 6 × Ø6 (punhos)'
    b = qc.bounds
    with PdfPages(os.path.join(CORTE, 'chapa_4mm_gabarito_A3.pdf')) as pdf:
        pagina(pdf, 420, 297, -210, (b[1] + b[3]) / 2 - 148.5, leg, chapa)
    with PdfPages(os.path.join(CORTE, 'chapa_4mm_gabarito_A4_2folhas.pdf')) as pdf:   # 2 folhas A4 em pé; emenda na linha do centro do cubo
        for nome, x0 in (('FOLHA 1 de 2 (esquerda)', -165.0), ('FOLHA 2 de 2 (direita)', -45.0)):
            def d(ax, x0=x0):
                chapa(ax); ax.plot([0, 0], [b[1] - 20, b[3] + 20], color='#888', lw=0.3, ls='--')
                ax.text(1.5, b[3] + 12, 'emenda: sobrepor esta linha e a cruz do centro', fontsize=5, color='#666', rotation=90, va='top')
            pagina(pdf, 210, 297, x0, (b[1] + b[3]) / 2 - 148.5, nome + ' — ' + leg[:62] + '\n' + leg[62:150] + '\n' + leg[150:], d)
    def pas(ax):
        for dx, esp, nome in ((20, 1, 'pá — cortar 2 iguais'), (150, -1, 'igual (as duas pás são a mesma peça)')):
            a = anel_pa * [esp, 1] + [dx + (anel_pa[:, 0].max() if esp < 0 else 0), 60]
            ax.plot(*np.vstack([a, a[:1]]).T, 'k', lw=0.35)
            for x, y, dd in furos_pa:
                x = x * esp + dx + (anel_pa[:, 0].max() if esp < 0 else 0); y += 60
                ax.add_patch(plt.Circle((x, y), dd / 2, fill=False, ec='#1f6fb2', lw=0.35)); ax.plot([x - 1.5, x + 1.5], [y, y], '#1f6fb2', lw=0.25); ax.plot([x, x], [y - 1.5, y + 1.5], '#1f6fb2', lw=0.25)
            ax.text(dx, 52, nome, fontsize=6)
    with PdfPages(os.path.join(CORTE, 'pa_3mm_gabarito_A4.pdf')) as pdf:
        pagina(pdf, 297, 210, 0, 0, f'AMG GT3 — pá 488, alumínio {PA_ESP:g} mm. 2 × Ø3,5, escareados até Ø6,5 para M3 cabeça chata, na face que NÃO encosta na alavanca. As duas são iguais.', pas)

# ───────────────────────── cubo e parafusos ─────────────────────────
def _abertura():
    """Recorte da face da frente (e das paredes por dentro), no plano XY com centro em C."""
    q = Point(0, 0).buffer(ABERT_R, 96)
    for a in ANG:
        t = Polygon([(RESS_R, -RESS_L / 2 + 1.5), (ABERT_R + 2, -RESS_L / 2 - 1), (ABERT_R + 2, RESS_L / 2 + 1), (RESS_R, RESS_L / 2 - 1.5)])
        q = q.difference(affinity.rotate(t, a, origin=(0, 0), use_radians=True))
    for a in ANG_BASE:
        r = Polygon([(ABERT_R - 2, -RASGO_L / 2), (RASGO_R, -RASGO_L / 2), (RASGO_R, RASGO_L / 2), (ABERT_R - 2, RASGO_L / 2)])
        q = q.union(affinity.rotate(r, a, origin=(0, 0), use_radians=True))
    return q

def gera_cubo():
    """Núcleo de alumínio do Lowv 01."""
    z1 = Z_TRAS; z0 = z1 - COMP
    c = cil(NUC_R, z0, z1, n=128)
    ab = _abertura()
    cs = mf.CrossSection([np.asarray(ab.exterior.coords[:-1])], mf.FillRule.EvenOdd)
    c = c - mf.Manifold.extrude(cs, COMP - FUNDO_E + 1).translate((0, 0, z0 + FUNDO_E))
    c = c - cil(FUNDO_FURO_R, z0 - 1, z0 + FUNDO_E + 1, n=128)                   # furo grande do fundo
    c = c.translate((C[0], C[1], 0))
    for a in ANG:       # frente: 6 × M5 roscados em Ø64
        c = c - cil(2.5, z1 - FACE_E, z1 + 1, C[0] + FURACAO_VOL / 2 * np.cos(a), C[1] + FURACAO_VOL / 2 * np.sin(a), 24)
    for a in ANG_BASE:  # base: 6 × Ø5,5 em Ø70 no fundo
        c = c - cil(2.75, z0 - 1, z0 + FUNDO_E + 1, C[0] + FURACAO_BASE / 2 * np.cos(a), C[1] + FURACAO_BASE / 2 * np.sin(a), 24)
    return c

def gera_capa():
    """Capa preta Ø82 × 54 com frisos; t = distância a partir da face da frente."""
    z1 = Z_TRAS; R = DIAM / 2
    perfil_t = [(0, R - 0.6), (0.6, R), (6, R), (6.6, R - 1.2), (7.6, R - 1.2), (8.2, R), (19.5, R), (20.1, R - 1.0), (21.3, R - 1.0),
                (21.9, R), (33.5, R), (34.1, R - 1.0), (35.3, R - 1.0), (35.9, R), (45, R), (COMP - 0.6, R - 1.6), (COMP, R - 2.0)]
    pts = [(NUC_R, COMP)] + [(r, COMP - t) for t, r in perfil_t] + [(NUC_R, 0)]
    cs = mf.CrossSection([np.array(pts[::-1])])
    if cs.area() < 0: cs = mf.CrossSection([np.array(pts)])
    return mf.Manifold.revolve(cs, 160).translate((C[0], C[1], z1 - COMP))

def gera_espacadores():
    tot = mf.Manifold()
    for a in ANG:
        x, y = C[0] + CIRCULO / 2 * np.cos(a), C[1] + CIRCULO / 2 * np.sin(a); r = ESPAC_AF / np.sqrt(3)
        e = mf.Manifold.cylinder(ESPAC_L - 1.0, r, r, 6).translate((0, 0, 0.5)) + mf.Manifold.cylinder(ESPAC_L, ESPAC_AF / 2, ESPAC_AF / 2, 48)      # pontas torneadas, como nos comprados
        tot = tot + (e - mf.Manifold.cylinder(ESPAC_L + 2, 2.1, 2.1, 32).translate((0, 0, -1))).translate((x, y, Z_TRAS - ESPAC_L))
    return tot

def gera_parafusos():
    # ISO 7380 M5 × 12: cabeça Ø9,5 × 2,75 (abaulada, aqui em 3 degraus), sextavado interno 3 mm, haste 12 mm
    tot = None
    for a in ANG:
        x, y = C[0] + CIRCULO / 2 * np.cos(a), C[1] + CIRCULO / 2 * np.sin(a)
        p = cil(2.05, Z_FRENTE - PARAF_L, Z_FRENTE, x, y, 24)
        p = p + cil(4.75, Z_FRENTE, Z_FRENTE + 1.2, x, y) + cil(4.1, Z_FRENTE + 1.2, Z_FRENTE + 2.1, x, y) + cil(3.0, Z_FRENTE + 2.1, Z_FRENTE + 2.75, x, y)
        p = p - cil(1.73, Z_FRENTE + 1.0, Z_FRENTE + 3, x, y, 6)
        tot = p if tot is None else tot + p
    return tot

# índices do amg.json que saem (cubo e eletrônica do autor; a lista do visor tira também as borboletas e os punhos do autor)
REMOVIDAS = {96, 97, 91} | set(range(40, 52)) | {1, 89, 90} | set(range(20, 40))
# o que do autor continua e acompanha a chapa de 4 mm: desloca em Z junto com o punho da frente ou o de trás
DZ_FRENTE = Z_FRENTE - 6.604                 # botões, punhos da frente e cabeças dos M5: a face da frente recuou
PARAF_PUNHO = {2: 'esq', 3: 'dir', 4: 'esq', 5: 'esq', 6: 'dir', 7: 'dir'}

def conferir(pecas, punhos, F, log):
    falhas = []
    def ok(c, t):
        log(('  OK    ' if c else '  FALHA ') + t)
        if not c: falhas.append(t)
    mm = lambda x: f'{x:.2f}'.replace('.', ',')
    ch = pecas['chapa']; esp = pecas['espacadores']; par = pecas['parafusos_cubo']
    log('1. CHAPA'); tm = tm_de(ch); q = secao(tm, Z_TRAS + 1.0)
    ok(ch.status() == mf.Error.NoError and len(ch.decompose()) == 1 and abs(tm.extents[2] - ESP) < 1e-3, f'chapa: 1 corpo válido, {mm(tm.extents[0])} × {mm(tm.extents[1])} × {mm(tm.extents[2])} mm, {ch.volume() / 1000:.1f} cm³, ≈ {ch.volume() * 2.7 / 1000:.0f} g em alumínio')
    med = furos_de(q, 18.0); ok(len(med) == len(F) == 26, f'{len(med)} furos redondos na chapa (esperados 26: 6 motor + 4 borboletas + 10 botões + 6 punhos)')
    for tipo in ('motor', 'borboleta', 'botao', 'punho', 'punho (novo)'):
        ds = [min(med, key=lambda m_: np.hypot(m_[0] - x, m_[1] - y)) for x, y, d, t in F if t == tipo]; nom = next(d for *_, d, t in F if t == tipo)
        ok(all(abs(m_[2] - nom) < 0.03 for m_ in ds), f'{len(ds)} × Ø{mm(nom)} ({tipo}): medidos Ø{mm(min(m_[2] for m_ in ds))} a Ø{mm(max(m_[2] for m_ in ds))}')
    ext = Polygon(q.exterior); pol = [Point(x, y).buffer(d / 2, 48) for x, y, d, _ in F]; dedos = [Polygon(r) for r in q.interiors if Polygon(r).area > 400]
    bd = [(min(ext.exterior.distance(p), min(p.distance(dd) for dd in dedos)), t) for p, (*_, t) in zip(pol, F)]
    entre = min((pol[i].distance(pol[j]), F[i][3], F[j][3]) for i in range(len(F)) for j in range(i + 1, len(F)))
    b_aut = min(b for b, t in bd if t == 'punho'); b_nov = min(b for b, t in bd if t == 'punho (novo)'); b_bot = min(b for b, t in bd if t == 'botao'); b_res = min(b for b, t in bd if not t.startswith('punho') and t != 'botao')
    ok(b_nov >= b_aut and b_bot >= 3.0 and b_res >= 4.0 and entre[0] >= 4.0, f'alumínio em volta dos furos: Ø6 dos cantos (do autor) {mm(b_aut)} até o recorte dos dedos; Ø6 novos {mm(b_nov)} até a borda; botões {mm(b_bot)}; demais furos {mm(b_res)} ou mais; mínimo {mm(entre[0])} entre dois furos ({entre[1]} × {entre[2]})')
    log('2. ESPAÇADORES M5 × 50 (no lugar do cubo)')
    ok((ch ^ esp).volume() < 1e-3 and (ch ^ par).volume() < 1e-3 and (esp ^ par).volume() < 1e-3 and len(esp.decompose()) == 6 and esp.min_gap(ch, 1) < 1e-3, 'chapa × 6 espaçadores × 6 parafusos: encostam sem se cruzar')
    ok(True, f'M5 × {PARAF_L:g} pela frente: {mm(ESP)} de chapa + {mm(PARAF_L - ESP)} de rosca no espaçador; o parafuso do motor pode entrar até {mm(ESPAC_L - PARAF_L + ESP)} do outro lado')
    dmin = min(np.hypot(x - C[0], y - C[1]) - d / 2 for x, y, d, t in F if t != 'motor'); re = CIRCULO / 2 + ESPAC_AF / np.sqrt(3)
    ok(dmin > re + 3, f'nenhum outro furo cai atrás dos espaçadores: o mais próximo começa a {mm(dmin)} do centro (espaçadores: até {mm(re)})')
    log('3. PUNHOS (lábio rebaixado para a chapa de 4 mm)')
    for lado in ('dir', 'esq'):
        tr, fr = punhos[f'punho_{lado}_tras'], punhos[f'punho_{lado}_frente']
        ok(abs(tr['labio_autor'] + fr['labio_autor'] - 5.82) < 0.05, f'{lado}: lábios do autor {mm(tr["labio_autor"])} + {mm(fr["labio_autor"])} = {mm(tr["labio_autor"] + fr["labio_autor"])} (maior que a chapa: não apertavam)')
        vt, vf, vx = (ch ^ tr['mont']).volume(), (ch ^ fr['mont']).volume(), (tr['mont'] ^ fr['mont']).volume()
        ok(vt < 0.5 and vf < 0.5 and vx < 0.5, f'{lado}: volume comum trás × chapa {vt:.2f}, frente × chapa {vf:.2f}, trás × frente {vx:.2f} mm³')
        g = tr['mont'].min_gap(fr['mont'], 3.0); gt, gf = ch.min_gap(tr['mont'], 3.0), ch.min_gap(fr['mont'], 3.0)
        ok(0.1 <= g <= 0.3 and gt < 0.01 and gf < 0.01, f'{lado}: os dois punhos encostam na chapa (folga {mm(gt)} e {mm(gf)}) e sobra {mm(g)} entre os lábios (2 × {mm(LABIO)} em {mm(ESP)} de chapa)')
        # lábio × borda da chapa, de lado
        lt = secao(tm_de(tr['mont']), Z_TRAS + 1.0).distance(q); lf = secao(tm_de(fr['mont']), Z_FRENTE - 1.0).distance(q)
        ok(lt > 0.2 and lf > 0.2, f'{lado}: folga de lado entre o lábio e a borda da chapa: trás {mm(lt)}, frente {mm(lf)}')
        alvo = [(x, y) for x, y, d, t in F if t.startswith('punho') and (x > C[0]) == (lado == 'dir')]
        for p, nome in ((tr, 'trás'), (fr, 'frente')):
            pts = p['cantos'] + [p['meio']]; des = max(min(np.hypot(x - a, y - b) for a, b in alvo) for x, y in pts)
            ok(len(alvo) == 3 and des < 0.06, f'{lado} {nome}: os 3 furos Ø6 do punho caem nos 3 Ø6 da chapa (maior desvio {mm(des)})')
        ok(tr['vol_autor'] - tr['vol'] > 1000 and fr['vol_autor'] - fr['vol'] > 1000, f'{lado}: saíram {(tr["vol_autor"] - tr["vol"]) / 1000:.2f} cm³ (trás) e {(fr["vol_autor"] - fr["vol"]) / 1000:.2f} cm³ (frente) de lábio; 1 corpo cada')
        for p, nome in ((tr, 'trás'), (fr, 'frente')):
            ti = tm_de(p['imp']); zmin = ti.bounds[0, 2]
            m_mesa = (ti.face_normals[:, 2] < -0.99) & (np.abs(ti.triangles_center[:, 2] - LABIO) < 0.05)
            a_assento = float(ti.area_faces[m_mesa].sum())
            ok(abs(zmin) < 1e-4 and a_assento > 3500, f'{lado} {nome} (imprimir/): apoiado em Z = {mm(zmin)}, lábio na mesa, assento plano em Z = {mm(LABIO)} ({a_assento:.0f} mm² p/ baixo) e curva externa p/ cima')
    log('4. PARAFUSOS DOS PUNHOS (M5 do autor, deslocados com os punhos; nos 2 furos de baixo prefira M5 × 20 + porca M5 comum de 4 mm)')
    for i, lado in PARAF_PUNHO.items():
        t = malha(i); b = t.bounds; c = b.mean(axis=0)[:2]; L = float(meta[i]['name'].split('x')[1].split('mm')[0])
        fr, tr = punhos[f'punho_{lado}_frente'], punhos[f'punho_{lado}_tras']
        alvo = min(((x, y) for x, y, d, t_ in F if t_.startswith('punho')), key=lambda a: np.hypot(a[0] - c[0], a[1] - c[1])); des = np.hypot(alvo[0] - c[0], alvo[1] - c[1])
        zc = b[1, 2] - 5.0 + DZ_FRENTE                           # apoio da cabeça (cabeça de 5), já com o punho da frente recuado
        # apoio da porca: fundo do rebaixo do punho de trás, medido no eixo do parafuso
        mt = tm_de(tr['mont']); zs = np.arange(mt.bounds[0, 2] + 0.05, Z_TRAS, 0.05)
        livre = [z for z in zs if not secao(mt, z).buffer(-0.01).contains(Point(*alvo)) and secao(mt, z).distance(Point(*alvo)) > 3.5]
        zn = max(livre) if livre else mt.bounds[0, 2]            # até onde vai o rebaixo largo (porca) vindo de trás
        pilha = zc - zn; sobra = L - pilha - 5.0
        ok(des < 0.15 and -0.6 <= sobra <= 2.5, f'#{i} M5 × {L:g} ({lado}): eixo a {mm(des)} do furo da chapa; do apoio da cabeça ao apoio da porca {mm(pilha)}; com a porca travante de 5 {"sobram" if sobra >= 0 else "faltam"} {mm(abs(sobra))} de rosca')
    log('5. BOTÕES DE 16 MM (botao.py) × chapa, punhos e borboletas')
    J = json.load(open(os.path.join(OUT, 'borboleta', 'borboleta.json'))); borb = {}
    for lado in ('dir', 'esq'):
        for p in J['pecas']:
            if p['lado'] in ('ambos', lado) and 'fio' not in p['arq']:
                t = trimesh.load(os.path.join(OUT, 'borboleta', p['arq'])); t.merge_vertices(); t.apply_transform(np.array(J['T'][lado], float).reshape(4, 4)); m = mf_de(t)
                borb[f"{p['arq'][:-4]} {lado}"] = m if m.status() == mf.Error.NoError and m.volume() > 0 else mf_de(t.convex_hull)
    pun = {k: p['mont'] for k, p in punhos.items()}; bots = [(x, y) for x, y, d, t in F if t == 'botao']
    real = [m.translate((x, y, Z_FRENTE)) for x, y in bots for m in BT.pecas(ESP).values()]; v = max((ch ^ m).volume() for m in real)
    ok(v < 0.5, f'corpo, aba e porca × chapa: não se cruzam ({v:.2f} mm³)')
    for nome, alvo in (('borboletas', borb), ('punhos', pun)):
        g = min((e.translate((x, y, Z_FRENTE)).min_gap(m, 20), k, n, round(x - C[0], 1), round(y - C[1], 1)) for x, y in bots for k, e in BT.espaco(ESP).items() for n, m in alvo.items())
        ok(g[0] >= 0.85, f'botão com a porca em qualquer giro e o fio soldado × {nome}: {mm(g[0])} no ponto mais justo ({g[1]} do botão ({g[3]}; {g[4]}) × {g[2]})')
    g = min(np.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(bots) for b in bots[:i]) - BT.PORCA_CANTO; ok(g > 0.8, f'porca × porca do botão vizinho, em qualquer giro: {mm(g)}')
    return falhas

if __name__ == '__main__':
    linhas = []
    def log(t): print(t); linhas.append(t)
    punhos = gera_punhos()
    F = furos_chapa(punhos)
    pecas = {'chapa': gera_chapa(F), 'cubo_vectra': gera_cubo(), 'cubo_capa': gera_capa(), 'espacadores': gera_espacadores(), 'parafusos_cubo': gera_parafusos()}
    log(f'CONFERÊNCIA DA CHAPA, DOS ESPAÇADORES E DOS PUNHOS — gerada por gerar.py (chapa de {ESP:g} mm)'); log('')
    for n, m in pecas.items():
        tm = tm_de(m); tm.export(os.path.join(OUT, n + '.stl'))
        assert m.status() == mf.Error.NoError
        log(f'   {n}.stl: {m.volume() / 1000:.1f} cm³, corpos={len(m.decompose())}, caixa={np.round(tm.extents, 1)}')
    os.makedirs(os.path.join(OUT, 'botao'), exist_ok=True)
    for k, m in BT.pecas(ESP).items(): tm_de(m).export(os.path.join(OUT, 'botao', k + '.stl'))
    json.dump([dict(arq=k + '.stl', nome=n, mat=m, dz=dz) for k, n, m, dz in BT.VISOR], open(os.path.join(OUT, 'botao', 'botao.json'), 'w'), ensure_ascii=False, indent=1)
    for k, p in punhos.items():
        tm_de(p['mont']).export(os.path.join(OUT_P, k + '.stl')); ti = tm_de(p['imp']); ti.export(os.path.join(IMP, k + '.stl'))
        log(f'   {k}.stl: {p["vol"] / 1000:.1f} cm³ (autor {p["vol_autor"] / 1000:.1f}), {ti.extents[0]:.1f} × {ti.extents[1]:.1f} × {ti.extents[2]:.1f} mm, estanque={ti.is_watertight}')
    json.dump({'esp': ESP, 'z_tras': Z_TRAS, 'z_frente': Z_FRENTE, 'dz_frente': DZ_FRENTE, 'dz_tras': punhos['punho_dir_tras']['t'][2] - (-78.55),
               'furos': [dict(x=round(x - C[0], 3), y=round(y - C[1], 3), d=d, tipo=t, **({'led': BT.led_cor(y, [f[1] for f in F if f[3] == 'botao'])} if t == 'botao' else {})) for x, y, d, t in F]}, open(os.path.join(OUT, 'chapa.json'), 'w'), ensure_ascii=False, indent=1)
    log(''); falhas = conferir(pecas, punhos, F, log)
    log('6. ARQUIVOS DE CORTE (cortar/)')
    arq = grava_dxf_chapa(F); n, a1, a2, dif = confere_dxf_chapa(arq, F, tm_de(pecas['chapa']))
    c = (n == 26 and dif < 3.0); log(('  OK    ' if c else '  FALHA ') + f'chapa_4mm.dxf relido: {n} círculos + contorno e 4 recortes em spline; área {a1:.1f} mm² × {a2:.1f} no STL; diferença de superfície {dif:.2f} mm² (só a discretização das curvas)')
    if not c: falhas.append('dxf da chapa')
    anel, fpa = perfil_pa(); grava_dxf_pa(anel, fpa); pa = Polygon(anel)
    dpa = np.hypot(fpa[0][0] - fpa[1][0], fpa[0][1] - fpa[1][1])
    c = abs(dpa - 10.0) < 0.01; log(('  OK    ' if c else '  FALHA ') + f'pa_3mm.dxf: {np.ptp(anel[:, 0]):.2f} × {np.ptp(anel[:, 1]):.2f} mm, {pa.area:.1f} mm², 2 × Ø{PA_FURO:g} a {dpa:.2f} um do outro (os furos da alavanca: 10,00)')
    if not c: falhas.append('dxf da pá')
    dif, bd = confere_pa(anel, fpa); c = dif < 12 and bd > 4.0; log(('  OK    ' if c else '  FALHA ') + f'pa_3mm.dxf × pá do 3D: diferença de superfície {dif:.1f} mm² (contorno e furos no mesmo lugar); eixo dos furos a {bd:.2f} da borda de dentro')
    if not c: falhas.append('dxf da pá × 3D')
    gabaritos(perfil_chapa(F), F, anel, fpa)
    log('   gabaritos 1:1: chapa_4mm_gabarito_A3.pdf, chapa_4mm_gabarito_A4_2folhas.pdf, pa_3mm_gabarito_A4.pdf')
    log(''); log('RESULTADO: ' + ('sem falhas.' if not falhas else f'{len(falhas)} FALHA(S): ' + ' | '.join(falhas)))
    open(os.path.join(OUT, 'conferencia_chapa.txt'), 'w').write('\n'.join(linhas) + '\n')
    sys.exit(1 if falhas else 0)
