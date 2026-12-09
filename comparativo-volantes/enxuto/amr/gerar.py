# -*- coding: utf-8 -*-
"""Volante enxuto — AMR (KODAI AMR, versao do Davi).

Gera, no referencial comum (X direita, Y cima, Z para o piloto, chapa Z -4..0, origem no eixo do cubo),
todas as pecas de enxuto/amr/ a partir dos STLs originais de viewer/models/ (somente leitura).

Uso:  ~/.venvs/cad/bin/python gerar.py          (gera STLs + pecas.json + conferencia + vistas PNG)
"""
import json, math, os, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
import trimesh
import manifold3d as mf
from shapely.geometry import Point, Polygon, MultiPoint, box
from shapely.ops import unary_union
from trimesh.transformations import rotation_matrix as RM, translation_matrix as TM

OUT = Path(__file__).resolve().parent
REPO = OUT.parents[2]
MOD = REPO / 'viewer' / 'models'
FERR = REPO / 'comparativo-volantes' / 'ferramentas'

# ---------------------------------------------------------------- referencial
# Projeto (viewer): X direita, Y profundidade (frente = -Y), Z cima; chapa em Y = 1..5; eixo do cubo em (X 0, Z -3,5).
# Comum: X direita, Y cima, Z para o piloto; chapa Z -4..0.  => novo = (x, z + 3,5, 1 - y)
C = np.array([[1, 0, 0, 0], [0, 0, 1, 3.5], [0, -1, 0, 1], [0, 0, 0, 1.]])
TILT = math.radians(7.511)  # inclinacao dos shifters no plano da chapa (viewer)
CURSO = 12.0                 # graus de curso da alavanca (dado do Davi; conferido abaixo)


def load(name, T=np.eye(4)):
    m = trimesh.load(MOD / name)
    m.apply_transform(C @ T)
    if m.volume < 0:
        m.invert()
    return m


def shifter_T(right=True):
    """Transformacao do viewer (Three.js) para Shifter_Body/Lever e tudo que e local do shifter."""
    s = 1 if right else -1
    return TM([s * 75.818, 51.25, 16.805]) @ RM(s * TILT, [0, 1, 0]) @ RM(-math.pi / 2, [1, 0, 0]) @ np.diag([s, 1, 1, 1.])


def to_man(m):
    return mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))


def to_tri(M):
    g = M.to_mesh()
    t = trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)
    t.update_faces(t.nondegenerate_faces())
    t.remove_unreferenced_vertices()
    return t


def poly_cs(poly):
    """shapely Polygon/MultiPolygon -> manifold CrossSection."""
    polys = [poly] if poly.geom_type == 'Polygon' else list(poly.geoms)
    loops = []
    for p in polys:
        loops.append(np.asarray(p.exterior.coords)[:-1])
        loops += [np.asarray(i.coords)[:-1] for i in p.interiors]
    return mf.CrossSection(loops, mf.FillRule.EvenOdd)


def prism(poly, z0, z1):
    return mf.Manifold.extrude(poly_cs(poly), z1 - z0).translate([0, 0, z0])


def cyl(x, y, r, z0, z1, n=64):
    return mf.Manifold.cylinder(z1 - z0, r, r, n).translate([x, y, z0])


def circ(x, y, r, n=96):
    return Point(x, y).buffer(r, quad_segs=n // 4)


def section_xy_cad(mesh_cad, y_cad):
    """Corte de um STL original (coordenadas do projeto) no plano Y = y_cad -> poligonos em (X, Z_cad + 3,5)."""
    s = mesh_cad.section(plane_origin=[0, y_cad, 0], plane_normal=[0, 1, 0])
    P2 = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]))[0]
    from shapely.affinity import translate
    return [translate(p, 0, 3.5) for p in P2.polygons_full]


# ---------------------------------------------------------------- dados medidos nos originais
BOTOES = [(113.79, 56.61), (96.47, 46.61), (79.15, 36.61), (70.82, 11.48), (66.25, -23.22), (63.43, -44.69)]
BOTOES = [(s * x, z + 3.5) for s in (1, -1) for x, z in BOTOES]          # 12 centros originais (furo agora Ø 16,3)
# 08/12/2026: o botao (±70,82; 14,98) fica embaixo da base do shifter (dentro da pegada do calco/corpo) -> REMOVIDO,
# furo fechado. Ficam 10 botoes.
BOTOES_REMOVIDOS = [(s * 70.82, 11.48 + 3.5) for s in (1, -1)]
BOTOES = [b for b in BOTOES if b not in BOTOES_REMOVIDOS]
PUNHO_M4 = [(s * x, z + 3.5) for s in (1, -1) for x, z in [(134.92, 23.0), (130.44, -47.0)]]       # Ø 4,3
CANTO_M3 = [(s * x, z + 3.5) for s in (1, -1) for x, z in [(117.14, -75.5), (107.69, -89.0)]]      # Ø 3,4
# insertos M3 do Shifter_Body (face de apoio, que ia na placa traseira) — lado direito
INS_CORPO = [(71.59, 15.35 + 3.5), (69.37, -1.51 + 3.5), (57.71, 17.17 + 3.5), (55.49, 0.32 + 3.5)]
INS_LONGOS = INS_CORPO               # 4 parafusos longos M3 x 35 pela chapa (sem botao embaixo, todos por fora)
CUBO_R, CUBO_FUROS_ANG = 32.0, 90.0  # 6 x M5 em circulo de 64 (cubo curto do Vectra, furacao Lotse); padrao a 90°

