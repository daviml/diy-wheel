#!/usr/bin/env python3
"""Volante enxuto — Audi DTM (stanoba). Gera as peças em comparativo-volantes/enxuto/audi-dtm/.

Uso:  ~/.venvs/cad/bin/python gerar.py [--vistas DIR | --so-vistas DIR]
  gera os STLs + pecas.json e roda a conferência (interferência, curso da alavanca, folgas); leva alguns minutos.
  --vistas DIR     também renderiza frente/trás/lado/baixo em PNG nesse diretório.
  --so-vistas DIR  gera e renderiza, sem a conferência.

Referencial (ver ../ESPECIFICACAO.md): mm, X = direita do piloto, Y = cima, Z = para o piloto,
origem no eixo do cubo, chapa em Z −4…0.

Tudo é medido nos STLs originais (../../audi-dtm/files); só as decisões de projeto ficam como constantes
(seção PROJETO). O mecanismo usado é o shifter_magnet_15x2.stl (suporte + alavanca impressos juntos).
"""
import json, sys, math
from pathlib import Path
import numpy as np
import trimesh
import manifold3d as mf
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

AQUI = Path(__file__).resolve().parent
ORIG = AQUI.parent.parent / 'audi-dtm' / 'files'
PLACA = ORIG / 'Formula_B1_-_Base_Drawing_without_USB_connector.stl'

# ----------------------------------------------------------------------------------------------- PROJETO
DESLOC_MEC = np.array([0.0, 0.0])  # mecanismo na posição ORIGINAL (furos M4 do suporte nos furos da caixa)
#   (versão anterior, com o cubo Ø86: 4,5 p/ fora e 10,13 p/ baixo). Com o cubo real (aba r41, corpo r36) o suporte
#   original fica a 5 mm do corpo; o conflito com o botão (56; 5,5) é resolvido pelo formato do calço (abaixo).
# CUBO REAL (Davi, 08/12): cubo curto do Vectra — aba Ø82 × 7 encostada na chapa, corpo Ø72, total 45 mm, furação 6 × 64
CUBO = dict(aba_d=82.0, aba_l=7.0, corpo_d=72.0, comp=45.0, furo_r=32.0)
# BOTÃO (troca de 08/12): preto 16 mm tipo R13-507 — furo Ø16,3; flange Ø19 × 2,2; tampa Ø13 saltando 4,5;
# rosca Ø15,65; 12,9 do assento do flange ao fundo; terminais ~4 mm além (8,5 entre si, 2,9 de largura);
# porca 19 entre faces × 3 (NÃO conferida, o desenho não dá).
BOT = dict(furo=16.3, flange_d=19.0, flange_h=2.2, tampa_d=13.0, tampa_h=4.5, rosca_d=15.65, corpo=12.9,
           term=4.0, term_dist=8.5, term_larg=2.9, porca_af=19.0, porca_h=3.0, fio=8.0)
R_PORCA = BOT['porca_af'] / math.sqrt(3)                     # 10,97 (entre cantos / 2)
Z_RESERVA = -BOT['corpo'] - BOT['term'] - BOT['fio']        # −24,9: fundo do corpo + terminal + fio
# BOTÃO SOB A BASE DA BORBOLETA: REMOVIDO (Davi, 08/12). Critério da especificação: projeção do botão (flange Ø19,
# porca ou reserva de fio) dentro da pegada do calço ou do suporte na posição ORIGINAL. A porca (r 10,97, pior giro) do
# botão (±57,2; −25,8) encosta 0,19 mm na pegada do suporte só em projeção (23 mm de distância em Z) → mantido.
TOL_REMOVER = 0.5          # sobreposição mínima (mm) da porca em projeção para remover; flange/corpo: qualquer
# CALÇO maciço (sem botão embaixo): bloco sobre os 2 furos M4 do suporte, recortado em volta da aba do cubo.
CALCO_MARG = 5.8           # da linha dos furos M4 até a ponta em X (parede 3 mm em volta do inserto M4 Ø5,6)
CALCO_LARG = 17.0          # em Y
CALCO_R_ABA = (42.0, -12.0)  # recorte: fora de r 42 (aba do cubo r 41 + 1) de Z −4 até −12
CALCO_M3 = [(52.0, -3.5), (52.0, 3.5)]   # insertos M3 pela chapa (entre os 2 M4, fora do recorte do cubo)
INS_M3 = (4.0, 8.0)        # furo p/ inserto M3 (Ø, profundidade) — face da frente do calço, parafuso vem da chapa
INS_M4 = (5.6, 10.0)       # furo p/ inserto M4 (Ø, profundidade) — face de trás, parafuso vem de dentro do suporte
ESP_PA = 4.0              # pá de metal
# Pico em pé abaixo do cubo (ver seção 8)
PICO = dict(x=0.0, y_topo=-44.5, parede=3.0, torre_h=4.0, L=57.0, H=25.0, folga_z=2.5,
            m3_x=15.0, boss_y=5.5, boss_z=9.0)

SEG = 64

# ----------------------------------------------------------------------------------------------- utilidades
def to_m(t: trimesh.Trimesh) -> mf.Manifold:
    m = mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32),
                            tri_verts=np.asarray(t.faces, np.uint32)))
    assert m.status() == mf.Error.NoError, m.status()
    return m

def to_t(m: mf.Manifold) -> trimesh.Trimesh:
    k = m.to_mesh()
    return trimesh.Trimesh(np.asarray(k.vert_properties)[:, :3], np.asarray(k.tri_verts), process=True)

def mat(lin3x4):
    A = np.eye(4); A[:3] = np.array(lin3x4, float); return A

