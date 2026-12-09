#!/usr/bin/env python3
"""Volante enxuto — AMG GT3 (Turn GT). Gera os STLs em posição de montagem, pecas.json e a conferência.

Uso:  ~/.venvs/cad/bin/python gerar.py            (gera STLs + pecas.json + conferência + vistas PNG)

Fontes (só leitura):
  ../../visor/modelos/amg.json + amg.bin  — montagem completa do autor convertida em malha (posições de montagem)
  ../../amg-gt3/Turn GT GT3 Front Plate.dxf — contorno e furos da chapa (o DXF vem com X espelhado nos splines)
  ../../amg-gt3/{Left,Right} Grip {Front,Back}.stl — punhos (a malha do punho esq. de trás na montagem está quebrada)

Referencial comum: mm, X = direita do piloto, Y = cima, Z = para o piloto, origem no eixo do cubo,
chapa em Z = -4..0. A montagem do autor já tem X = direita, Y = cima, Z = para o piloto; só translada.
"""
import json, os, sys
import numpy as np
import trimesh, manifold3d as mf, ezdxf
from shapely.geometry import Polygon, Point, box
from shapely import affinity

AQUI = os.path.dirname(os.path.abspath(__file__))
CV = os.path.normpath(os.path.join(AQUI, '..', '..'))
ORIG = os.path.join(CV, 'amg-gt3')
VIS = os.path.join(CV, 'visor', 'modelos')
OUT = AQUI
VISTAS = os.path.join(OUT, 'vistas')

# ------------------------------------------------------------------ utilidades
def M(m):
    return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32),
                               tri_verts=np.asarray(m.faces, np.uint32)))

def T(x):
    mm = x.to_mesh()
    return trimesh.Trimesh(np.asarray(mm.vert_properties[:, :3], float), np.asarray(mm.tri_verts), process=True)

def extrude(poly, z0, z1):
    """Prisma de um polígono shapely entre z0 e z1 (via manifold, sai estanque)."""
    polys = [np.asarray(poly.exterior.coords)[:-1]] + [np.asarray(r.coords)[:-1] for r in poly.interiors]
    cs = mf.CrossSection(polys, mf.FillRule.EvenOdd)
    return mf.Manifold.extrude(cs, z1 - z0).translate((0, 0, z0))

def cyl(r, z0, z1, x=0.0, y=0.0, n=64):
    return mf.Manifold.cylinder(z1 - z0, r, r, n).translate((x, y, z0))

def hexprism(af, z0, z1, x, y, giro=np.pi / 6):
    rc = af / np.sqrt(3)
    pts = [(x + rc * np.cos(giro + k * np.pi / 3), y + rc * np.sin(giro + k * np.pi / 3)) for k in range(6)]
    return extrude(Polygon(pts), z0, z1)

def boxm(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))