# botao de metal 12 mm (especificacao comum)
# botao preto 16 mm (tipo R13-507), troca de 08/12/2026: furo Ø 16,3; flange Ø 19 x 2,2; tampa Ø 13 saltando 4,5;
# rosca Ø 15,65, corpo Ø 14,8; 12,9 do assento do flange ao fundo; terminais 4 mm alem do fundo (8,5 entre si, 2,9 de largura);
# porca 19 entre faces x 3 (NAO conferida no desenho)
BT_FURO = 16.3
BT_FLANGE_R, BT_FLANGE_H, BT_ATU_R, BT_ATU_H = 9.5, 2.2, 6.5, 4.5
BT_ROSCA_R, BT_CORPO_R, BT_Z_FUNDO = 15.65 / 2, 14.8 / 2, -12.9
BT_Z_ROSCA = -8.0                           # fim da rosca (chapa 4 + porca 3 + 1): o desenho nao da, estimado
BT_PORCA_AF, BT_PORCA_H = 19.0, 3.0
BT_TERM = 4.0                               # terminais alem do fundo
BT_FIO = 8.0                                # fio atras dos terminais
BT_Z_RESERVA = BT_Z_FUNDO - BT_TERM - BT_FIO  # -24,9
BT_PORCA_RC = BT_PORCA_AF / 2 / math.cos(math.pi / 6)   # 10,97 entre centro e canto

# Pico
PICO_C = (0.0, -60.0)                      # centro da placa (X, Y)
PICO_Z_BAIXO = -10.0                       # face de baixo da placa (lado da chapa); torres de 3 mm sobre a base de 3 mm
BERCO_M3 = [(-33.0, -47.5), (33.0, -47.5)]


# ---------------------------------------------------------------- chapa
def gerar_chapa(extra_furos):
    plate_cad = trimesh.load(MOD / 'AMR FrontPlate.stl')
    P = section_xy_cad(plate_cad, 3.0)
    assert len(P) == 1
    P = P[0]
    ext = Polygon(P.exterior)
    # fecha o entalhe do capo GT3 com uma reta entre os dois cantos de cima (|X| <= 41, Y >= 50,5)
    pts = [p for p in ext.exterior.coords if abs(p[0]) <= 41.0 and p[1] >= 50.5]
    ext = unary_union([ext, MultiPoint(pts).convex_hull]).buffer(0)
    maos = [Polygon(i) for i in P.interiors if Polygon(i).area > 3000]
    assert len(maos) == 2
    furos = []
    for x, y in BOTOES:
        furos.append((x, y, BT_FURO, 'botao 16 mm'))
    for x, y in PUNHO_M4:
        furos.append((x, y, 4.3, 'punho M4 x 20 (original)'))
    for x, y in CANTO_M3:
        furos.append((x, y, 3.4, 'canto M3 x 20 (original)'))
    for k in range(6):
        a = math.radians(CUBO_FUROS_ANG + 60 * k)
        furos.append((CUBO_R * math.cos(a), CUBO_R * math.sin(a), 5.2, 'cubo M5'))
    furos += extra_furos
    shape = ext.difference(unary_union(maos + [circ(x, y, d / 2) for x, y, d, _ in furos]))
    chapa = to_tri(prism(shape, -4.0, 0.0))
    return chapa, shape, ext, maos, furos


