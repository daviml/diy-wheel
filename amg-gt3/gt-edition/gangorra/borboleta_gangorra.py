"""Borboleta da GT Edition, no arranjo da foto da traseira (28/12/2026): o braço é a peça de trás e trabalha como GANGORRA.
GUARDADO em 28/12/2026: a GT Edition usa o mecanismo do outro volante (../borboleta_anterior.py). Para voltar a este, troque MECANISMO no
../gerar_gt.py, rode este arquivo e depois gerar_gt.py e conferir_gt.py (muda a furação da chapa).
Rode:  ~/.venvs/cad/bin/python amg-gt3/gt-edition/gangorra/borboleta_gangorra.py

A ponta do lado do cubo tem o ímã (a "bolinha" da foto); o pivô fica no meio; a pá, na outra ponta. Puxar a pá desgruda o ímã e o
dente do braço aperta o microswitch, que fica escondido dentro da base. Duas peças impressas por lado (base e braço), iguais nos
dois lados (o esquerdo é o direito girado 180°).

Referencial "mec" igual ao do ../borboleta.py: X para fora, Y = eixo de giro, Z para trás do volante; a chapa fica em Z = −25,4.
O braço é inclinado 14,9° como a pá: (u, y, n) = ao longo do braço, eixo de giro, normal ao braço (para trás)."""
import json, math, os, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); PAI = os.path.dirname(os.path.dirname(AQUI)); sys.path.insert(0, PAI)
import borboleta as B
from borboleta import MIC, MIC_R, caixa, cil, prisma_hex, poe, um_solido
from build123d import Axis, Polygon, Pos, Rot, Plane, Sphere, chamfer, extrude, export_stl, export_step
PASTA = '../../gangorra/modelos/'           # onde estão os STL, visto de gt-edition/modelos/borboleta
OUT, IMP = os.path.join(AQUI, 'modelos'), os.path.join(AQUI, 'imprimir')

# ───────── decisões (mude aqui) ─────────
XC, YC = 58.838, 19.5            # origem do mec no volante (lado direito, a partir do centro do cubo): altura do braço como na foto
N1 = 21.624                      # face de trás do braço = face da pá que encosta nele (mesma posição da pá 488)
BR_T, BR_L = 8.0, 8.0            # espessura e meia largura do braço (foto: 15,7 de largura)
U_IMA, U_FIM = 4.0, 47.5         # centro do ímã e ponta do braço, em u
UP, NP = 21.2, 17.2              # pivô: pino Ø4 × 20
U_PA, DY_PA = 43.195, 3.5        # 2 × M3 da pá, a 7 mm um do outro (foto: 6,6)
IMA_D, IMA_H, IMA_BOLSO = 12.0, 3.0, 12.2
IMA_PISO, IMA_REC = 0.6, 0.3     # plástico sob os 2 ímãs do braço; quanto o ímã da base fica abaixo da face
BASE_L, PE_L, CANAL = 11.0, 10.0, 0.3     # meia largura da base em cima e no pé; folga de lado do braço
MIC_U0, DENTE_U, DENTE_R, DENTE_T = 16.7, 30.9, 1.2, 1.5      # 1º furo do micro; dente do braço
TOPO = 21.0                      # topo das laterais da base (n): 1,8 de parede acima do furo do pino
CAVA = 3.35                      # meia largura da cava do micro (corpo de 6,4)
PAREDE_M2 = 1.8                  # parede entre o micro e a cabeça / porca do M2 × 12
TOQUE, SOBRA = 1.5, 0.66         # ângulo em que o dente encosta no micro (nominal); quanto a ponta passa do clique até o batente
RASGO = 0.7                      # ± regulagem do clique
M4_X = (-7.0, 9.0); Z_CH = -25.4; NUT_Z = Z_CH + 9.0; M4_XY = [(x, 0.0) for x in M4_X]            # 2 × M4 × 20 chata, na horizontal; apoio das porcas travantes

BETA = math.degrees(math.atan2(0.257, 0.9664)); N0 = N1 - BR_T
U = np.array([math.cos(math.radians(BETA)), 0, math.sin(math.radians(BETA))]); N = np.array([-U[2], 0, U[0]]); Y = np.array([0, 1.0, 0])
inc = lambda s: Rot(0, -BETA, 0) * s                            # (u, y, n) → mec
pt = lambda u, y, n: U * u + Y * y + N * n