def aplica(t, A):
    t = t.copy(); t.apply_transform(A)
    if np.linalg.det(A[:3, :3]) < 0: t.invert()
    return t

def espelho_x(t):
    return aplica(t, np.diag([-1.0, 1, 1, 1]))

def circ(cx, cy, r, n=SEG):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.c_[cx + r * np.cos(a), cy + r * np.sin(a)]

def cs_from_shapely(poly):
    polys = poly.geoms if hasattr(poly, 'geoms') else [poly]
    cont = []
    for p in polys:
        cont.append(np.asarray(p.exterior.coords)[:-1])
        cont += [np.asarray(r.coords)[:-1] for r in p.interiors]
    return mf.CrossSection(cont, mf.FillRule.EvenOdd)

def extrude(poly, z0, z1):
    return cs_from_shapely(poly).extrude(z1 - z0).translate((0, 0, z0))

def cyl(cx, cy, d, z0, z1, n=SEG):
    return mf.Manifold.cylinder(z1 - z0, d / 2, d / 2, n).translate((cx, cy, z0))

def caixa(x0, y0, z0, x1, y1, z1):
    return mf.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))

def secao(t, eixo, v):
    n = [0, 0, 0]; n[eixo] = 1; o = [0, 0, 0]; o[eixo] = v
    s = t.section(plane_origin=o, plane_normal=n)
    keep = [i for i in range(3) if i != eixo]
    return [] if s is None else [Polygon(e[:, keep]) for e in s.discrete if len(e) > 3]

def furos(t, eixo, v, dmin=0, dmax=1e9):
    """centros/diâmetros dos laços pequenos (furos) da seção (laços que não são o maior)."""
    ls = sorted(secao(t, eixo, v), key=lambda p: -abs(p.area))
    out = []
    for p in ls[1:]:
        d = 2 * math.sqrt(abs(p.area) / math.pi)
        if dmin <= d <= dmax: out.append((np.array(p.centroid.coords[0]), d))
    return out

def perto(lista, alvo, tol=1.0):
    c = min(lista, key=lambda h: np.linalg.norm(h[0] - alvo))
    assert np.linalg.norm(c[0] - alvo) < tol, (c, alvo)
    return c

def salva(nome, t):
    t = to_t(t) if isinstance(t, mf.Manifold) else t
    t.export(AQUI / nome)
    return t

# ----------------------------------------------------------------------------------------------- 1. CHAPA
# visor/index.html: placa T(-154.5,-119,-0.5) num referencial em que a placa fica em Z −2,5…1,5.
placa_orig = trimesh.load(PLACA)
A_placa_vis = mat([[1, 0, 0, -154.5], [0, 1, 0, -119], [0, 0, 1, -0.5]])
pv = aplica(placa_orig, A_placa_vis)
hub_v = [h for h in furos(pv, 2, -0.5) if 4.5 < h[1] < 6]
assert len(hub_v) == 6
c_hub = np.mean([h[0] for h in hub_v], axis=0)            # centro do padrão do cubo (no visor)
OFF = np.array([c_hub[0], c_hub[1], 1.5])                  # visor -> comum (placa: chapa em Z −4…0)
r_hub = np.mean([np.linalg.norm(h[0] - c_hub) for h in hub_v])
placa = aplica(pv, trimesh.transformations.translation_matrix(-OFF))
assert abs(placa.bounds[0, 2] + 4) < 1e-6 and abs(placa.bounds[1, 2]) < 1e-6

ls = sorted(secao(placa, 2, -2.0), key=lambda p: -abs(p.area))
contorno = Polygon(ls[0].exterior.coords)
recortes = [Polygon(p.exterior.coords) for p in ls[1:] if abs(p.area) > 500]          # 4 aberturas das mãos
furos_placa = [(np.array(p.centroid.coords[0]), 2 * math.sqrt(abs(p.area) / math.pi))
               for p in ls[1:] if abs(p.area) <= 500]
assert len(recortes) == 4 and len(furos_placa) == 28, (len(recortes), len(furos_placa))
botoes_xy = sorted([h[0] for h in furos_placa if 11 < h[1] < 13], key=lambda c: (c[0], c[1]))
m3_orig = [h[0] for h in furos_placa if 2.5 < h[1] < 4]
assert len(botoes_xy) == 12 and len(m3_orig) == 10

# ----------------------------------------------------------------------------------------------- 2. PUNHOS
def T(tx, ty, tz, sx=1, sy=1, sz=1): return mat([[sx, 0, 0, tx], [0, sy, 0, ty], [0, 0, sz, tz]])
PUNHOS = {  # visor/index.html (tabela AUDI)
    'punho_frente_esq': ('handle_front_left', T(-238.5, -109.6, 1.5)),
    'punho_tras_esq':   ('handle_back_left', T(-238.5, 100.4, -2.5, 1, -1, -1)),
    'punho_frente_dir': ('handle_front_right', T(-11.5, -109.6, 1.5)),
    'punho_tras_dir':   ('handle_back_right', T(-11.5, 100.4, -2.5, 1, -1, -1)),
}
punhos = {}
for nome, (f, A) in PUNHOS.items():
    t = aplica(trimesh.load(ORIG / f'{f}.stl'), A)
    t.apply_translation(-OFF)
    zf = t.bounds[0, 2] + 0.5 if 'frente' in nome else t.bounds[1, 2] - 0.5
    fh = furos(t, 2, zf, 2.5, 4)
    assert len(fh) == 3, (nome, fh)
    # alinhar os 3 furos do punho com os 3 furos da chapa mais próximos (só translação em XY)
    pares = [(c, min(m3_orig, key=lambda q: np.linalg.norm(q - c))) for c, _ in fh]
    d = np.mean([q - c for c, q in pares], axis=0)
    t.apply_translation([d[0], d[1], 0])
    punhos[nome] = (t, d, [q for _, q in pares])
