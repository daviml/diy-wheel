"""AMG GT Edition — chapa de alumínio de 4 mm com recortes no desenho da foto, punhos e borboletas novos.
Rode:  ~/.venvs/cad/bin/python amg-gt3/gt-edition/gerar_gt.py  e depois  conferir_gt.py     (não mexe em nada da versão atual do amg-gt3)

Aproveita da versão atual, sem alterar: os 6 espaçadores M5 × 50 nos parafusos do motor (Ø70; o cubo do Vectra saiu em 28/12/2026), botões de 16 mm (../botao.py), mecanismo das borboletas (../borboleta.py),
chapa de 4 mm com a face de trás em Z = 2,104. Origem no centro do volante (X = direita, Y = cima, Z = para o piloto, mm)."""
import json, os, sys
import numpy as np, trimesh, ezdxf, shapely
import scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy import ndimage as nd
from shapely.geometry import Point, Polygon, box
from shapely import affinity
import manifold3d as mf
from build123d import BuildSketch, Edge, Wire, Face, Solid, Vector, Axis, Cylinder, Cone, Pos, extrude, chamfer, export_stl, export_step
from contorno import *
MECANISMO = 'anterior'               # 'anterior' = o do outro volante (borboleta_anterior.py); 'gangorra' = o guardado em gangorra/
if MECANISMO == 'anterior': import borboleta_anterior as BG
else: sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gangorra')); import borboleta_gangorra as BG

AQUI = os.path.dirname(os.path.abspath(__file__)); PAI = os.path.dirname(AQUI); sys.path.insert(0, PAI)
import botao as BT                   # botão de 16 mm, o mesmo do outro volante
MOD, IMP, CORTE = (os.path.join(AQUI, d) for d in ('modelos', 'imprimir', 'cortar'))
for d in (MOD, IMP, CORTE): os.makedirs(d, exist_ok=True)

# ───────── decisões (mude aqui) ─────────
ESP, ZT = 4.0, 2.104; ZF = ZT + ESP; ZM = ZT + ESP / 2
FURO = dict(motor=5.5, borboleta=4.5, botao=BT.FURO, encoder=7.3, punho=4.5)
CIRCULO = 70.0                       # parafusos do motor (medido pelo Davi em 28/12/2026); o mesmo do ../gerar.py
MOTOR = [(CIRCULO / 2 * np.cos(np.radians(90 + 60 * k)), CIRCULO / 2 * np.sin(np.radians(90 + 60 * k))) for k in range(6)]
BORB = [(s * (BG.XC + x), BG.YC + y) for s in (1, -1) for x, y in BG.M4_XY]     # 2 × M4 da base de cada borboleta
BOTOES = [(121.8, 65.2), (84.6, 60.4), (83.7, 10.8), (59.4, -18.6), (72.2, -41.2), (85.0, -64.2)]     # lado direito; todos iguais, direto na chapa
ENC = None                           # botão de girar (EC11): tirado a pedido do Davi em 29/12/2026, lugar vazio. Para voltar: (57.5, 43.5) aqui e ENC_GT no ../pico/fios.py
P_PUNHO = [(130.0, 38.0), (107.0, 9.0), (136.5, -20.0), (118.5, -66.0)]   # M4 dos punhos, por trás, em insertos na metade da frente
H_FRENTE, H_TRAS, S_REF = 14.6, 19.6, 13.0   # altura do punho a partir do meio da chapa e meia largura de referência
LABIO_FOLGA, LABIO_VAO = 0.6, 0.1    # folga de lado entre lábio e chapa; meio vão entre os dois lábios
INS_D, INS_P = 5.6, 7.0              # inserto M4 × 6 × Ø6 (latão, a quente): furo Ø5,6 × 7
CAB_D, CAB_APOIO = 7.8, 6.0          # rebaixo da cabeça do M4 (DIN 912, Ø7); plástico entre a cabeça e a chapa → M4 × 16