# ───────── cinemática (plano u–n) ─────────
def gira2(u, n, th): a = math.radians(th); du, dn = u - UP, n - NP; return UP + math.cos(a) * du + math.sin(a) * dn, NP - math.sin(a) * du + math.cos(a) * dn
def phi_toque(th, nh):
    """φ da alavanquinha encostada no dente com o braço a th."""
    cu, cn = gira2(DENTE_U, N0 - DENTE_T + DENTE_R, th); hu, hn = MIC_U0 + MIC['piv_u'], nh + MIC['piv_v']; a, b = -40.0, 60.0
    for _ in range(50):
        m = (a + b) / 2; r = math.radians(m)
        if -(cu - hu) * math.sin(r) + (cn - hn) * math.cos(r) > DENTE_R + MIC['alav_t'] / 2: a = m
        else: b = m
    return (a + b) / 2
h_phi = lambda phi: MIC['piv_v'] + MIC_R * math.sin(math.radians(phi)) + MIC['alav_t'] / 2 * math.cos(math.radians(phi))
def bis(f, a, b):
    s = f(a) > 0
    for _ in range(60):
        m = (a + b) / 2
        if (f(m) > 0) == s: a = m
        else: b = m
    return (a + b) / 2
NH = bis(lambda nh: h_phi(phi_toque(TOQUE, nh)) - MIC['fp_nom'], -10, 8)          # altura dos furos do micro
ang_h = lambda h, nh=None: bis(lambda th: h_phi(phi_toque(th, NH if nh is None else nh)) - h, 0, 30)
CLIQUE = ang_h(MIC['op']); BATENTE = ang_h(MIC['op'] - SOBRA); PHI_FP = bis(lambda p: h_phi(p) - MIC['fp_nom'], -10, 20)