furos_punho = [q for nome in punhos for q in punhos[nome][2]]
furos_punho = list({(round(q[0], 2), round(q[1], 2)): q for q in furos_punho}.values())
assert len(furos_punho) == 6
fechados = [q for q in m3_orig if min(np.linalg.norm(q - p) for p in furos_punho) > 1]
assert len(fechados) == 4

# ----------------------------------------------------------------------------------------------- 3. MECANISMO
# shifter.stl (padrão) e shifter_magnet_15x2.stl (ímã 15×2) são a mesma peça; a versão ímã vem girada 180° em Y.
# A montagem do visor é para as peças separadas de shifter.stl na posição de impressão.
sh = sorted(trimesh.load(ORIG / 'shifter.stl').split(only_watertight=False), key=lambda g: -g.volume)
mg = sorted(trimesh.load(ORIG / 'shifter_magnet_15x2.stl').split(only_watertight=False), key=lambda g: -g.volume)
A_BR_VIS = T(-79.6, 114.3, -28.5, 1, -1, -1)                          # suporte câmbio dir. (visor)
A_LEV_VIS = mat([[1, 0, 0, -66.3], [0, 0, -1, 9.7], [0, 1, 0, -132.7]])  # alavanca câmbio dir. (visor)
def mag_no_visor(mag, orig, A):
    t = aplica(mag, np.diag([-1.0, 1, -1, 1]))
    t.apply_translation(orig.bounds[0] - t.bounds[0])
    return aplica(t, A)
br_v = mag_no_visor(mg[0], sh[0], A_BR_VIS)    # referencial do visor = da caixa (base_*.stl)
lev_v = mag_no_visor(mg[1], sh[1], A_LEV_VIS)

# furos de montagem do suporte (face de cima, encostava atrás da caixa em Z_vis −28,5)
fm = sorted([h for h in furos(br_v, 2, -29.0) if 3.5 < h[1] < 4.5], key=lambda h: h[0][0])
assert len(fm) == 2
# furos da caixa onde o suporte parafusava (face de trás da caixa, Z_vis −27)
base = trimesh.load(ORIG / 'base_no_clutch.stl')
fb = sorted([h for h in furos(base, 2, -27.0) if 5.5 < h[1] < 6.5 and h[0][0] > 0], key=lambda h: h[0][0])
assert len(fb) == 2 and abs((fb[1][0][0] - fb[0][0][0]) - (fm[1][0][0] - fm[0][0][0])) < 0.05
corr_br = fb[0][0] - fm[0][0]                    # correção do visor (o suporte estava fora dos furos da caixa)
# pivô: furo do suporte (eixo Y) e anel da alavanca
piv_br = perto(furos(br_v, 1, 12.0), np.array([36.4, -44.6]))
piv_lev = perto(furos(lev_v, 1, 0.0), np.array([34.45, -42.76]))
corr_lev = np.array([piv_br[0][0] - piv_lev[0][0], 0, piv_br[0][1] - piv_lev[0][1]])
# visor -> comum para o mecanismo: a caixa tem o cubo na origem; a chapa da frente ficava em Z_vis −2,5…1,5
desl = np.array([corr_br[0] + DESLOC_MEC[0], corr_br[1] + DESLOC_MEC[1], -1.5])
A_desl = trimesh.transformations.translation_matrix(desl)
suporte_d = aplica(br_v, A_desl)
alav_d = aplica(lev_v, trimesh.transformations.translation_matrix(desl + corr_lev))
PIVO = np.array([piv_br[0][0] + desl[0], piv_br[0][1] + desl[2]])  # (X, Z) do eixo do pivô (eixo paralelo a Y)
FUROS_M4 = [np.array([h[0][0] + desl[0], h[0][1] + desl[1]]) for h in fm]
Z_MONT = suporte_d.bounds[1, 2]                    # face de montagem do suporte (−30)

# ímãs 15×2: alojamentos medidos (bolso Ø15,2 × 2,5 no fundo do suporte, aberto p/ dentro; e na alavanca, aberto p/ trás)
b_sup = perto(furos(suporte_d, 2, -59.5), np.array([58.41, -1.69]) + desl[:2], 1.0)
b_alv = perto(furos(alav_d, 2, alav_d.bounds[0, 2] + 0.5), np.array([56.3 + corr_lev[0], -1.68]) + desl[:2], 1.0)
def fundo(t, xy, de_cima):
    o = [xy[0], xy[1], 500 if de_cima else -500]; d = [0, 0, -1 if de_cima else 1]
    z = sorted(t.ray.intersects_location([o], [d])[0][:, 2]); return z
zs_sup = fundo(suporte_d, b_sup[0], True)      # [fundo ext, fundo do bolso, ...]
zs_alv = fundo(alav_d, b_alv[0], False)        # de trás p/ frente: [fundo do bolso, face da frente]
Z_IMA_SUP = zs_sup[1]                          # fundo do bolso do suporte (ímã apoiado aqui, sobe 2 mm)
Z_IMA_ALV = zs_alv[0]                          # fundo do bolso da alavanca (ímã desce 2 mm)
imas_d = [cyl(*b_sup[0], 15.0, Z_IMA_SUP, Z_IMA_SUP + 2.0), cyl(*b_alv[0], 15.0, Z_IMA_ALV - 2.0, Z_IMA_ALV)]

