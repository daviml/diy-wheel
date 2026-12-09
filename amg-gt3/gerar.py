"""Peças novas do AMG GT3 para o visor (amg-gt3/modelos/*.stl), no referencial da montagem do autor
(o mesmo de amg-gt3/malha/amg.bin: X = direita, Y = cima, Z = para o piloto, mm).

Rode:  ~/.venvs/cad/bin/python amg-gt3/gerar.py

09/12/2026 — cubo original (Hub v1 + placa traseira + 4 × M5 × 70) sai; a chapa vai direto no cubo curto do Vectra
(o mesmo do diy-dd e do enxuto: aba Ø82 × 7, corpo Ø72, 45 mm; frente 6 × M5 em Ø64, base 6 × Ø70).
- chapa.stl: a chapa do autor refeita a partir de seções da malha (mesmo contorno, mesmos furos, mesmo chanfro da
  frente em degraus de 0,25 mm), sem os 4 furos escareados do cubo antigo e com 6 × Ø5,5 em círculo de 64.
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

# ---- cubo curto do Vectra (mesmos números do diy-dd/viewer: P.lowv) ----
ABA_R, ABA_E, CORPO_R, COMP, FUNDO_E, OCO_R, MIOLO_R = 41.0, 7.0, 36.0, 45.0, 6.0, 30.0, 24.0
FRENTE_FURO_R = 26.0  # A MEDIR: furo do meio na face da frente (aba). Os M5 em Ø64 precisam de parede por dentro;
                      # com o oco de Ø60 do diy-dd os furos rasgavam 0,5 mm para dentro do oco (visto em 09/12)
FUNDO_R = 41.0      # A MEDIR: aba do fundo; com corpo Ø72 os 6 × Ø70 da base não caberiam, então o fundo tem aba igual à da frente

def mf_de(tm): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))
def tm_de(m): g = m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts))
def cil(r, z0, z1, x=0, y=0, n=48): return mf.Manifold.cylinder(z1 - z0, r, r, n).translate((x, y, z0))

def gera_chapa():
    orig = malha(0)
    furos_novos = [Point(C[0] + FURACAO_VOL / 2 * np.cos(a), C[1] + FURACAO_VOL / 2 * np.sin(a)).buffer(FURO_M5 / 2, 32) for a in ANG]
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
            furos.append(r)
        q = Polygon(q.exterior, furos)
        for f in furos_novos: q = q.difference(f)
        cs = mf.CrossSection([np.asarray(q.exterior.coords[:-1])] + [np.asarray(i.coords[:-1]) for i in q.interiors], mf.FillRule.EvenOdd)
        s = mf.Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))
        tot = s if tot is None else tot + s
    assert removidos == 4 * (len(zs) - 1), removidos
    return tot

def gera_cubo():
    z1 = Z_TRAS; z0 = z1 - COMP
    perfil = [(MIOLO_R, 0), (FUNDO_R, 0), (FUNDO_R, FUNDO_E), (CORPO_R, FUNDO_E), (CORPO_R, COMP - ABA_E), (ABA_R, COMP - ABA_E),
              (ABA_R, COMP), (FRENTE_FURO_R, COMP), (FRENTE_FURO_R, COMP - ABA_E), (OCO_R, COMP - ABA_E), (OCO_R, FUNDO_E), (MIOLO_R, FUNDO_E)]
    cs = mf.CrossSection([np.array(perfil)])
    c = mf.Manifold.revolve(cs, 128).translate((C[0], C[1], z0))
    for a in ANG:       # frente: 6 × M5 roscados em Ø64 (passantes na aba)
        c = c - cil(2.5, z1 - ABA_E - 1, z1 + 1, C[0] + FURACAO_VOL / 2 * np.cos(a), C[1] + FURACAO_VOL / 2 * np.sin(a), 24)
    for a in ANG_BASE:  # base: 6 × Ø5,5 em Ø70 no fundo
        c = c - cil(2.75, z0 - 1, z0 + FUNDO_E + 1, C[0] + FURACAO_BASE / 2 * np.cos(a), C[1] + FURACAO_BASE / 2 * np.sin(a), 24)
    return c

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
    pecas = {'chapa': gera_chapa(), 'cubo_vectra': gera_cubo(), 'parafusos_cubo': gera_parafusos()}
    for n, m in pecas.items():
        tm = tm_de(m); tm.export(os.path.join(OUT, n + '.stl'))
        print(f'{n}.stl: {m.volume() / 1000:.1f} cm³, sólido válido (manifold)={m.status() == mf.Error.NoError}, corpos={len(m.decompose())}, caixa={np.round(tm.extents, 1)}')
    a, b = pecas['chapa'], pecas['cubo_vectra']
    print('chapa × cubo (volume comum, mm³):', round((a ^ b).volume(), 3))
    print('chapa × parafusos (mm³):', round((a ^ pecas['parafusos_cubo']).volume(), 3), ' cubo × parafusos (mm³):', round((b ^ pecas['parafusos_cubo']).volume(), 3))
    print('interferência zero com as peças que ficaram' if conferir(pecas) else 'HÁ INTERFERÊNCIA')
