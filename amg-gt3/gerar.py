"""Peças novas do AMG GT3 para o visor (amg-gt3/modelos/*.stl), no referencial da montagem do autor
(o mesmo de amg-gt3/malha/amg.bin: X = direita, Y = cima, Z = para o piloto, mm).

Rode:  ~/.venvs/cad/bin/python amg-gt3/gerar.py

09/12/2026 — cubo original (Hub v1 + placa traseira + 4 × M5 × 70) sai; a chapa vai direto no cubo curto do Vectra
(o mesmo do diy-dd e do enxuto: aba Ø82 × 7, corpo Ø72, 45 mm; frente 6 × M5 em Ø64, base 6 × Ø70).
- chapa.stl: a chapa do autor refeita a partir de seções da malha (mesmo contorno, mesmos furos, mesmo chanfro da
  frente em degraus de 0,25 mm), sem os 4 furos escareados do cubo antigo e com 6 × Ø5,5 em círculo de 64.
  Os 2 M4 de cada borboleta saem de lado a lado (8 mm) para a vertical (16 mm entre centros), escareados pela frente.
- cubo_vectra.stl: cubo encostado atrás da chapa.
- parafusos_cubo.stl: 6 × M5 × 10 cabeça abaulada (ISO 7380) pela frente da chapa, rosqueados na aba do cubo.
"""
import json, os, sys
import numpy as np, trimesh, shapely
from shapely import affinity
from shapely.geometry import Point, Polygon
import manifold3d as mf

AQUI = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(AQUI, 'malha')
OUT = os.path.join(AQUI, 'modelos'); os.makedirs(OUT, exist_ok=True)

meta = json.load(open(os.path.join(MOD, 'amg.json'))); BIN = open(os.path.join(MOD, 'amg.bin'), 'rb').read()
def malha(i):
    p = meta[i]
    P = np.frombuffer(BIN, np.float32, p['p'][1], p['p'][0]).reshape(-1, 3)
    I = np.frombuffer(BIN, np.uint32, p['i'][1], p['i'][0]).reshape(-1, 3)
    return trimesh.Trimesh(P, I, process=False)

# ---- referência: centro do círculo dos 4 furos do cubo antigo (Ø70) na chapa ----
C = np.array([-151.10, -16.76])
Z_TRAS, Z_FRENTE = 2.104, 6.604           # faces da chapa (4,5 mm)
R_ANTIGO = 35.0                            # 4 × M5 escareados do Hub v1
FURACAO_VOL, FURACAO_BASE = 64.0, 70.0     # cubo do Vectra: lado do volante / lado da base
ANG = [np.radians(90 + 60 * k) for k in range(6)]          # um furo às 12h (como no Lotse/diy-dd)
ANG_BASE = [a + np.radians(30) for a in ANG]               # A MEDIR: defasagem dos 6 × 70 da base
FURO_M5 = 5.5
# M4 das borboletas: o autor fura 2 lado a lado (8 mm, cabeças coladas); agora 2 na vertical, a ±8 do meio (igual ao CALCO_DY do borboleta.py)
CALCO_DY, FURO_M4, CAB_M4 = 8.0, 4.5, 8.2      # furo passante e boca do escareado de 90° para cabeça chata Ø8

# ---- cubo do Vectra real: Lowv 01 (fotos e medidas do anúncio, 09/12/2026) ----
# Ø82 × 54, frente 6 × M5 em Ø64. Núcleo de alumínio (face da frente com recorte em estrela: 6 ressaltos por dentro
# dos furos e 6 rasgos entre eles) dentro de uma capa preta com frisos.
DIAM, COMP = 82.0, 54.0
NUC_R = 39.0           # núcleo de alumínio; a capa vai de 39 a 41
ABERT_R = 28.5         # recorte da face (A MEDIR): círculo base
RESS_R, RESS_L = 25.0, 13.0   # ressaltos sob cada furo (parede dos M5): até r 25, 13 mm de largura
RASGO_R, RASGO_L = 34.0, 9.0  # rasgos entre furos: até r 34, 9 mm de largura
FACE_E = 8.0           # profundidade da rosca M5 na face (A MEDIR)
FUNDO_E = 8.0          # fundo do lado da base (A MEDIR)
FUNDO_FURO_R = 28.0   # furo do meio no fundo (lado da base): Ø56 ≈ 70 % do Ø78 do núcleo; 4,25 mm de parede até os furos de Ø70

def mf_de(tm): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))
def tm_de(m): g = m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts))
def cil(r, z0, z1, x=0, y=0, n=48): return mf.Manifold.cylinder(z1 - z0, r, r, n).translate((x, y, z0))