lados = lambda L: [(s * x, y) for x, y in L for s in (1, -1)]
def furos():
    F = [(x, y, 'motor') for x, y in MOTOR] + [(x, y, 'borboleta') for x, y in BORB]
    F += [(x, y, 'botao') for x, y in lados(BOTOES)] + [(x, y, 'encoder') for x, y in lados([ENC] if ENC else [])]
    F += [(x, y, 'punho') for x, y in lados(P_PUNHO)]
    return [(x, y, FURO[t], t) for x, y, t in F]

# ───────── sólidos por retas e arcos (build123d) ─────────
def fio(V):
    E = []
    for s in filete(V):
        if s[0] == 'L': E.append(Edge.make_line(Vector(*s[1]), Vector(*s[2])))
        else: E.append(Edge.make_three_point_arc(Vector(*s[3]), Vector(*s[5]), Vector(*s[4])))
    return Wire(E)
def prisma(V, z0, z1, chanf=0.0, furos_v=()):
    s = extrude(Face(fio(V), [fio(a) for a in furos_v]), amount=z1 - z0, dir=(0, 0, 1))
    if chanf: s = chamfer(s.faces().sort_by(Axis.Z)[-1].edges(), chanf)
    return Pos(0, 0, z0) * s
def cilb(d, z0, z1, x=0, y=0, d2=None):
    h = z1 - z0; s = Cylinder(d / 2, h) if d2 is None else Cone(d / 2, d2 / 2, h); return Pos(x, y, (z0 + z1) / 2) * s
def espelho(s):
    from build123d import mirror, Plane; return mirror(s, Plane.YZ)

def tm_b(s, nome=None):
    arq = os.path.join(MOD, (nome or '_tmp') + '.stl'); export_stl(s, arq, tolerance=0.01, angular_tolerance=0.1); t = trimesh.load(arq); t.merge_vertices()
    if nome is None: os.remove(arq)
    return t
def mf_t(t): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
def tm_m(m): g = m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts))
def cil(d, z0, z1, x=0, y=0, d2=None, n=64): return mf.Manifold.cylinder(z1 - z0, d / 2, (d2 or d) / 2, n).translate((x, y, z0))
def ext(q, z0, z1):
    cs = mf.CrossSection([np.asarray(q.exterior.coords[:-1])] + [np.asarray(i.coords[:-1]) for i in q.interiors], mf.FillRule.EvenOdd)
    return mf.Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))
def esp_m(m): return m.mirror((1, 0, 0))

# ───────── chapa ─────────
def faz_chapa(F):
    fora, ab = chapa_vertices()
    s = prisma(fora, ZT, ZF, 0.5, ab)
    for x, y, d, t in F:
        s -= cilb(d, ZT - 1, ZF + 1, x, y)
        if t in ('borboleta',): s -= cilb(4.5, ZF - 1.85, ZF + 0.01, x, y, 8.2 + 0.02)
    q = poli(fora, 0.05)
    for a in ab: q = q.difference(poli(a, 0.05))
    for x, y, d, _ in F: q = q.difference(Point(x, y).buffer(d / 2, 64))
    return s, q, fora, ab

def dxf_chapa(fora, ab, F, arq):
    doc = ezdxf.new('R2010'); doc.units = ezdxf.units.MM; doc.layers.add('CORTE', color=7); ms = doc.modelspace(); n = 0
    for V in [fora] + ab:
        pts = []
        for s in filete(V):
            if s[0] == 'L': pts.append((*s[1], 0.0))
            else:
                _, c, r, p, q, m = s; a = np.arctan2(*(p - c)[::-1]); b = np.arctan2(*(q - c)[::-1]); d = (b - a + np.pi) % (2 * np.pi) - np.pi
                pts.append((*p, np.tan(d / 4)))
        ms.add_lwpolyline(pts, format='xyb', close=True, dxfattribs={'layer': 'CORTE'}); n += 1
    for x, y, d, _ in F: ms.add_circle((x, y), d / 2, dxfattribs={'layer': 'CORTE'})
    doc.saveas(arq)
    from ezdxf import path as P                                        # relê e devolve o polígono, para conferir contra o sólido
    ms = ezdxf.readfile(arq).modelspace(); an = []; q = None
    for e in ms:
        if e.dxftype() == 'LWPOLYLINE': an.append(Polygon([(v.x, v.y) for v in P.make_path(e).flattening(0.002)]))
    an.sort(key=lambda g: -g.area); q = an[0]
    for g in an[1:]: q = q.difference(g)
    c = [e for e in ms if e.dxftype() == 'CIRCLE']
    for e in c: q = q.difference(Point(e.dxf.center.x, e.dxf.center.y).buffer(e.dxf.radius, 64))
    return q, len(an), len(c)