# microswitch: 2 furos Ø2,4 (M2,5) 10 mm entre si, eixo X, na parede interna; corpo 20 × 10 × 6,4 (não conferido)
ms = sorted([h for h in furos(suporte_d, 0, 58.4 + desl[0], 2, 3)], key=lambda h: h[0][0])
assert len(ms) == 2
ms_y = np.mean([h[0][0] for h in ms]); ms_z = ms[0][0][1]
# face interna da parede (onde o corpo encosta): raio a partir de dentro
def face_int(z):
    o = [30 + desl[0], ms_y, z]
    x = sorted(suporte_d.ray.intersects_location([o], [[1, 0, 0]])[0][:, 0]); return x[0]
# corpo: furos a 2,17 mm do topo, base do corpo no plano do fundo da parede (batente da alavanca). Folga 0,3 da parede.
x_par = min(face_int(z) for z in np.linspace(ms_z + 2.17 - 10, ms_z + 2.17, 21)) - 0.3
MS = dict(x0=x_par - 6.4, x1=x_par, y0=ms_y - 10, y1=ms_y + 10, z1=ms_z + 2.17, z0=ms_z + 2.17 - 10)
micro_d = caixa(MS['x0'], MS['y0'], MS['z0'], MS['x1'], MS['y1'], MS['z1'])

# ----------------------------------------------------------------------------------------------- 5. PÁ PLANA
pa_orig = trimesh.load(ORIG / 'paddle_right.stl')
A_PA_VIS = T(-36.7, 121.2, -53.7, 1, -1, -1)
pa_v = aplica(pa_orig, A_PA_VIS)
zs = np.linspace(pa_v.bounds[0, 2] + 0.05, pa_v.bounds[1, 2] - 0.05, 41)
silh = unary_union([Polygon(p.exterior.coords) for z in zs for p in secao(pa_v, 2, z)
                    if abs(p.area) > 500]).buffer(0).simplify(0.05)
rasgos = [p for p in secao(pa_v, 2, float(np.mean(pa_v.bounds[:, 2]))) if abs(p.area) < 100]
assert len(rasgos) == 2 and silh.geom_type == 'Polygon'
pa_poly = Polygon(silh.exterior.coords, [r.exterior.coords for r in rasgos])
# furos M3 da alavanca (eixo Z), já na posição final
fl = sorted([h for h in furos(alav_d, 2, alav_d.bounds[0, 2] + 1.0, 3, 4)], key=lambda h: h[0][1])
assert len(fl) == 2
rc = sorted([np.array(r.centroid.coords[0]) for r in rasgos], key=lambda c: c[1])
rx0, rx1 = rasgos[0].bounds[0], rasgos[0].bounds[2]
# pá encostada atrás da alavanca; parafuso na ponta de DENTRO do rasgo (pá o mais p/ fora possível: o fundo do
# suporte vai até X 74 no visor e a pá começa em 70,3 — pela foto 20210701_181046 a pá fica atrás da alavanca)
dy = fl[0][0][1] - rc[0][1]
dx = fl[0][0][0] - (rx0 + 1.6)          # centro do parafuso a 1,6 mm (raio) da ponta interna do rasgo
Z_PA_FRENTE = alav_d.bounds[0, 2]
from shapely import affinity
pa_poly_d = affinity.translate(pa_poly, dx, dy)
pa_d = extrude(pa_poly_d, Z_PA_FRENTE - ESP_PA, Z_PA_FRENTE)

# ----------------------------------------------------------------------------------------------- 4. CALÇO
# botões sob o mecanismo (posição original): pegada do suporte + calço
peg_sup = unary_union([Polygon(q) for q in to_m(suporte_d).project().to_polygons()]).buffer(0)
y_c = FUROS_M4[0][1]
x_c0 = FUROS_M4[0][0] - CALCO_MARG; x_c1 = FUROS_M4[1][0] + CALCO_MARG
peg_calco = box(x_c0, y_c - CALCO_LARG / 2, x_c1, y_c + CALCO_LARG / 2)
pegada = unary_union([peg_sup, peg_calco])
REMOVIDOS, AVALIACAO = [], []
for c in [c for c in botoes_xy if c[0] > 0]:
    P_ = Point(*c)
    pen = R_PORCA - P_.distance(pegada) if not pegada.contains(P_) else 99.0   # > 0: porca entra na pegada
    sai = (P_.buffer(BOT['flange_d'] / 2).intersects(pegada) or P_.buffer(BOT['rosca_d'] / 2).intersects(pegada)
           or pen > TOL_REMOVER)
    AVALIACAO.append((c, pen, sai))
    if sai: REMOVIDOS += [c, np.array([-c[0], c[1]])]
botoes_orig = botoes_xy
botoes_xy = [c for c in botoes_xy if min(np.linalg.norm(c - r) for r in REMOVIDOS) > 0.5] if REMOVIDOS else botoes_xy
calco_d = extrude(peg_calco, Z_MONT, -4.0) - (cyl(0, 0, 2 * CALCO_R_ABA[0], CALCO_R_ABA[1], -3.99, 128))
FUROS_CALCO = [np.array(c) for c in CALCO_M3]
for f in FUROS_CALCO:
    calco_d = calco_d - cyl(f[0], f[1], INS_M3[0], -4.0 - INS_M3[1], -4.0 + 0.01)
for f in FUROS_M4:
    calco_d = calco_d - cyl(f[0], f[1], INS_M4[0], Z_MONT - 0.01, Z_MONT + INS_M4[1])
PAREDE_M3 = min(min(peg_calco.exterior.distance(Point(*c)), Point(*c).distance(Point(0, 0)) - CALCO_R_ABA[0])
                for c in CALCO_M3) - INS_M3[0] / 2