# ---------------------------------------------------------------- botoes, cubo, pico
def hexagono(x, y, af, z0, z1):
    r = af / 2 / math.cos(math.pi / 6)
    pts = [(x + r * math.cos(math.radians(30 + 60 * k)), y + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    return prism(Polygon(pts), z0, z1)


def gerar_botoes():
    ms = []
    for x, y in BOTOES:
        b = (cyl(x, y, BT_FLANGE_R, 0.0, BT_FLANGE_H) + cyl(x, y, BT_ATU_R, BT_FLANGE_H, BT_FLANGE_H + BT_ATU_H) +
             cyl(x, y, BT_ROSCA_R, BT_Z_ROSCA, 0.0) + cyl(x, y, BT_CORPO_R, BT_Z_FUNDO, BT_Z_ROSCA + 0.01))
        b = b + hexagono(x, y, BT_PORCA_AF, -4.0 - BT_PORCA_H, -4.0)
        for sx in (-4.25, 4.25):   # 2 terminais de solda 2,9 x 0,8, 4 mm alem do fundo
            b = b + mf.Manifold.cube([0.8, 2.9, BT_TERM + 0.5]).translate([x + sx - 0.4, y - 1.45, BT_Z_FUNDO - BT_TERM])
        ms.append(b)
    return to_tri(mf.Manifold.batch_boolean(ms, mf.OpType.Add))


def zona_botoes():
    """Volume reservado atras de cada botao: porca (r 11,0 = canto do sextavado 19) e corpo + terminais + fio (r 8)
    ate 4 + 8 mm atras do fundo do corpo."""
    ms = [cyl(x, y, BT_PORCA_RC, -4.0 - BT_PORCA_H, -4.0) + cyl(x, y, 8.0, BT_Z_RESERVA, -6.5) for x, y in BOTOES]
    return mf.Manifold.batch_boolean(ms, mf.OpType.Add)


def gerar_cubo():
    # cubo curto do Vectra: aba Ø 82 x 7 encostada na chapa + corpo Ø 72 (estimado), total 45 mm (Z -49..-4)
    c = cyl(0, 0, 41.0, -11.0, -4.0, 128) + cyl(0, 0, 36.0, -49.0, -10.9, 128)
    for k in range(6):
        a = math.radians(CUBO_FUROS_ANG + 60 * k)
        c = c - cyl(CUBO_R * math.cos(a), CUBO_R * math.sin(a), 2.6, -50, -3)
    return to_tri(c)


def gerar_pico():
    cx, cy = PICO_C
    z0 = PICO_Z_BAIXO
    placa = mf.Manifold.cube([51, 21, 1]).translate([cx - 25.5, cy - 10.5, z0 - 1])
    # micro-USB por cima da placa (lado -Z), saliente ~1,3 mm da borda; plugue de 12 mm para fora em +X
    rec = mf.Manifold.cube([6.3, 7.5, 2.6]).translate([cx + 20.5, cy - 3.75, z0 - 1 - 2.6])
    zc = z0 - 1 - 1.3
    plug = mf.Manifold.cube([12, 10.5, 7]).translate([cx + 26.8, cy - 5.25, zc - 3.5])
    for (px, py) in [(-23.5, -5.7), (-23.5, 5.7), (23.5, -5.7), (23.5, 5.7)]:
        placa = placa - cyl(cx + px, cy + py, 1.05, z0 - 2, z0 + 1, 24)
    return to_tri(placa + rec), to_tri(plug)


def gerar_berco():
    cx, cy = PICO_C
    base = box(cx - 30, cy - 12.5, cx + 30, cy + 13.0)
    base = unary_union([base] + [circ(x, y, 5.0) for x, y in BERCO_M3])
    # alivio no meio (economia de material, nao atrapalha a Pico)
    base = base.difference(box(cx - 17, cy - 6.5, cx + 17, cy + 6.5))
    b = prism(base, -7.0, -4.0)
    for px, py in [(-23.5, -5.7), (-23.5, 5.7), (23.5, -5.7), (23.5, 5.7)]:
        b = b + cyl(cx + px, cy + py, 2.6, -10.0, -6.9, 48)
        b = b - cyl(cx + px, cy + py, 0.9, -10.5, -3.5, 24)      # piloto Ø 1,8 para M2 x 6 autoatarraxante
    for x, y in BERCO_M3:
        b = b - cyl(x, y, 1.7, -8, -3)                           # Ø 3,4 passante; porca M3 atras (Z -7..-9,4)
    return to_tri(b)


# ---------------------------------------------------------------- mecanismo
def ss5_local():
    """Omron SS-5 no referencial local do Shifter_Body (medidas do viewer: corpo 6,4 x 19,8 x 10,2; pino ate Z -2,5)."""
    corpo = mf.Manifold.cube([6.4, 19.8, 10.2], center=True).translate([9.70, 10.50, -9.20])
    pino = mf.Manifold.cylinder(1.6, 1.1, 1.1, 24).translate([9.70, 5.75, -4.10])
    furos = [mf.Manifold.cylinder(8, 1.2, 1.2, 24).rotate([0, 90, 0]).translate([5.5, hy, -11.40]) for hy in (5.75, 15.25)]
    m = corpo + pino
    for f in furos:
        m = m - f
    return to_tri(m)


def ima_local(z):
    return to_tri(mf.Manifold.cylinder(5.0, 7.5, 7.5, 64).translate([-11.0, 10.5, z - 2.5]))


def pa_plana():
    """Pa pela silhueta: corte no meio da espessura (a original tem quebra de canto 0,4) extrudado 4 mm."""
    pa = trimesh.load(MOD / 'AMR Paddle.stl')
    s = pa.section(plane_origin=[0, 2.0, 0], plane_normal=[0, 1, 0])
    P2 = s.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]))[0].polygons_full
    assert len(P2) == 1
    m = to_tri(prism(P2[0], 0.0, 4.0))           # em (X, Z_cad) e espessura em z -> volta para (X, Y_cad, Z_cad)
    m.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1.]]))
    if m.volume < 0:
        m.invert()
    return m, P2[0]