# ───────── punhos: seção elíptica que acompanha o contorno (membrana de Poisson) ─────────
class Inflado:
    """u(x, y) resolve ∇²u = −1 com u = 0 na borda. Numa faixa de meia largura w dá 2u = w² − s²: a altura √(2u) é uma elipse, sem quinas."""
    def __init__(s, dom, h=0.4, borda=5.0):
        x0, y0, x1, y1 = dom.bounds; s.h = h; s.x0, s.y0 = x0 - borda, y0 - borda; nx, ny = int((x1 - x0 + 2 * borda) / h) + 1, int((y1 - y0 + 2 * borda) / h) + 1
        X, Y = np.meshgrid(s.x0 + np.arange(nx) * h, s.y0 + np.arange(ny) * h, indexing='ij'); P = shapely.points(X.ravel(), Y.ravel())
        d = shapely.distance(P, dom.boundary); den = shapely.contains(dom, P); d = np.where(den, d, -d).reshape(nx, ny); den = den.reshape(nx, ny) & (d > 1e-3)
        idx = -np.ones((nx, ny), int); idx[den] = np.arange(den.sum()); I, J, V = [], [], []; diag = np.zeros(den.sum()); ii = idx[den]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            viz = np.roll(idx, (-dx, -dy), (0, 1))[den]; dv = np.roll(d, (-dx, -dy), (0, 1))[den]; dd = d[den]; ok = viz >= 0
            I.append(ii[ok]); J.append(viz[ok]); V.append(-np.ones(ok.sum())); diag[ok] += 1
            th = np.clip(dd[~ok] / (dd[~ok] - np.minimum(dv[~ok], -1e-6)), 0.05, 1); diag[~ok] += 1 / th
        A = sp.csr_matrix((np.r_[np.concatenate(V), diag], (np.r_[np.concatenate(I), ii], np.r_[np.concatenate(J), ii])))
        u = np.zeros((nx, ny)); u[den] = spl.spsolve(A.tocsc(), np.full(den.sum(), h * h))
        q = np.zeros_like(u); bom = d > 0.3; q[bom] = u[bom] / d[bom]                     # inclinação na borda, levada para fora
        near = nd.distance_transform_edt(~bom, return_distances=False, return_indices=True); q = nd.gaussian_filter(q[tuple(near)], 1.5)
        s.u = np.where(d > 1.0, u, q * d); s.nx, s.ny = nx, ny; s.L = s.u.tolist()
    def __call__(s, x, y):
        a = (x - s.x0) / s.h; b = (y - s.y0) / s.h; i = min(max(int(a), 0), s.nx - 2); j = min(max(int(b), 0), s.ny - 2); a -= i; b -= j; L, M = s.L[i], s.L[i + 1]
        return (L[j] * (1 - b) + L[j + 1] * b) * (1 - a) + (M[j] * (1 - b) + M[j + 1] * b) * a
    def h2(s, x, y, H): t = 2 * s(x, y) / S_REF ** 2; return H * H * t / (1 + t * t) ** 0.5
    def alt(s, x, y, H): return max(s.h2(x, y, H), 0) ** 0.5

