#!/usr/bin/env python3
"""Borboletas (paddle shifters) do AMG GT3 em 1:1 com as peças reais, prontas para imprimir.

Rode:  ~/.venvs/cad/bin/python amg-gt3/borboleta.py

Parte dos STEP do autor (originais/Turn 3d Shifter Assembly (STEP).step e os dois Shifter Spacer) e:
- refaz o bolso dos ímãs para o ímã real (neodímio Ø12 × 3 de kit), embutido: não fica para fora da peça;
- põe os 2 M4 do calço na vertical, a 16 mm um do outro (o autor: lado a lado, cabeças coladas);
- prende o microswitch real (Omron SS-5GL / SS-01GL, comum no AliExpress) com 2 × M2 por fora e porcas por dentro da carcaça,
  com um dos furos em rasgo para regular o ponto do clique;
- cria o batente da alavanca e o dente que toca só a ponta da alavanquinha do micro;
- funde o calço (Shifter Spacer) na base inferior: uma peça só, com o contorno de fora da base descendo reto até a chapa;
- modela o microswitch pelo datasheet da Omron (série SS, en-ss.pdf), os ímãs e cada parafuso e porca por norma;
- confere folgas e interferências no curso todo e grava STL, JSON do visor e arquivos de impressão.

Referencial "mec" (mecanismo, mm): origem no meio dos dois furos M4 do fundo do Base Bottom do autor, na face que
encostava no calço (hoje é onde o pé começa; a chapa fica em Z = −25,4). +Z sai da chapa (para trás do volante), +X vai do eixo para a ponta da pá, Y é o eixo de giro.
Puxar a borboleta = rotação positiva em torno de +Y (a ponta desce, na direção da chapa).
"""
import json, math, os, sys
import numpy as np
from build123d import (Axis, Box, Cylinder, Cone, GeomType, Location, Plane, Polygon, Pos, Rot, Solid, Compound,
                       RegularPolygon, extrude, import_step, export_stl, export_step, Vector, Sphere, Align)
from OCP.BRepExtrema import BRepExtrema_DistShapeShape

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(AQUI, 'originais')
OUT = os.path.join(AQUI, 'modelos', 'borboleta')
IMP = os.path.join(AQUI, 'imprimir')

# ───────────────────────── decisões (mude aqui) ─────────────────────────
IMA_D, IMA_H = 12.0, 3.0        # ímã real: neodímio Ø12 × 3 N35, de kit (o do autor é 7/16" × 3/16" = Ø11,11 × 4,76 e ficava 2 mm para fora)
IMA_FOLGA = 0.20                # folga no diâmetro do bolso (a mesma do autor: 11,303 − 11,087)
IMA_PISO = 0.75                 # plástico que sobra no fundo do bolso da alavanca (o autor deixa 1,00)
IMA_PISO_SUP = 0.60             # fundo do bolso da base superior (3 camadas de 0,20): bolso de 3,40 mm deixa 0,40 mm de margem p/ ponte sem suporte
IMA_BOCA = (0.4, 0.5)           # alargamento da boca do bolso: + no diâmetro × fundo (engole o chanfro do autor)
ANG_BATENTE = 15.5              # graus: onde a alavanca para
BAT_Y = (-8.5, 8.5)             # faixa em Y do ressalto do batente (só sob a alavanca; 0,5 mm longe do Base Top)
MICRO_Z = 6.0                   # altura (mec) do centro dos furos de fixação do micro
MICRO_YA = 7.0                  # Y da ponta A da alavanquinha (o corpo vai para −Y); fica sob o dente da alavanca
RASGO = 0.7                     # ± curso do furo de regulagem (o micro bascula no outro furo): ±1,07 mm na ponta A
BOLSO_PORCA = (4.2, 2.2)        # alojamento da porca M2 na face de DENTRO da parede (por dentro da carcaça): entre faces × fundo
ENTRADA_PORCA = 2.6             # o sextavado do alojamento continua isto para dentro da cavidade (abre o canto arredondado e o piso): a porca M2 entra reta
CALCO_DY = 8.0                  # os 2 M4 do calço ficam na VERTICAL (ao longo do eixo de giro), em Y = ±8: 16 mm entre centros (o autor: lado a lado, a 8 mm, cabeças coladas)
FURO_M4 = 4.5                   # furo passante dos M4 que prendem a base na chapa (chapa e base inferior, de ponta a ponta do pé)
BOLSO_M4 = 7.2                  # alojamento sextavado das porcas travantes M4 no piso da base: entre faces
FURO_M2 = 2.4                   # furo passante do M2 na parede
DENTE_Z = 14.14                 # face de baixo do dente da alavanca, com a alavanca no batente (clique 0,66 mm antes)
DENTE_X = (13.2, 17.9)          # o dente cobre a largura da lâmina (3,6) com 0,5 de sobra de cada lado
DENTE_Y0, DENTE_R = 5.8, 1.2    # começa em Y 5,8 com canto arredondado; vai até a face lateral da alavanca
CHAPA_E, CALCO_H = 4.0, 25.4    # espessura da chapa e altura do pé da base (o antigo calço, agora fundido na base inferior: uma peça só)

# Microswitch Omron SS-5GL / SS-01GL (alavanca articulada, terminais de solda) — datasheet da série SS (en-ss.pdf).
# u = ao longo do corpo, a partir do furo do lado do eixo da alavanquinha; v = altura acima do centro dos furos.
MIC = dict(
    comp=19.8, esp=6.4, alt=9.5, alt_max=10.2, furo_base=2.9,     # corpo 19,8 × 6,4 × 9,5 (10,2 no ressalto); furos a 2,9 do fundo
    furo_esq=5.1, furo_passo=9.5, furo_d=2.35,                    # 2 furos Ø2,35 (+0,075/−0,05), passo 9,5 ± 0,1, o 1º a 5,1 da ponta
    furo_meio=3.3, furo_meio_d=2.5,                               # furo do meio Ø2,5 ± 0,07 (posição: LEITURA DO DESENHO)
    emb_u=2.0, emb_d=2.0, emb_op=8.4, emb_pt=0.5, emb_ot=0.5,     # êmbolo a 2,0 do 1º furo; OP 8,4 ± 0,5; PT 0,5 máx; OT 0,5 mín
    alav_a=14.5, alav_t=0.3, alav_l=3.6, alav_sobra=0.3,          # lâmina inox t 0,3 × 3,6; ponta A a 14,5 do 1º furo
    piv_u=-3.8, piv_v=8.5,                                        # eixo da lâmina (LEITURA DO DESENHO + OP do êmbolo e da ponta A)
    fp_max=13.6, fp_nom=10.1,                                     # ponta A livre: 13,6 máx; 10,1 = êmbolo com PT de 0,4 (calculado)
    op=8.8, op_tol=0.8, ot=1.2, ttp=7.6, md=0.8,                  # OP 8,8 ± 0,8; OT 1,2 mín → curso garantido até 7,6; MD 0,8 máx
    term=(1.6, 10.4, 17.7), term_t=0.5, term_l=3.2, term_h=6.4,   # terminais (comum, NA, NF) a partir da ponta; descem 6,4 abaixo dos furos
)
MIC_R = MIC['alav_a'] - MIC['piv_u']                              # do eixo da lâmina à ponta A

# Fixadores (norma: medidas nominais)
DIN912 = {'M2': dict(d=2.0, dk=3.8, k=2.0, s=1.5), 'M3': dict(d=3.0, dk=5.5, k=3.0, s=2.5), 'M4': dict(d=4.0, dk=7.0, k=4.0, s=3.0)}      # Allen cabeça cilíndrica
DIN7991 = {'M3': dict(d=3.0, dk=6.0, k=1.7, s=2.0), 'M4': dict(d=4.0, dk=8.0, k=2.3, s=2.5)}     # Allen cabeça chata 90°
DIN934 = {'M2': dict(d=2.0, s=4.0, m=1.6), 'M3': dict(d=3.0, s=5.5, m=2.4), 'M4': dict(d=4.0, s=7.0, m=3.2)}                      # porca comum
DIN985 = {'M3': dict(d=3.0, s=5.5, m=4.0), 'M4': dict(d=4.0, s=7.0, m=5.0)}                      # porca travante (nylon)
L_MICRO = 10                    # M2 × 10 do micro: corpo 6,4 + parede até a porca embutida por dentro
L_EIXO, L_TRAVA, L_CALCO, L_PA = 40, 5, 40, 12       # comprimentos escolhidos (o autor usa M4 × 35 no calço)
PA_FACE = 5.28                  # face de trás da pá ao longo do eixo do furo, a partir do meio do furo da alavanca (medido na malha)
PA_CORDA = 15.5                 # da borda de dentro da pá para fora: daqui em diante as duas metades espelhadas são ligadas por uma borda lisa (gerar.py usa o mesmo)

# ───────────────────────── utilidades de geometria ─────────────────────────
def v3(v): return np.array([v.X, v.Y, v.Z])

def dist(a, b):
    """Menor distância entre dois sólidos (0 se tocam ou se cruzam) e o ponto em b."""
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped); d.Perform()
    p = d.PointOnShape2(1)
    return d.Value(), np.array([p.X(), p.Y(), p.Z()])

def vol_comum(a, b):
    try:
        c = a & b
    except Exception:
        return float('nan')
    if c is None: return 0.0
    try: return float(sum(s.volume for s in c.solids()))
    except Exception: return 0.0

def cilindros(s, d=None, tol=3e-3):
    """Faces cilíndricas: (diâmetro, direção unitária, ponto do eixo no meio da face, comprimento ao longo do eixo)."""
    out = []
    for f in s.faces():
        if f.geom_type != GeomType.CYLINDER: continue
        if f.radius is None or (d is not None and abs(2 * f.radius - d) > tol): continue
        ax = f.axis_of_rotation; dr = v3(ax.direction); p = v3(ax.position)
        if dr[np.argmax(np.abs(dr))] < 0: dr = -dr
        ts = np.array([v3(v) for v in f.vertices()]) @ dr
        t0, t1 = ts.min(), ts.max()
        pm = p + dr * ((t0 + t1) / 2 - p @ dr)
        out.append((2 * f.radius, dr, pm, t1 - t0))
    return out

def planos(s, n, amin=1.0, tol=2e-3):
    """Faces planas com normal n: lista de (cota ao longo de n, área, caixa) em ordem de cota."""
    n = np.asarray(n, float); out = []
    for f in s.faces():
        if f.geom_type != GeomType.PLANE or f.area < amin: continue
        if np.linalg.norm(v3(f.normal_at(f.center())) - n) > tol: continue
        b = f.bounding_box()
        out.append((float(v3(f.center()) @ n), f.area, (b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z)))
    return sorted(out)