def pivo(right=True):
    T = C @ shifter_T(right)
    p = T @ np.array([0, 0, 0, 1.])
    d = T[:3, :3] @ np.array([0, 1, 0.])
    return p[:3], d / np.linalg.norm(d)


def rot_curso(right, graus):
    p, d = pivo(right)
    R = RM(math.radians(graus), d, p)
    # sinal: puxar a pa traz a ponta (lado de fora) em direcao ao piloto (+Z)
    q = np.array([p[0] + (1 if right else -1) * 35.0, p[1], p[2], 1.0])
    if (R @ q)[2] < q[2]:
        R = RM(math.radians(-graus), d, p)
    return R


def gerar_mecanismo(right=True):
    T = C @ shifter_T(right)
    s = 1 if right else -1
    corpo = load('Shifter_Body.stl', shifter_T(right))
    alav = load('Shifter_Lever.stl', shifter_T(right))
    sw = ss5_local(); sw.apply_transform(T)
    im_c = ima_local(-6.5); im_c.apply_transform(T)
    im_a = ima_local(0.75); im_a.apply_transform(T)
    pa, _ = pa_plana()
    pa.apply_transform(C @ TM([s * 89.326, 54.5, 9.476]) @ np.diag([s, 1, 1, 1.]))
    for m in (sw, im_c, im_a, pa):
        if m.volume < 0:
            m.invert()
    return dict(corpo=corpo, alavanca=alav, microswitch=sw, ima_corpo=im_c, ima_alavanca=im_a, pa=pa)


# ---------------------------------------------------------------- calco
Z_CORPO = -30.0         # face de apoio do Shifter_Body (no original: atras da placa traseira, 26 mm da chapa)
PAREDES = {}
CANAL_Y = (7.5, 13.5)   # canal dos fios do microswitch, rente a chapa (Z -4..-8), do rasgo para fora (+X)


def gerar_calco_dir(corpo_dir):
    s = corpo_dir.section(plane_origin=[0, 0, Z_CORPO - 0.05], plane_normal=[0, 0, 1])
    pts = np.vstack([e[:, :2] for e in s.discrete])
    pe = MultiPoint([tuple(p) for p in pts]).convex_hull.buffer(2.0, quad_segs=16)   # pegada = casco da face + 2 mm
    calco = prism(pe, Z_CORPO, -4.0)
    # passagem dos fios do microswitch: o mesmo rasgo da placa traseira original
    rear = trimesh.load(MOD / 'AMR RearPlate.stl')
    # o rasgo dos fios do shifter direito fica em (70,5; 10,4); o furo do GX12 (43; -46,6) NAO e ele
    rasgo = min((Polygon(p) for p in section_xy_cad(rear, 29.0)[0].interiors),
                key=lambda q: q.centroid.distance(Point(70.48, 10.42)))
    assert rasgo.centroid.distance(Point(70.48, 10.42)) < 0.5 and 50 < rasgo.area < 75, rasgo.area
    # passagem estreitada para deixar >= 3 mm ate os furos M3 vizinhos (1,99 e 18,85 em Y)
    rasgo = rasgo.intersection(box(0, 6.7, 200, 14.1)).intersection(pe.buffer(-3.0))   # e >= 3 ate a borda
    calco = calco - prism(rasgo, Z_CORPO - 0.1, -3.9)
    # canal aberto na face da chapa (fica para cima na impressao) levando os fios do rasgo para fora (+X)
    calco = calco - prism(box(rasgo.centroid.x, CANAL_Y[0], 120, CANAL_Y[1]), -8.0, -3.9)
    for x, y in INS_LONGOS:
        calco = calco - cyl(x, y, 1.7, Z_CORPO - 0.1, -3.9)            # M3 x 35 pela chapa
    # paredes minimas (em planta) entre furos, rasgo, canal e contorno
    furos = [circ(x, y, 1.7) for x, y in INS_LONGOS]
    canal = box(rasgo.centroid.x, CANAL_Y[0], 120, CANAL_Y[1]).intersection(pe)
    for i, f in enumerate(furos):
        PAREDES[f'furo M3 {INS_LONGOS[i]}'] = dict(
            rasgo=f.distance(rasgo), canal=f.distance(canal), borda=f.distance(pe.exterior),
            outro_furo=min(f.distance(g) for g in furos if g is not f))
    PAREDES['rasgo x borda'] = dict(borda=rasgo.distance(pe.exterior))
    return to_tri(calco), pe, rasgo