def gera_chapa():
    orig = malha(0)
    furos_novos = [Point(C[0] + FURACAO_VOL / 2 * np.cos(a), C[1] + FURACAO_VOL / 2 * np.sin(a)).buffer(FURO_M5 / 2, 32) for a in ANG]
    ant = np.array([malha(k).bounds.mean(axis=0)[:2] for k in (52, 53, 54, 55)])          # M4 × 35 do autor: centros dos furos antigos
    m4 = [(c[0], c[1] + s * CALCO_DY) for c in (ant[:2].mean(axis=0), ant[2:].mean(axis=0)) for s in (-1, 1)]
    fechados = 0
    # fatias: corpo reto até 4,1 e o chanfro da frente em degraus de 0,25 mm
    zs = [Z_TRAS, 4.1] + list(np.arange(4.35, Z_FRENTE, 0.25)) + [Z_FRENTE]
    tot = None; removidos = 0
    for z0, z1 in zip(zs[:-1], zs[1:]):
        sec = orig.section([0, 0, 1], [0, 0, (z0 + z1) / 2]).to_2D(to_2D=np.eye(4))[0]
        q = max(sec.polygons_full, key=lambda q: q.area)
        furos = []
        for r in q.interiors:
            pr = Polygon(r); c = np.array(pr.centroid.coords[0])
            if abs(np.linalg.norm(c - C) - R_ANTIGO) < 1.0 and pr.area < 120: removidos += 1; continue   # furo do cubo antigo: some
            if np.linalg.norm(ant - c, axis=1).min() < 1.0 and pr.area < 120: fechados += 1; continue     # furo M4 lado a lado da borboleta: some
            furos.append(r)
        q = Polygon(q.exterior, furos)
        for f in furos_novos: q = q.difference(f)
        rm4 = max(FURO_M4 / 2, CAB_M4 / 2 - (Z_FRENTE - z1))                      # escareado de 90° em degraus, pela frente
        for x, y in m4: q = q.difference(Point(x, y).buffer(rm4, 32))
        cs = mf.CrossSection([np.asarray(q.exterior.coords[:-1])] + [np.asarray(i.coords[:-1]) for i in q.interiors], mf.FillRule.EvenOdd)
        s = mf.Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))
        tot = s if tot is None else tot + s
    assert removidos == 4 * (len(zs) - 1), removidos
    assert fechados == 4 * (len(zs) - 1), fechados
    return tot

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
    pts = [(r, h) for r, h in pts]
    cs = mf.CrossSection([np.array(pts[::-1])])
    if cs.area() < 0: cs = mf.CrossSection([np.array(pts)])
    return mf.Manifold.revolve(cs, 160).translate((C[0], C[1], z1 - COMP))

def gera_parafusos():
    # ISO 7380 M5 × 10: cabeça Ø9,5 × 2,75 (abaulada, aqui em 3 degraus), sextavado interno 3 mm, haste 10 mm
    tot = None
    for a in ANG:
        x, y = C[0] + FURACAO_VOL / 2 * np.cos(a), C[1] + FURACAO_VOL / 2 * np.sin(a)
        p = cil(2.45, Z_FRENTE - 10, Z_FRENTE, x, y, 24)
        p = p + cil(4.75, Z_FRENTE, Z_FRENTE + 1.2, x, y) + cil(4.1, Z_FRENTE + 1.2, Z_FRENTE + 2.1, x, y) + cil(3.0, Z_FRENTE + 2.1, Z_FRENTE + 2.75, x, y)
        p = p - cil(1.73, Z_FRENTE + 1.0, Z_FRENTE + 3, x, y, 6)
        tot = p if tot is None else tot + p
    return tot

def conferir(pecas):
    """Interferência das peças novas com tudo que continua na montagem (vértices das peças do autor dentro do sólido novo)."""
    mantidas = [i for i in range(len(meta)) if i not in REMOVIDAS and i != 0]
    ok = True
    for nome, m in pecas.items():
        tm = tm_de(m)
        for i in mantidas:
            v = malha(i).vertices
            bb = tm.bounds
            sel = v[np.all((v >= bb[0] - 0.01) & (v <= bb[1] + 0.01), axis=1)]
            if nome == 'chapa':   # da chapa só mudou a região dos furos do cubo; o resto é o original (que já tem choques do CAD do autor)
                sel = sel[np.abs(np.linalg.norm(sel[:, :2] - C, axis=1) - 33.5) < 8]
            if len(sel) == 0: continue
            dentro = tm.contains(sel)
            if dentro.any(): ok = False; print(f'  INTERFERE: {nome} × #{i} {meta[i]["name"] or meta[i]["group"]} ({dentro.sum()} pontos)')
    return ok

# índices do amg.json que saem (lista igual à REMOVIDAS do visor/index.html)
REMOVIDAS = {96, 97, 91} | set(range(40, 52)) | {1, 89, 90} | set(range(20, 40))

if __name__ == '__main__':
    pecas = {'chapa': gera_chapa(), 'cubo_vectra': gera_cubo(), 'cubo_capa': gera_capa(), 'parafusos_cubo': gera_parafusos()}
    for n, m in pecas.items():
        tm = tm_de(m); tm.export(os.path.join(OUT, n + '.stl'))
        print(f'{n}.stl: {m.volume() / 1000:.1f} cm³, sólido válido (manifold)={m.status() == mf.Error.NoError}, corpos={len(m.decompose())}, caixa={np.round(tm.extents, 1)}')
    a, b = pecas['chapa'], pecas['cubo_vectra'] + pecas['cubo_capa']
    print('chapa × cubo (volume comum, mm³):', round((a ^ b).volume(), 3))
    print('chapa × parafusos (mm³):', round((a ^ pecas['parafusos_cubo']).volume(), 3), ' cubo × parafusos (mm³):', round((b ^ pecas['parafusos_cubo']).volume(), 3))
    print('interferência zero com as peças que ficaram' if conferir(pecas) else 'HÁ INTERFERÊNCIA')