def circ(x, y, d, n=96):
    return Point(x, y).buffer(d / 2, quad_segs=n // 4)

def salvar(nome, malha):
    if isinstance(malha, mf.Manifold):
        malha = T(malha)
    malha.export(os.path.join(OUT, nome))
    return malha

# ------------------------------------------------------------------ montagem do autor
def carregar_montagem():
    meta = json.load(open(os.path.join(VIS, 'amg.json')))
    buf = open(os.path.join(VIS, 'amg.bin'), 'rb').read()
    out = []
    for p in meta:
        v = np.frombuffer(buf, np.float32, p['p'][1], p['p'][0]).reshape(-1, 3).astype(float)
        f = np.frombuffer(buf, np.uint32, p['i'][1], p['i'][0]).reshape(-1, 3)
        out.append((p['name'], p['group'], trimesh.Trimesh(v, f, process=True)))
    return out

A = carregar_montagem()
def nome(i): return A[i][0]
def malha(i): return A[i][2].copy()
def centro(i):
    b = A[i][2].bounds; return (b[0] + b[1]) / 2

# índices na lista de 136 peças (conferidos por nome/caixa envolvente)
I_CHAPA = 0
I_M5_CUBO = [40, 41, 42, 43]            # M5 x 70 cabeça chata: atravessam chapa, Hub v1 e placa traseira
I_M5_PUNHO = [2, 3, 4, 5, 6, 7]         # M5 x 25/22: prendem punho frente + chapa + punho trás
I_M4_ESPACADOR = [52, 53, 54, 55]       # M4 x 35 cabeça chata: chapa -> Shifter Spacer -> porca no Base Bottom
I_PIVO = {'dir': 104, 'esq': 121}       # M4 x 40: eixo da alavanca (paralelo a Y)
MEC = {  # mecanismo "Turn 3d Shifter" de cada lado
    'dir': dict(base_inf=98, base_sup=99, alavanca=100, ima_fixo=101, ima_movel=102, micro=103, pa=133, espacador=135),
    'esq': dict(base_inf=115, base_sup=116, alavanca=117, ima_fixo=118, ima_movel=119, micro=120, pa=132, espacador=134),
}
for lado, d in MEC.items():
    esperado = dict(base_inf='Base Bottom', base_sup='Base Top', alavanca='Lever', ima_fixo='Top Magnet',
                    ima_movel='Bottom Magnet', micro='D2HW-BR213MR')
    for k, n in esperado.items():
        assert nome(d[k]) == n, (lado, k, nome(d[k]))

# ------------------------------------------------------------------ referencial
C_CUBO = np.mean([centro(i)[:2] for i in I_M5_CUBO], axis=0)      # centro do círculo de 70 dos M5 do cubo
R_CUBO = np.mean([np.linalg.norm(centro(i)[:2] - C_CUBO) for i in I_M5_CUBO])
assert abs(R_CUBO - 35) < 0.1, R_CUBO

def xy(p):  # montagem -> referencial comum (XY)
    return np.asarray(p)[..., :2] - C_CUBO

# Chapa original: 4,5 mm, face da frente em z = 6.6 e de trás em 2.1 (na montagem)
bch = A[I_CHAPA][2].bounds
Z_CH_FRENTE, Z_CH_TRAS = bch[1][2], bch[0][2]
# Mecanismo: o Shifter Spacer (25,4 mm) encosta na chapa e o Base Bottom encosta no espaçador.
# Na montagem há 0,3 mm de folga espúria entre espaçador e chapa; vale a medida física: face do Base Bottom
# fica 25,4 mm atrás da face de trás da chapa.
ALT_ESP = A[MEC['dir']['espacador']][2].extents[2]                  # 25.4
Z_FACE_BASE_ASM = A[MEC['dir']['base_inf']][2].bounds[1][2]         # topo do Base Bottom (face de montagem)
Z_FACE_BASE = -4 - ALT_ESP                                          # novo referencial
DZ_MEC = Z_FACE_BASE - Z_FACE_BASE_ASM

def para_novo(m, dz):
    m = m.copy(); m.apply_translation([-C_CUBO[0], -C_CUBO[1], dz]); return m

# ------------------------------------------------------------------ chapa
def contorno_dxf():
    d = ezdxf.readfile(os.path.join(ORIG, 'Turn GT GT3 Front Plate.dxf'))
    abertos, recortes, circulos = [], [], []
    for e in d.modelspace():
        if e.dxftype() == 'SPLINE':
            p = np.array([(q.x, q.y) for q in e.construction_tool().flattening(0.005)])
            p[:, 0] *= -1      # os splines do DXF estão espelhados em X em relação aos círculos e à montagem
            (recortes if np.allclose(p[0], p[-1], atol=1e-6) else abertos).append(p)
        elif e.dxftype() == 'CIRCLE':
            circulos.append((e.dxf.center.x, e.dxf.center.y, 2 * e.dxf.radius))
    a, b = abertos
    melhor = min(((np.linalg.norm(aa[-1] - bb[0]) + np.linalg.norm(bb[-1] - aa[0]), aa, bb)
                  for aa in (a, a[::-1]) for bb in (b, b[::-1])), key=lambda t: t[0])
    ext = Polygon(np.vstack([melhor[1], melhor[2]])).buffer(0)
    return ext, [Polygon(r).buffer(0) for r in recortes], circulos

EXT_ASM, RECORTES_ASM, CIRC_ASM = contorno_dxf()
EXT = affinity.translate(EXT_ASM, -C_CUBO[0], -C_CUBO[1])
RECORTES = [affinity.translate(r, -C_CUBO[0], -C_CUBO[1]) for r in RECORTES_ASM]

def classifica_furos():
    """Separa os 24 círculos do DXF pelo uso (conferido contra os parafusos da montagem)."""
    botoes, punho, espac, cubo, sem_uso = [], [], [], [], []
    p_punho = [xy(centro(i)) for i in I_M5_PUNHO]
    p_esp = [xy(centro(i)) for i in I_M4_ESPACADOR]
    p_cubo = [xy(centro(i)) for i in I_M5_CUBO]
    for x, y, dd in CIRC_ASM:
        p = np.array([x, y]) - C_CUBO
        perto = lambda L: min(np.linalg.norm(p - q) for q in L) < 0.6
        if abs(dd - 13.6) < 0.05: botoes.append(p)
        elif perto(p_punho): punho.append((p, dd))
        elif perto(p_esp): espac.append((p, dd))
        elif perto(p_cubo): cubo.append((p, dd))
        else: sem_uso.append((p, dd))
    return botoes, punho, espac, cubo, sem_uso

BOTOES, F_PUNHO, F_ESPAC, F_CUBO_ORIG, F_SEM_USO = classifica_furos()
assert (len(BOTOES), len(F_PUNHO), len(F_ESPAC), len(F_CUBO_ORIG), len(F_SEM_USO)) == (10, 4, 4, 4, 2)  # 2 dos 6 M5 dos punhos passam fora da chapa (só pelos lábios)
# Botão sob a base da borboleta: no AMG o Davi decidiu MANTER (08/12). Os de (±83,48; 16,31) ficam atrás do Base Top /
# alavanca; o calço desvia deles com cavidade e o mecanismo fica na posição original.
BOT_SOB_MEC = [p for p in BOTOES if abs(abs(p[0]) - 83.48) < 0.1 and abs(p[1] - 16.31) < 0.1]
assert len(BOT_SOB_MEC) == 2
# Cubo real do Davi (correção 08/12): cubo curto do Vectra, aba Ø82 x 7 na chapa, corpo Ø72 (estimado), 45 mm
# (Z -49..-4), furação 6 x M5 em círculo de 64 no mesmo centro do padrão de 70 do original.
R_FURACAO = 32.0
CUBO_ABA_R, CUBO_ABA_E, CUBO_CORPO_R, CUBO_COMP = 41.0, 7.0, 36.0, 45.0
CUBO6 = [np.array([R_FURACAO * np.cos(np.radians(a)), R_FURACAO * np.sin(np.radians(a))]) for a in (30, 90, 150, 210, 270, 330)]

# ------------------------------------------------------------------ Pico e berço (posição escolhida)
# O pescoço central da chapa tem só ~86 mm de altura (Y -43..+43) e a aba Ø82 do cubo ocupa quase tudo. Deitada (51 x 21) a Pico não cabe em
# lugar nenhum atrás da chapa (sobra só o crescente entre cubo, botões e mecanismo). Solução: Pico EM PÉ,
# perpendicular à chapa (placa no plano YZ, comprimento ao longo de Z), no crescente direito-inferior entre o cubo
# e o botão de baixo, com o plugue micro-USB na ponta de trás (acessível por trás do volante).
# Berço = "L": pé de 3 mm apoiado na chapa (2 x M3) + parede vertical de 3 mm com 4 torres M2.
PICO_X_PAREDE = 52.0                 # face da parede do berço voltada para a Pico (a Pico fica do lado -X, rumo ao cubo)
PICO_YC = -29.0                      # centro da Pico em Y
PICO_Z_TOPO = -12.0                  # ponta da placa mais perto da chapa (deixa lugar para as porcas M3 do pé)
TORRE_H, TORRE_D = 4.0, 5.0
PAREDE_E, PE_E, PE_X0 = 3.0, 3.0, 41.5      # espessuras e início do pé (lado do cubo)
BERCO_W = 23.0                       # largura (Y) do berço
FUROS_PICO = [(sy * 5.7, sz * 23.5) for sy in (-1, 1) for sz in (-1, 1)]   # (dy, dz) 11,4 x 47 mm
M3_BERCO = [(47.0, PICO_YC - 6.0), (47.0, PICO_YC + 6.0)]                  # (x, y) na chapa

# Botão preto 16 mm tipo R13-507 (troca de 08/12): furo Ø16,3, flange Ø19 x 2,2 na frente, tampa Ø13 saltando 4,5,
# 12,9 do assento do flange ao fundo, rosca Ø15,65 / corpo Ø14,8, terminais ~4 mm além do fundo (8,5 entre si, 2,9 de
# largura), porca 19 entre faces x 3 (NÃO conferida: o desenho não dá). Comprimento da rosca não informado: modelado
# Ø15,65 até 8 mm atrás do flange e Ø14,8 daí até o fundo.
BOT_FURO, BOT_FLANGE_D, BOT_FLANGE_E, BOT_TAMPA_D, BOT_TAMPA_H = 16.3, 19.0, 2.2, 13.0, 4.5
BOT_FUNDO, BOT_ROSCA_D, BOT_ROSCA_L, BOT_CORPO_D = 12.9, 15.65, 8.0, 14.8
BOT_PORCA_AF, BOT_PORCA_E, BOT_TERM, BOT_FIO = 19.0, 3.0, 4.0, 8.0
BOT_PORCA_RC = BOT_PORCA_AF / np.sqrt(3)
Z_BOT_FUNDO = -BOT_FUNDO
Z_BOT_RESERVA = Z_BOT_FUNDO - BOT_TERM - BOT_FIO          # -24.9

def furos_chapa():
    F = []  # (x, y, diâmetro, rótulo)
    for p in BOTOES: F.append((p[0], p[1], BOT_FURO, 'botão 16 mm'))
    for p in CUBO6: F.append((p[0], p[1], 5.2, 'cubo M5'))
    for p, dd in F_PUNHO: F.append((p[0], p[1], dd, 'punho M5'))
    for p, dd in F_ESPAC: F.append((p[0], p[1], dd, 'calço da borboleta M4'))
    for x, y in M3_BERCO: F.append((x, y, 3.4, 'berço da Pico M3'))
    return F

FUROS = furos_chapa()

def gera_chapa():
    pol = EXT
    for r in RECORTES: pol = pol.difference(r)
    for x, y, dd, _ in FUROS: pol = pol.difference(circ(x, y, dd))
    return extrude(pol, -4.0, 0.0), pol

# ------------------------------------------------------------------ punhos
def registra(src, alvo, it=8):
    """Translação pura (a orientação já confere: erro médio ~0,08 mm) por ICP só de translação."""
    t = (alvo.bounds[0] + alvo.bounds[1]) / 2 - (src.bounds[0] + src.bounds[1]) / 2
    pts = src.vertices[np.random.default_rng(0).choice(len(src.vertices), 3000, replace=False)]
    for _ in range(it):
        cp, dist, _ = trimesh.proximity.closest_point(alvo, pts + t)
        t = t + np.median(cp - (pts + t), axis=0)
    _, dist, _ = trimesh.proximity.closest_point(alvo, pts + t)
    return t, float(np.mean(dist))

def niveis_z(m, sinal):
    """Planos horizontais de maior área com normal +Z (sinal=1) ou -Z (sinal=-1): {z: área}."""
    n = m.face_normals; c = m.triangles_center; a = m.area_faces
    sel = n[:, 2] * sinal > 0.99
    u = {}
    for z, ar in zip(np.round(c[sel, 2], 2), a[sel]): u[z] = u.get(z, 0) + ar
    return sorted([(k, v) for k, v in u.items() if v > 500], key=lambda t: -t[1])

PUNHOS = {}
def gera_punhos():
    arq = {('dir', 'tras'): ('Right Grip Back.stl', 92), ('esq', 'tras'): ('Left Grip Back.stl', 93),
           ('dir', 'frente'): ('Right Grip Front.stl', 94), ('esq', 'frente'): ('Left Grip Front.stl', 95)}
    info = {}
    for (lado, parte), (f, k) in arq.items():
        src = trimesh.load(os.path.join(ORIG, f))
        t, err = registra(src, A[k][2])
        src.apply_translation(t)
        info[(lado, parte)] = (src, err)
    # Níveis: frente -> fundo (assenta na face da frente da chapa) e lábio (desce além da borda da chapa);
    #         trás   -> face (fica sob a face de trás da chapa) e lábio (sobe além da borda).
    res = {}
    for lado in ('dir', 'esq'):
        fr, _ = info[(lado, 'frente')]; tr, _ = info[(lado, 'tras')]
        nf = niveis_z(fr, -1); nt = niveis_z(tr, +1)
        fundo_f = max(z for z, _ in nf[:2]); labio_f = min(z for z, _ in nf[:2])
        face_t = min(z for z, _ in nt[:2]); labio_t = max(z for z, _ in nt[:2])
        # Os lábios dos dois meios ocupam a mesma faixa XY: na montagem do autor eles se sobrepõem.
        # Fisicamente: frente apoiada na face da frente da chapa (Z=0), trás com o lábio encostado no lábio da frente.
        dz_f = 0.0 - fundo_f
        dz_t = (labio_f + dz_f) - labio_t
        fr2 = fr.copy(); fr2.apply_translation([-C_CUBO[0], -C_CUBO[1], dz_f])
        tr2 = tr.copy(); tr2.apply_translation([-C_CUBO[0], -C_CUBO[1], dz_t])
        res[lado] = dict(frente=fr2, tras=tr2, fundo_f=fundo_f, labio_f=labio_f, face_t=face_t, labio_t=labio_t,
                         sobrepos_asm=labio_t - labio_f, vao=(fundo_f - labio_f) + (labio_t - face_t),
                         face_tras_novo=face_t + dz_t, err=(info[(lado, 'frente')][1], info[(lado, 'tras')][1]))
    return res

# ------------------------------------------------------------------ mecanismo, pá, calço
def eixo_pa(m):
    n = m.face_normals; a = m.area_faces
    ref = n[np.argmax(a)]
    if ref[2] < 0: ref = -ref
    sel = (n @ ref) > 0.99
    u = (n[sel] * a[sel, None]).sum(0); u /= np.linalg.norm(u)
    return u

def gera_pa(m):
    """Pá plana de 4 mm pela silhueta da pá original (3 mm), mesmos furos. A face que encosta na alavanca (+n)
    fica no mesmo lugar; o milímetro a mais cresce para trás (lado da cabeça dos parafusos)."""
    u = eixo_pa(m)
    e1 = np.cross([0, 1, 0], u); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    R = np.vstack([e1, e2, u])               # linhas = eixos locais
    v = m.vertices @ R.T
    smax, smin = v[:, 2].max(), v[:, 2].min()
    loc = trimesh.Trimesh(v, m.faces)
    sec = loc.section([0, 0, 1], [0, 0, smax - 0.3])
    p2, _ = sec.to_2D(to_2D=np.eye(4))
    pol = p2.polygons_full; assert len(pol) == 1
    pol = pol[0]
    furos = [Polygon(h) for h in pol.interiors]
    sol = extrude(pol, smax - 4.0, smax)
    Rinv = np.eye(4); Rinv[:3, :3] = R.T
    sol = sol.transform(Rinv[:3, :])
    return sol, dict(esp_orig=smax - smin, furos=[(round(f.centroid.x, 2), round(f.centroid.y, 2),
                                                   round(2 * np.sqrt(f.area / np.pi), 2)) for f in furos],
                     silhueta=pol.bounds)

def gera_calco(lado, micro_novo):
    """Calço = seção do Shifter Spacer original (prisma constante) com 25,4 mm, entre a chapa e o Base Bottom.
    Rebaixo de 0,6 mm onde o corpo do microswitch encosta (no original ele invade 0,2 mm o espaçador)."""
    esp = malha(MEC[lado]['espacador'])
    zc = (esp.bounds[0][2] + esp.bounds[1][2]) / 2
    sec = esp.section([0, 0, 1], [0, 0, zc])
    p2, _ = sec.to_2D(to_2D=np.eye(4))
    pol = p2.polygons_full; assert len(pol) == 1
    pol = affinity.translate(pol[0], -C_CUBO[0], -C_CUBO[1])
    sol = extrude(pol, Z_FACE_BASE, -4.0)
    b = micro_novo.bounds
    sol = sol - boxm(b[0][0] - 0.5, b[1][0] + 0.5, b[0][1] - 0.5, b[1][1] + 0.5, Z_FACE_BASE - 1, b[1][2] + 0.5)
    # cavidade para os botões de 16 mm vizinhos: porca (círculo entre cantos + 0,5) e corpo/terminais/fio (Ø corpo + 1,5)
    for p in BOTOES:
        cav = (cyl(BOT_PORCA_RC + 0.5, -4.0 - BOT_PORCA_E - 1.0, -3.9, p[0], p[1])
               + cyl(BOT_CORPO_D / 2 + 0.75, Z_BOT_RESERVA - 0.5, -4.0 - BOT_PORCA_E - 0.9, p[0], p[1]))
        sol = sol - cav
    furos = [(round(Polygon(h).centroid.x, 2), round(Polygon(h).centroid.y, 2),
              round(2 * np.sqrt(Polygon(h).area / np.pi), 2)) for h in pol.interiors]
    return sol, pol, furos

def rot_y(angulo_graus, cx, cz):
    a = np.radians(angulo_graus); c, s = np.cos(a), np.sin(a)
    Tm = np.eye(4)
    Tm[:3, :3] = [[c, 0, s], [0, 1, 0], [-s, 0, c]]
    Tm[:3, 3] = np.array([cx, 0, cz]) - Tm[:3, :3] @ np.array([cx, 0, cz])
    return Tm

# ------------------------------------------------------------------ botões, cubo, Pico, berço
def gera_botoes():
    tudo = []
    for p in BOTOES:
        x, y = p
        b = (cyl(BOT_FLANGE_D / 2, 0, BOT_FLANGE_E, x, y) + cyl(BOT_TAMPA_D / 2, BOT_FLANGE_E - 0.01, BOT_FLANGE_E + BOT_TAMPA_H, x, y)
             + cyl(BOT_ROSCA_D / 2, -BOT_ROSCA_L, 0.01, x, y) + cyl(BOT_CORPO_D / 2, Z_BOT_FUNDO, -BOT_ROSCA_L + 0.01, x, y)
             + hexprism(BOT_PORCA_AF, -4.0 - BOT_PORCA_E, -4.0, x, y, giro=0.0))  # faces planas voltadas para ±Y (calço)
        for sx in (-1, 1):
            b = b + boxm(x + sx * 4.25 - 0.3, x + sx * 4.25 + 0.3, y - 1.45, y + 1.45, Z_BOT_FUNDO - BOT_TERM, Z_BOT_FUNDO + 0.01)
        tudo.append(b)
    return mf.Manifold.batch_boolean(tudo, mf.OpType.Add)

def reserva_botoes(folga=0.0):
    """Volume reservado atrás de cada botão: terminais (4 mm) + 8 mm de fio, no diâmetro do corpo."""
    return mf.Manifold.batch_boolean([cyl(BOT_CORPO_D / 2 + folga, Z_BOT_RESERVA, Z_BOT_FUNDO + 0.01, p[0], p[1]) for p in BOTOES], mf.OpType.Add)

def gera_cubo():
    z0 = -4 - CUBO_COMP
    c = cyl(CUBO_ABA_R, -4 - CUBO_ABA_E, -4, n=128) + cyl(CUBO_CORPO_R, z0, -4 - CUBO_ABA_E + 0.01, n=128)
    for p in CUBO6: c = c - cyl(2.6, z0 - 1, -3, p[0], p[1], n=32)
    return c

def gera_pico():
    xb = PICO_X_PAREDE - TORRE_H            # face de baixo da placa (encosta nas torres)
    zt, zb = PICO_Z_TOPO, PICO_Z_TOPO - 51.0
    zc = (zt + zb) / 2; y0 = PICO_YC
    placa = boxm(xb - 1.0, xb, y0 - 10.5, y0 + 10.5, zb, zt)
    for dy, dz in FUROS_PICO:
        placa = placa - cyl(1.05, 0, 3, n=24).rotate((0, 90, 0)).translate((xb - 2, y0 + dy, zc + dz))
    xr = xb - 1.0 - 1.3                     # centro do conector micro-USB (componentes voltados para -X)
    recept = boxm(xr - 1.3, xb - 1.0, y0 - 4, y0 + 4, zb - 1.0, zb + 5.5)
    plug = boxm(xr - 3.5, xr + 3.5, y0 - 5.5, y0 + 5.5, zb - 1.0 - 12.0, zb - 1.0)
    return placa + recept, plug

def gera_berco():
    y0 = PICO_YC; zc = PICO_Z_TOPO - 25.5; zb = PICO_Z_TOPO - 51.0
    xw = PICO_X_PAREDE
    parede = boxm(xw, xw + PAREDE_E, y0 - BERCO_W / 2, y0 + BERCO_W / 2, zb, -4.0)
    pe = boxm(PE_X0, xw + PAREDE_E, y0 - BERCO_W / 2, y0 + BERCO_W / 2, -4.0 - PE_E, -4.0)
    b = parede + pe
    for x, y in M3_BERCO: b = b - cyl(1.7, -10, 0, x, y, n=32)
    for dy, dz in FUROS_PICO:
        t = cyl(TORRE_D / 2, 0, TORRE_H + 0.5, n=40).rotate((0, -90, 0)).translate((xw + 0.5, y0 + dy, zc + dz))
        f = cyl(0.9, 0, 4.0, n=24).rotate((0, -90, 0)).translate((xw - TORRE_H + 4.0 - 0.01, y0 + dy, zc + dz))
        b = (b + t) - f
    return b

# ------------------------------------------------------------------ renderização simples (z-buffer, ortográfica)
CORES = dict(aluminio=(0.75, 0.77, 0.80), impresso=(0.25, 0.25, 0.28), punho=(0.55, 0.35, 0.20), botao=(0.85, 0.85, 0.2),
             aco=(0.5, 0.5, 0.55), ima=(0.6, 0.2, 0.6), pcb=(0.1, 0.55, 0.2), fantasma=(0.75, 0.85, 1.0))

def render(pecas, direcao, cima, arq, px=0.4, titulo=''):
    from PIL import Image, ImageDraw
    d = np.asarray(direcao, float); d /= np.linalg.norm(d)          # direção de onde se olha (da câmera p/ cena: -d)
    up = np.asarray(cima, float); r = np.cross(up, d); r /= np.linalg.norm(r); up = np.cross(d, r)
    luz = d + 0.4 * up + 0.3 * r; luz /= np.linalg.norm(luz)
    todos = []
    for m, mat in pecas:
        v = m.vertices; f = m.faces
        p = np.c_[v @ r, v @ up, v @ d]
        todos.append((p, f, m.face_normals, mat))
    allp = np.vstack([p for p, *_ in todos])
    lo = allp[:, :2].min(0) - 5; hi = allp[:, :2].max(0) + 5
    W, H = (np.ceil((hi - lo) / px)).astype(int) + 1
    zb = np.full(W * H, -1e9); col = np.ones((W * H, 3))
    for p, f, n, mat in todos:
        tri = p[f]; xy2 = (tri[:, :, :2] - lo) / px; xy2[:, :, 1] = H - 1 - xy2[:, :, 1]
        sh = np.clip(np.abs(n @ luz), 0, 1) * 0.75 + 0.25
        if mat == 'fantasma': sh = sh * 0 + 0.9
        base = np.array(CORES.get(mat, (0.5, 0.5, 0.5)))
        mn = np.floor(xy2.min(1)).astype(int); mx = np.ceil(xy2.max(1)).astype(int)
        mn = np.clip(mn, 0, [W - 1, H - 1]); mx = np.clip(mx, 0, [W - 1, H - 1])
        for k in range(len(f)):
            x0, y0 = mn[k]; x1, y1 = mx[k]
            if x1 < x0 or y1 < y0: continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
            a, b, c = xy2[k]
            den = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
            if abs(den) < 1e-12: continue
            w1 = ((gx - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (gy - a[1])) / den
            w2 = ((b[0] - a[0]) * (gy - a[1]) - (gx - a[0]) * (b[1] - a[1])) / den
            w0 = 1 - w1 - w2
            ok = (w0 >= -0.05) & (w1 >= -0.05) & (w2 >= -0.05)
            if not ok.any(): continue
            z = w0 * tri[k, 0, 2] + w1 * tri[k, 1, 2] + w2 * tri[k, 2, 2]
            idx = (gy * W + gx)[ok]; z = z[ok]
            m2 = z > zb[idx]
            zb[idx[m2]] = z[m2]; col[idx[m2]] = base * sh[k]
    img = Image.fromarray((col.reshape(H, W, 3) * 255).astype(np.uint8))
    # eixo do cubo e grade de 50 mm não são desenhados; só o título
    ImageDraw.Draw(img).text((5, 5), titulo, fill=(0, 0, 0))
    img.save(arq)
    return arq

# ------------------------------------------------------------------ principal
def main(renderizar=True):
    os.makedirs(VISTAS, exist_ok=True)
    rel = []  # linhas do relatório
    P = []    # (arquivo, malha trimesh, rotulo, material, origem, grupo-de-conferência)

    chapa, pol_chapa = gera_chapa()
    pol_chapa_cheia = EXT
    for r in RECORTES: pol_chapa_cheia = pol_chapa_cheia.difference(r)
    P.append(('chapa.stl', salvar('chapa.stl', chapa), 'Chapa frontal alumínio 4 mm', 'aluminio', 'cortar'))

    G = gera_punhos()
    for lado, L in (('esq', 'esquerdo'), ('dir', 'direito')):
        for parte, nomep in (('frente', 'frente'), ('tras', 'trás')):
            arq = f'punho_{lado}_{parte}.stl'
            P.append((arq, salvar(arq, G[lado][parte]), f'Punho {L} · {nomep}', 'punho', 'imprimir'))

    mec_info = {}
    for lado, L in (('esq', 'esquerda'), ('dir', 'direita')):
        d = MEC[lado]
        partes = {}
        for k, rot, mat, org in (('base_inf', 'Base Bottom (corpo)', 'impresso', 'imprimir'),
                                 ('base_sup', 'Base Top (braço fixo)', 'impresso', 'imprimir'),
                                 ('alavanca', 'Lever (alavanca)', 'impresso', 'imprimir'),
                                 ('ima_fixo', 'ímã fixo', 'ima', 'comprar'),
                                 ('ima_movel', 'ímã da alavanca', 'ima', 'comprar'),
                                 ('micro', 'microswitch D2HW-BR213MR', 'pcb', 'comprar')):
            m = para_novo(malha(d[k]), DZ_MEC)
            partes[k] = m
            arq = f'borboleta_{lado}_{k}.stl'
            P.append((arq, salvar(arq, m), f'Borboleta {L} · {rot}', mat, org))
        pa_m, pa_inf = gera_pa(malha(d['pa']))
        pa = para_novo(T(pa_m), DZ_MEC)
        partes['pa'] = pa
        P.append((f'pa_{lado}.stl', salvar(f'pa_{lado}.stl', pa), f'Pá {L} (metal 4 mm)', 'aco', 'cortar'))
        calco, pol_calco, furos_calco = gera_calco(lado, partes['micro'])
        P.append((f'calco_{lado}.stl', salvar(f'calco_{lado}.stl', calco), f'Calço da borboleta {L}', 'impresso', 'imprimir'))
        partes['calco'] = T(calco)
        cp = centro(I_PIVO[lado])
        mec_info[lado] = dict(partes=partes, pa=pa_inf, pivo=(cp[0] - C_CUBO[0], cp[2] + DZ_MEC), furos_calco=furos_calco,
                              calco_bounds=pol_calco.bounds)

    bot = salvar('botoes.stl', gera_botoes())
    P.append(('botoes.stl', bot, f'Botões pretos 16 mm tipo R13-507 ({len(BOTOES)})', 'botao', 'comprar'))
    cubo = salvar('cubo_ref.stl', gera_cubo())
    P.append(('cubo_ref.stl', cubo, 'Cubo curto do Vectra (ref.: aba Ø82 × 7, corpo Ø72, 45 mm; 6 × M5 em Ø64)', 'fantasma', 'referencia'))
    pico_placa, pico_plug = gera_pico()
    pico = salvar('pico.stl', pico_placa + pico_plug)
    P.append(('pico.stl', pico, 'Raspberry Pi Pico + plugue micro-USB', 'pcb', 'comprar'))
    berco = salvar('berco_pico.stl', gera_berco())
    P.append(('berco_pico.stl', berco, 'Berço da Pico', 'impresso', 'imprimir'))

    json.dump({'nome': 'AMG GT3 (Turn GT)', 'pecas': [dict(arquivo=a, rotulo=r, material=mt, origem=o)
                                                       for a, _, r, mt, o in P]},
              open(os.path.join(OUT, 'pecas.json'), 'w'), ensure_ascii=False, indent=1)

    # ================================================================ CONFERÊNCIA
    def out(s=''):
        print(s); rel.append(s)
    out('# Conferência (gerada por gerar.py)')
    out(f'centro do cubo na montagem do autor: ({C_CUBO[0]:.2f}; {C_CUBO[1]:.2f}), raio dos M5 = {R_CUBO:.2f}')
    out(f'chapa original na montagem: z {Z_CH_TRAS:.2f}..{Z_CH_FRENTE:.2f} ({Z_CH_FRENTE - Z_CH_TRAS:.2f} mm); '
        f'espaçador {ALT_ESP:.2f} mm; deslocamento Z do mecanismo = {DZ_MEC:+.2f}')
    out('')
    out('## Estanqueidade (peças novas e todas as demais)')
    MF = {}
    for a, m, r, mt, o in P:
        ok = m.is_watertight and m.is_winding_consistent
        corpos = len(m.split(only_watertight=False))
        mm = M(m); MF[a] = mm
        out(f'- {a}: estanque={ok} corpos={corpos} status={mm.status().name} vol={mm.volume():.0f} mm³')
    out('')
    out('## Interferência (volume da interseção booleana, manifold3d) — limiar 0,01 mm³')
    nomes = [a for a, *_ in P]
    ruim = []
    for i in range(len(nomes)):
        for j in range(i + 1, len(nomes)):
            a, b = nomes[i], nomes[j]
            bi, bj = MF[a].bounding_box(), MF[b].bounding_box()
            if any(bi[k] > bj[k + 3] or bj[k] > bi[k + 3] for k in range(3)): continue
            x = MF[a] ^ MF[b]
            v = x.volume()
            if v > 0.01:
                bb = x.bounding_box(); esp = min(bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2])
                ruim.append((a, b, v, esp))
    contato = [r for r in ruim if r[3] < 0.02]
    inter = [r for r in ruim if r[3] >= 0.02]
    for a, b, v, e in contato: out(f'- contato de face (não é interferência; espessura numérica {e:.4f} mm): {a} × {b} ({v:.2f} mm³)')
    for a, b, v, e in inter: out(f'- INTERFERÊNCIA {a} × {b}: {v:.3f} mm³ (espessura da caixa da interseção {e:.2f} mm)')
    if not inter: out('- nenhuma interferência entre as peças na posição de repouso')
    out('')

    def gap(a, b, busca=60.0):
        ma = MF[a] if isinstance(a, str) else a; mb = MF[b] if isinstance(b, str) else b
        return ma.min_gap(mb, busca)

    out('## Fim de curso da alavanca (giro em torno do pino M4 × 40, eixo paralelo a Y)')
    for lado in ('esq', 'dir'):
        I = mec_info[lado]; px_, pz_ = I['pivo']
        moveis = [I['partes'][k] for k in ('alavanca', 'ima_movel', 'pa')]
        fixos = {k: MF[f'borboleta_{lado}_{k}.stl'] for k in ('base_inf', 'base_sup', 'ima_fixo', 'micro')}
        fixos['calco'] = MF[f'calco_{lado}.stl']; fixos['chapa'] = MF['chapa.stl']; fixos['cubo'] = MF['cubo_ref.stl']
        for k in ('frente', 'tras'): fixos[f'punho_{k}'] = MF[f'punho_{lado}_{k}.stl']
        mov = mf.Manifold.batch_boolean([M(m) for m in moveis], mf.OpType.Add)
        sentidos = {}
        for sgn in (+1, -1):
            limite, quem = None, None
            for k10 in range(1, 301):
                ang = sgn * k10 * 0.1
                Tm = rot_y(ang, px_, pz_)
                mr = mov.transform(Tm[:3, :])
                bate = [(k, (mr ^ f).volume()) for k, f in fixos.items()]
                bate = [(k, v) for k, v in bate if v > 0.01]
                if bate: limite, quem = ang, bate; break
            # batente rígido: continua ignorando o microswitch (o atuador dele cede)
            rig, quem_r = None, None
            if quem and all(k == 'micro' for k, _ in quem):
                for k10 in range(int(abs(limite) * 10), 301):
                    ang = sgn * k10 * 0.1
                    mr = mov.transform(rot_y(ang, px_, pz_)[:3, :])
                    bate = [(k, (mr ^ f).volume()) for k, f in fixos.items() if k != 'micro']
                    bate = [(k, v) for k, v in bate if v > 0.01]
                    if bate: rig, quem_r = ang, bate; break
            sentidos[sgn] = (limite, quem)
            sentidos[('rig', sgn)] = (rig, quem_r)
        # qual sentido aproxima a ponta da pá do piloto (+Z)?
        pa = I['partes']['pa']; ponta = pa.vertices[np.argmax(np.abs(pa.vertices[:, 0] - px_))]
        for sgn in (+1, -1):
            lim, quem = sentidos[sgn]
            pr = (rot_y(sgn * 1.0, px_, pz_) @ np.r_[ponta, 1])[:3]
            tipo = 'PUXAR (ponta vem p/ o piloto)' if pr[2] > ponta[2] else 'empurrar (ponta afasta)'
            if lim is None: out(f'- {lado} {tipo}: sem contato até {sgn * 30}°')
            else:
                desl = np.linalg.norm(((rot_y(lim, px_, pz_) @ np.r_[ponta, 1])[:3] - ponta))
                out(f'- {lado} {tipo}: encosta em {lim:+.1f}° em ' + ', '.join(f'{k} ({v:.2f} mm³)' for k, v in quem)
                    + f'; curso na ponta da pá ≈ {desl:.1f} mm')
                rig, qr = sentidos[('rig', sgn)]
                if rig is not None:
                    d2 = np.linalg.norm(((rot_y(rig, px_, pz_) @ np.r_[ponta, 1])[:3] - ponta))
                    mr = mov.transform(rot_y(rig - np.sign(rig) * 0.1, px_, pz_)[:3, :])
                    g2 = {k: mr.min_gap(MF[f], 80) for k, f in (('cubo', 'cubo_ref.stl'), ('chapa', 'chapa.stl'), (f'punho_tras', f'punho_{lado}_tras.stl'), ('calco', f'calco_{lado}.stl'))}
                    out(f'    ignorando o microswitch, batente rígido em {rig:+.1f}° em ' + ', '.join(f'{k} ({v:.2f} mm³)' for k, v in qr)
                        + f' (ponta ≈ {d2:.1f} mm); folgas aí: ' + ', '.join(f'{k} {v:.1f}' for k, v in g2.items()))
            if sgn == +1 or True:
                # conferência no fim de curso (um passo antes do contato): pá/alavanca contra peças externas
                if lim is not None:
                    a_ok = lim - np.sign(lim) * 0.1
                    mr = mov.transform(rot_y(a_ok, px_, pz_)[:3, :])
                    ext = {k: f for k, f in fixos.items() if k in ('chapa', 'cubo', 'punho_frente', 'punho_tras', 'calco')}
                    ext['botoes'] = MF['botoes.stl']; ext['pico'] = MF['pico.stl']; ext['berco'] = MF['berco_pico.stl']
                    g = {k: mr.min_gap(f, 80) for k, f in ext.items()}
                    out('    folgas no fim de curso: ' + ', '.join(f'{k} {v:.1f}' for k, v in g.items()))
    out('')
    out('## Medidas')
    for lado in ('esq', 'dir'):
        pa = MF[f'pa_{lado}.stl']
        out(f'- pá {lado} em repouso → face de trás do punho {lado}: {gap(pa, f"punho_{lado}_tras.stl", 100):.1f} mm (menor distância 3D); '
            f'→ chapa: {gap(pa, "chapa.stl", 100):.1f} mm; Z da pá {mec_info[lado]["partes"]["pa"].bounds[0][2]:.1f}..{mec_info[lado]["partes"]["pa"].bounds[1][2]:.1f}')
        zt = G[lado]['tras'].bounds[0][2]
        out(f'  (Z: face de trás do punho {lado} = {zt:.1f}; face da pá voltada ao piloto = {mec_info[lado]["partes"]["pa"].bounds[1][2]:.1f})')
        mec = mf.Manifold.batch_boolean([MF[f'borboleta_{lado}_{k}.stl'] for k in ('base_inf', 'base_sup', 'alavanca', 'ima_fixo', 'ima_movel', 'micro')] + [MF[f'pa_{lado}.stl']], mf.OpType.Add)
        out(f'- mecanismo {lado} × cubo: {mec.min_gap(MF["cubo_ref.stl"], 60):.1f} mm; calço {lado} × cubo: {gap(f"calco_{lado}.stl", "cubo_ref.stl"):.1f} mm')
        # botão mais próximo (com +8 mm de fio atrás: cilindro Ø11,6 até Z -22,7)
        fios = mf.Manifold.batch_boolean([cyl(BOT_CORPO_D / 2, Z_BOT_RESERVA, Z_BOT_FUNDO + 0.01, p[0], p[1]) for p in BOTOES], mf.OpType.Add)
        bot_fio = MF['botoes.stl'] + fios
        out(f'- mecanismo {lado} × botão mais próximo (com 4 mm de terminal + 8 mm de fio): {mec.min_gap(bot_fio, 60):.1f} mm; '
            f'calço {lado} × botões+fio: {gap(f"calco_{lado}.stl", bot_fio):.1f} mm')
    fios = mf.Manifold.batch_boolean([cyl(BOT_CORPO_D / 2, Z_BOT_RESERVA, Z_BOT_FUNDO + 0.01, p[0], p[1]) for p in BOTOES], mf.OpType.Add)
    bot_fio = MF['botoes.stl'] + fios
    pico_m = MF['pico.stl']
    for k in ('cubo_ref.stl', 'chapa.stl', 'punho_esq_tras.stl', 'punho_dir_tras.stl', 'calco_esq.stl', 'calco_dir.stl',
              'borboleta_esq_base_inf.stl', 'borboleta_dir_base_inf.stl', 'pa_esq.stl', 'pa_dir.stl'):
        out(f'- Pico × {k}: {pico_m.min_gap(MF[k], 80):.1f} mm')
    out(f'- Pico × botões (+terminal+fio): {pico_m.min_gap(bot_fio, 80):.1f} mm; berço × botões+fio: {MF["berco_pico.stl"].min_gap(bot_fio, 80):.1f} mm; '
        f'berço × cubo: {gap("berco_pico.stl", "cubo_ref.stl"):.1f} mm')
    # recorte para os dedos com o punho montado: recorte da chapa menos a sombra (projeção XY) do punho
    from shapely.ops import unary_union
    for lado in ('esq', 'dir'):
        sombra = unary_union([Polygon(c).buffer(0) for parte in ('frente', 'tras')
                              for c in MF[f'punho_{lado}_{parte}.stl'].project().to_polygons()])
        for r in RECORTES:
            if (r.centroid.x < 0) != (lado == 'esq'): continue
            livre = r.difference(sombra)
            if livre.is_empty: out(f'- recorte {lado} centro ({r.centroid.x:.0f};{r.centroid.y:.0f}): totalmente coberto pelo punho'); continue
            b = livre.bounds
            out(f'- recorte {lado} centro ({r.centroid.x:.0f};{r.centroid.y:.0f}): na chapa {r.bounds[2]-r.bounds[0]:.1f} × {r.bounds[3]-r.bounds[1]:.1f} mm; '
                f'livre com punho {b[2]-b[0]:.1f} × {b[3]-b[1]:.1f} mm (área {livre.area:.0f} de {r.area:.0f} mm²)')
    out('')
    out('## Punhos (meios frente/trás)')
    for lado in ('esq', 'dir'):
        g = G[lado]
        out(f'- {lado}: lábio da frente {g["fundo_f"] - g["labio_f"]:.2f} mm abaixo do fundo; lábio de trás {g["labio_t"] - g["face_t"]:.2f} mm acima da face; '
            f'vão para a chapa com lábios encostados = {g["vao"]:.2f} mm (chapa 4 mm → sobra {g["vao"] - 4:.2f} mm); '
            f'face do punho de trás em Z = {g["face_tras_novo"]:.2f}; registro (erro médio) frente {g["err"][0]:.3f} / trás {g["err"][1]:.3f} mm')
    out('')
    out('## Furos da chapa nova')
    for x, y, dd, r in FUROS: out(f'- ({x:7.2f}; {y:7.2f}) Ø {dd:.1f}  {r}')
    out('Fechados: ' + '; '.join(f'({p[0]:.2f}; {p[1]:.2f}) Ø {dd:.1f}' for p, dd in F_SEM_USO) +
        ' (sem uso) e os 4 do cubo antigo (Ø 5,5 escareados, padrão de 70); cubo novo: 6 × Ø 5,2 em círculo de 64.')
    # furos novos não caem em recorte e têm parede
    for x, y, dd, r in FUROS:
        c = circ(x, y, dd)
        parede = EXT.exterior.distance(Point(x, y)) - dd / 2
        parede = min([parede] + [rr.exterior.distance(Point(x, y)) - dd / 2 for rr in RECORTES])
        if parede < 3: out(f'  ! parede pequena em ({x:.1f};{y:.1f}) {r}: {parede:.1f} mm')
    out('')
    out('## Botão mantido sob a base da borboleta (±83,48; 16,31)')
    for lado in ('esq', 'dir'):
        p = [q for q in BOT_SOB_MEC if (q[0] < 0) == (lado == 'esq')][0]
        x, y = p
        fl = cyl(BOT_FLANGE_D / 2, 0, BOT_FLANGE_E, x, y) + cyl(BOT_TAMPA_D / 2, BOT_FLANGE_E, BOT_FLANGE_E + BOT_TAMPA_H, x, y)
        pc = hexprism(BOT_PORCA_AF, -4.0 - BOT_PORCA_E, -4.0, x, y, giro=0.0)
        cp = cyl(BOT_ROSCA_D / 2, Z_BOT_FUNDO, 0, x, y)
        rs = cyl(BOT_CORPO_D / 2, Z_BOT_RESERVA, Z_BOT_FUNDO, x, y)
        mec = mf.Manifold.batch_boolean([MF[f'borboleta_{lado}_{k}.stl'] for k in ('base_inf', 'base_sup', 'alavanca', 'ima_fixo', 'ima_movel', 'micro')] + [MF[f'pa_{lado}.stl']], mf.OpType.Add)
        cal = MF[f'calco_{lado}.stl']
        out(f'- {lado} ({x:.2f}; {y:.2f}): flange × calço {fl.min_gap(cal, 60):.1f} / × mecanismo {fl.min_gap(mec, 80):.1f}; '
            f'porca × calço {pc.min_gap(cal, 60):.2f} / × mecanismo {pc.min_gap(mec, 60):.1f}; '
            f'corpo × calço {cp.min_gap(cal, 60):.2f} / × mecanismo {cp.min_gap(mec, 60):.1f}; '
            f'terminal+fio × calço {rs.min_gap(cal, 60):.2f} / × mecanismo {rs.min_gap(mec, 60):.1f} mm')
    out('')
    out('## Botões 16 mm: vizinhos e paredes')
    for i, p in enumerate(BOTOES):
        dviz = sorted((float(np.linalg.norm(p - q)), j) for j, q in enumerate(BOTOES) if j != i)[0]
        c = Point(*p)
        par_b = EXT.exterior.distance(c) - BOT_FURO / 2
        par_r = min(r.exterior.distance(c) for r in RECORTES) - BOT_FURO / 2
        par_f = min(np.hypot(x - p[0], y - p[1]) - BOT_FURO / 2 - dd / 2 for x, y, dd, r in FUROS if 'botão' not in r)
        # flange Ø19 e porca (círculo entre cantos) cabem dentro da chapa?
        fl_fora = Point(*p).buffer(BOT_FLANGE_D / 2, quad_segs=32).difference(pol_chapa_cheia).area
        pc_fora = Point(*p).buffer(BOT_PORCA_RC, quad_segs=32).difference(pol_chapa_cheia).area
        out(f'- botão ({p[0]:7.2f}; {p[1]:6.2f}): vizinho mais perto a {dviz[0]:.1f} mm entre centros (flange Ø19 pede 19,0; porca pede 19,0–21,9); '
            f'parede até borda {par_b:.1f}, até recorte {par_r:.1f}, até outro furo {par_f:.1f} mm; '
            f'flange fora da chapa {fl_fora:.1f} mm², porca (círculo entre cantos) fora {pc_fora:.1f} mm²')
    for lado in ('esq', 'dir'):
        I = mec_info[lado]
        out(f'- pá {lado}: espessura original {I["pa"]["esp_orig"]:.2f} mm; furos (local) {I["pa"]["furos"]}; furos do calço {I["furos_calco"]}')
    open(os.path.join(VISTAS, 'conferencia.txt'), 'w').write('\n'.join(rel) + '\n')

    if renderizar:
        pe = [(m, mt) for a, m, r, mt, o in P]
        vistas = {'frente': ([0, 0, 1], [0, 1, 0]), 'tras': ([0, 0, -1], [0, 1, 0]),
                  'lado_dir': ([1, 0, 0], [0, 1, 0]), 'baixo': ([0, -1, 0], [0, 0, -1]),
                  'iso_tras': ([0.5, -0.35, -1], [0, 1, 0])}
        for n_, (dd, up) in vistas.items():
            render(pe, dd, up, os.path.join(VISTAS, f'{n_}.png'), titulo=n_)
            print('vista', n_)
        semcubo = [(m, mt) for a, m, r, mt, o in P if a != 'cubo_ref.stl']
        render(semcubo, [0, 0, -1], [0, 1, 0], os.path.join(VISTAS, 'tras_sem_cubo.png'), titulo='tras sem cubo')

if __name__ == '__main__':
    main(renderizar='--sem-vistas' not in sys.argv)