def espelhar(m):
    m = m.copy()
    m.apply_transform(np.diag([-1, 1, 1, 1.]))
    if m.volume < 0:
        m.invert()
    return m


# ---------------------------------------------------------------- punhos
def punhos():
    off = TM([-125.0, -104.0, -63.52])
    return {
        'punho_frente_esq': load('GripLF FDM.stl', off), 'punho_frente_dir': load('GripRF FDM.stl', off),
        'punho_tras_esq': load('GripLB FDM.stl'), 'punho_tras_dir': load('GripRB FDM.stl'),
        'canto_frente_esq': load('CornerFL FDM.stl'), 'canto_frente_dir': load('CornerFR FDM.stl'),
        'canto_tras_esq': load('CornerBL FDM.stl'), 'canto_tras_dir': load('CornerBR FDM.stl'),
    }


# ---------------------------------------------------------------- principal
def main():
    pecas = {}
    mec_d = gerar_mecanismo(True)
    mec_e = gerar_mecanismo(False)
    calco_d, pegada, rasgo = gerar_calco_dir(mec_d['corpo'])
    calco_e = espelhar(calco_d)

    extra = []
    for s in (1, -1):
        for x, y in INS_LONGOS:
            extra.append((s * x, y, 3.4, 'calco/shifter M3 x 35'))
    for x, y in BERCO_M3:
        extra.append((x, y, 3.4, 'berco da Pico M3 x 10'))
    chapa, shape, ext, maos, furos = gerar_chapa(extra)

    pecas['chapa'] = chapa
    pecas.update(punhos())
    for lado, mec in (('dir', mec_d), ('esq', mec_e)):
        pecas[f'shifter_corpo_{lado}'] = mec['corpo']
        pecas[f'shifter_alavanca_{lado}'] = mec['alavanca']
        pecas[f'pa_{lado}'] = mec['pa']
        pecas[f'microswitch_{lado}'] = mec['microswitch']
    pecas['imas'] = trimesh.util.concatenate([mec_d['ima_corpo'], mec_d['ima_alavanca'], mec_e['ima_corpo'], mec_e['ima_alavanca']])
    pecas['calco_dir'] = calco_d
    pecas['calco_esq'] = calco_e
    pecas['botoes'] = gerar_botoes()
    pecas['cubo_ref'] = gerar_cubo()
    pico, plug = gerar_pico()
    pecas['pico'] = trimesh.util.concatenate([pico, plug])
    pecas['berco_pico'] = gerar_berco()

    for k, m in pecas.items():
        m.export(OUT / f'{k}.stl')

    rot = {
        'chapa': ('Chapa frontal 4 mm', 'aluminio', 'cortar'),
        'punho_frente_esq': ('Punho frente esq. (GripLF FDM)', 'punho', 'imprimir'),
        'punho_frente_dir': ('Punho frente dir. (GripRF FDM)', 'punho', 'imprimir'),
        'punho_tras_esq': ('Punho trás esq. (GripLB FDM)', 'punho', 'imprimir'),
        'punho_tras_dir': ('Punho trás dir. (GripRB FDM)', 'punho', 'imprimir'),
        'canto_frente_esq': ('Canto frente esq. (CornerFL FDM)', 'impresso', 'imprimir'),
        'canto_frente_dir': ('Canto frente dir. (CornerFR FDM)', 'impresso', 'imprimir'),
        'canto_tras_esq': ('Canto trás esq. (CornerBL FDM)', 'impresso', 'imprimir'),
        'canto_tras_dir': ('Canto trás dir. (CornerBR FDM)', 'impresso', 'imprimir'),
        'shifter_corpo_esq': ('Shifter corpo esq. (Shifter_Body espelhado)', 'impresso', 'imprimir'),
        'shifter_corpo_dir': ('Shifter corpo dir. (Shifter_Body)', 'impresso', 'imprimir'),
        'shifter_alavanca_esq': ('Shifter alavanca esq. (espelhada)', 'impresso', 'imprimir'),
        'shifter_alavanca_dir': ('Shifter alavanca dir.', 'impresso', 'imprimir'),
        'pa_esq': ('Pá esq. alumínio 4 mm (plana)', 'aluminio', 'cortar'),
        'pa_dir': ('Pá dir. alumínio 4 mm (plana)', 'aluminio', 'cortar'),
        'microswitch_esq': ('Microswitch Omron SS-5 esq.', 'botao', 'comprar'),
        'microswitch_dir': ('Microswitch Omron SS-5 dir.', 'botao', 'comprar'),
        'imas': ('Ímãs N52 Ø 15 × 5 (4)', 'ima', 'comprar'),
        'calco_esq': ('Calço do shifter esq. (novo)', 'impresso', 'imprimir'),
        'calco_dir': ('Calço do shifter dir. (novo)', 'impresso', 'imprimir'),
        'botoes': ('Botões pretos 16 mm (10)', 'botao', 'comprar'),
        'cubo_ref': ('Cubo curto Vectra (ref.: aba Ø 82 × 7, corpo Ø 72, 45 mm)', 'fantasma', 'referencia'),
        'pico': ('Raspberry Pi Pico + plugue USB', 'pcb', 'comprar'),
        'berco_pico': ('Berço da Pico (novo)', 'impresso', 'imprimir'),
    }
    js = {'nome': 'AMR (KODAI, versão do Davi)',
          'pecas': [{'arquivo': f'{k}.stl', 'rotulo': rot[k][0], 'material': rot[k][1], 'origem': rot[k][2]} for k in pecas]}
    (OUT / 'pecas.json').write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding='utf-8')

    rel = conferir(pecas, mec_d, mec_e, shape, ext, maos, furos, plug)
    (OUT / 'conferencia.txt').write_text(rel, encoding='utf-8')
    print(rel)
    vistas(pecas)