PAREDE_M4 = min(peg_calco.exterior.distance(Point(*f)) for f in FUROS_M4) - INS_M4[0] / 2

# ----------------------------------------------------------------------------------------------- 8. PICO + BERÇO
# Deitada (51 × 21 paralela à chapa) não cabe em nenhum lugar livre (ver NOTAS). Vai EM PÉ, abaixo do cubo:
# placa de circuito no plano XZ, eixo longo em X, presa por 4 torres M2 (47 × 11,4) numa parede vertical.
P = PICO
yw1 = P['y_topo']; yw0 = yw1 - P['parede']                 # parede do berço (face de cima = mais perto do cubo)
yb1 = yw0 - P['torre_h']; yb0 = yb1 - 1.0                   # placa da Pico (1 mm), componentes p/ baixo (−Y)
zc = -4.0 - P['folga_z'] - 10.5                             # centro da Pico em Z
berco = caixa(-P['L'] / 2, yw0, zc - P['H'] / 2, P['L'] / 2, yw1, -4.0)
for sx in (-1, 1):
    for sz in (-1, 1):
        tx, tz = sx * 47.0 / 2, zc + sz * 11.4 / 2
        t = mf.Manifold.cylinder(P['torre_h'] + 0.01, 2.5, 2.5, SEG).rotate((90, 0, 0)).translate((tx, yw0 + 0.01, tz))
        f = mf.Manifold.cylinder(P['torre_h'] + 2.0, 0.9, 0.9, SEG).rotate((90, 0, 0)).translate((tx, yw0 + 1.0, tz))
        berco = berco + t - f
    bx = sx * P['m3_x']
    berco = berco + caixa(bx - 4.5, yw1 - P['boss_y'], -4.0 - P['boss_z'], bx + 4.5, yw1, -4.0)
    berco = berco - cyl(bx, yw1 - P['boss_y'] / 2, INS_M3[0], -4.0 - INS_M3[1], -3.99)
pcb = caixa(-25.5, yb0, zc - 10.5, 25.5, yb1, zc + 10.5)
plug = caixa(25.5, yb0 - 5.0, zc - 5.25, 25.5 + 12.0, yb0 + 1.0, zc + 5.25)   # plugue micro-USB 12 × 10,5 × 6 (estimado)
berco_d = berco.translate((P['x'], 0, 0))
pico_d = (pcb + plug).translate((P['x'], 0, 0))
FUROS_PICO = [np.array([P['x'] + sx * P['m3_x'], yw1 - P['boss_y'] / 2]) for sx in (-1, 1)]