def faz_punhos(q_chapa, aresta=0.8):
    dom = punho_2d(ext=7.0); inf = Inflado(dom); G = punho_2d(); x0, y0, x1, y1 = dom.bounds; R = {}
    so_borda = Polygon(q_chapa.exterior, [i for i in q_chapa.interiors if Polygon(i).area > 400]).buffer(LABIO_FOLGA, 32)
    meio = lambda c: ext(Polygon([Reta(*c).p + k for k in (-300 * Reta(*c).d, 300 * Reta(*c).d, 300 * Reta(*c).d - 200 * Reta(*c).n, -300 * Reta(*c).d - 200 * Reta(*c).n)]), -60, 60)
    for frente in (True, False):
        H, sg = (H_FRENTE, 1) if frente else (H_TRAS, -1)
        f = lambda x, y, z: inf.h2(x, y, H) - z * z if z > -2 else -1.0
        m = mf.Manifold.level_set(f, (x0 - 1.5, y0 - 1.5, -1.5, x1 + 1.5, y1 + 1.5, H * 1.02 + 1.5), aresta)
        m = m.trim_by_plane((0, 0, 1), LABIO_VAO)
        if not frente: m = m.mirror((0, 0, 1))
        m = m.translate((0, 0, ZM))
        for c in (CORTE_CIMA, CORTE_MEIO, CORTE_BAIXO): m = m ^ meio(c)                          # termina em face reta
        m = m - (ext(so_borda, ZM - 1, ZF) if frente else ext(so_borda, ZT, ZM + 1))              # assento da chapa e lábio
        for x, y in P_PUNHO:
            if frente: m = m - cil(INS_D, ZF - 1, ZF + INS_P, x, y) - cil(INS_D + 1.0, ZF - 0.01, ZF + 0.6, x, y, INS_D)
            else: m = m - cil(4.5, ZT - 60, ZT + 1, x, y) - cil(CAB_D, ZT - 60, ZT - CAB_APOIO, x, y)
        m = m.simplify(0.008); partes = sorted(m.decompose(), key=lambda p: -p.volume()); m = partes[0]; R['frente' if frente else 'tras'] = m
        R['sobras_' + ('frente' if frente else 'tras')] = sum(p.volume() for p in partes[1:])
    return R, inf, G, dom

# ───────── ferragens e eletrônica (modelo simples, medidas nominais) ─────────
def faz_ferragens(inf):
    F = {}
    for k, m in BT.pecas(ESP).items(): F['botao_' + k] = m             # z = 0 na face da frente da chapa
    # EC11: corpo 12 × 12,5 × 6,5, bucha M7 × 7, eixo Ø6 meia-lua até 15 da face, porca M7 (chave 10); z = 0 na face de trás da chapa
    e = mf.Manifold.cube((12, 12.5, 6.5)).translate((-6, -6.25, -6.5)) + cil(6.9, -0.1, 7) + (cil(5.9, 6, 15) - mf.Manifold.cube((8, 4, 12)).translate((-4, 1.6, 8)))
    for x, y in ((-2.5, -6.2), (0, -6.2), (2.5, -6.2), (-2.5, 5.8), (2.5, 5.8)): e = e + mf.Manifold.cube((0.8, 0.4, 3.6)).translate((x - 0.4, y, -10))
    F['encoder_corpo'] = e; F['encoder_porca'] = cil(10 / np.cos(np.pi / 6), 0, 2.0, n=6) - cil(6.9, -1, 3)
    # knob comprado, Ø15 × 11, 8 gomos, para eixo Ø6 meia-lua
    k = cil(15.0, 0, 9.8, n=96) + cil(15.0, 9.8, 11, d2=12.6, n=96)
    for i in range(8): a = np.radians(45 * i + 22.5); k = k - cil(4.0, -1, 12, 8.6 * np.cos(a), 8.6 * np.sin(a))
    F['encoder_knob'] = k - (cil(6.1, -1, 8.5) - mf.Manifold.cube((8, 4, 12)).translate((-4, 1.7, 1.0)))
    # M5 × 12 abaulado, nos espaçadores (ISO 7380), M4 × 16 do punho (DIN 912), inserto M4
    p = mf.Manifold()
    for x, y in MOTOR: p = p + cil(4.1, ZF - 12, ZF + 0.1, x, y) + (cil(9.5, ZF, ZF + 1.0, x, y, 9.0) + cil(9.0, ZF + 1.0, ZF + 2.75, x, y, 5.2) - cil(3.46, ZF + 1.0, ZF + 4, x, y, n=6))
    F['parafusos_cubo'] = p
    p, i_ = mf.Manifold(), mf.Manifold()
    for x, y in P_PUNHO:
        z = ZT - CAB_APOIO; p = p + cil(3.9, z - 0.1, z + 16, x, y) + cil(7.0, z - 4, z, x, y) - cil(3.46, z - 5, z - 2, x, y, n=6)
        i_ = i_ + (cil(6.0, ZF + 0.1, ZF + 6.1, x, y) - cil(3.95, ZF - 1, ZF + 8, x, y))
    F['parafusos_punho'], F['insertos_punho'] = p, i_
    return F