# ---------------------------------------------------------------- conferencia
def conferir(pecas, mec_d, mec_e, shape, ext, maos, furos, plug):
    L = []
    w = L.append
    man = {k: to_man(m) for k, m in pecas.items()}
    w('== Pecas novas: estanques / corpo unico')
    for k in ('chapa', 'calco_dir', 'calco_esq', 'berco_pico', 'pa_dir', 'pa_esq'):
        m = pecas[k]
        w(f'  {k:12s} estanque={m.is_watertight} corpos={len(m.split(only_watertight=False))} vol={m.volume:.0f} mm3 '
          f'caixa={np.round(m.bounds, 2).tolist()}')

    w('== Calco: paredes minimas em planta (mm)')
    for k, v in PAREDES.items():
        w(f'  {k}: ' + ', '.join(f'{a} {b:.2f}' for a, b in v.items()))
    w('== Interferencia (volume da intersecao booleana, mm3; > 0,01 e problema)')
    ks = list(man)
    ruins = 0
    for i, a in enumerate(ks):
        for b in ks[i + 1:]:
            if {a, b} <= {'pico'}:
                continue
            v = (man[a] ^ man[b]).volume()
            if v > 0.01:
                ruins += 1
                w(f'  !! {a} x {b}: {v:.3f}')
    w(f'  pares com interferencia: {ruins} (de {len(ks) * (len(ks) - 1) // 2})')

    w('== Fim de curso (alavanca + pa + ima da alavanca girados no eixo do pivo)')
    for lado, mec in (('dir', mec_d), ('esq', mec_e)):
        R = rot_curso(lado == 'dir', CURSO)
        mov = {}
        for k in ('alavanca', 'pa', 'ima_alavanca'):
            m = mec[k].copy(); m.apply_transform(R); mov[k] = to_man(m)
        fixos = {k: man[k] for k in ks if not k.startswith(('shifter_alavanca_', 'pa_', 'imas'))}
        fixos['ima_corpo'] = to_man(mec['ima_corpo'])
        for a, ma in mov.items():
            for b, mb in fixos.items():
                v = (ma ^ mb).volume()
                if v > 0.01:
                    w(f'  {lado}: {a} x {b}: {v:.2f} mm3')
        p0 = mec['pa'].vertices
        p1 = trimesh.transform_points(p0, R)
        w(f'  {lado}: deslocamento maximo da pa no fim de curso = {np.linalg.norm(p1 - p0, axis=1).max():.1f} mm; '
          f'Z da pa: repouso {p0[:, 2].min():.1f}..{p0[:, 2].max():.1f}, fim {p1[:, 2].min():.1f}..{p1[:, 2].max():.1f}')
        # angulo em que a alavanca encosta: no pino do SS-5, na caixa do SS-5 e no corpo do shifter
        T = C @ shifter_T(lado == 'dir')
        cx_sw = to_tri(mf.Manifold.cube([6.4, 19.8, 10.2], center=True).translate([9.70, 10.50, -9.20]))
        cx_sw.apply_transform(T)
        if cx_sw.volume < 0:
            cx_sw.invert()
        alvo = {'pino SS-5': to_man(mec['microswitch']) - to_man(cx_sw), 'caixa SS-5': to_man(cx_sw),
                'corpo do shifter': to_man(mec['corpo'])}
        for nome, alv in alvo.items():
            ang = None
            for a10 in range(0, 251, 5):
                m = mec['alavanca'].copy(); m.apply_transform(rot_curso(lado == 'dir', a10 / 10))
                if (to_man(m) ^ alv).volume() > 0.001:
                    ang = a10 / 10; break
            w(f'  {lado}: alavanca toca {nome} a partir de ~{ang} graus' if ang is not None else
              f'  {lado}: alavanca nao toca {nome} ate 25 graus')
        mf_pa = to_man(mec['pa'])
        lav = mec['alavanca'].copy(); lav.apply_transform(R)
        w(f'  {lado}: folga alavanca girada x corpo = {to_man(lav).min_gap(to_man(mec["corpo"]), 10):.2f} mm; '
          f'alavanca girada x microswitch = {to_man(lav).min_gap(to_man(mec["microswitch"]), 10):.2f} mm; '
          f'repouso alavanca x microswitch = {to_man(mec["alavanca"]).min_gap(to_man(mec["microswitch"]), 10):.2f} mm')

    w('== Medidas')
    pa = pecas['pa_dir']
    w(f'  pa em repouso: Z {pa.bounds[0][2]:.2f}..{pa.bounds[1][2]:.2f} -> face da frente da pa a '
      f'{-4.0 - pa.bounds[1][2]:.2f} mm da face de tras da chapa (Z -4)')
    w(f'  pa x face de tras da placa traseira original (Z -30): {Z_CORPO - pa.bounds[1][2]:.2f} mm')
    for g in ('punho_tras_dir', 'punho_frente_dir'):
        w(f'  pa x {g}: menor distancia = {to_man(pa).min_gap(man[g], 60):.2f} mm; face de tras do punho Z min = '
          f'{pecas[g].bounds[0][2]:.2f} -> distancia em Z ate a pa = {pecas[g].bounds[0][2] - pa.bounds[1][2]:.2f} mm')
    # distancia em Z da pa ate o punho na area em que a pa fica atras do punho
    pts = pa.vertices[pa.vertices[:, 2] > pa.bounds[1][2] - 0.01]
    g = pecas['punho_tras_dir']
    ray = g.ray.intersects_location(pts, np.tile([0, 0, 1.0], (len(pts), 1)))[0]
    if len(ray):
        w(f'  pa -> punho de tras, raio em +Z a partir da face da pa: menor {ray[:, 2].min() - pa.bounds[1][2]:.2f} mm')
    else:
        w('  pa -> punho de tras: nenhum ponto da pa fica atras do punho (raio +Z nao bate)')
    cub = man['cubo_ref']
    bt = man['botoes']
    zona = zona_botoes()
    for lado in ('dir', 'esq'):
        mec_all = man[f'shifter_corpo_{lado}'] + man[f'shifter_alavanca_{lado}'] + man[f'pa_{lado}'] + man[f'microswitch_{lado}']
        w(f'  mecanismo {lado} x cubo: {mec_all.min_gap(cub, 30):.2f} mm; x botoes: {mec_all.min_gap(bt, 30):.2f} mm; '
          f'calco x cubo: {man["calco_" + lado].min_gap(cub, 30):.2f} mm; calco x botoes: {man["calco_" + lado].min_gap(bt, 30):.2f} mm')
        w(f'  calco {lado} x zona reservada dos botoes (porca r 11,0; corpo+terminal+fio r 8 ate Z {BT_Z_RESERVA:.1f}): '
          f'interseccao {(man["calco_" + lado] ^ zona).volume():.3f} mm3')
    pico = man['pico'] + man['berco_pico']
    viz = {k: man[k] for k in ks if k not in ('pico', 'berco_pico', 'chapa')}
    for k, m in sorted(viz.items(), key=lambda kv: pico.min_gap(kv[1], 80)):
        gap = pico.min_gap(m, 80)
        if gap < 80:
            w(f'  pico+berco x {k}: {gap:.2f} mm')
    w(f'  pico+berco x zona dos botoes: interseccao {(pico ^ zona).volume():.3f} mm3')
    w('== Botoes 16 mm: vizinhos (flange Ø 19 = 19,0 entre centros; porca 19 entre faces / 21,9 entre cantos)')
    for i, (x1, y1) in enumerate(BOTOES):
        for (x2, y2) in BOTOES[i + 1:]:
            d = math.hypot(x2 - x1, y2 - y1)
            if d < 30 and x1 * x2 > 0:
                w(f'  ({x1:7.2f};{y1:6.2f}) x ({x2:7.2f};{y2:6.2f}): {d:5.2f} entre centros -> flanges {d - 19:+.2f}, '
                  f'porcas face-face {d - 19:+.2f}, canto-canto {d - 2 * BT_PORCA_RC:+.2f}, parede de chapa {d - BT_FURO:.2f}')
    fl = mf.Manifold.batch_boolean([cyl(x, y, BT_FLANGE_R, 0, BT_FLANGE_H) for x, y in BOTOES], mf.OpType.Add)
    for k in ks:
        if k.startswith(('punho', 'canto')):
            g = fl.min_gap(man[k], 10)
            if g < 10:
                w(f'  flanges x {k}: {g:.2f} mm')
    # chapa: borda minima entre furos e com o contorno
    w('== Chapa: furos')
    for x, y, d, u in furos:
        c = circ(x, y, d / 2)
        outros = [circ(a, b, e / 2) for a, b, e, _ in furos if (a, b) != (x, y)] + maos
        dmin = min(c.distance(o) for o in outros)
        dbord = c.distance(ext.exterior)
        if dmin < 4 or dbord < 4 or u.startswith(('cubo', 'calco', 'berco', 'botao')):
            w(f'  {u:24s} ({x:7.2f};{y:7.2f}) Ø{d}: menor parede a outro furo/recorte {dmin:.2f}, a borda {dbord:.2f}')
    w(f'  total de furos: {len(furos)}  ' + ', '.join(f'{u}: {sum(1 for f in furos if f[3] == u)}' for u in dict.fromkeys(f[3] for f in furos)))
    # recorte livre para os dedos
    w('== Recorte das maos livre (projecao XY menos punhos)')
    proj = []
    for k in ('punho_frente_dir', 'punho_tras_dir', 'canto_frente_dir', 'canto_tras_dir'):
        m = pecas[k]
        proj.append(unary_union([Polygon(t[:, :2]).buffer(0) for t in m.triangles if Polygon(t[:, :2]).area > 1e-6]))
    proj = unary_union(proj)
    mao = [m for m in maos if m.centroid.x > 0][0]
    livre = mao.difference(proj)
    b = livre.bounds
    w(f'  recorte original (dir): {mao.bounds[2] - mao.bounds[0]:.1f} x {mao.bounds[3] - mao.bounds[1]:.1f} mm, area {mao.area:.0f} mm2')
    w(f'  livre com punhos: caixa {b[2] - b[0]:.1f} (X) x {b[3] - b[1]:.1f} (Y) mm, area {livre.area:.0f} mm2 '
      f'({100 * livre.area / mao.area:.0f}%), X {b[0]:.1f}..{b[2]:.1f}, Y {b[1]:.1f}..{b[3]:.1f}')
    for yy in (-40, -20, 0, 20):
        from shapely.geometry import LineString
        seg = livre.intersection(LineString([(0, yy), (200, yy)]))
        w(f'    largura livre em Y = {yy}: {seg.length:.1f} mm')
    return '\n'.join(L) + '\n'