def sextavado(s, n, cota, centro, tol=0.02):
    """Alojamento sextavado na face plana de normal n e cota dada: (entre faces, direção de um canto)."""
    n = np.asarray(n, float); centro = np.asarray(centro, float); ds = []
    for f in s.faces():
        if f.geom_type != GeomType.PLANE or np.linalg.norm(v3(f.normal_at(f.center())) - n) > 2e-3 or abs(v3(f.center()) @ n - cota) > tol: continue
        for e in f.edges():
            if e.geom_type != GeomType.LINE: continue
            pm = v3(e.position_at(0.5)) - centro; pm -= n * (pm @ n)
            p0 = v3(e.position_at(0)) - centro; p0 -= n * (p0 @ n)
            ds.append((np.linalg.norm(pm), np.linalg.norm(p0), p0))
    ap = min(d[0] for d in ds); canto = min((d for d in ds if abs(d[0] - ap) < 0.05), key=lambda d: d[1])[2]
    return 2 * ap, canto / np.linalg.norm(canto)

def um_solido(s, nome):
    ss = s.solids()
    assert len(ss) == 1, f'{nome}: {len(ss)} corpos'
    assert ss[0].is_valid, f'{nome}: sólido inválido'
    return ss[0]

def cil(d, p0, p1):
    """Cilindro de diâmetro d do ponto p0 ao p1."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); z = (p1 - p0) / L
    return Plane(origin=tuple(p0), z_dir=tuple(z)) * Cylinder(d / 2, L, align=(Align.CENTER, Align.CENTER, Align.MIN))

def caixa(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)

def prisma_hex(s, h):
    """Prisma sextavado: s entre faces, altura h, base em z = 0."""
    return extrude(RegularPolygon(s / math.sqrt(3), 6), h)

# ───────────────────────── fixadores (eixo local +Z) ─────────────────────────
def allen_cilindrica(n, L):
    """DIN 912: apoio da cabeça em z = 0, cabeça para +Z, haste para −Z."""
    q = DIN912[n]
    p = cil(q['dk'], (0, 0, 0), (0, 0, q['k'])) + cil(q['d'], (0, 0, -L), (0, 0, 0.01))
    return um_solido(p - Pos(0, 0, q['k'] - q['d'] * 0.5) * prisma_hex(q['s'], q['d']), 'allen')

def allen_chata(n, L):
    """DIN 7991: topo da cabeça em z = 0, haste para −Z; L é o comprimento total (com a cabeça)."""
    q = DIN7991[n]; hc = (q['dk'] - q['d']) / 2          # cone de 90°
    cone = Pos(0, 0, -hc / 2) * Cone(q['d'] / 2, q['dk'] / 2, hc)
    p = cone + cil(q['d'], (0, 0, -L), (0, 0, -hc + 0.01))
    return um_solido(p - Pos(0, 0, -q['d'] * 0.45) * prisma_hex(q['s'], q['d']), 'chata')

def porca(n):
    """DIN 934: apoio em z = 0, corpo para +Z."""
    q = DIN934[n]
    return um_solido(prisma_hex(q['s'], q['m']) - cil(q['d'], (0, 0, -1), (0, 0, q['m'] + 1)), 'porca')

def porca_travante(n):
    """DIN 985: apoio em z = 0; sextavado e, por cima, o colar redondo do anel de nylon."""
    q = DIN985[n]; hs = q['m'] * 0.62
    p = prisma_hex(q['s'], hs) + cil(q['s'] * 0.93, (0, 0, hs - 0.01), (0, 0, q['m']))
    return um_solido(p - cil(q['d'], (0, 0, -1), (0, 0, q['m'] + 1)), 'travante')

def poe(s, origem, z, x=None):
    """Leva o eixo local +Z para a direção z (e o +X local para x, se dado), com a origem local em 'origem'."""
    z = np.asarray(z, float)
    if x is None: x = np.cross((0, 1, 0), z) if abs(z[1]) < 0.9 else np.cross(z, (0, 0, 1))
    return Plane(origin=tuple(origem), x_dir=tuple(x), z_dir=tuple(z)) * s

# ───────────────────────── leitura dos STEP do autor ─────────────────────────
def carrega_autor():
    """Devolve os sólidos do autor no referencial 'mec' e a transformação asm → mec."""
    A = import_step(os.path.join(ORIG, 'Turn 3d Shifter Assembly (STEP).step'))
    tab = {6557: 'BaseBottom', 2865: 'BaseTop', 4013: 'Lever', 1022: 'D2HW', 533: 'M4x40'}
    P = {}
    for s in A.solids():
        v = s.volume; n = None
        for k, nome in tab.items():
            if abs(v - k) < 3: n = nome
        if n is None and abs(v - 456.4) < 3: n = 'MagTop' if s.bounding_box().max.Z > 39 else 'MagBot'
        if n: P[n] = s
    assert set(P) == {'BaseBottom', 'BaseTop', 'Lever', 'D2HW', 'M4x40', 'MagTop', 'MagBot'}, sorted(P)
    # 1) a montagem do autor está 0,78° torta em relação à face de apoio do Base Bottom: endireita
    n = None
    for f in P['BaseBottom'].faces():
        if f.geom_type == GeomType.PLANE and f.area > 500 and abs(f.normal_at(f.center()).Y) < 0.5: n = v3(f.normal_at(f.center()))
    beta = math.degrees(math.atan2(-n[0], -n[2]))            # normal do fundo aponta para −Z
    g = lambda s: s.rotate(Axis.Y, -beta)
    bb = g(P['BaseBottom'])
    z0 = planos(bb, (0, 0, -1), 400)[0][0] * -1
    furos = [c for c in cilindros(bb, 4.5) if abs(c[1][2]) > 0.999]
    xs = sorted({round(c[2][0], 3) for c in furos}); y0 = furos[0][2][1]
    assert len(xs) == 2 and abs(xs[1] - xs[0] - 8) < 0.01, xs
    t = (-(xs[0] + xs[1]) / 2, -y0, -z0)
    T = lambda s: g(s).translate(t)
    b = P['BaseBottom'].bounding_box()
    return {k: T(s) for k, s in P.items()}, dict(beta=beta, t=t, bb_asm=(v3(b.min), v3(b.max)))


# ───────────────────────── peças ─────────────────────────
class Mec:
    """Tudo do mecanismo no referencial 'mec'."""
    def __init__(self):
        self.AUT, self.norm = carrega_autor()
        bb, bt, lv = self.AUT['BaseBottom'], self.AUT['BaseTop'], self.AUT['Lever']
        pv = cilindros(lv, 4.4)[0][2]
        self.PX, self.PZ = float(pv[0]), float(pv[2])
        self.EIXO = Axis((self.PX, 0, self.PZ), (0, 1, 0))
        # parede do micro e furos dos pinos
        self.xw = planos(bb, (1, 0, 0), 300)[0][0]                    # face de fora da parede (onde o micro encosta)
        self.xw0 = -planos(bb, (-1, 0, 0), 100)[0][0]                 # face de dentro da parede
        self.zt = planos(bb, (0, 0, 1), 100)[-1][0]                   # topo da parede = batente do autor
        fp = sorted(cilindros(bb, 2.6), key=lambda c: c[2][1])
        self.zp_aut = float(fp[0][2][2]); self.yp_aut = (float(fp[0][2][1]), float(fp[1][2][1]))   # furos dos pinos do D2HW do autor (serão fechados)
        self.zp = MICRO_Z; self.yp = (MICRO_YA - MIC['alav_a'], MICRO_YA - MIC['alav_a'] + MIC['furo_passo'])       # furos do SS-5GL: eixo de báscula e rasgo
        self.z_porca = planos(bb, (0, 0, 1), 50)[0][0]                # apoio das porcas do calço
        self.z_piso = max((q for q in planos(bb, (0, 0, 1), 50) if q[0] < 10), key=lambda q: q[1])[0]   # piso da cavidade
        ys = planos(bb, (0, 1, 0), 5)
        self.y_fora = ys[-1][0]; self.y_reb = ys[-2][0]; self.y_dentro = -ys[0][0]
        yt = planos(bt, (0, 1, 0), 5)
        self.yt_fora = yt[-1][0]; self.yt_dentro = -yt[1][0]; self.yt_porca = -yt[0][0]
        self.y_alav = planos(lv, (0, 1, 0), 50)[-1][0]
        ft = cilindros(bt, 3.5)[0][2]; self.trava = (float(ft[0]), float(ft[2]))
        self.pecas = {}; self.info = {}
        self._pe = self.pe()
        self._impressas(); self._micro(); self._fixadores()

    def gira(self, s, ang): return s.rotate(self.EIXO, ang) if ang else s

    # ---- peças impressas alteradas ----
    def _bolso(self, s, sentido, nome, esp_piso=IMA_PISO):
        """Bolso do ímã: mais largo (Ø12,2), com o fundo mais fino, para o ímã de 3 mm ficar abaixo da face."""
        d, a, pm, L = cilindros(s, 11.303)[0]; u = sentido * a
        piso_a, boca_a = pm - u * L / 2, pm + u * L / 2                 # bolso do autor
        face = boca_a + u * 0.5                                         # face da peça (fim do chanfro de 0,5 do autor)
        piso = piso_a - u * (1.0 - esp_piso)
        novo = s - cil(IMA_D + IMA_FOLGA, piso, face + u * 3) - cil(IMA_D + IMA_FOLGA + IMA_BOCA[0], face - u * IMA_BOCA[1], face + u * 3)
        ima = cil(IMA_D, piso, piso + u * IMA_H)
        self.info['bolso_' + nome] = dict(eixo=a, piso=piso, esp_piso=esp_piso, prof=float((face - piso) @ u), d_autor=d, prof_autor=L)
        return um_solido(novo, nome), um_solido(ima, 'ima')

    def pe(self):
        """Pé da base: o antigo calço, agora continuação da base inferior. O contorno de fora da base (o do piso: retângulo de cantos
        chanfrados, com o recuo de trás por onde a alavanca passa) desce reto até a chapa, e os arredondados do fundo da base
        são preenchidos para a parede ficar lisa de cima a baixo. Não mexe em nada de dentro da base."""
        b = self.AUT['BaseBottom']; bx = b.bounding_box(); X0, X1, Y = bx.min.X, bx.max.X, bx.max.Y
        fx0, fx1, fy0, fy1 = planos(b, (0, 0, -1), 400)[0][2][:4]                      # face de apoio do autor (z = 0): sem os arredondados
        ch = Y - fy1                                                                   # chanfro de 0,5 das arestas
        eixo_y = [c for c in cilindros(b, 8.0) if abs(c[1][1]) > 0.99]                 # arredondados R4 do fundo, dos dois lados
        z_dir = max(c[2][2] for c in eixo_y if c[2][0] > 0); z_tras = max(c[2][2] for c in eixo_y if c[2][0] < 0)
        vert = sorted((c for c in cilindros(b, 8.0) if abs(c[1][2]) > 0.99 and c[2][0] < X0), key=lambda c: c[2][1])   # cantos R4 do recuo de trás
        assert len(vert) == 2 and abs(vert[0][2][1] + vert[1][2][1]) < 0.01 and abs(vert[0][2][0] + 4 - fx0) < 0.01, vert
        cx, yn = float(vert[0][2][0]), float(vert[1][2][1])
        pts = [(X0 + ch, -Y), (X1 - ch, -Y), (X1, -Y + ch), (X1, Y - ch), (X1 - ch, Y), (X0 + ch, Y), (X0, Y - ch), (X0, -Y + ch)]
        def prisma(z0, z1):
            p = Pos(0, 0, z0) * extrude(Polygon(*pts, align=None), z1 - z0)
            return p - (caixa(X0 - 2, fx0, -yn, yn, z0 - 1, z1 + 1) + cil(8.0, (cx, -yn, z0 - 1), (cx, -yn, z1 + 1)) + cil(8.0, (cx, yn, z0 - 1), (cx, yn, z1 + 1)))
        fora = float(sum(q.volume for q in ((b & caixa(X0 - 1, X1 + 1, -Y - 1, Y + 1, 0, z_tras)) - prisma(-1, z_tras + 1)).solids()))
        assert fora < 0.05, f'o contorno do pé não cobre a base do autor: {fora:.3f} mm³ de fora'
        zp = self.z_piso - 0.1
        enche = prisma(0, z_tras) & (caixa(fx1 - 0.3, X1 + 1, -Y - 1, Y + 1, 0, zp)                 # sob o arredondado do lado do micro
                                     + caixa(X0 - 1, fx0 + 0.3, -Y - 1, Y + 1, 0, zp)               # sob o chanfro e o arredondado de trás
                                     + caixa(X0 - 1, fx0 + 0.3, self.y_dentro, Y + 1, zp - 0.1, z_tras) + caixa(X0 - 1, fx0 + 0.3, -Y - 1, -self.y_dentro, zp - 0.1, z_tras)
                                     + caixa(X0 - 1, X1 + 1, fy1 - 0.3, Y + 1, 0, ch) + caixa(X0 - 1, X1 + 1, -Y - 1, -fy1 + 0.3, 0, ch))   # chanfros das laterais
        self.info['pe'] = dict(x=(X0, X1), y=Y, recuo=(fx0, yn), z_enche=(z_dir, z_tras))
        return prisma(-CALCO_H, 0.05) + enche

    def base_inf(self, h):
        """Base do autor + pé até a chapa (o antigo calço, na mesma peça) + ressalto do batente (h) + M4 do pé na vertical + fixação do
        SS-5GL (fecha os furos do D2HW; furo, rasgo e alojamentos das porcas M2 na face de dentro da parede)."""
        b = self.AUT['BaseBottom'] + self._pe; xw, xw0, zh = self.xw, self.xw0, self.zp
        if h > 0: b = b + caixa(xw0 + 0.1, xw - 0.1, BAT_Y[0], BAT_Y[1], self.zt - 0.5, self.zt + h)
        for y in self.yp_aut: b = b + cil(3.8, (xw0, y, self.zp_aut), (xw, y, self.zp_aut))    # Ø3,8 cobre também o escareado de Ø3,6
        # calço: fecha os 2 furos lado a lado e o alojamento duplo do autor; 2 furos novos na vertical, cada um com seu sextavado (cantos em ±X)
        zf = self.z_piso
        b = b + caixa(-8.0, 8.0, -4.4, 4.4, 0, zf)
        for y in (-CALCO_DY, CALCO_DY):
            b = b - cil(FURO_M4, (0, y, -CALCO_H - 1), (0, y, zf + 1)) - Pos(0, y, self.z_porca) * prisma_hex(BOLSO_M4, zf - self.z_porca + 1)
        af, pf = BOLSO_PORCA; r = af / math.sqrt(3); yb, yr = self.yp
        # Alojamentos das porcas M2: sextavados (canto para cima), na face de DENTRO da parede. O sextavado segue para dentro da cavidade
        # por ENTRADA_PORCA: abre o canto arredondado da cavidade (que cobria parte do alojamento) e o piso, e a porca entra reta.
        hexa = lambda y, z: Plane(origin=(xw0 - ENTRADA_PORCA, y, z), x_dir=(0, 0, 1), z_dir=(1, 0, 0)) * prisma_hex(af, ENTRADA_PORCA + pf)
        # furo de báscula: passante + sextavado
        b = b - cil(FURO_M2, (xw0 - 1, yb, zh), (xw + 1, yb, zh)) - hexa(yb, zh)
        # furo de regulagem: rasgo vertical ± RASGO + sextavado alongado (um sextavado em cada ponta do curso), onde a porca corre sem girar
        b = b - (cil(FURO_M2, (xw0 - 1, yr, zh - RASGO), (xw + 1, yr, zh - RASGO)) + cil(FURO_M2, (xw0 - 1, yr, zh + RASGO), (xw + 1, yr, zh + RASGO))
                 + caixa(xw0 - 1, xw + 1, yr - FURO_M2 / 2, yr + FURO_M2 / 2, zh - RASGO, zh + RASGO))
        b = b - (hexa(yr, zh - RASGO) + hexa(yr, zh + RASGO) + caixa(xw0 - ENTRADA_PORCA, xw0 + pf, yr - af / 2, yr + af / 2, zh - RASGO, zh + RASGO))
        self.z_entrada = (zh - r, zh - RASGO - r)
        return um_solido(b, 'base_inferior')

    def dente(self):
        """Dente sob a alavanca que toca a ponta A da alavanquinha (desenhado com a alavanca no batente, devolvido em repouso)."""
        x0, x1 = DENTE_X; y1 = self.y_alav; z0 = DENTE_Z; yc, zc = DENTE_Y0 + DENTE_R, DENTE_Z + DENTE_R
        d = caixa(x0, x1, DENTE_Y0, y1, z0, z0 + 2.4)
        d = d - (caixa(x0 - 0.1, x1 + 0.1, DENTE_Y0 - 0.01, yc, z0 - 0.01, zc) - cil(2 * DENTE_R, (x0 - 0.2, yc, zc), (x1 + 0.2, yc, zc)))
        return self.gira(d, -ANG_BATENTE)

    def ang_batente(self, base, alav, a0=5.0, a1=21.0):
        """Ângulo em que a alavanca encosta na base (bisseção)."""
        assert dist(self.gira(alav, a0), base)[0] > 1e-4 and dist(self.gira(alav, a1), base)[0] < 1e-4
        for _ in range(18):
            m = (a0 + a1) / 2
            if dist(self.gira(alav, m), base)[0] > 1e-4: a0 = m
            else: a1 = m
        return (a0 + a1) / 2

    def _impressas(self):
        P = self.pecas
        P['base_superior'], P['ima_fixo'] = self._bolso(self.AUT['BaseTop'], +1, 'base_superior', IMA_PISO_SUP)
        P['alavanca'], P['ima_movel'] = self._bolso(self.AUT['Lever'], -1, 'alavanca', IMA_PISO)
        self.alav_sem_dente = P['alavanca']; P['alavanca'] = um_solido(P['alavanca'] + self.dente(), 'alavanca')
        self.ang_bat_autor = self.ang_batente(self.AUT['BaseBottom'], self.AUT['Lever'])
        # altura do ressalto: primeira estimativa = folga da alavanca a ANG_BATENTE sobre o topo da parede; depois secante
        al = self.gira(P['alavanca'], ANG_BATENTE)
        chapa = caixa(self.xw0 + 0.1, self.xw - 0.1, BAT_Y[0], BAT_Y[1], self.zt - 0.5, self.zt)
        h0 = dist(al, chapa)[0]; h1 = h0 + 0.15
        f = lambda h: self.ang_batente(self.base_inf(h), P['alavanca']) - ANG_BATENTE
        f0, f1 = f(h0), f(h1)
        for _ in range(6):
            if abs(f1) < 0.01: break
            h0, h1, f0 = h1, h1 - f1 * (h1 - h0) / (f1 - f0), f1
            f1 = f(h1)
        self.h_bat = round(h1, 2)
        P['base_inferior'] = self.base_inf(self.h_bat)
        self.ang_bat = self.ang_batente(P['base_inferior'], P['alavanca'])

    # ---- microswitch SS-5GL pelo datasheet ----
    def _micro(self):
        M, P = MIC, self.pecas; xw, zh = self.xw, self.zp; yL = self.yp[0]
        xc = xw + M['esp'] / 2; y0 = yL - M['furo_esq']; y1 = y0 + M['comp']
        topo = zh - M['furo_base'] + M['alt']; fundo = zh - M['furo_base']
        self.mic_topo, self.mic_fundo, self.mic_xc = topo, zh - M['term_h'], xc
        self.mic_y = (y0, y1); self.y_emb = yL + M['emb_u']
        self.piv_mic = np.array([xc, yL + M['piv_u'], zh + M['piv_v']])                  # eixo da alavanquinha
        corpo = caixa(xw, xw + M['esp'], y0, y1, fundo, topo)
        corpo += caixa(xw, xw + M['esp'], y0, yL + 0.5, topo - 0.1, fundo + M['alt_max'])  # ressalto de 10,2 do lado do eixo
        for u, d in ((0, M['furo_d']), (M['furo_passo'], M['furo_d']), (M['furo_meio'], M['furo_meio_d'])):
            corpo -= cil(d, (xw - 1, yL + u, zh), (xw + M['esp'] + 1, yL + u, zh))
        for e in M['term']:
            yt = y0 + e
            corpo += caixa(xc - M['term_l'] / 2, xc + M['term_l'] / 2, yt - M['term_t'] / 2, yt + M['term_t'] / 2, zh - M['term_h'], fundo + 0.05) \
                     - cil(1.6, (xc, yt - 1, zh - M['term_h'] + 1.5), (xc, yt + 1, zh - M['term_h'] + 1.5))
        P['micro_corpo'] = um_solido(corpo, 'micro_corpo')
        self.EIXO_BASC = Axis((xw, yL, zh), (1, 0, 0))               # o micro bascula no furo de −Y ao regular
        # alavanquinha em φ = 0 (lâmina horizontal), com o eixo em piv_mic; ponta para +Y
        t2, l2 = M['alav_t'] / 2, M['alav_l'] / 2
        lam = caixa(-l2, l2, -0.4, MIC_R + M['alav_sobra'], -t2, t2) + caixa(-l2, l2, -0.4, -0.1, -1.1, t2)
        self.alav0 = um_solido(Pos(*self.piv_mic) * lam, 'micro_alavanca')
        self.EIXO_MIC = Axis(tuple(self.piv_mic), (1, 0, 0))         # φ positivo levanta a ponta
        r = M['emb_d'] / 2
        emb = cil(M['emb_d'], (0, 0, -3.5), (0, 0, -r + 0.01)) + Pos(0, 0, -r) * Sphere(r)
        self.emb0 = um_solido(emb, 'micro_embolo')                    # topo em z = 0 local

    def micro_basculado(self, dz):
        """Corpo do micro com o furo de regulagem deslocado dz no rasgo."""
        return self.pecas['micro_corpo'].rotate(self.EIXO_BASC, math.degrees(math.atan2(dz, MIC['furo_passo'])))

    def h_de_phi(self, phi):
        """Altura da ponta A (face de cima da lâmina) acima do centro dos furos."""
        r = math.radians(phi); return MIC['piv_v'] + MIC_R * math.sin(r) + MIC['alav_t'] / 2 * math.cos(r)

    def phi_de_h(self, h):
        a, b = -20.0, 40.0
        for _ in range(40):
            m = (a + b) / 2
            if self.h_de_phi(m) < h: a = m
            else: b = m
        return (a + b) / 2

    def z_embolo(self, phi):
        """Topo do êmbolo = face de baixo da lâmina sobre ele (z no mec)."""
        r = math.radians(phi); dy = self.y_emb - self.piv_mic[1]
        return self.piv_mic[2] + dy * math.tan(r) - MIC['alav_t'] / 2 / math.cos(r)

    def alavanquinha(self, phi): return self.alav0.rotate(self.EIXO_MIC, phi)
    def embolo(self, phi): return Pos(self.mic_xc, self.y_emb, self.z_embolo(phi)) * self.emb0

    def ang_para_phi(self, phi, alav=None):
        """Ângulo da alavanca em que ela encosta na alavanquinha parada em φ."""
        alav = alav or self.pecas['alavanca']; lam = self.alavanquinha(phi)
        a0, a1 = 0.0, 25.0
        if dist(alav, lam)[0] < 1e-4: return 0.0
        for _ in range(18):
            m = (a0 + a1) / 2
            if dist(self.gira(alav, m), lam)[0] > 1e-4: a0 = m
            else: a1 = m
        return (a0 + a1) / 2

    def phi_para_ang(self, ang):
        """φ da alavanquinha com a alavanca em 'ang' (livre = φ do FP nominal)."""
        alav = self.gira(self.pecas['alavanca'], ang)
        if dist(alav, self.alavanquinha(self.phi_fp))[0] > 1e-4: return self.phi_fp
        a, b = -20.0, self.phi_fp
        for _ in range(18):
            m = (a + b) / 2
            if dist(alav, self.alavanquinha(m))[0] > 1e-4: a = m
            else: b = m
        return a

    # ---- fixadores ----
    def _fixadores(self):
        P = self.pecas; PX, PZ = self.PX, self.PZ; Y = np.array([0, 1, 0.]); Z = np.array([0, 0, 1.])
        P['eixo_m4x40'] = poe(allen_cilindrica('M4', L_EIXO), (PX, self.y_fora, PZ), Y)
        P['eixo_porca'] = poe(porca_travante('M4'), (PX, -self.y_fora, PZ), -Y)
        tx, tz = self.trava
        for s, lado in ((1, 'a'), (-1, 'b')):
            P['trava_m3x5_' + lado] = poe(allen_cilindrica('M3', L_TRAVA), (tx, s * self.y_reb, tz), s * Y)
            af, canto = sextavado(self.AUT['BaseTop'], (0, -s, 0), -self.yt_porca, (tx, s * self.yt_porca, tz))
            self.af_trava = af
            P['trava_porca_' + lado] = poe(porca('M3'), (tx, s * self.yt_porca, tz), -s * Y, x=canto)
        X = np.array([1., 0, 0]); xh = self.xw + MIC['esp']
        for y, lado in zip(self.yp, ('a', 'b')):
            P['micro_m2x10_' + lado] = poe(allen_cilindrica('M2', L_MICRO), (xh, y, self.zp), X)
            P['micro_porca_' + lado] = poe(porca('M2'), (self.xw0 + BOLSO_PORCA[1], y, self.zp), -X, x=(0, 0, 1))   # por dentro da carcaça, apoiada no fundo do alojamento
        zc = -(CALCO_H + CHAPA_E)
        self.af_calco = BOLSO_M4
        for y, lado in ((-CALCO_DY, 'a'), (CALCO_DY, 'b')):
            P['calco_m4_' + lado] = poe(allen_chata('M4', L_CALCO), (0, y, zc), -Z)
            P['calco_porca_' + lado] = poe(porca_travante('M4'), (0, y, self.z_porca), Z, x=(1, 0, 0))
        furos = sorted(cilindros(self.AUT['Lever'], 3.5), key=lambda c: c[2][1])
        self.furos_pa = furos
        # face de trás da pá (onde a cabeça fica rente): medida na malha da pá do autor, que apoia num ressalto da alavanca
        self.t_pa = PA_FACE
        for (d, a, m, L), lado in zip(furos, ('a', 'b')):
            P['pa_m3x12_' + lado] = poe(allen_chata('M3', L_PA), m + a * self.t_pa, a)
            P['pa_porca_' + lado] = poe(porca_travante('M3'), m - a * L / 2, -a)


# ───────────────────────── volante: malhas do autor e posição real ─────────────────────────
import trimesh, manifold3d as mf
from scipy.spatial import cKDTree

META = json.load(open(os.path.join(AQUI, 'malha', 'amg.json'))); BIN = open(os.path.join(AQUI, 'malha', 'amg.bin'), 'rb').read()
Z_TRAS = 2.104                                   # face de trás da chapa no referencial da malha (gerar.py)
def malha(i):
    p = META[i]
    return trimesh.Trimesh(np.frombuffer(BIN, np.float32, p['p'][1], p['p'][0]).reshape(-1, 3),
                           np.frombuffer(BIN, np.uint32, p['i'][1], p['i'][0]).reshape(-1, 3), process=True)

def tm_de(s, tol=0.01):
    """Sólido build123d → trimesh."""
    import tempfile
    with tempfile.NamedTemporaryFile(suffix='.stl') as f:
        export_stl(s, f.name, tolerance=tol, angular_tolerance=0.15)
        return trimesh.load(f.name, process=True)

def fecha_stl(arq, vol):
    """O OCC não consegue malhar 3 chanfros cônicos dos furos da pá (vêm do STEP do autor) e o STL sai com 6 laços abertos.
    Fecha cada chanfro com uma faixa de triângulos entre os seus dois laços e confere: malha estanque e volume igual ao do sólido."""
    import networkx as nx
    t = trimesh.load(arq, process=True); t.merge_vertices()
    if t.is_watertight: return 0
    e = t.edges_sorted; u, c = np.unique(e, axis=0, return_counts=True); g = nx.Graph(u[c == 1].tolist())
    lacos = [np.array(nx.cycle_basis(g.subgraph(k))[0]) for k in nx.connected_components(g)]
    assert len(lacos) % 2 == 0 and all(len(l) == g.subgraph(l).number_of_edges() for l in lacos), 'laços abertos que não são anéis simples'
    cen = [t.vertices[l].mean(axis=0) for l in lacos]; livres = list(range(len(lacos))); novas = []
    while livres:
        i = livres.pop(0); j = min(livres, key=lambda k: np.linalg.norm(cen[k] - cen[i])); livres.remove(j)
        ax = cen[j] - cen[i]; assert 0.05 < np.linalg.norm(ax) < 2.0, 'par de laços inesperado'; ax /= np.linalg.norm(ax)
        p = np.cross(ax, (1, 0, 0) if abs(ax[0]) < 0.9 else (0, 1, 0)); p /= np.linalg.norm(p); q = np.cross(ax, p)
        def ordena(k):
            v = t.vertices[lacos[k]] - cen[k]; a = np.arctan2(v @ q, v @ p); o = np.argsort(a); return lacos[k][o], a[o]
        (A, aa), (B, ab) = ordena(i), ordena(j); na, nb = len(A), len(B); ia = ib = 0
        while ia < na or ib < nb:      # avança no laço cujo próximo vértice vem antes em ângulo
            pa = aa[ia + 1] if ia + 1 < na else aa[0] + 2 * np.pi; pb = ab[ib + 1] if ib + 1 < nb else ab[0] + 2 * np.pi
            if ib >= nb or (ia < na and pa <= pb): novas.append((A[ia % na], B[ib % nb], A[(ia + 1) % na])); ia += 1
            else: novas.append((A[ia % na], B[ib % nb], B[(ib + 1) % nb])); ib += 1
    t = trimesh.Trimesh(t.vertices, np.vstack([t.faces, novas]), process=True); trimesh.repair.fix_normals(t)
    assert t.is_watertight and t.is_winding_consistent and abs(t.volume - vol) / vol < 0.003, (arq, t.is_watertight, t.volume, vol)
    t.export(arq); return len(lacos) // 2

def mf_de(tm): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))

def folga_malhas(a, b, busca=60.0):
    """Menor distância entre duas malhas (manifold; se alguma não for sólido válido, distância entre pontos amostrados)."""
    ma, mb = mf_de(a), mf_de(b)
    if ma.status() == mf.Error.NoError and mb.status() == mf.Error.NoError and ma.volume() > 0 and mb.volume() > 0:
        return float(ma.min_gap(mb, busca)), 'exata'
    pa = np.vstack([a.vertices, a.sample(20000)]); pb = np.vstack([b.vertices, b.sample(20000)])
    return float(cKDTree(pb).query(pa)[0].min()), 'amostrada'

class Volante:
    """Passagens mec ↔ malha para os dois lados. Posição real: o pé da base inferior (antigo calço) encostado na chapa."""
    def __init__(self, M):
        self.M = M; n = M.norm
        zs = Z_TRAS - CALCO_H                                       # z = 0 do mec: onde o pé da base vira a base do autor
        par = {'dir': (52, 53), 'esq': (54, 55)}                    # M4 × 35 do autor: dão o centro dos furos da chapa
        self.T = {}; self.autor = {}
        th = math.radians(-n['beta']); c, s_ = math.cos(th), math.sin(th)
        Ry = np.array([[c, 0, s_], [0, 1, 0], [-s_, 0, c]])
        for lado, (i, j) in par.items():
            cs = np.array([malha(k).bounds.mean(axis=0) for k in (i, j)]); hx, hy = cs[:, 0].mean(), cs[:, 1].mean()
            assert abs(abs(cs[0, 0] - cs[1, 0]) - 8) < 0.02
            R = np.diag([1., -1., -1.]) if lado == 'dir' else np.diag([-1., 1., -1.])
            T = np.eye(4); T[:3, :3] = R; T[:3, 3] = (hx, hy, zs); self.T[lado] = T
            # posição do autor (asm → malha), ajustada pela caixa do Base Bottom; serve para trazer a pá para o mec
            bm = malha(98 if lado == 'dir' else 115).bounds; a0, a1 = n['bb_asm']
            o = (bm[0, 0] - a0[0], bm[1, 1] + a0[1], bm[1, 2] + a0[2]) if lado == 'dir' else (bm[1, 0] + a0[0], bm[0, 1] - a0[1], bm[1, 2] + a0[2])
            res = np.abs(np.array([R @ a0 + o, R @ a1 + o]).min(axis=0) - bm[0]).max()
            assert res < 0.05, (lado, res)
            A = np.eye(4); A[:3, :3] = R; A[:3, 3] = o
            N = np.eye(4); N[:3, :3] = Ry; N[:3, 3] = n['t']       # asm → mec
            self.autor[lado] = dict(asm2malha=A, malha2mec=N @ np.linalg.inv(A), res=res)
        self.zs = zs

    def para_malha(self, tm, lado): t = tm.copy(); t.apply_transform(self.T[lado]); return t
    def pa_mec(self, lado):
        """Pá 488 do autor com o lado curto trocado pelo espelho do lado longo (pedido do Davi, 28/12/2026): 63 → 101 mm, simétrica em
        torno do braço, então a direita e a esquerda viram a mesma peça."""
        t = malha(132); t.apply_transform(self.autor['esq']['malha2mec']); t.merge_vertices(); m = mf_de(t)      # a mesma malha nos dois lados
        assert m.status() == mf.Error.NoError and m.volume() > 0
        s = 1.0 if t.bounds[1, 1] > -t.bounds[0, 1] else -1.0
        h = m.trim_by_plane((0, s, 0), 0.0); m = h + h.mirror((0, 1, 0))                      # metade longa + espelho
        nm = t.facets_normal[np.argmax(t.facets_area)]; u = np.array([abs(nm[2]), 0, -nm[0] * np.sign(nm[2])]); u /= np.linalg.norm(u)
        corte = float((t.vertices @ u).min()) + PA_CORDA                                          # a borda de fora liga as duas metades sem o vale do meio
        m = m + m.trim_by_plane(tuple(u), corte).hull()
        g = m.to_mesh(); r = trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts)); r.merge_vertices(); assert r.is_watertight, 'pá aberta'; return r

# ───────────────────────── conferência ─────────────────────────
class Conf:
    def __init__(self): self.linhas = []; self.falhas = []
    def __call__(self, *a):
        t = ' '.join(str(x) for x in a); print(t); self.linhas.append(t)
    def ok(self, cond, texto):
        self(('  OK    ' if cond else '  FALHA ') + texto)
        if not cond: self.falhas.append(texto)

def confere(M, V, out):
    P = M.pecas; mm = lambda x: f'{x:.2f}'.replace('.', ',')
    out('CONFERÊNCIA DAS BORBOLETAS — gerada por borboleta.py'); out('')
    out(f'Referencial: montagem do autor endireitada em {mm(M.norm["beta"])}° (o Base Bottom estava torto em relação ao próprio fundo).')
    out('')
    out('1. ENCAIXES (peça real × furo ou bolso do impresso)')
    def furo(nome, s, d, real, minimo):
        ds = {round(c[0], 3) for c in cilindros(s, d)}
        out.ok(len(ds) == 1 and d - real >= minimo - 1e-9, f'{nome}: furo Ø{mm(d)} × peça Ø{mm(real)} → folga {mm(d - real)} no diâmetro')
    furo('Eixo M4 na base inferior', P['base_inferior'], 4.4, 4.0, 0.3); furo('Eixo M4 na base superior', P['base_superior'], 4.4, 4.0, 0.3)
    furo('Eixo M4 na alavanca', P['alavanca'], 4.4, 4.0, 0.3)
    furo('M4 da chapa atravessando o pé da base', P['base_inferior'], 4.5, 4.0, 0.3)
    furo('M3 da trava no rasgo da base', P['base_inferior'], 3.2, 3.0, 0.2); furo('Cabeça do M3 da trava no rebaixo', P['base_inferior'], 6.2, DIN912['M3']['dk'], 0.5)
    furo('M3 da trava na base superior', P['base_superior'], 3.5, 3.0, 0.3); furo('M3 da pá na alavanca', P['alavanca'], 3.5, 3.0, 0.3)
    furo('M2 do micro na parede da base (furo de báscula)', P['base_inferior'], FURO_M2, 2.0, 0.3)
    out.ok(MIC['furo_d'] - 0.05 - 2.0 >= 0.25, f'M2 nos furos do micro: furo Ø{mm(MIC["furo_d"])} (+0,075/−0,05) × parafuso Ø2,00 → folga {mm(MIC["furo_d"] - 2)} no diâmetro')
    af, pf = BOLSO_PORCA; par = M.xw - M.xw0
    out.ok(0.1 <= af - DIN934['M2']['s'] <= 0.4 and pf >= DIN934['M2']['m'] and par - pf >= 1.5,
           f'Porcas M2 do micro: alojamento de {mm(af)} entre faces × {mm(pf)} de fundo na face de DENTRO da parede (por dentro da carcaça), para porca 4,00 × 1,60 → {mm(af - 4)} de folga, não gira; '
           f'o parafuso aperta o micro contra a parede de {mm(par)} (ficam {mm(par - pf)} de plástico entre o micro e a porca)')
    ponta = M.xw + MIC['esp'] - L_MICRO; passa = (M.xw0 + pf - DIN934['M2']['m']) - ponta
    out.ok(passa >= 0.3 and ponta >= M.xw0, f'M2 × {L_MICRO} do micro: corpo {mm(MIC["esp"])} + {mm(par - pf)} de parede + porca de 1,60 = {mm(MIC["esp"] + par - pf + 1.6)}; pega a porca inteira e passa {mm(passa)} dela; '
                                            f'a ponta fica {mm(ponta - M.xw0)} antes da face de dentro (não aparece na cavidade)')
    zf = M.z_piso
    out.ok(all(z < zf for z in M.z_entrada) and min(M.z_entrada) >= 2.5,
           f'entrada das porcas M2: o sextavado de {mm(af)} continua {mm(ENTRADA_PORCA)} para dentro da cavidade, atravessando o canto arredondado e o piso ({mm(zf)}), até Z {mm(M.z_entrada[0])} e {mm(M.z_entrada[1])} '
           f'(sobram {mm(min(M.z_entrada))} de fundo); a porca entra reta e nada fica na frente do alojamento. No furo de regulagem o sextavado é alongado ±{mm(RASGO)}')
    for y, nome in zip(M.yp, ('báscula', 'regulagem')):
        g = Plane(origin=(M.xw0 - ENTRADA_PORCA + 0.01, y, M.zp), x_dir=(0, 0, 1), z_dir=(1, 0, 0)) * prisma_hex(DIN934['M2']['s'], ENTRADA_PORCA + pf - 0.02)
        vc = vol_comum(g, P['base_inferior'])
        out.ok(vc < 1e-3, f'caminho da porca M2 ({nome}) livre, da entrada ({mm(ENTRADA_PORCA)} antes da parede) até o fundo do alojamento: volume comum com a base {vc:.3f} mm³')
    out(f'       regulagem: o micro bascula no furo de Y {mm(M.yp[0])}; o furo de Y {mm(M.yp[1])} é um rasgo de ±{mm(RASGO)} → ponta A sobe ou desce ±{mm(RASGO * MIC["alav_a"] / MIC["furo_passo"])} (a tolerância do clique é ±{mm(MIC["op_tol"])})')
    out.ok(RASGO * MIC['alav_a'] / MIC['furo_passo'] >= MIC['op_tol'] + 0.15, 'o rasgo cobre toda a tolerância do ponto de clique do micro')
    for k in ('base_superior', 'alavanca'):
        q = M.info['bolso_' + k]; im = P['ima_fixo' if k == 'base_superior' else 'ima_movel']
        out.ok(len(cilindros(P[k], IMA_D + IMA_FOLGA)) >= 1 and q['prof'] - IMA_H >= 0.2 and vol_comum(P[k], im) < 0.01,
               f'Ímã na {k.replace("_", " ")}: bolso Ø{mm(IMA_D + IMA_FOLGA)} × {mm(q["prof"])} para ímã Ø{mm(IMA_D)} × {mm(IMA_H)} → folga {mm(IMA_FOLGA)} no diâmetro; '
               f'o ímã fica {mm(q["prof"] - IMA_H)} ABAIXO da face (o do autor ficava {mm(4.7625 - q["prof_autor"] - 0.5)} para fora); fundo de {mm(q["esp_piso"])}')
    a1, a2 = M.info['bolso_base_superior'], M.info['bolso_alavanca']
    dim = dist(P['ima_fixo'], P['ima_movel'])[0]
    out.ok(1.4 <= dim <= 1.8, f'distância entre os dois ímãs em repouso: {mm(dim)} (fundos de {mm(a1["esp_piso"])} + {mm(a2["esp_piso"])} + folga; não se tocam). Força calculada ≈ 1,14 kgf com N35 (autor: ≈ 1,25 kgf)')
    out.ok(0.15 <= M.af_trava - 5.5 <= 0.6, f'Porca M3 da trava: alojamento sextavado de {mm(M.af_trava)} entre faces × {mm(M.yt_porca - M.yt_dentro)} de fundo para porca 5,50 × 2,40 → {mm(M.af_trava - 5.5)} de folga, não gira, fica {mm(M.yt_porca - M.yt_dentro - 2.4)} abaixo da face')
    engate = M.yt_porca - (M.y_reb - L_TRAVA)
    out.ok(engate >= 1.5 and (M.y_reb - L_TRAVA) - (M.y_fora - M.y_dentro - (M.y_fora - M.y_dentro)) > M.y_alav,
           f'M3 × {L_TRAVA} da trava: entra {mm(engate)} na porca de 2,40 ({mm(engate / 0.5)} fios); ponta a {mm(M.y_reb - L_TRAVA - M.y_alav)} da alavanca '
           f'(a {mm(M.y_reb - L_TRAVA - (M.y_dentro - M.yt_fora) - M.y_alav)} com as paredes fechadas no aperto). M3 × 6 encostaria na alavanca.')
    ponta = -(CALCO_H + CHAPA_E) + L_CALCO; topo_p = M.z_porca + DIN985['M4']['m']
    out.ok(ponta >= topo_p, f'M4 × {L_CALCO} cabeça chata: chapa {mm(CHAPA_E)} + pé da base {mm(CALCO_H)} + fundo {mm(M.z_porca)} = {mm(CHAPA_E + CALCO_H + M.z_porca)}; '
                            f'atravessa a porca travante de 5 e sobra {mm(ponta - topo_p)}')
    p35 = -(CALCO_H + CHAPA_E) + 35 - M.z_porca
    out(f'       com o M4 × 35 do autor entrariam só {mm(p35)} na porca de 5,00: não chega ao anel de nylon (começa a ≈ 3,1).')
    out.ok(0.1 <= M.af_calco - 7.0 <= 0.5, f'Porcas M4 da fixação na chapa: alojamento sextavado de {mm(M.af_calco)} entre faces para porca de 7,00 → {mm(M.af_calco - 7)} de folga; a porca fica presa, aperta-se pela frente da chapa')
    dk = DIN7991['M4']['dk']; bc = P['base_inferior'].bounding_box(); borda = min(bc.max.Y, -bc.min.Y) - CALCO_DY - FURO_M4 / 2; dn = dist(P['calco_porca_a'], P['calco_porca_b'])[0]
    out.ok(2 * CALCO_DY - dk >= 4 and borda >= 2.0 and dn >= 3 and len({round(float(c[2][1]), 2) for c in cilindros(P['base_inferior'], FURO_M4) if abs(c[1][2]) > 0.99}) == 2,
           f'M4 da chapa na VERTICAL (ao longo do eixo de giro): {mm(2 * CALCO_DY)} entre centros (o autor: 8,00 lado a lado, cabeças de Ø8 coladas); sobram {mm(2 * CALCO_DY - dk)} entre as cabeças, '
           f'{mm(dn)} entre as porcas e {mm(borda)} de parede do furo até a lateral da base; os furos antigos foram fechados na base e na chapa')
    dmn = min(dist(P[a], P[b])[0] for a in ('micro_porca_a', 'micro_porca_b') for b in ('calco_porca_a', 'calco_porca_b'))
    out.ok(dmn >= 2.0, f'porcas M2 do micro × porcas M4 da chapa, todas dentro da cavidade: menor distância {mm(dmn)} (com os M4 lado a lado a porca M4 ficava a ≈ 1 mm da parede do micro)')
    q = M.furos_pa[0]; emp = q[3] / 2 + M.t_pa
    out.ok(L_PA - emp >= DIN985['M3']['m'], f'M3 × {L_PA} cabeça chata da pá: pá 3,00 + alavanca {mm(emp - 3)} (com o ressalto de apoio) = {mm(emp)}; sobra {mm(L_PA - emp)} para a porca travante de 4,00')
    eixo_emp = 2 * M.y_fora; out.ok(L_EIXO - eixo_emp >= DIN985['M4']['m'], f'M4 × {L_EIXO} do eixo: base com {mm(eixo_emp)} de largura; sobra {mm(L_EIXO - eixo_emp)} para a porca travante de 5,00')
    out(f'       folga lateral: alavanca dentro da base superior {mm(M.yt_dentro - M.y_alav)} por lado; base superior dentro da inferior {mm(M.y_dentro - M.yt_fora)} por lado')
    q = M.info['pe']; bi = P['base_inferior']; bz = bi.bounding_box(); ba_ = M.AUT['BaseBottom'].bounding_box()
    dentro = vol_comum(bi, caixa(q['recuo'][0] + 0.01, M.xw0 - 0.01, -M.y_dentro + 0.01, M.y_dentro - 0.01, M.z_piso + 0.01, bz.max.Z + 1) - caixa(-9, 9, -9, 9, 0, M.z_piso + 3.3))
    dentro_a = vol_comum(M.AUT['BaseBottom'], caixa(q['recuo'][0] + 0.01, M.xw0 - 0.01, -M.y_dentro + 0.01, M.y_dentro - 0.01, M.z_piso + 0.01, bz.max.Z + 1) - caixa(-9, 9, -9, 9, 0, M.z_piso + 3.3))
    out.ok(len(bi.solids()) == 1 and abs(bz.min.Z + CALCO_H) < 1e-3 and abs(bz.min.X - ba_.min.X) < 1e-3 and abs(bz.max.X - ba_.max.X) < 1e-3 and abs(bz.max.Y - ba_.max.Y) < 1e-3 and dentro <= dentro_a + 0.05,
           f'Base inferior e calço numa PEÇA SÓ: o contorno de fora da base ({mm(bz.size.X)} × {mm(bz.size.Y)}, cantos chanfrados, com o recuo de trás) desce reto {mm(CALCO_H)} até a chapa; '
           f'os arredondados do fundo foram preenchidos (até Z {mm(q["z_enche"][0])} do lado do micro e {mm(q["z_enche"][1])} atrás); nada entrou na cavidade ({dentro:.2f} mm³ ali, {dentro_a:.2f} na base do autor); '
           f'altura total {mm(bz.size.Z)}, {bi.volume / 1000:.1f} cm³')
    out('')
    out('2. MICROSWITCH Omron SS-5GL / SS-01GL (datasheet da série SS) no lugar do D2HW do autor')
    ba = M.AUT['D2HW'].bounding_box(); bn = P['micro_corpo'].bounding_box()
    out(f'   D2HW do autor: X {mm(ba.min.X)}…{mm(ba.max.X)}  Y {mm(ba.min.Y)}…{mm(ba.max.Y)}  Z {mm(ba.min.Z)}…{mm(ba.max.Z)}  (pinos Ø2,5 a 8 mm; furos fechados na base nova)')
    out(f'   SS-5GL       : X {mm(bn.min.X)}…{mm(bn.max.X)}  Y {mm(bn.min.Y)}…{mm(bn.max.Y)}  Z {mm(bn.min.Z)}…{mm(bn.max.Z)}  (corpo {mm(MIC["comp"])} × {mm(MIC["esp"])} × {mm(MIC["alt"])}, encostado na parede)')
    out(f'   furos de fixação em Z {mm(M.zp)}, Y {mm(M.yp[0])} e {mm(M.yp[1])}; êmbolo em Y {mm(M.y_emb)}; eixo da alavanquinha em Y {mm(M.piv_mic[1])}; ponta A em Y {mm(MICRO_YA)}')
    out(f'   terminais de solda descem até Z {mm(M.mic_fundo)}, ao lado do pé da base (que acaba na parede do micro, X {mm(M.xw)}): ficam soltos, a {mm(CALCO_H + M.mic_fundo)} da chapa, com o fio livre')
    out.ok(abs(M.z_embolo(M.phi_de_h(MIC['op'])) - M.zp - MIC['emb_op']) < 0.05, f'modelo da alavanquinha coerente com o datasheet: com a ponta A em {mm(MIC["op"])} o êmbolo fica em {mm(M.z_embolo(M.phi_de_h(MIC["op"])) - M.zp)} (OP do êmbolo: {mm(MIC["emb_op"])})')
    out('')
    out('3. CURSO (ângulo da alavanca; altura da ponta A da alavanquinha acima do centro dos furos do micro)')
    K = M.cine; lev = K['braco_pa']
    def linha(nome, ang, extra=''): out(f'   {nome:34s} {mm(ang):>6}°   ponta da pá {mm(lev * math.radians(ang)):>6} mm {extra}')
    linha('repouso (encostada na base sup.)', 0.0)
    linha(f'encosta na alavanquinha (livre {mm(MIC["fp_nom"])})', K['toque'], f'(a {mm(K["toque_max"])}° se a ponta livre estiver no máximo de {mm(MIC["fp_max"])})')
    linha(f'CLIQUE nominal (OP {mm(MIC["op"])})', K['op'])
    linha(f'  sem regular, OP {mm(MIC["op"] + MIC["op_tol"])}', K['op_cedo']); linha(f'  sem regular, OP {mm(MIC["op"] - MIC["op_tol"])}', K['op_tarde'], '(depois do batente: sem regular não clicaria; por isso o rasgo)')
    linha('BATENTE', M.ang_bat, f'→ ponta A em {mm(K["h_bat"])}; êmbolo em {mm(K["emb_bat"])}')
    linha(f'fim do curso garantido (OP − {mm(MIC["ot"])})', K['ttp']); linha('batente do autor (sem o ressalto)', M.ang_bat_autor, f'→ ponta A iria a {mm(K["h_bat_autor"])}')
    out(f'   ressalto do batente: {mm(M.h_bat)} mm de altura sobre o topo da parede do micro, Y {mm(BAT_Y[0])}…{mm(BAT_Y[1])}')
    out(f'   dente da alavanca: X {mm(DENTE_X[0])}…{mm(DENTE_X[1])}, Y {mm(DENTE_Y0)}…{mm(M.y_alav)}, {mm(K["dente_h"])} mm abaixo da face da alavanca; toca a lâmina só na ponta')
    out.ok(0.4 <= MIC['op'] - K['h_bat'] <= MIC['ot'] - 0.4, f'micro no meio do rasgo e OP nominal: o clique vem {mm(MIC["op"] - K["h_bat"])} mm (na ponta A) antes do batente = {mm(M.ang_bat - K["op"])}° = {mm(lev * math.radians(M.ang_bat - K["op"]))} mm na ponta da pá')
    out.ok(K['h_bat'] - MIC['ttp'] >= 0.4, f'o batente chega antes do fim do curso garantido do micro (sobram {mm(K["h_bat"] - MIC["ttp"])} mm na ponta A = {mm(K["ttp"] - M.ang_bat)}°)')
    out.ok(K['toque_max'] > 0.3, f'em repouso a alavanca não encosta no micro, nem com a ponta livre no máximo de {mm(MIC["fp_max"])}')
    out(f'   regulando o rasgo, qualquer micro dentro da tolerância (OP {mm(MIC["op"] - MIC["op_tol"])} a {mm(MIC["op"] + MIC["op_tol"])}) volta a clicar {mm(MIC["op"] - K["h_bat"])} mm antes do batente.')
    out('')
    out('4. INTERFERÊNCIAS E FOLGAS NO CURSO (menor distância entre peças; 0 = encostado)')
    fixas = ['base_inferior', 'base_superior', 'ima_fixo', 'micro_corpo', 'micro_m2x10_a', 'micro_porca_a', 'micro_m2x10_b', 'micro_porca_b', 'eixo_m4x40', 'eixo_porca',
             'trava_m3x5_a', 'trava_porca_a', 'trava_m3x5_b', 'trava_porca_b', 'calco_m4_a', 'calco_porca_a', 'calco_m4_b', 'calco_porca_b']
    moveis = ['alavanca', 'ima_movel', 'pa_m3x12_a', 'pa_porca_a', 'pa_m3x12_b', 'pa_porca_b']
    # contatos de projeto: (par) → motivo
    esperado = {('alavanca', 'eixo_m4x40'): 'gira no eixo', ('alavanca', 'base_superior'): 'apoio de repouso', ('alavanca', 'base_inferior'): 'batente'}
    pior = {}
    angs = [('repouso', 0.0), ('toque', K['toque']), ('clique', K['op']), ('batente', M.ang_bat)]
    for nome, ang in angs:
        phi = M.phi_para_ang(ang); lam = M.alavanquinha(phi); emb = M.embolo(phi)
        for m in moveis:
            sm = M.gira(P[m], ang)
            for f in fixas:
                sf = P[f]
                d = dist(sm, sf)[0]
                if d < pior.get((m, f), (9e9,))[0]: pior[(m, f)] = (d, nome, vol_comum(sm, sf) if d < 1e-6 else 0.0)
            pior[(m, 'micro_alavanca @' + nome)] = (dist(sm, lam)[0], nome, vol_comum(sm, lam))
        for f in fixas:
            if f == 'micro_corpo': continue
            d = dist(lam, P[f])[0]
            if d < pior.get(('micro_alavanca', f), (9e9,))[0]: pior[('micro_alavanca', f)] = (d, nome, 0.0)
        out(f'   {nome:8s} {mm(ang):>6}°: alavanquinha em φ = {mm(phi)}°, ponta A em {mm(M.h_de_phi(phi))}, êmbolo em {mm(M.z_embolo(phi) - M.zp)}; '
            f'lâmina × corpo do micro {mm(dist(lam, P["micro_corpo"])[0])}')
    for (m, f), (d, nome, vc) in sorted(pior.items(), key=lambda kv: kv[1][0]):
        if d > 1.0 and not f.startswith('micro_alavanca'): continue
        mot = esperado.get((m, f))
        if f.startswith('micro_alavanca'):
            out.ok(vc < 0.01, f'{m} × alavanquinha do micro ({nome}): {mm(d)} mm, volume comum {vc:.3f} mm³')
        elif mot: out.ok(vc < 0.05, f'{m} × {f}: {mm(d)} em {nome} ({mot}), volume comum {vc:.3f} mm³')
        else: out.ok(d > 0.15, f'{m} × {f}: menor folga {mm(d)} (em {nome})')
    out('   micro nos extremos do rasgo de regulagem:')
    alb = M.gira(P['alavanca'], M.ang_bat)
    for dz in (-RASGO, RASGO):
        mc = M.micro_basculado(dz); da = dist(mc, alb)[0]; vb = vol_comum(mc, P['base_inferior'])
        out.ok(da > 0.3 and vb < 0.05, f'rasgo em {dz:+.1f}: micro × alavanca no batente {mm(da)}, micro × base {vb:.3f} mm³ em comum')
    resto = [(d, m, f, n) for (m, f), (d, n, _) in pior.items() if d > 1.0 and not f.startswith('micro_alavanca')]
    d, m, f, n = min(resto); out(f'   demais pares: todos acima de 1 mm (menor: {m} × {f}, {mm(d)} em {n})')
    # peças fixas entre si
    out('   peças fixas entre si:')
    fx = fixas; S = {f: P[f] for f in fx}
    proj = {('base_inferior', 'micro_corpo'): 'micro encostado na parede', ('micro_corpo', 'micro_m2x10_a'): 'cabeça apoiada', ('micro_corpo', 'micro_m2x10_b'): 'cabeça apoiada', ('base_inferior', 'eixo_m4x40'): 'cabeça apoiada', ('base_inferior', 'eixo_porca'): 'porca apoiada',
            ('base_superior', 'ima_fixo'): 'ímã no bolso', ('eixo_m4x40', 'eixo_porca'): 'parafuso na porca', ('base_superior', 'trava_porca_a'): 'porca no alojamento', ('base_superior', 'trava_porca_b'): 'porca no alojamento'}
    for i, a in enumerate(fx):
        for b in fx[i + 1:]:
            d = dist(S[a], S[b])[0]
            if d > 0.3: continue
            vc = vol_comum(S[a], S[b]); mot = proj.get((a, b)) or ('parafuso na porca' if 'porca' in b and a.replace('m3x5', 'porca').replace('m2x10', 'porca').replace('m4', 'porca') == b else None) \
                or ('fixador no furo' if a.startswith('base') else None)
            out.ok(vc < 0.05 if mot else False, f'{a} × {b}: {mm(d)}, volume comum {vc:.3f} mm³' + (f' ({mot})' if mot else ' — NÃO PREVISTO'))
    out('')
    out('5. REGULAGEM DA BASE SUPERIOR (rasgo em arco: gira até −14,7° na direção da chapa, encurtando o curso)')
    grupo = ['base_superior', 'ima_fixo', 'trava_m3x5_a', 'trava_porca_a', 'trava_m3x5_b', 'trava_porca_b']
    lam = M.alavanquinha(M.phi_fp); menor = (9e9, 0, ''); ref = 9e9
    for dlt in np.arange(0, 14.71, 2.45):
        ref = min(ref, dist(M.gira(M.AUT['BaseTop'], dlt), M.AUT['BaseBottom'])[0])
        for g in grupo[:2]:
            sg = M.gira(P[g], dlt)
            for f, sf in (('base_inferior', P['base_inferior']), ('micro_corpo', P['micro_corpo']), ('alavanquinha', lam), ('calco_porca', P['calco_porca_b']), ('calco_m4', P['calco_m4_b'])):
                d = dist(sg, sf)[0]
                if d < menor[0]: menor = (d, dlt, f'{g} × {f}')
    out.ok(menor[0] >= ref - 0.01, f'base superior no rasgo todo: menor folga {mm(menor[0])} ({menor[2]}, com a base superior a {mm(menor[1])}°); nas peças do autor: {mm(ref)} (o ressalto não piora)')
    out(f'   para o micro ficar solto em repouso, a base superior pode descer até ≈ {mm(K["toque"] - 1)}° (1° antes de encostar na alavanquinha livre; encurta o curso até o clique para ≈ {mm(K["op"] - K["toque"] + 1)}°)')
    out('')
    out('6. NO VOLANTE (posição real: pé da base encostado na chapa; o autor deixou 0,32 mm de vão e a base 0,78° torta)')
    ctx = {'chapa': trimesh.load(os.path.join(AQUI, 'modelos', 'chapa.stl')), 'cubo (capa Ø82)': trimesh.load(os.path.join(AQUI, 'modelos', 'cubo_capa.stl'))}
    for i, n in ((92, 'punho_dir_tras'), (93, 'punho_esq_tras'), (94, 'punho_dir_frente'), (95, 'punho_esq_frente')):      # punhos de lábio rebaixado (gerar.py), já na posição com a chapa de 4 mm
        ctx[f'punho #{i}'] = trimesh.load(os.path.join(AQUI, 'modelos', 'punhos', n + '.stl'))
    ctx['botões'] = trimesh.util.concatenate([malha(i) for i in range(68, 88, 2)])
    for lado in ('dir', 'esq'):
        pa = V.pa_mec(lado); alav_tm = tm_de(P['alavanca'])
        g, modo = folga_malhas(pa, alav_tm, 5); vc = (mf_de(pa) ^ mf_de(alav_tm)).volume()
        out.ok(g < 0.15 and vc < 1.0, f'{lado}: pá × alavanca: distância {mm(g)}, volume comum {vc:.2f} mm³ (a pá apoia na alavanca)')
        d_, a_, m_, L_ = M.furos_pa[0]; vv = pa.vertices - m_; tt = vv @ a_; rr = np.linalg.norm(vv - np.outer(tt, a_), axis=1)
        out.ok(abs(tt[rr < 3.4].max() - PA_FACE) < 0.03, f'{lado}: face de trás da pá a {mm(tt[rr < 3.4].max())} do meio do furo (PA_FACE = {mm(PA_FACE)}); escareado da pá Ø{mm(2 * rr[(rr < 3.4) & (tt > PA_FACE - 0.03)].max())} para cabeça Ø6,00')
        for k in ('pa_m3x12_a', 'pa_m3x12_b'):
            vp = (mf_de(pa) ^ mf_de(tm_de(P[k]))).volume()
            out.ok(vp < 0.3, f'{lado}: {k} × pá: volume comum {vp:.2f} mm³ (cabeça no escareado da pá)')
        Rb = trimesh.transformations.rotation_matrix(math.radians(M.ang_bat), (0, 1, 0), (M.PX, 0, M.PZ))
        for nome, ang_m in (('repouso', np.eye(4)), ('batente', Rb)):
            movel = trimesh.util.concatenate([pa] + [tm_de(P[k]) for k in moveis]); movel.apply_transform(ang_m)
            fixo = trimesh.util.concatenate([tm_de(P[k]) for k in fixas] + [tm_de(M.alavanquinha(M.phi_fp))])
            for parte, tmv in (('conjunto móvel', movel), ('conjunto fixo', fixo)):
                if parte == 'conjunto fixo' and nome == 'batente': continue
                w = V.para_malha(tmv, lado); res = []
                for cn, cm in ctx.items():
                    if parte == 'conjunto fixo' and cn == 'chapa': continue     # o pé da base e os parafusos encostam na chapa de propósito
                    if lado == 'dir' and cn in ('punho #92', 'punho #94') or lado == 'esq' and cn in ('punho #93', 'punho #95'):
                        if abs(cm.bounds.mean(axis=0)[0] - w.bounds.mean(axis=0)[0]) > 150: continue
                    d, modo = folga_malhas(w, cm); res.append((d, cn, modo))
                d, cn, modo = min(res)
                out.ok(d > 2.0, f'{lado}, {nome}: {parte} → menor folga {mm(d)} até {cn} ({modo}); ' + ', '.join(f'{c} {mm(x)}' for x, c, _ in sorted(res)[1:4]))
    out('')
    out('RESULTADO: ' + ('sem falhas.' if not out.falhas else f'{len(out.falhas)} FALHA(S): ' + ' | '.join(out.falhas)))

def cinematica(M, V):
    """Ângulos característicos e tabela para o visor."""
    M.phi_fp = M.phi_de_h(MIC['fp_nom'])
    K = dict(toque=M.ang_para_phi(M.phi_fp), toque_max=M.ang_para_phi(M.phi_de_h(MIC['fp_max'])),
             op=M.ang_para_phi(M.phi_de_h(MIC['op'])), op_cedo=M.ang_para_phi(M.phi_de_h(MIC['op'] + MIC['op_tol'])),
             op_tarde=M.ang_para_phi(M.phi_de_h(MIC['op'] - MIC['op_tol'])), ttp=M.ang_para_phi(M.phi_de_h(MIC['ttp'])))
    phi_b = M.phi_para_ang(M.ang_bat); K['phi_bat'] = phi_b; K['h_bat'] = M.h_de_phi(phi_b); K['emb_bat'] = M.z_embolo(phi_b) - M.zp
    K['dente_h'] = dist(M.gira(M.alav_sem_dente, M.ang_bat), caixa(DENTE_X[0], DENTE_X[1], DENTE_Y0 + DENTE_R, M.y_alav, DENTE_Z - 0.01, DENTE_Z))[0]
    # onde a ponta iria com o batente do autor (sem o micro segurar): extrapola a face de baixo da alavanca
    lam = M.alavanquinha(0.0); a = M.gira(M.pecas['alavanca'], M.ang_bat_autor)
    lo, hi = -20.0, M.phi_fp
    for _ in range(18):
        m = (lo + hi) / 2
        if dist(a, M.alavanquinha(m))[0] > 1e-4: lo = m
        else: hi = m
    K['h_bat_autor'] = M.h_de_phi(lo)
    pa = V.pa_mec('dir'); r = np.hypot(pa.vertices[:, 0] - M.PX, pa.vertices[:, 2] - M.PZ); K['braco_pa'] = float(r.max())
    K['tabela'] = [(round(float(a), 2), round(M.phi_para_ang(float(a)), 3)) for a in np.linspace(0, M.ang_bat, 32)]
    return K


# ───────────────────────── exportação ─────────────────────────
PECAS = [  # chave, nome no visor, grupo, material, quem move, lado, explosão (mec), grupo de explosão
    ('base_inferior', 'Base inferior com o pé até a chapa, peça única (impressa) — batente, M4 na vertical e fixação do SS-5GL', 'Borboletas (mecanismo)', 'impresso', 'fixo', 'ambos', (0, 0, 0), 'mec'),
    ('base_superior', 'Base superior (impressa) — ímã Ø12 × 3 embutido', 'Borboletas (mecanismo)', 'impresso', 'fixo', 'ambos', (0, 0, 45), 'mec'),
    ('alavanca', 'Alavanca (impressa) — ímã Ø12 × 3 embutido e dente do micro', 'Borboletas (mecanismo)', 'impresso', 'alavanca', 'ambos', (60, 0, 45), 'mec'),
    ('pa_dir', 'Pá 488 espelhada, direita (3 mm; as duas são iguais)', 'Pás 488', 'aluminio', 'alavanca', 'dir', (60, 0, 120), 'mec'),
    ('pa_esq', 'Pá 488 espelhada, esquerda (3 mm; as duas são iguais)', 'Pás 488', 'aluminio', 'alavanca', 'esq', (60, 0, 120), 'mec'),
    ('ima_fixo', 'Ímã fixo — neodímio Ø12 × 3 (N35)', 'Ímãs', 'ima', 'fixo', 'ambos', (0, 0, 85), 'mec'),
    ('ima_movel', 'Ímã móvel — neodímio Ø12 × 3 (N35)', 'Ímãs', 'ima', 'alavanca', 'ambos', (60, 0, 18), 'mec'),
    ('micro_corpo', 'Microswitch Omron SS-5GL / SS-01GL — corpo 19,8 × 6,4 × 9,5 e terminais de solda', 'Microswitch', 'micro', 'fixo', 'ambos', (32, 0, 0), 'mec'),
    ('micro_alavanca', 'Microswitch — alavanquinha de inox (t 0,3 × 3,6)', 'Microswitch', 'inox', 'micro_alavanca', 'ambos', (32, 0, 14), 'mec'),
    ('micro_embolo', 'Microswitch — êmbolo', 'Microswitch', 'embolo', 'micro_embolo', 'ambos', (32, 0, 7), 'mec'),
    ('micro_m2x10_a', 'Micro: M2 × 10 Allen cabeça cilíndrica, por fora (furo de báscula)', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (55, 0, 0), 'mec'),
    ('micro_m2x10_b', 'Micro: M2 × 10 Allen cabeça cilíndrica, por fora (furo de regulagem)', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (55, 0, 0), 'mec'),
    ('micro_porca_a', 'Micro: porca M2 por dentro da carcaça, embutida na face interna da parede', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (-6, 0, 30), 'mec'),
    ('micro_porca_b', 'Micro: porca M2 por dentro da carcaça (corre no canal ao regular)', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (-6, 0, 30), 'mec'),
    ('eixo_m4x40', 'Eixo: M4 × 40 Allen cabeça cilíndrica (DIN 912)', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, 55, 0), 'mec'),
    ('eixo_porca', 'Eixo: porca travante M4 (DIN 985)', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, -40, 0), 'mec'),
    ('trava_m3x5_a', 'Trava da base superior: M3 × 5 Allen cabeça cilíndrica', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, 40, 45), 'mec'),
    ('trava_m3x5_b', 'Trava da base superior: M3 × 5 Allen cabeça cilíndrica', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, -40, 45), 'mec'),
    ('trava_porca_a', 'Trava da base superior: porca M3 comum (DIN 934)', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, 22, 45), 'mec'),
    ('trava_porca_b', 'Trava da base superior: porca M3 comum (DIN 934)', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, -22, 45), 'mec'),
    ('calco_m4_a', 'Base na chapa: M4 × 40 Allen cabeça chata (DIN 7991), pela frente da chapa', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, 0, 0), 'frente'),
    ('calco_m4_b', 'Base na chapa: M4 × 40 Allen cabeça chata (DIN 7991), pela frente da chapa', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, 0, 0), 'frente'),
    ('calco_porca_a', 'Base na chapa: porca travante M4 presa no alojamento da base', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, 0, 22), 'mec'),
    ('calco_porca_b', 'Base na chapa: porca travante M4 presa no alojamento da base', 'Parafusos e porcas', 'aco', 'fixo', 'ambos', (0, 0, 22), 'mec'),
    ('pa_m3x12_a', 'Pá: M3 × 12 Allen cabeça chata (DIN 7991)', 'Parafusos e porcas', 'aco', 'alavanca', 'ambos', (60, 0, 150), 'mec'),
    ('pa_m3x12_b', 'Pá: M3 × 12 Allen cabeça chata (DIN 7991)', 'Parafusos e porcas', 'aco', 'alavanca', 'ambos', (60, 0, 150), 'mec'),
    ('pa_porca_a', 'Pá: porca travante M3 (DIN 985)', 'Parafusos e porcas', 'aco', 'alavanca', 'ambos', (60, 0, 18), 'mec'),
    ('pa_porca_b', 'Pá: porca travante M3 (DIN 985)', 'Parafusos e porcas', 'aco', 'alavanca', 'ambos', (60, 0, 18), 'mec'),
]

def deita(s, modo, M):
    """Orientação de impressão: devolve o sólido com a face de apoio em z = 0."""
    if modo == 'lado': s = s.rotate(Axis.X, -90)                      # alavanca deitada de lado, com a face do dente na mesa: furo do eixo em pé
    elif modo == 'boca':                                              # base superior com a face do ímã na mesa
        a = M.info['bolso_base_superior']['eixo']
        s = s.rotate(Axis.Y, math.degrees(math.atan2(-a[0], a[2]))).rotate(Axis.X, 180)
    b = s.bounding_box()
    return s.translate((-(b.min.X + b.max.X) / 2, -(b.min.Y + b.max.Y) / 2, -b.min.Z))

def area_na_mesa(s):
    return sum(f.area for f in s.faces() if f.geom_type == GeomType.PLANE and abs(f.center().Z) < 1e-3 and f.normal_at(f.center()).Z < -0.99)

def exporta(M, V, out):
    os.makedirs(OUT, exist_ok=True); os.makedirs(IMP, exist_ok=True)
    S = dict(M.pecas)
    S['micro_alavanca'] = M.alav0; S['micro_embolo'] = Pos(M.mic_xc, M.y_emb, 0) * M.emb0
    lista = []
    for k, nome, grupo, mat, move, lado, expl, gex in PECAS:
        arq = os.path.join(OUT, k + '.stl')
        if k.startswith('pa_d') or k.startswith('pa_e'): V.pa_mec(k[-3:]).export(arq)
        else:
            assert len(S[k].solids()) == 1 and S[k].is_valid, k
            export_stl(S[k], arq, tolerance=0.01, angular_tolerance=0.12)
            if k in ('base_inferior', 'base_superior', 'alavanca'): fecha_stl(arq, S[k].volume)
        lista.append(dict(arq=k + '.stl', nome=nome, grupo=grupo, mat=mat, move=move, lado=lado, expl=list(expl), gexpl=gex))
    K = M.cine
    J = dict(
        obs='Gerado por borboleta.py. Peças no referencial mec; T leva mec → malha (visor) em cada lado, por linhas.',
        eixo=dict(p=[M.PX, 0, M.PZ], d=[0, 1, 0]),
        micro=dict(modelo='Omron SS-5GL / SS-01GL', eixo_p=[float(x) for x in M.piv_mic], eixo_d=[1, 0, 0], phi_livre=M.phi_fp, dy_embolo=float(M.y_emb - M.piv_mic[1]),
                   desl=-MIC['alav_t'] / 2, z_pinos=M.zp, alav_r=MIC_R, alav_desl=MIC['alav_t'] / 2, h_eixo=MIC['piv_v']),
        T={l: [float(x) for x in V.T[l].flatten()] for l in ('dir', 'esq')},
        ang=dict(toque=K['toque'], clique=K['op'], clique_cedo=K['op_cedo'], clique_tarde=K['op_tarde'], batente=M.ang_bat, ttp=K['ttp'], batente_autor=M.ang_bat_autor),
        braco_pa=K['braco_pa'], tabela=K['tabela'], pecas=lista)
    json.dump(J, open(os.path.join(OUT, 'borboleta.json'), 'w'), ensure_ascii=False, indent=1)
    out(''); out('7. ARQUIVOS DE IMPRESSÃO (imprimir/, já na posição de imprimir, face de apoio em z = 0)')
    for k, modo, qt in (('base_inferior', '', 2), ('base_superior', 'boca', 2), ('alavanca', 'lado', 2)):
        s = deita(S[k], modo, M); b = s.bounding_box()
        arq = os.path.join(IMP, k + '.stl'); export_stl(s, arq, tolerance=0.01, angular_tolerance=0.12); export_step(s, os.path.join(IMP, k + '.step'))
        nf = fecha_stl(arq, s.volume); tmi = trimesh.load(arq)
        out.ok(tmi.is_watertight and abs(tmi.volume - s.volume) / s.volume < 0.003,
               f'{k + ".stl":20s} × {qt}: {b.size.X:.1f} × {b.size.Y:.1f} × {b.size.Z:.1f} mm, {s.volume / 1000:.2f} cm³, área apoiada na mesa {area_na_mesa(s):.0f} mm², malha estanque ({tmi.volume / 1000:.2f} cm³)'
               + (f'; {nf} chanfros dos furos da pá fechados à mão (o OCC não malha essas 3 faces do STEP do autor)' if nf else ''))
    open(os.path.join(OUT, 'conferencia.txt'), 'w').write('\n'.join(out.linhas) + '\n')

if __name__ == '__main__':
    np.set_printoptions(precision=3, suppress=True)
    M = Mec(); V = Volante(M)
    M.cine = cinematica(M, V)
    out = Conf(); confere(M, V, out)
    exporta(M, V, out)
    out(''); out('RESULTADO FINAL: ' + ('sem falhas.' if not out.falhas else f'{len(out.falhas)} FALHA(S)'))
    open(os.path.join(OUT, 'conferencia.txt'), 'w').write('\n'.join(out.linhas) + '\n')
    sys.exit(1 if out.falhas else 0)