# ───────── pá (3 mm, mesma furação e mesma inclinação da pá 488) ─────────
PA_DESENHO = 'gt'                    # 'gt' = cheia, só retas, com + e − recortados (29/12/2026); 'foto' = a folha arredondada copiada da foto (28/12/2026)
# 'foto':
# A pá fica ≈ 60 mm atrás da chapa: a foto de trás a aumenta e a da frente a encolhe. Cruzando as duas: 5,5 % para cada lado, já descontados.
PA_N = np.array([-0.257, 0, 0.9664]); PA_N /= np.linalg.norm(PA_N); PA_U = np.array([PA_N[2], 0, -PA_N[0]]); PA_O = np.array([36.991, 0, 32.213])
PA_OFF = PA_O @ PA_N                             # face da pá que encosta na alavanca (por trás dela; PA_N aponta para o motor)
def no_plano(t, off): M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = PA_U, [0, 1, 0], PA_N, PA_N * off; t.apply_transform(M); return t
PA_U0, PA_YC, PA_DY = BG.U_PA, BG.YC, BG.DY_PA      # furos do braço: eixo u, altura do meio e ± entre os 2 M3
# Metade de cima da pá da foto (x no volante, altura acima do meio do braço, raio), alongada de 29 para 43 mm; a de baixo é o espelho dela
# (pedido do Davi, 28/12/2026: igual ao que foi feito no AMG GT3). Simétrica: a direita e a esquerda são a mesma peça.
PA_CIMA = 43.0; _k = PA_CIMA / 29.3
PA_META = [(90.6, 12.0 * _k, 30), (97.4, 29.3 * _k, 6.5), (107.2, 29.1 * _k, 6.5), (117.3, 16.8 * _k, 45), (122.6, 4.5 * _k, 25)]
# 'gt' (escolha do Davi, 29/12/2026, depois de ver as de GT3 e protótipo): cheia, borda de fora reta onde o dedo puxa, cantos inclinados como os da chapa.
# Metade de cima; a de baixo é o espelho. O símbolo do BMW M4 GT3 (+ na direita, − na esquerda) é recortado de lado a lado, onde o piloto o vê pela abertura de cima.
PA_GT = [(90.6, 9.5, 4), (101.5, 38.0, 4), (113.0, 42.0, 4), (121.0, 28.5, 7)]      # afinada a pedido dele: era 33,4 de largura, 124,0 por fora
SIMB = dict(dir='+', esq='-'); SIMB_X, SIMB_H, SIMB_L, SIMB_T, SIMB_R = 107.8, 15.0, 13.0, 3.6, 0.8    # centro (x no volante, altura acima dos parafusos), tamanho, traço, raio
_META = PA_GT if PA_DESENHO == 'gt' else PA_META
PA_XY = [(x, PA_YC + h, r) for x, h, r in _META] + [(x, PA_YC - h, r) for x, h, r in _META[::-1]]
PA_ENFEITE = [(PA_U0 + 5.5 * k, PA_YC + d) for k in (1, 2, 3) for d in (-PA_DY, PA_DY)] if PA_DESENHO == 'foto' else []        # 3 × 2 furos Ø3,5 em linha com os parafusos, como na foto
_uv = lambda V: [((x - 58.836 + 5.9) / PA_U[0], y, r) for x, y, r in V]
def pa_uv(): return _uv(PA_XY)
def simbolo_uv(lado):
    """Contorno do + ou do − no plano da pá (sentido horário, como as aberturas da chapa)."""
    if PA_DESENHO != 'gt': return []
    u, y = _uv([(SIMB_X, PA_YC + SIMB_H, 0)])[0][:2]; a, b, r = SIMB_L / 2, SIMB_T / 2, SIMB_R
    V = [(-a, b), (a, b), (a, -b), (-a, -b)] if SIMB[lado] == '-' else [(-a, b), (-b, b), (-b, a), (b, a), (b, b), (a, b), (a, -b), (b, -b), (b, -a), (-b, -a), (-b, -b), (-a, -b)]
    return [[(u + p, y + q, r) for p, q in V]]