# ---------------------------------------------------------------- vistas
def vistas(pecas):
    raster = FERR / 'raster.mjs'
    if not raster.exists():
        print('sem raster.mjs: vistas nao geradas'); return
    pasta = OUT / 'vistas'
    pasta.mkdir(exist_ok=True)
    ordem = ['chapa', 'botoes', 'calco_dir', 'calco_esq', 'shifter_corpo_dir', 'shifter_corpo_esq', 'shifter_alavanca_dir',
             'shifter_alavanca_esq', 'pa_dir', 'pa_esq', 'microswitch_dir', 'microswitch_esq', 'imas', 'pico', 'berco_pico',
             'punho_frente_dir', 'punho_frente_esq', 'punho_tras_dir', 'punho_tras_esq', 'canto_frente_dir', 'canto_frente_esq',
             'canto_tras_dir', 'canto_tras_esq', 'cubo_ref']
    views = {  # nome: (matriz aplicada, eixos)
        'frente': (np.eye(4), 'xy'),
        'tras': (RM(math.pi, [0, 1, 0]), 'xy'),
        'lado': (np.eye(4), 'zy'),
        'baixo': (RM(math.pi, [1, 0, 0]), 'xz'),
    }
    with tempfile.TemporaryDirectory() as td:
        for nome, (T, ax) in views.items():
            for grupo, sem in (('', set()), ('_sem_punhos', {k for k in ordem if k.startswith(('punho', 'canto', 'cubo'))})):
                fs = []
                for k in ordem:
                    if k in sem:
                        continue
                    m = pecas[k].copy(); m.apply_transform(T)
                    f = Path(td) / f'{nome}_{k}.stl'; m.export(f); fs.append(str(f))
                subprocess.run(['node', str(raster), str(pasta / f'{nome}{grupo}.png'), ax] + fs, check=True)


if __name__ == '__main__':
    main()