# ----------------------------------------------------------------------------------------------- CHAPA nova
def furo(c, d): return Point(c[0], c[1]).buffer(d / 2, quad_segs=SEG // 4)
furos_novos = ([furo(c, BOT['furo']) for c in botoes_xy] +
               [furo((CUBO['furo_r'] * math.cos(math.radians(30 + 60 * k)), CUBO['furo_r'] * math.sin(math.radians(30 + 60 * k))), 5.2)
                for k in range(6)] +
               [furo(c, 3.2) for c in furos_punho] +
               [furo((sx * c[0], c[1]), 3.2) for c in FUROS_CALCO for sx in (1, -1)] +
               [furo(c, 3.2) for c in FUROS_PICO])
chapa_poly = contorno.difference(unary_union(recortes + furos_novos))
chapa = extrude(chapa_poly, -4.0, 0.0)

# ----------------------------------------------------------------------------------------------- 6. BOTÕES / 7. CUBO
def botao(c):
    x, y = c; B_ = BOT
    hexa = mf.CrossSection([circ(x, y, R_PORCA, 6)]).extrude(B_['porca_h']).translate((0, 0, -4.0 - B_['porca_h']))
    corpo = cyl(x, y, B_['rosca_d'], -B_['corpo'], 0.0)
    t = [caixa(x + sx * B_['term_dist'] / 2 - 0.4, y - B_['term_larg'] / 2, -B_['corpo'] - B_['term'],
               x + sx * B_['term_dist'] / 2 + 0.4, y + B_['term_larg'] / 2, -B_['corpo'] + 0.01) for sx in (-1, 1)]
    return (cyl(x, y, B_['flange_d'], 0.0, B_['flange_h']) + cyl(x, y, B_['tampa_d'], B_['flange_h'] - 0.01,
            B_['flange_h'] + B_['tampa_h']) + corpo + hexa + t[0] + t[1])
botoes = mf.Manifold.batch_boolean([botao(c) for c in botoes_xy], mf.OpType.Add)
z_aba = -4.0 - CUBO['aba_l']; z_fim = -4.0 - CUBO['comp']
cubo = cyl(0, 0, CUBO['aba_d'], z_aba, -4.0, 128) + cyl(0, 0, CUBO['corpo_d'], z_fim, z_aba + 0.01, 128)
for k in range(6):
    a = math.radians(30 + 60 * k)
    cubo = cubo - cyl(CUBO['furo_r'] * math.cos(a), CUBO['furo_r'] * math.sin(a), 5.2, z_fim - 0.1, -3.9)

# ----------------------------------------------------------------------------------------------- LADO ESQUERDO
M_ESP = lambda m: m.mirror((1, 0, 0))
suporte_e = espelho_x(suporte_d); alav_e = espelho_x(alav_d)
pecas_mec = {
    'borboleta_suporte_dir.stl': to_m(suporte_d), 'borboleta_suporte_esq.stl': to_m(suporte_e),
    'borboleta_alavanca_dir.stl': to_m(alav_d), 'borboleta_alavanca_esq.stl': to_m(alav_e),
}
imas = mf.Manifold.batch_boolean(imas_d + [M_ESP(i) for i in imas_d], mf.OpType.Add)
micro = micro_d + M_ESP(micro_d)
pa_e = M_ESP(pa_d); calco_e = M_ESP(calco_d)

# ----------------------------------------------------------------------------------------------- SALVAR
SAIDA = [
    ('chapa.stl', chapa, 'Chapa frontal 4 mm', 'aluminio', 'cortar'),
    ('punho_frente_esq.stl', punhos['punho_frente_esq'][0], 'Punho esq. (frente)', 'punho', 'imprimir'),
    ('punho_tras_esq.stl', punhos['punho_tras_esq'][0], 'Punho esq. (trás)', 'punho', 'imprimir'),
    ('punho_frente_dir.stl', punhos['punho_frente_dir'][0], 'Punho dir. (frente)', 'punho', 'imprimir'),
    ('punho_tras_dir.stl', punhos['punho_tras_dir'][0], 'Punho dir. (trás)', 'punho', 'imprimir'),
    ('borboleta_suporte_dir.stl', suporte_d, 'Borboleta dir. · suporte (original ímã 15×2)', 'impresso', 'imprimir'),
    ('borboleta_suporte_esq.stl', suporte_e, 'Borboleta esq. · suporte (original ímã 15×2)', 'impresso', 'imprimir'),
    ('borboleta_alavanca_dir.stl', alav_d, 'Borboleta dir. · alavanca', 'impresso', 'imprimir'),
    ('borboleta_alavanca_esq.stl', alav_e, 'Borboleta esq. · alavanca', 'impresso', 'imprimir'),
    ('calco_dir.stl', calco_d, 'Calço dir. (novo)', 'impresso', 'imprimir'),
    ('calco_esq.stl', calco_e, 'Calço esq. (novo)', 'impresso', 'imprimir'),
    ('pa_dir.stl', pa_d, 'Pá dir. alumínio 4 mm (plana)', 'aluminio', 'cortar'),
    ('pa_esq.stl', pa_e, 'Pá esq. alumínio 4 mm (plana)', 'aluminio', 'cortar'),
    ('imas.stl', imas, 'Ímãs Ø15 × 2 (4)', 'ima', 'comprar'),
    ('microswitch.stl', micro, 'Microswitch (bloco 20 × 10 × 6,4)', 'aco', 'comprar'),
    ('botoes.stl', botoes, f'Botões pretos 16 mm ({len(botoes_xy)})', 'botao', 'comprar'),
    ('berco_pico.stl', berco_d, 'Berço da Pico (novo)', 'impresso', 'imprimir'),
    ('pico.stl', pico_d, 'Raspberry Pi Pico + plugue', 'pcb', 'comprar'),
    ('cubo_ref.stl', cubo, 'Cubo curto do Vectra (referência: aba Ø82, corpo Ø72, 45 mm)', 'fantasma', 'referencia'),
]

# ----------------------------------------------------------------------------------------------- CONFERÊNCIA
def gira(m, ang, lado=1):
    """gira em torno do eixo do pivô (paralelo a Y). ang > 0 = puxar a pá (ponta vai para +Z)."""
    px, pz = PIVO[0] * lado, PIVO[1]
    return m.translate((-px, 0, -pz)).rotate((0, -ang * lado, 0)).translate((px, 0, pz))

def conferir(malhas, argv):
    M = {n: to_m(t) for n, t in malhas.items()}
    print('\n== estanque / corpo único (peças novas) ==')
    for n in ['chapa.stl', 'calco_dir.stl', 'calco_esq.stl', 'berco_pico.stl', 'pa_dir.stl', 'pa_esq.stl']:
        t = malhas[n]
        print(f'  {n:24s} estanque={t.is_watertight} corpos={t.body_count} vol={t.volume:.0f} mm³')
    print('\n== interferência (volume da interseção, mm³) ==')
    nomes = list(M); ruins = 0
    for i in range(len(nomes)):
        for j in range(i + 1, len(nomes)):
            v = (M[nomes[i]] ^ M[nomes[j]]).volume()
            if v > 0.01:
                ruins += 1; print(f'  !! {nomes[i]} × {nomes[j]}: {v:.3f}')
    print(f'  pares com interferência: {ruins} de {len(nomes) * (len(nomes) - 1) // 2}')

    print('\n== curso da alavanca (lado dir.; o esq. é espelho) ==')
    movel = M['borboleta_alavanca_dir.stl'] + M['pa_dir.stl'] + to_m(to_t(imas_d[1]))
    fixos = [n for n in M if not n.endswith('_dir.stl') or n.startswith(('calco', 'punho'))]
    fixos = [n for n in fixos if n not in ('imas.stl',)] + ['_ima_sup', '_supd']
    FIX = dict(M); FIX['_ima_sup'] = imas_d[0]; FIX['_supd'] = M['borboleta_suporte_dir.stl']
    FIX['imas.stl'] = None
    def bate(ang):
        g = gira(movel, ang)
        hits = [(n, (g ^ FIX[n]).volume()) for n in fixos if FIX.get(n) is not None]
        return [(n, v) for n, v in hits if v > 0.01]
    def limite(sinal):
        lo, hi = 0.0, 15.0
        if not bate(sinal * hi): return hi, []
        for _ in range(30):
            md = (lo + hi) / 2
            (hi := md) if bate(sinal * md) else (lo := md)
        return lo, bate(sinal * hi)
    puxa, com = limite(+1); repo, com2 = limite(-1)
    ponta = max(np.linalg.norm(np.array([x, z]) - PIVO) for x, _, z in malhas['pa_dir.stl'].vertices)
    print(f'  puxar: {puxa:.2f}° até bater em {[n for n, _ in com]} -> ponta da pá anda {math.radians(puxa) * ponta:.1f} mm (raio {ponta:.0f})')
    print(f'  soltar (ímãs puxam): {repo:.2f}° até encostar em {[n for n, _ in com2]}')
    for ang in (puxa - 0.05, -(repo - 0.05)):
        hits = bate(ang)
        print(f'  a {ang:+.2f}°: interferências {hits}')

    print('\n== medidas ==')
    pa = M['pa_dir.stl']
    print(f'  pá em repouso: face da frente Z = {Z_PA_FRENTE:.2f}; até a face de trás da chapa (Z −4): {-4 - Z_PA_FRENTE:.2f} mm')
    zp = malhas['punho_tras_dir.stl'].bounds[0, 2]
    print(f'  face de trás do punho Z = {zp:.2f} -> distância em Z até a pá: {zp - Z_PA_FRENTE:.2f} mm; '
          f'menor distância 3D pá × punho: {pa.min_gap(M["punho_tras_dir.stl"], 100):.2f} mm')
    mec = M['borboleta_suporte_dir.stl'] + M['borboleta_alavanca_dir.stl'] + pa
    print(f'  mecanismo × cubo_ref: {mec.min_gap(M["cubo_ref.stl"], 50):.2f} mm; calço × cubo_ref: '
          f'{M["calco_dir.stl"].min_gap(M["cubo_ref.stl"], 50):.2f} mm')
    fio = mf.Manifold.batch_boolean([cyl(c[0], c[1], BOT['rosca_d'], Z_RESERVA, -4.0) for c in botoes_xy], mf.OpType.Add)
    porca = mf.Manifold.batch_boolean([cyl(c[0], c[1], 2 * R_PORCA, -4.0 - BOT['porca_h'], -4.0) for c in botoes_xy], mf.OpType.Add)
    reserva = M['botoes.stl'] + fio + porca     # corpo + 4 terminal + 8 fio (Ø rosca) e porca em qualquer giro
    print(f'  parede mínima: insertos M3 do calço {PAREDE_M3:.2f} mm; insertos M4 {PAREDE_M4:.2f} mm')
    for c, pen, sai in AVALIACAO:
        print(f'  botão {tuple(np.round(c, 2))}: {"REMOVIDO" if sai else "fica"} (porca no pior giro entra {pen:.2f} mm na pegada suporte+calço)')
    print(f'  botões: {len(botoes_orig)} -> {len(botoes_xy)}; removidos {[tuple(np.round(r, 2)) for r in REMOVIDOS]}')
    print(f'  mecanismo × botões: {mec.min_gap(M["botoes.stl"], 50):.2f} mm (com terminal + 8 mm de fio e porca em qualquer giro: '
          f'{mec.min_gap(reserva, 50):.2f})')
    print(f'  calço × reserva dos botões (porca em qualquer giro, terminal + 8 mm de fio): {M["calco_dir.stl"].min_gap(reserva, 50):.2f} mm')
    pc = M['pico.stl'] + M['berco_pico.stl']
    for n in ['cubo_ref.stl', 'botoes.stl', 'calco_dir.stl', 'calco_esq.stl', 'borboleta_suporte_dir.stl',
              'punho_tras_dir.stl', 'punho_tras_esq.stl']:
        print(f'  Pico+berço × {n}: {pc.min_gap(M[n], 80):.2f} mm')
    print(f'  Pico+berço × reserva dos botões (terminal + 8 mm fio, porca): {pc.min_gap(reserva, 80):.2f} mm')
    print(f'  Pico (placa+plugue) × chapa: {M["pico.stl"].min_gap(M["chapa.stl"], 80):.2f} mm')
    print('\n== botões 16 mm na chapa ==')
    cs = botoes_xy; pares = sorted(((np.linalg.norm(cs[i] - cs[j]), i, j) for i in range(len(cs)) for j in range(i + 1, len(cs))))
    for d, i, j in pares[:8]:
        print(f'  centros {tuple(cs[i].round(1))} × {tuple(cs[j].round(1))}: {d:.2f} mm (parede entre furos {d - BOT["furo"]:.2f}; '
              f'flanges {d - BOT["flange_d"]:+.2f}; porcas canto-a-canto {d - 2 * R_PORCA:+.2f})')
    outros = [furo(c, 3.2) for c in furos_punho] + [furo(c, 3.2) for c in FUROS_PICO] + \
             [furo((sx * c[0], c[1]), 3.2) for c in FUROS_CALCO for sx in (1, -1)] + \
             [furo((CUBO['furo_r'] * math.cos(math.radians(30 + 60 * k)), CUBO['furo_r'] * math.sin(math.radians(30 + 60 * k))), 5.2) for k in range(6)]
    borda = contorno.exterior
    for c in sorted(cs, key=lambda c: (c[0] < 0, -c[1])):
        if c[0] < 0: continue
        h = furo(c, BOT['furo'])
        db = h.distance(borda); dr = min(h.distance(r) for r in recortes); do = min(h.distance(o) for o in outros)
        dv = min(np.linalg.norm(c - q) for q in cs if np.linalg.norm(c - q) > 1e-6) - BOT['furo']
        fl = BOT['flange_d'] / 2 - BOT['furo'] / 2
        print(f'  botão {tuple(c.round(2))}: parede até borda {db:.2f}, recorte {dr:.2f}, outro furo {do:.2f}, botão vizinho {dv:.2f}'
              f'{"  << flange passa da borda/recorte" if min(db, dr) < fl else ""}'
              f'{"  << porca (canto) passa da borda/recorte" if min(db, dr) < R_PORCA - BOT["furo"] / 2 else ""}')
    pf_ = unary_union([Polygon(q) for q in to_m(malhas['punho_frente_dir.stl']).project().to_polygons()]).buffer(0)
    for c in cs:
        if c[0] > 0 and Point(*c).buffer(BOT['flange_d'] / 2).intersects(pf_):
            print(f'  !! flange do botão {tuple(c.round(1))} sobre o punho da frente')
    # recorte dos dedos: abertura da chapa menos a sombra do punho da frente
    import shapely
    pf = to_m(malhas['punho_frente_dir.stl']).project()
    sombra = unary_union([Polygon(q) for q in pf.to_polygons()]).buffer(0)
    for r in sorted([r for r in recortes if r.centroid.x > 0], key=lambda r: -r.centroid.y):
        livre = r.difference(sombra)
        livre = max(livre.geoms, key=lambda g: g.area) if hasattr(livre, 'geoms') else livre
        x0, y0, x1, y1 = livre.bounds; mic = shapely.maximum_inscribed_circle(livre)
        print(f'  recorte {"de cima" if r.centroid.y > 0 else "de baixo"} (dir.): abertura {r.bounds[2]-r.bounds[0]:.1f} × '
              f'{r.bounds[3]-r.bounds[1]:.1f}; livre c/ punho {x1-x0:.1f} (X) × {y1-y0:.1f} (Y), área {livre.area:.0f} mm², '
              f'maior círculo Ø{2*mic.length:.1f}')
    print('\n== correções e posições ==')
    print(f'  OFF visor->comum (placa) = {OFF.round(3)}; raio do padrão original (70) = {r_hub:.3f} -> fechado; novo r = {CUBO['furo_r']}')
    for n, (t, d, _) in punhos.items(): print(f'  {n}: deslocado {d.round(2)} p/ casar os furos com a chapa')
    print(f'  suporte: correção do visor p/ os furos da caixa {corr_br.round(2)}, + deslocamento de projeto {DESLOC_MEC}')
    print(f'  alavanca: correção p/ ficar concêntrica ao pivô {corr_lev.round(2)}; pivô (X,Z) = {PIVO.round(2)}')
    print(f'  furos M4 do suporte: {[f.round(2) for f in FUROS_M4]}; M3 do calço: {[f.round(2) for f in FUROS_CALCO]}; Z de montagem {Z_MONT:.2f}')
    print(f'  pá: deslocada ({dx:.2f}, {dy:.2f}) em XY a partir do visor; Pico: furos M3 {[f.round(2) for f in FUROS_PICO]}')
    print(f'  microswitch: {dict((k, round(v, 2)) for k, v in MS.items())}')
    if '--vistas' in argv:
        vistas(malhas, Path(argv[argv.index('--vistas') + 1]))

CORES = {'aluminio': '#b8bcc2', 'impresso': '#3a6ea5', 'punho': '#444444', 'botao': '#202020', 'aco': '#d08030',
         'ima': '#c03030', 'pcb': '#2a9d4a', 'fantasma': '#f0e0a0'}
def vistas(malhas, pasta):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    pasta.mkdir(parents=True, exist_ok=True)
    mat_de = {n: ma for n, _, _, ma, _ in SAIDA}
    VS = {'frente': (0, -90, 'z'), 'tras': (0, 90, 'z'), 'lado_dir': (0, 0, 'x'), 'baixo': (-90, -90, 'y'),
          'iso_tras': (25, 130, None)}  # eixos do matplotlib: (X, −Z, Y) — mantém a mão direita
    L = np.array([0.3, 0.4, 0.85]); L /= np.linalg.norm(L)
    for nome, (el, az, _) in VS.items():
        fig = plt.figure(figsize=(14, 9)); ax = fig.add_subplot(projection='3d', proj_type='ortho')
        for n, t in malhas.items():
            if n == 'cubo_ref.stl' and nome in ('frente',): continue
            tt = t
            sh = 0.35 + 0.65 * np.abs(tt.face_normals @ L)
            c = np.array(matplotlib.colors.to_rgb(CORES[mat_de[n]]))
            ax.add_collection3d(Poly3DCollection(tt.triangles[:, :, [0, 2, 1]] * np.array([1, -1, 1]), facecolors=np.clip(c * sh[:, None], 0, 1),
                                                 linewidths=0, alpha=0.35 if n == 'cubo_ref.stl' else 1))
        ax.set_xlim(-150, 150); ax.set_ylim(-150, 150); ax.set_zlim(-150, 150)
        ax.set_xlabel('X'); ax.set_ylabel('−Z'); ax.set_zlabel('Y'); ax.view_init(el, az); ax.set_box_aspect((1, 1, 1))
        ax.set_title(nome); plt.tight_layout(); plt.savefig(pasta / f'vista_{nome}.png', dpi=80); plt.close()
    print('  vistas em', pasta)

if __name__ == '__main__':
    malhas = {}
    for nome, m, rot, matl, orig in SAIDA:
        malhas[nome] = salva(nome, m)
    json.dump({'nome': 'Audi DTM', 'pecas': [{'arquivo': n, 'rotulo': r, 'material': ma, 'origem': o}
                                            for n, _, r, ma, o in SAIDA]},
              open(AQUI / 'pecas.json', 'w'), ensure_ascii=False, indent=1)
    print('gerado:', len(SAIDA), 'STLs em', AQUI)
    if '--so-vistas' in sys.argv:
        vistas(malhas, Path(sys.argv[sys.argv.index('--so-vistas') + 1]))
    else:
        conferir(malhas, sys.argv)