# do plano do volante para o plano da pá
def furos_pa(): return [(PA_U0, PA_YC + d, 3.5, 'pa') for d in (-PA_DY, PA_DY)] + [(u, y, 3.5, 'enfeite') for u, y in PA_ENFEITE]
def faz_pa(lado):
    sg = -1 if lado == 'dir' else 1; my = lambda y: sg * (y - PA_YC)                    # contorno e furos simétricos; só o símbolo muda de um lado para o outro
    s = extrude(Face(fio([(u, my(y), r) for u, y, r in pa_uv()]), [fio([(u, my(y), r) for u, y, r in V]) for V in simbolo_uv(lado)]), amount=3.0, dir=(0, 0, 1)); s = chamfer(s.faces().sort_by(Axis.Z)[-1].edges(), 0.6); s = chamfer(s.faces().sort_by(Axis.Z)[0].edges(), 0.4)
    for u, y, d, k in furos_pa(): s -= cilb(d, -1, 4, u, my(y)); s -= cilb(3.5, 1.5, 3.01, u, my(y), 6.5) if k == 'pa' else cilb(3.5, 2.6, 3.01, u, my(y), 4.3)
    return no_plano(tm_b(s), PA_OFF)
def braco_pa(): p = PA_U * max(v[0] for v in pa_uv()) + PA_N * PA_OFF - np.array(BG.dados()['eixo']['p']); return float(np.hypot(p[0], p[2]))

def T_borb(lado):
    b = BG.dados(); T = np.array(b['T'][lado], float).reshape(4, 4); T[0, 3] += 151.10; T[1, 3] += 16.76; return T, b

# ───────── exportação ─────────
def gira_mesa(m, vira):
    m = m.rotate((180, 0, 0)) if vira else m; b = m.bounding_box(); return m.translate((-(b[0] + b[3]) / 2, -(b[1] + b[4]) / 2, -b[2]))
def grava(m, *cam): t = tm_m(m) if isinstance(m, mf.Manifold) else m; t.export(os.path.join(*cam)); return t