# ───────── peças ─────────
def prisma_un(pts, y0, y1):
    """Polígono (u, n) extrudado de y0 a y1, em coordenadas locais (u, y, n)."""
    p = Plane(origin=(0, y1, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * extrude(Polygon(*pts, align=None), y1 - y0); return p
def pilula(r, u1, n0, n1): return cil(2 * r, (U_IMA, 0, n0), (U_IMA, 0, n1)) + caixa(U_IMA, u1, -r, r, n0, n1)

def braco():
    s = um_solido(pilula(BR_L, U_FIM, N0, N1), 'braço')
    s = chamfer([e for e in s.edges() if abs(e.center().X - U_FIM) < 1e-3 and abs(abs(e.center().Y) - BR_L) < 1e-3 and e.length > 5], 1.5)
    s = chamfer(s.faces().sort_by(Axis.Z)[-1].edges(), 0.8); s = chamfer(s.faces().sort_by(Axis.Z)[0].edges(), 0.4)
    s -= extrude(Pos(0, 0, N1 - 1.2) * Polygon((12.8, -4.4), (39.8, -5.4), (39.8, 5.4), (12.8, 4.4), align=None), 3)       # rebaixo da foto
    s -= cil(IMA_BOLSO, (U_IMA, 0, N0 + IMA_PISO), (U_IMA, 0, N1 + 1)); s -= cil(IMA_BOLSO + 0.6, (U_IMA, 0, N1 - 0.4), (U_IMA, 0, N1 + 1))
    s -= cil(4.2, (UP, -20, NP), (UP, 20, NP))
    for y in (-DY_PA, DY_PA): s -= cil(3.4, (U_PA, y, 0), (U_PA, y, 40)); s -= Pos(U_PA, y, N0 - 1) * prisma_hex(5.7, 4.8)
    s += caixa(DENTE_U - DENTE_R, DENTE_U + DENTE_R, -2.6, 2.6, N0 - DENTE_T + DENTE_R, N0 + 0.2) + cil(2 * DENTE_R, (DENTE_U, -2.6, N0 - DENTE_T + DENTE_R), (DENTE_U, 2.6, N0 - DENTE_T + DENTE_R))
    return um_solido(inc(s), 'braço')

def rampa(u, th=None): a = math.radians(BATENTE if th is None else th); return NP - (NP - N0) / math.cos(a) - (u - UP) * math.tan(a)
def base():
    assert TOPO - NP - 2.0 >= 1.5, 'parede fina sobre o pino'
    XF, ZF_, L, P = 28.0, Z_CH + 17.0, BASE_L, PE_L
    pe = Pos(0, 0, Z_CH) * extrude(Polygon((-12, -5), (-7, -P), (14, -P), (14, P), (-7, P), (-12, 5), align=None), 14)
    cima = Pos(0, 0, Z_CH + 13) * extrude(Polygon((-12, -5), (-6.5, -L), (XF, -L), (XF, L), (-6.5, L), (-12, 5), align=None), 60)
    for s in (1, -1):                                             # passagem de 10 para 11 a 45°
        w = Plane(origin=(-20, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * extrude(Polygon((s * P, Z_CH + 13), (s * (L + .1), Z_CH + 13), (s * (L + .1), Z_CH + 14.1), align=None), 60); cima -= w
    fl = Plane(origin=(0, 20, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * extrude(Polygon((14, Z_CH), (60, Z_CH), (60, ZF_ + 46), (14, ZF_), align=None), 40)   # aba a 45°: passa por trás do botão e imprime sem suporte
    s = pe + (cima - fl)
    loc = caixa(-60, 80, -30, 30, TOPO, 90)                       # topo da base: o braço fica um pouco mais alto, como na foto
    ur = UP + (rampa(UP) - (N0 - 0.5)) / math.tan(math.radians(BATENTE))
    perfil = prisma_un([(-20, N0), (12.3, N0), (12.3, N0 - 0.5), (ur, N0 - 0.5), (60, rampa(60)), (60, 60), (-20, 60)], -9, 9)
    loc += perfil & pilula(BR_L + CANAL, 60, -20, 60)
    loc += cil(IMA_BOLSO, (U_IMA, 0, N0 - IMA_H - IMA_REC), (U_IMA, 0, N0 + 5))
    loc += caixa(11.3, 60, -CAVA, CAVA, -9, 40)                   # cava do micro, aberta para fora (fios saem por ali)
    loc += cil(4.0, (UP, -20, NP), (UP, 20, NP))
    y1 = CAVA + PAREDE_M2
    for k, u in enumerate((MIC_U0, MIC_U0 + MIC['furo_passo'])):
        for d in ((0,) if k == 0 else (-RASGO, RASGO)):
            loc += cil(2.4, (u, -20, NH + d), (u, 20, NH + d)) + cil(4.4, (u, y1, NH + d), (u, 20, NH + d)) + Plane(origin=(u, -y1, NH + d), x_dir=(0, 0, 1), z_dir=(0, -1, 0)) * prisma_hex(4.2, 15)
        if k: loc += caixa(u - 1.2, u + 1.2, -y1 - .1, y1 + .1, NH - RASGO, NH + RASGO) + caixa(u - 2.2, u + 2.2, y1, 20, NH - RASGO, NH + RASGO) + caixa(u - 2.1, u + 2.1, -20, -y1, NH - RASGO, NH + RASGO)
    s -= inc(loc)
    for x in M4_X:
        s -= cil(4.5, (x, 0, Z_CH - 1), (x, 0, Z_CH + 17.4)); s -= Pos(x, 0, NUT_Z) * Rot(0, 0, 30) * prisma_hex(7.2, 5.3); s -= caixa(x - 3.6, x + 3.6, 0, 20, NUT_Z, NUT_Z + 5.3)
    return um_solido(s, 'base')

def micro():
    """O mesmo SS-5GL do ../borboleta.py, deitado ao longo do braço: local (y do micro → u, x do micro → −y)."""
    M = MIC; y0 = -M['furo_esq']; f = -M['furo_base']; e2 = M['esp'] / 2
    c = caixa(y0, y0 + M['comp'], -e2, e2, f, f + M['alt']) + caixa(y0, 0.5, -e2, e2, f + M['alt'] - .1, f + M['alt_max'])
    for u, d in ((0, M['furo_d']), (M['furo_passo'], M['furo_d']), (M['furo_meio'], M['furo_meio_d'])): c -= cil(d, (u, -9, 0), (u, 9, 0))
    for e in M['term']: c += caixa(y0 + e - .25, y0 + e + .25, -1.6, 1.6, -M['term_h'], f + .05) - cil(1.6, (y0 + e - 1, 0, -M['term_h'] + 1.5), (y0 + e + 1, 0, -M['term_h'] + 1.5))
    leva = Pos(MIC_U0, 0, NH); t2, l2 = M['alav_t'] / 2, M['alav_l'] / 2
    lam = Pos(M['piv_u'], 0, M['piv_v']) * (caixa(-.4, MIC_R + M['alav_sobra'], -l2, l2, -t2, t2) + caixa(-.4, -.1, -l2, l2, -1.1, t2))
    r = M['emb_d'] / 2; emb = cil(M['emb_d'], (0, 0, -3.5), (0, 0, -r + .01)) + Pos(0, 0, -r) * Sphere(r)
    return um_solido(inc(leva * c), 'micro'), um_solido(inc(leva * lam), 'lâmina'), um_solido(inc(Pos(MIC_U0 + M['emb_u'], 0, 0) * emb), 'êmbolo')

def pecas():
    P = {'base': base(), 'braco': braco()}; P['micro_corpo'], P['micro_alavanca'], P['micro_embolo'] = micro()
    P['ima_fixo'] = inc(cil(IMA_D, (U_IMA, 0, N0 - IMA_REC - IMA_H), (U_IMA, 0, N0 - IMA_REC)))
    for k in (0, 1): P[f'ima_movel_{k+1}'] = inc(cil(IMA_D, (U_IMA, 0, N0 + IMA_PISO + 3 * k), (U_IMA, 0, N0 + IMA_PISO + 3 * k + 3)))
    P['pino'] = inc(cil(4.0, (UP, -10, NP), (UP, 10, NP)))
    y1 = CAVA + PAREDE_M2
    for k, u in (('a', MIC_U0), ('b', MIC_U0 + MIC['furo_passo'])):
        P['micro_m2x12_' + k] = poe(B.allen_cilindrica('M2', 12), pt(u, y1, NH), Y); P['micro_porca_' + k] = poe(B.porca('M2'), pt(u, -y1, NH), -Y, x=N)
    for k, x in zip('ab', M4_X):
        P['m4x20_' + k] = poe(B.allen_chata('M4', 20), (x, 0, Z_CH - 4.0), (0, 0, -1)); P['m4_porca_' + k] = poe(B.porca_travante('M4'), (x, 0, NUT_Z), (0, 0, 1), x=(0, 1, 0))
    for k, y in (('a', -DY_PA), ('b', DY_PA)):
        P['pa_m3x12_' + k] = poe(B.allen_chata('M3', 12), pt(U_PA, y, N1 + 3), N); P['pa_porca_' + k] = poe(B.porca_travante('M3'), pt(U_PA, y, N0 + 3.8), -N, x=U)
    return P

NOMES = {  # nome, grupo, material, quem move, explosão
    'base': ('Base da borboleta, peça única (impressa): micro por dentro, 2 porcas M4 entram pelo lado', 'Borboletas (mecanismo)', 'impresso', 'fixo', (0, 0, 0)),
    'braco': ('Braço em gangorra (impresso): ímã numa ponta, pivô no meio, pá na outra', 'Borboletas (mecanismo)', 'impresso', 'alavanca', (0, 0, 60)),
    'pino': ('Pivô: pino guia de aço Ø4 × 20', 'Parafusos e porcas', 'aco', 'fixo', (0, 45, 30)),
    'ima_fixo': ('Ímã da base — neodímio Ø12 × 3 (N35)', 'Ímãs', 'ima', 'fixo', (0, 0, 25)),
    'ima_movel_1': ('Ímã do braço 1 — neodímio Ø12 × 3 (N35)', 'Ímãs', 'ima', 'alavanca', (0, 0, 85)), 'ima_movel_2': ('Ímã do braço 2 — neodímio Ø12 × 3 (N35)', 'Ímãs', 'ima', 'alavanca', (0, 0, 95)),
    'micro_corpo': ('Microswitch Omron SS-5GL / SS-01GL', 'Microswitch', 'micro', 'fixo', (45, 0, 12)), 'micro_alavanca': ('Microswitch — alavanquinha de inox', 'Microswitch', 'inox', 'micro_alavanca', (45, 0, 24)),
    'micro_embolo': ('Microswitch — êmbolo', 'Microswitch', 'embolo', 'micro_embolo', (45, 0, 18)),
    'pa_dir': ('Pá direita (alumínio de 3 mm, cortada)', 'Pás GT', 'aluminio', 'alavanca', (45, 0, 95)), 'pa_esq': ('Pá esquerda (alumínio de 3 mm; a mesma peça virada)', 'Pás GT', 'aluminio', 'alavanca', (45, 0, 95)),
}
for k in 'ab':
    NOMES['micro_m2x12_' + k] = ('Micro: M2 × 12 Allen' + (' (furo de regulagem)' if k == 'b' else ''), 'Parafusos e porcas', 'aco', 'fixo', (0, 30, 0)); NOMES['micro_porca_' + k] = ('Micro: porca M2', 'Parafusos e porcas', 'aco', 'fixo', (0, -30, 0))
    NOMES['m4x20_' + k] = ('Base na chapa: M4 × 20 Allen cabeça chata, pela frente', 'Parafusos e porcas', 'aco', 'fixo', (0, 0, -170)); NOMES['m4_porca_' + k] = ('Base na chapa: porca travante M4 (entra pelo lado)', 'Parafusos e porcas', 'aco', 'fixo', (0, 30, 0))
    NOMES['pa_m3x12_' + k] = ('Pá: M3 × 12 Allen cabeça chata', 'Parafusos e porcas', 'aco', 'alavanca', (45, 0, 125)); NOMES['pa_porca_' + k] = ('Pá: porca travante M3', 'Parafusos e porcas', 'aco', 'alavanca', (45, 0, 45))

def dados():
    hu, hn = MIC_U0 + MIC['piv_u'], NH + MIC['piv_v']
    T = {'dir': [1, 0, 0, XC - 151.10, 0, -1, 0, YC - 16.76, 0, 0, -1, -23.296, 0, 0, 0, 1], 'esq': [-1, 0, 0, -XC - 151.10, 0, 1, 0, YC - 16.76, 0, 0, -1, -23.296, 0, 0, 0, 1]}
    tab = [(round(float(t), 2), round(min(PHI_FP, phi_toque(float(t), NH)), 3)) for t in np.linspace(0, BATENTE, 40)]
    return dict(obs='Gerado por borboleta_gangorra.py', eixo=dict(p=pt(UP, 0, NP).tolist(), d=[0, 1, 0]), T=T, tabela=tab,
                micro=dict(modelo='Omron SS-5GL / SS-01GL', eixo_p=pt(hu, 0, hn).tolist(), eixo_d=[0, -1, 0], emb_dir=N.tolist(), n_eixo=hn, dy_embolo=MIC['emb_u'] - MIC['piv_u'], desl=-MIC['alav_t'] / 2, alav_r=MIC_R, alav_desl=MIC['alav_t'] / 2, h_eixo=MIC['piv_v']),
                ang=dict(toque=TOQUE, clique=CLIQUE, batente=BATENTE, clique_cedo=ang_h(MIC['op'] + MIC['op_tol']), clique_tarde=ang_h(MIC['op'] - MIC['op_tol'])),
                pecas=[dict(arq=k + '.stl' if k in ('pa_dir', 'pa_esq') else PASTA + k + '.stl', nome=v[0], grupo=v[1], mat=v[2], move=v[3], lado=k[3:] if k in ('pa_dir', 'pa_esq') else 'ambos', expl=list(v[4]), gexpl='gt') for k, v in NOMES.items()])

def main():
    os.makedirs(OUT, exist_ok=True); os.makedirs(IMP, exist_ok=True); P = pecas()
    for k, s in P.items(): export_stl(s, os.path.join(OUT, k + '.stl'), tolerance=0.01, angular_tolerance=0.12)
    for k, s in (('borboleta_base', P['base']), ('borboleta_braco', Rot(180, 0, 0) * (Rot(0, BETA, 0) * P['braco']))):      # base em pé na face da chapa; braço com a face de trás na mesa
        b = s.bounding_box(); s = Pos(-(b.min.X + b.max.X) / 2, -(b.min.Y + b.max.Y) / 2, -b.min.Z) * s; export_stl(s, os.path.join(IMP, k + '.stl'), tolerance=0.01, angular_tolerance=0.12); export_step(s, os.path.join(IMP, k + '.step'))
    print(f'NH {NH:.2f}; toque {TOQUE:.1f}°, clique {CLIQUE:.2f}° ({ang_h(MIC["op"]+.8):.1f} a {ang_h(MIC["op"]-.8):.1f}), batente {BATENTE:.2f}°; base {P["base"].volume/1000:.1f} cm³, braço {P["braco"].volume/1000:.2f} cm³')
    print({k: [round(v, 1) for v in P[k].bounding_box().size] for k in ('base', 'braco')})
if __name__ == '__main__': main()