def main():
    F = furos(); chapa, q, fora, ab = faz_chapa(F); P = []
    def peca(arq, nome, grupo, mat, expl, pos=(0, 0, 0), esp=False, **k): P.append(dict(arq=arq, nome=nome, grupo=grupo, mat=mat, expl=expl, pos=[round(float(v), 3) for v in pos], esp=esp, **k))
    tm_b(chapa, 'chapa'); export_step(chapa, os.path.join(CORTE, 'chapa_gt_4mm.step'))
    peca('chapa.stl', 'Chapa de alumínio de 4 mm — GT Edition (peça única, corte a laser ou jato d’água)', 'Chapa', 'chapa', [0, 0, 0])
    qd, na, nc = dxf_chapa(fora, ab, F, os.path.join(CORTE, 'chapa_gt_4mm.dxf'))
    json.dump(dict(area=q.area, dif=qd.symmetric_difference(q).area, aneis=na, circulos=nc), open(os.path.join(MOD, 'dxf.json'), 'w'))
    # punhos
    R, inf, _, _ = faz_punhos(q)
    for k, vira, dz in (('frente', False, 55), ('tras', True, -50)):
        for lado in ('dir', 'esq'):
            m = R[k] if lado == 'dir' else esp_m(R[k]); grava(m, MOD, f'punho_{lado}_{k}.stl'); grava(gira_mesa(m, vira), IMP, f'punho_{lado}_{k}.stl')
            peca(f'punho_{lado}_{k}.stl', f'Punho {"direito" if lado == "dir" else "esquerdo"} — metade {"da frente (4 insertos M4 por dentro, sem parafuso à vista)" if k == "frente" else "de trás (4 × M4 × 16)"}', 'Punhos', 'impresso', [85 if lado == 'dir' else -85, 0, dz])
    # ferragens
    for k, m in faz_ferragens(inf).items():
        if k.startswith('encoder') and not ENC: continue
        assert not isinstance(m, mf.Manifold) or m.status() == mf.Error.NoError, k; grava(m, MOD, k + '.stl')
    peca('parafusos_cubo.stl', '6 × M5 × 12 cabeça abaulada (chapa → espaçador)', 'Parafusos e porcas', 'aco', [0, 0, 60])
    for e in (False, True):
        s = -1 if e else 1
        peca('parafusos_punho.stl', '4 × M4 × 16 Allen (punho, por trás)', 'Parafusos e porcas', 'aco', [85 * s, 0, -80], esp=e); peca('insertos_punho.stl', '4 insertos de latão M4 × 6 × Ø6 (metade da frente)', 'Parafusos e porcas', 'latao', [85 * s, 0, 30], esp=e)
        for x, y in BOTOES:
            for k, n, mt, dz in BT.VISOR: cor = BT.led_cor(y, [b[1] for b in BOTOES]); peca(f'botao_{k}.stl', n + (f' {cor}' if mt == 'led' else ''), 'Botões', f'led_{cor}' if mt == 'led' else mt, [0, 0, dz], (s * x, y, ZF))
        if not ENC: continue
        x, y = ENC
        peca('encoder_corpo.stl', 'Botão de girar — encoder EC11', 'Botões', 'micro', [0, 0, -45], (s * x, y, ZT)); peca('encoder_porca.stl', 'Botão de girar — porca M7', 'Botões', 'aco', [0, 0, 60], (s * x, y, ZF)); peca('encoder_knob.stl', 'Botão de girar — knob comprado Ø15, eixo Ø6 meia-lua', 'Botões', 'botao', [0, 0, 100], (s * x, y, ZF + 3.4))
    os.makedirs(os.path.join(MOD, 'borboleta'), exist_ok=True); json.dump(BG.dados(), open(os.path.join(MOD, 'borboleta', 'borboleta.json'), 'w'), ensure_ascii=False, indent=1)
    for l in ('dir', 'esq'): grava(BG.ajusta(faz_pa(l)) if MECANISMO == 'anterior' else faz_pa(l), MOD, 'borboleta', f'pa_{l}.stl')
    if MECANISMO == 'anterior': BG.grava_pecas(os.path.join(MOD, 'borboleta'), IMP)
    u0, y0 = min(v[0] for v in pa_uv()), min(v[1] for v in pa_uv())
    dp = {}
    for l, nome in (('dir', 'direita_mais'), ('esq', 'esquerda_menos')):        # cada uma como o piloto a vê
        g = 1 if l == 'dir' else -1; mv = lambda V: [(g * (u - u0), y - y0, r) for u, y, r in V][::g]
        qp, na, nc = dxf_chapa(mv(pa_uv()), [mv(V) for V in simbolo_uv(l)], [(g * (u - u0), y - y0, d, k) for u, y, d, k in furos_pa()], os.path.join(CORTE, f'pa_gt_3mm_{nome}.dxf')); dp[l] = dict(area=qp.area, aneis=na, circulos=nc)
    json.dump(dp, open(os.path.join(MOD, 'dxf_pa.json'), 'w'))
    json.dump(dict(esp=ESP, zt=ZT, zf=ZF, braco_pa=braco_pa(), pecas=P,
                   furos=[dict(x=round(x, 3), y=round(y, 3), d=d, tipo=t) for x, y, d, t in F]), open(os.path.join(MOD, 'gt.json'), 'w'), ensure_ascii=False, indent=1)
    print(len(P), 'peças;', 'chapa', round(chapa.volume * 2.7 / 1000), 'g; dxf dif', round(qd.symmetric_difference(q).area, 3), 'mm²')
if __name__ == '__main__': main()
