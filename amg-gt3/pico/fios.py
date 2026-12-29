"""Fiação dos volantes AMG: dos botões, dos botões de girar e dos micros das borboletas até a Pico.
Rode:  ~/.venvs/cad/bin/python amg-gt3/pico/fios.py     (depois de gerar_pico.py; menos de 1 min)

Três chicotes de cada lado (cima, meio, baixo) entram pelo vão entre dois espaçadores e abrem em leque na Pico, um fio por pino, na ordem.
O traçado sai por pontos de passagem e depois relaxa: os fios se empurram, encostam na chapa e desviam das peças. Referencial do gerar_pico.py."""
import json, os, sys
import numpy as np, trimesh, shapely
from scipy.spatial import cKDTree
from shapely.geometry import Point, Polygon
AQUI = AQUI0 = os.path.dirname(os.path.abspath(__file__)); PAI = os.path.dirname(AQUI); sys.path[:0] = [AQUI, PAI, os.path.join(PAI, 'gt-edition')]
import gerar_pico as GP, botao as BT
PINO_Z = -(BT.FUNDO - 4.0) + .2         # ponta do pino do botão, a partir da face de trás da chapa
PINO_X = BT.PINO_NO / 2
D = 1.3; R_ = D / 2             # fio 26 a 28 AWG com capa: Ø1,3
PASSO = 1.0                     # menor que o diâmetro: dois fios não passam um pelo outro entre os pontos
Z_PLACA = -(GP.W0 + GP.BASE_T + GP.TORRE_H + GP.PICO['t'])     # face dos componentes da Pico
FOLGA_F = 1.12                  # os fios se acomodam a 1,12 diâmetro um do outro
BASE_AD = 3.0                   # base adesiva 10 × 10 para abraçadeira

# ───────── ligação (a mesma nos dois volantes; o AMG GT3 só não tem B6 nem o botão de girar) ─────────
#            função: (pino, nome) — lado direito e esquerdo de quem dirige
PINOS = {'dir': {'B1': (21, 'GP16'), 'B2': (22, 'GP17'), 'GND1': (23, 'GND'), 'A': (24, 'GP18'), 'B': (25, 'GP19'), 'P': (26, 'GP20'), 'B3': (27, 'GP21'), 'GND2': (28, 'GND'), 'PA': (29, 'GP22'), 'B4': (31, 'GP26'), 'B5': (32, 'GP27'), 'GND3': (33, 'GND'), 'B6': (34, 'GP28')},
         'esq': {'B1': (20, 'GP15'), 'B2': (19, 'GP14'), 'GND1': (18, 'GND'), 'A': (17, 'GP13'), 'B': (16, 'GP12'), 'P': (15, 'GP11'), 'B3': (14, 'GP10'), 'GND2': (13, 'GND'), 'PA': (12, 'GP9'), 'B4': (11, 'GP8'), 'B5': (10, 'GP7'), 'GND3': (8, 'GND'), 'B6': (9, 'GP6')}}
NOME = {'B1': 'botão de cima, por fora', 'B2': 'botão de cima, por dentro', 'B3': 'botão do meio', 'B4': 'botão de baixo, 1º', 'B5': 'botão de baixo, 2º', 'B6': 'botão de baixo, 3º', 'A': 'botão de girar, canal A', 'B': 'botão de girar, canal B', 'P': 'botão de girar, apertar', 'PA': 'borboleta'}
COR = {'B1': 'amarelo', 'B2': 'laranja', 'A': 'branco', 'B': 'cinza', 'P': 'roxo', 'B3': 'azul', 'PA': 'vermelho', 'B4': 'verde', 'B5': 'marrom', 'B6': 'rosa'}
FEIXE = {'cima': ['B1', 'B2', 'GND1', 'A', 'B', 'P'], 'meio': ['B3', 'GND2', 'PA'], 'baixo': ['B4', 'B5', 'GND3', 'B6']}

# LEDs em pares, direto na Pico, sem chip (pedido do Davi, 29/12/2026): cada botão e o espelho dele no mesmo pino. O − emenda no GND do próprio botão.
#            botão: (pino da Pico, nome, posição na fita de fios, chicote que ele acompanha)
PAR = {'B1': (1, 'GP0', 5, 'cima'), 'B2': (2, 'GP1', 4, 'cima'), 'B3': (4, 'GP2', 3, 'meio'), 'B4': (5, 'GP3', 2, 'baixo'), 'B5': (6, 'GP4', 1, 'baixo'), 'B6': (7, 'GP5', 0, 'baixo')}
LED_COR = {'B1': 'turquesa', 'B2': 'lima', 'B3': 'ciano', 'B4': 'bege', 'B5': 'lilás', 'B6': 'ouro'}; LED_Y = BT.PINO_LED / 2
LED_FUNDO = -5.2                # os fios dos LEDs vão por trás dos chicotes dos botões, amarrados juntos
ENC_GT = None                   # botões de girar tirados da GT Edition em 29/12/2026; para voltar: (57.5, 43.5)
VOL = {
 'gt': dict(bots={'B1': (121.8, 65.2), 'B2': (84.6, 60.4), 'B3': (83.7, 10.8), 'B4': (59.4, -18.6), 'B5': (72.2, -41.2), 'B6': (85.0, -64.2)}, enc=ENC_GT, gnd_cima=0.8, enc_gnd=((4.5, -10.5), (4.5, -8.5)), base_y=(2.7, 35.7), micro_z=-20.3, micro={'dir': (30.2, 21.4), 'esq': (8.2, 17.0)},
   cima=[(112, 61), (100, 56.2), (93, 51.2), (84.5, 49), (74.5, 49.8), (66, 53.6), (56, 53.8), (47.5, 47.5), (41.6, 38), (40.8, 22), (39.5, 9), (34, 6)], entra_c={'B1': 0, 'B2': 4, 'enc': 7},
   meio=[(74.0, 6), (72.5, 0.2), (68, -1.4), (58, -3.6), (48, -3.2), (40, -1), (34, 0)], baixo=[(76, -59.5), (68, -52.5), (60.4, -44), (54.4, -32.4), (46.8, -21.5), (43.4, -13), (39, -7.5), (34, -6)], entra_b={'B6': 0, 'B5': 2, 'B4': 3},
   led={'B1': [(41.4, 24), (41.8, 36), (47.5, 47.5), (56, 53.8), (66, 53.6), (74.5, 49.8), (84.5, 48.2), (93, 51.0), (100, 56.2), (109, 60.3)], 'B2': [(41.4, 24), (41.8, 36), (47.5, 47.5), (56, 53.8), (66, 53.6), (72.0, 52.0)],
        'B3': [(48, -3.2), (58, -3.6), (68, -1.4), (72.5, .2)], 'B4': [(44.0, -13), (46.8, -17.0)], 'B5': [(44.0, -13), (46.8, -21.5), (54.4, -32.4), (59.4, -38.0)], 'B6': [(44.0, -13), (46.8, -21.5), (54.4, -32.4), (60.4, -44), (68, -52.5), (72, -56.5)]},
   pres=[('cima', (74.5, 49.8)), ('cima', (52, 51)), ('cima', (40.6, 18.5)), ('meio', (55, -3.6)), ('baixo', (57.5, -37.5)), ('baixo', (47, -18))]),
 'amg': dict(bots={'B1': (109.8, 65.0), 'B2': (77.1, 41.0), 'B3': (83.2, 16.31), 'B4': (79.6, -9.8), 'B5': (68.29, -31.38)}, enc=None, base_y=(-2.0, 31.0), micro={'dir': (25.52, 16.72), 'esq': (3.52, 12.32)},
   cima=[(101, 60.5), (88, 54.0), (77, 49.6), (66, 43.6), (56, 39.2), (47, 37), (41.6, 31), (40.8, 18), (39.5, 8), (34, 6)], entra_c={'B1': 0, 'B2': 3},
   meio=[(74.0, 9), (72.6, 2), (69.5, -4.6), (62, -7.2), (50, -5.4), (40, -1.5), (34, 0)], baixo=[(62, -26), (55, -21), (48, -15.5), (42, -9.5), (38, -7), (34, -6)], entra_b={'B5': 0, 'B4': 1},
   led={'B1': [(41.4, 22), (43.0, 33), (47, 37), (56, 39.2), (62, 43.0), (67.5, 49.8), (76, 53.8), (86, 54.5), (97, 58.5)], 'B2': [(41.4, 22), (43.0, 33), (47, 37), (56, 39.2), (64, 42.6)],
        'B3': [(50, -5.4), (62, -7.2), (69.5, -5.6), (74.2, -1.5), (74.6, 3.0)], 'B4': [(43.5, -9.5), (49, -14.5), (56, -18.0), (66, -15.0)], 'B5': [(43.5, -9.5), (48, -15.5), (55, -21), (57, -23.5)]},
   pres=[('cima', (62, 41.8)), ('cima', (48, 37.2)), ('cima', (40.8, 19)), ('meio', (60, -7.2)), ('baixo', (51.5, -18.2))])}

g = np.radians(GP.GIRO); EU = np.array([np.cos(g), np.sin(g)]); EV = np.array([np.sin(g), -np.cos(g)])
mundo = lambda u, v, z: np.array([*(EU * u + EV * v), z]); local = lambda P: (P[:, :2] @ EU, P[:, :2] @ EV)
def pino_uv(n): return (24.13 - 2.54 * (n - 1), 8.89) if n <= 20 else (-24.13 + 2.54 * (n - 21), -8.89)

def contorno_chapa(nome):
    if nome == 'gt':
        from contorno import chapa_vertices, poli
        f, ab = chapa_vertices(); q = poli(f)
        for a in ab: q = q.difference(poli(a))
        return q
    t = trimesh.load(os.path.join(PAI, 'modelos', 'chapa.stl')); t.merge_vertices(); s = t.section([0, 0, 1], [0, 0, 4]).to_2D(to_2D=np.eye(4))[0].polygons_full[0]; s = shapely.affinity.translate(s, 151.1, 16.76)
    return Polygon(s.exterior, [i for i in s.interiors if Polygon(i).area > 400])

class Fio:
    def __init__(s, nome, cor, pts, rot, preso=False): s.nome, s.cor, s.rot, s.preso = nome, cor, rot, preso; P = np.array(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(6, int(d[-1] / PASSO)); t = np.linspace(0, d[-1], n); s.P = np.stack([np.interp(t, d, P[:, k]) for k in range(3)], 1); s.fix = range(n) if preso else [0, 1, 2, n - 3, n - 2, n - 1]

def monta(nome):
    V = VOL[nome]; fios = []; pres = []
    for lado, sx in (('dir', 1), ('esq', -1)):
        m2 = lambda p, z=-R_: np.array([sx * p[0], p[1], z]); pin = PINOS[lado]; tem = lambda f: f in V['bots'] or (V['enc'] and f in 'ABP') or f == 'PA' or f.startswith('GND')
        term = {}
        for b, (x, y) in V['bots'].items(): term[b] = (np.array([sx * (x - PINO_X), y, PINO_Z]), np.array([sx * (x + PINO_X), y, PINO_Z]))      # (sinal: o de dentro, GND: o de fora)
        if V['enc']: ex, ey = V['enc']; ex *= sx; E = {'A': (ex - 2.5, ey - 6.0), 'C': (ex, ey - 6.0), 'B': (ex + 2.5, ey - 6.0), 'P': (ex - 2.5 * sx, ey + 6.0), 'G': (ex + 2.5 * sx, ey + 6.0)}; E = {k: np.array([*p, -9.9]) for k, p in E.items()}
        yc, yn = V['micro'][lado]; MC, MN = np.array([sx * 74.77, yc, V.get('micro_z', -25.3)]), np.array([sx * 74.77, yn, V.get('micro_z', -25.3)])
        # ordem de baixo para cima no chicote do centro: quem solda mais longe da entrada vai embaixo
        ordem = [f for f in ('B1 B2 GND1 A B P B3 GND2 PA B4 B5 GND3 B6'.split()) if tem(f)]; ordem = ordem if lado == 'dir' else ordem[::-1]
        def faixa(lst, i, w=3): k = lst.index(i); r, c = divmod(k, w); n = min(w, len(lst) - r * w); return (c - (n - 1) / 2) * 1.42, -R_ - r * 1.25
        def tronco(fx, fun, ini):
            W = V[fx][ini:]; lst = [f for f in FEIXE[fx] if tem(f)]; off, z = faixa(lst, fun, 2 if fx == 'meio' else 3); out = []
            for i, p in enumerate(W):
                a, b = np.array(W[max(0, i - 1)]), np.array(W[min(len(W) - 1, i + 1)]); d = (b - a) / np.linalg.norm(b - a); out.append(m2(np.array(p) + np.array([-d[1], d[0]]) * off, z))
            return out
        def chega(fun, fx):
            n = pin[fun][0]; u, v = pino_uv(n); sv = np.sign(v); k = ordem.index(fun); r, c = divmod(k, 3); vv = sv * (18.4 + 1.4 * c); z = -R_ - 1.25 * r
            u0 = {'dir': {'cima': 9, 'meio': 14, 'baixo': 18}, 'esq': {'cima': -23, 'meio': -16, 'baixo': -11}}[lado][fx]; w = [mundo(u0, vv + sv * 1.0, z)]
            if abs(u - u0) > 4: w.append(mundo(u - np.sign(u - u0) * 2.5, vv, z))
            return w + [mundo(u, sv * 17.3, -7.0), mundo(u, sv * 14.5, -10.2), mundo(u, sv * 11.5, Z_PLACA - 2.6), mundo(u, v + sv * 0.4, Z_PLACA - 1.9), mundo(u, v, Z_PLACA + 0.3)]
        def sai(t, alvo, z=-3.5):                                       # do terminal para trás, faz a curva e desce ao lado da peça
            for x, y in V['bots'].values():                             # botão: passa por trás do corpo e desce por fora da porca
                c = np.array([sx * x, y])
                if np.linalg.norm(c - t[:2]) < 6: a = np.asarray(alvo[:2]) - c; a /= np.linalg.norm(a); return [t, t + [0, 0, -1.8], np.array([*(c + a * 9.0), -16.6]), np.array([*(c + a * 12.4), -9.0]), np.array([*(c + a * 12.8), z])]
            a = np.asarray(alvo[:2]) - t[:2]; a /= np.linalg.norm(a); return [t, t + [0, 0, -1.8], t + [*(a * 3.2), -3.0], t + [*(a * 7.5), 0.5], np.array([*(t[:2] + a * 9.5), z])]
        def rod(t, fun):                                               # botão de girar: passa por trás do corpo dele antes de descer até a chapa
            k = {'A': 0, 'GND1': 1, 'B': 2}[fun]
            return [t, t + [0, 0, -1.8], np.array([t[0] - sx * 1.5, t[1] - .4 * k, -12.4 - 1.35 * k]), np.array([sx * (50.6 - .3 * k), t[1] + 1.2 + 1.5 * k, -12.0 - 1.35 * k]), np.array([sx * (47.6 - .4 * k), t[1] + 1.5 + 1.6 * k, -5.5 - 1.3 * k])]
        def fio(fun, t, fx, ini):
            tr = tronco(fx, fun, ini); s = (rod(t, fun) if V['enc'] and fun in ('A', 'B', 'GND1') else [t, t + [0, 0, -1.8], t + [0, 1.6, -2.4], t + [0, 5.4, 0.5]] if fun == 'P' else sai(t, tr[0])) if t[2] > -20 else [t, t + [0, 0, 1.8], np.array([sx * 74.4, t[1] - 3, -16]), np.array([sx * 73.8, min(t[1] - 5, V['meio'][0][1] + 6), -6])]
            gnd = fun.startswith('GND'); fios.append(Fio(f'{pin[fun][1]} (pino {pin[fun][0]})', 'preto' if gnd else COR[fun], s + tr + chega(fun, fx), f'{"GND: " + gnd_de[fun] if gnd else NOME[fun]}, {"direita" if sx > 0 else "esquerda"}'))
        gnd_de = {'GND1': 'chicote de cima', 'GND2': 'chicote do meio', 'GND3': 'chicote de baixo'}
        def salto(a, b, meio, txt): fios.append(Fio('GND, emenda', 'preto', sai(a, meio[0]) + meio + sai(b, meio[-1])[::-1], f'GND: {txt}, {"direita" if sx > 0 else "esquerda"}'))
        def trecho(fx, i, j, off): W = V[fx]; o = [] ; r = range(i, j + 1); return [m2(np.array(W[k]) + off * np.array([0, 1.0]), -R_ - 1.3) for k in r]
        ec, eb = V['entra_c'], V['entra_b']
        for b in ('B1', 'B2'): fio(b, term[b][0], 'cima', ec[b])
        if V['enc']:
            eg = V['enc_gnd'][0 if sx > 0 else 1]                       # por onde a emenda do comum contorna o botão de girar
            for k in 'ABP': fio(k, E[k], 'cima', 8 if k != 'P' else 6)
            fio('GND1', E['C'], 'cima', 8); salto(E['C'], E['G'], [np.array([ex + sx * 8.4, ey - eg[0], eg[1]]), np.array([ex + sx * 8.8, ey, -9.5]), np.array([ex + sx * 8.4, ey + 4.5, -10.5])], 'botão de girar, comum até o de apertar'); salto(E['G'], term['B2'][1], trecho('cima', 3, 5, 1.8)[::-1], 'botão de girar até o de cima, por dentro')
        else: fio('GND1', term['B2'][1], 'cima', ec['B2'])
        salto(term['B2'][1], term['B1'][1], trecho('cima', 0, 2 if nome == 'gt' else 1, V.get('gnd_cima', 1.8))[::-1], 'entre os dois botões de cima')
        fio('B3', term['B3'][0], 'meio', 0); fio('PA', MN, 'meio', 0); fio('GND2', term['B3'][1], 'meio', 0)
        fios.append(Fio('GND, emenda', 'preto', [MC, MC + [0, 0, 1.8], np.array([sx * 76.3, (MC[1] + V['bots']['B3'][1]) / 2, -17])] + sai(term['B3'][1], (sx * 78, MC[1]))[::-1][1:], f'GND: borboleta até o botão do meio, {"direita" if sx > 0 else "esquerda"}'))
        bx = [b for b in ('B4', 'B5', 'B6') if b in V['bots']]
        for b in bx: fio(b, term[b][0], 'baixo', eb[b])
        fio('GND3', term['B4'][1], 'baixo', eb['B4'])
        for a, b in zip(bx, bx[1:]):
            A_, B_ = np.array(V['bots'][a]), np.array(V['bots'][b]); d = (B_ - A_) / np.linalg.norm(B_ - A_); n_ = np.array([-d[1], d[0]]); n_ *= np.sign(n_[0]) or 1; mm_ = (A_ + B_) / 2 + n_ * 7.0; salto(term[a][1], term[b][1], [m2(mm_, -2.5)], f'{NOME[a]} até o {NOME[b][-2:]}')
        for fx, p in V['pres']: W = np.array(V[fx]); i = np.argmin(np.linalg.norm(W - p, axis=1)); a, b = W[max(0, i - 1)], W[min(len(W) - 1, i + 1)]; pres.append((np.array([sx * p[0], p[1]]), (b - a) / np.linalg.norm(b - a) * [sx, 1], 'chapa'))
        sv = -1 if sx > 0 else 1
        for u in ((-11, 11) if sx > 0 else (-11,)): pres.append((mundo(u, sv * 18.6, 0)[:2], EU.copy(), 'alça'))      # do lado esquerdo os fios acabam antes da 2ª alça
    # ───────── LEDs ─────────  + de cada LED direto no pino do par; os dois lados chegam ao mesmo pino
    for sx, tit in ((1, 'direita'), (-1, 'esquerda')):
        for b in [b for b in PAR if b in V['bots']]:
            pin_, nm, j, fx = PAR[b]; x, y = V['bots'][b]; c = np.array([sx * x, y]); u, v = pino_uv(pin_); ul = 8.8 - 1.7 * j; fita = -13.6; amg = nome == 'amg'; off = {'B1': .8 if amg else -.8, 'B2': -.8 if amg else .8, 'B3': 0, 'B4': 1.5, 'B5': 0, 'B6': -1.5}[b]
            if sx > 0:                                                  # lado direito: seis fios lado a lado por cima do processador, voltam por fora até o pino
                vj = 13.0 + 1.6 * j; volta = [mundo(u, vj - 1.0, fita), mundo(u - 1.5, vj, fita), mundo(ul + 1.5, vj, fita), mundo(ul, vj - 1.5, fita)] if j else []
                ini = [mundo(u, v, Z_PLACA + .3), mundo(u, v + .3, Z_PLACA - 1.9), mundo(u, 11.4, fita)] + volta + [mundo(ul, 3, fita), mundo(ul, -21, fita), np.array([36.0, 1.5 - (ul - 4.6) * 1.2, fita + (1.2 if b == 'B1' else 0)])]
                zc = -9.6 if b == 'B1' else -12.4; yc = {'B1': 13.8, 'B2': 12.2}.get(b, 13)
                ini += [np.array(p) + ([0, 0, 0] if fx == 'cima' else [off * .5, off, 0]) for p in {'cima': [(40.6, yc, zc)], 'meio': [(43.0, -1.0, -9.0)], 'baixo': [(41.0, -6.5, -10.5)]}[fx]]
            else:                                                       # lado esquerdo: entra por baixo, cada fio numa altura, e sobe no pino
                z = -.7 - 1.5 * {'B4': 0, 'B5': 1, 'B6': 2, 'B3': 3, 'B2': 4, 'B1': 5}[b]; zc = {'B2': -9.4, 'B1': -10.9}.get(b, z)      # alturas diferentes: aqui eles se cruzam
                ini = [mundo(u, v, Z_PLACA + .3), mundo(u, v + .3, Z_PLACA - 1.7), mundo(u, 11.7, -10.9), mundo(u, 13.0, -10.3), mundo(u, 17.0, -9.6), mundo(u, 21.5, min(z, -2.5) - .5), mundo(u, 30, z)]
                ini += [np.array([*p, zc if abs(p[1]) < 10 else z]) for p in {'cima': [(-35.5 - off, -24.5 - off), (-41.0 - off, -9), (-41.0 - off, 9)], 'meio': [(-34.5, -22.5), (-42.0, -8.0)], 'baixo': [(-37.0, -23.0 + off * 1.4)]}[fx]]
            W = [np.array(p, float) for p in V['led'][b][1 if sx < 0 and fx == 'baixo' else 0:]]; tr = []      # (à esquerda os de baixo já saem do chicote mais cedo)
            if fx == 'cima': W[0] = np.array([*W[0][:2], (-9.3 if b == 'B1' else -10.9) if sx > 0 else zc])
            if b == 'B6' and sx < 0: W[0] = np.array([*W[0][:2], -6.8])
            for i, p in enumerate(W):
                a, d = W[max(0, i - 1)][:2], W[min(len(W) - 1, i + 1)][:2]; d = (d - a) / max(np.linalg.norm(d - a), 1e-6); p2 = p[:2] + np.array([-d[1], d[0]]) * off; tr.append(np.array([sx * p2[0], p2[1], p[2] if len(p) > 2 else LED_FUNDO]))
            t0 = np.array([sx * x, y + LED_Y, PINO_Z]); a = tr[-1][:2] - c; a /= np.linalg.norm(a); l_ = np.array([-a[1], a[0]]); l_ *= np.sign(l_ @ (t0[:2] - c)) or 1; jj = l_ * 2.4
            fim = [np.array([*(c + a * 12.8 + jj), LED_FUNDO]), np.array([*(c + a * 12.2 + jj), -10.0]), np.array([*(c + a * 8.0 + jj), -20.2]), t0 + [0, 0, -3.4], t0]
            fios.append(Fio(f'{nm} (pino {pin_})', LED_COR[b], (ini + tr + fim)[::-1], f'LED + do {NOME[b]}, {tit}', True))
            a_, b_ = np.array([sx * x, y - LED_Y, PINO_Z]), np.array([sx * (x + PINO_X), y, PINO_Z])
            fios.append(Fio('GND do próprio botão', 'preto', [a_, a_ + [0, 0, -.7], (a_ + b_) / 2 + [sx * .6, -.6, -1.0], b_ + [0, 0, -.7], b_], f'LED −: {NOME[b]}, {tit}', True))
    pres.append((mundo(4.65, -17, 0)[:2], EV.copy(), 'feixe'))
    return fios, pres

def relaxa(nome, fios, pres, n=800):
    for f in fios:                                                      # o chicote sobe para passar por cima de cada base adesiva
        for p, d, t in pres:
            if t == 'chapa' and not (f.preso and np.linalg.norm(p) < 46): e = np.linalg.norm(f.P[:, :2] - p, axis=1); m = (e < 13) & (f.P[:, 2] > -9); f.P[m, 2] -= (BASE_AD + .9) * np.cos(np.clip((e[m] - 5) / 8, 0, 1) * np.pi / 2) ** 2
    V = VOL[nome]; q = contorno_chapa(nome); x0, y0, x1, y1 = q.bounds; h = 0.8; gx, gy = np.arange(x0 - 4, x1 + 4, h), np.arange(y0 - 4, y1 + 4, h); XX, YY = np.meshgrid(gx, gy, indexing='ij'); pp = shapely.points(XX.ravel(), YY.ravel())
    S = shapely.distance(q.boundary, pp); S = np.where(shapely.contains(q, pp), S, -S).reshape(XX.shape); GX, GY = np.gradient(S, h)
    X = np.vstack([f.P for f in fios]); dono = np.concatenate([[i] * len(f.P) for i, f in enumerate(fios)]); ini = np.cumsum([0] + [len(f.P) for f in fios]); fix = np.zeros(len(X), bool); X0 = X.copy(); ordem = np.concatenate([np.arange(len(f.P)) for f in fios])
    for i, f in enumerate(fios): fix[[ini[i] + k for k in f.fix]] = True
    ini_ = np.r_[True, dono[1:] != dono[:-1]]; fim_ = np.r_[dono[1:] != dono[:-1], True]; livre = ~fix
    bots = [(s * x, y) for x, y in V['bots'].values() for s in (1, -1)]; perto = np.minimum(ordem, np.concatenate([[len(f.P)] * len(f.P) for f in fios]) - ordem)
    yb0, yb1 = V['base_y']
    def empurra_circ(c, r, z0): d = X[:, :2] - c; L = np.linalg.norm(d, axis=1); m = (L < r + R_ + .1) & (X[:, 2] > z0 - R_) & livre & (perto > 4); X[m, :2] += d[m] / np.maximum(L[m], 1e-6)[:, None] * (r + R_ + .1 - L[m])[:, None]
    def empurra_caixa(cx, cy, hx, hy, z0, ex=None):
        a, b = (X[:, 0] - cx, X[:, 1] - cy) if ex is None else ex; dx, dy = hx + R_ + .1 - np.abs(a), hy + R_ + .1 - np.abs(b); m = (dx > 0) & (dy > 0) & (X[:, 2] > z0 - R_) & livre & (perto > 4); return a, b, dx, dy, m
    MOLA = {'gt': 0.018, 'amg': 0.025}[nome]                           # quanto cada fio insiste no caminho desenhado
    for it in range(n):
        fim = it > n - 340
        if not fim:
            M = np.zeros_like(X); k = livre & ~ini_ & ~fim_; j = np.flatnonzero(k); M[j] = (X[j - 1] + X[j + 1]) / 2 - X[j]; X[j] += 0.45 * M[j]; X[livre] += MOLA * (X0[livre] - X[livre])
            u, v = local(X); dentro = np.hypot(X[:, 0], X[:, 1]) < 26; m = livre & ~dentro & (perto > 9); X[m, 2] += 0.06 * (-R_ - X[m, 2])
        if fim and it % 4 == 0: j = np.flatnonzero(livre & ~ini_ & ~fim_); X[j] += .12 * ((X[j - 1] + X[j + 1]) / 2 - X[j])
        for _ in range(3 if fim else 1):
            pares = cKDTree(X).query_pairs(D * FOLGA_F, output_type='ndarray'); a, b = pares[:, 0], pares[:, 1]; m = (dono[a] != dono[b]) | (np.abs(ordem[a] - ordem[b]) > 5); a, b = a[m], b[m]; d = X[b] - X[a]
            tg = np.zeros_like(X); tg[1:-1] = X[2:] - X[:-2]; tg /= np.maximum(np.linalg.norm(tg, axis=1), 1e-6)[:, None]; cz = np.abs((tg[a] * tg[b]).sum(1)) < .8       # cruzando em ângulo: um passa por cima do outro, sempre o mesmo
            sg = np.where(dono[a] < dono[b], -1.0, 1.0); d[cz, 2] = sg[cz] * np.maximum(np.abs(d[cz, 2]), .5); L = np.linalg.norm(d, axis=1); d[L < 1e-6] = [0, 0, -1]; L = np.maximum(L, 1e-6); e = (D * FOLGA_F - L)[:, None] * d / L[:, None] * .5
            Z = np.zeros_like(X); np.add.at(Z, b, e); np.add.at(Z, a, -e); X[livre] += np.clip(Z[livre], -.5, .5)
        # peças
        for x, y in bots: empurra_circ(np.array([x, y]), BT.PORCA_CANTO / 2, -BT.PORCA_E); empurra_circ(np.array([x, y]), BT.ROSCA_D / 2, 4.0 - BT.CORPO)
        for x, y in GP.COL: empurra_circ(np.array([x, y]), GP.CANTO + .3, -60)
        for s in (1, -1):
            a, b, dx, dy, m = empurra_caixa(s * 58.95, (yb0 + yb1) / 2, 12.4, (yb1 - yb0) / 2 + .1, -60); w = m & (dx < dy); X[w, 0] += np.sign(a[w]) * dx[w]; w = m & (dx >= dy); X[w, 1] += np.sign(b[w]) * dy[w]
            if V['enc']: a, b, dx, dy, m = empurra_caixa(s * V['enc'][0], V['enc'][1], 6.0, 6.3, -6.5); w = m & (dx < dy); X[w, 0] += np.sign(a[w]) * dx[w]; w = m & (dx >= dy); X[w, 1] += np.sign(b[w]) * dy[w]
        i = np.clip(((X[:, 0] - gx[0]) / h).round().astype(int), 0, len(gx) - 1); j = np.clip(((X[:, 1] - gy[0]) / h).round().astype(int), 0, len(gy) - 1); s_ = S[i, j]; m = (s_ < 2.0) & livre & (X[:, 2] > -22); X[m, 0] += GX[i, j][m] * (2.0 - s_[m]) * .7; X[m, 1] += GY[i, j][m] * (2.0 - s_[m]) * .7
        u, v = local(X); piso = np.full(len(X), -R_); r = np.hypot(X[:, 0], X[:, 1]); piso[(np.abs(v) < GP.BASE_V + R_) & (r < GP.BASE_R + R_)] = -(GP.W0 + GP.BASE_T) - R_
        piso[(np.abs(np.abs(u) - 11) < 4 + R_) & (np.abs(np.abs(v) - 14.6) < 1.3 + R_)] = -(GP.W0 + GP.BASE_T + 5) - R_; piso[(np.abs(u) < 25.5 + R_) & (np.abs(v) < 10.5 + R_)] = Z_PLACA - R_
        for p, d, t in pres:
            if t == 'chapa': e = X[:, :2] - p; piso[(np.abs(e @ d) < 5 + R_) & (np.abs(e @ [-d[1], d[0]]) < 5 + R_)] = -BASE_AD - .9 - R_
        X[livre, 2] = np.minimum(X[livre, 2], piso[livre])
    for i, f in enumerate(fios): f.P = X[ini[i]:ini[i + 1]]
    return X, dono, ordem

def tubo(P, r=R_, k=10):
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; n = np.cross(T[0], [0, 0, 1.0]); n = n if np.linalg.norm(n) > .1 else np.cross(T[0], [1.0, 0, 0]); n /= np.linalg.norm(n); V = []; a = np.arange(k) / k * 2 * np.pi
    for p, t in zip(P, T): n = n - t * (n @ t); n /= np.linalg.norm(n); b = np.cross(t, n); V.append(p + r * (np.cos(a)[:, None] * n + np.sin(a)[:, None] * b))
    m = len(P); V = np.vstack(V + [P[:1], P[-1:]]); F = [];
    for i in range(m - 1):
        for j in range(k): j2 = (j + 1) % k; F += [(i * k + j, i * k + j2, (i + 1) * k + j2), (i * k + j, (i + 1) * k + j2, (i + 1) * k + j)]
    for j in range(k): F += [(m * k, (j + 1) % k, j), (m * k + 1, (m - 1) * k + j, (m - 1) * k + (j + 1) % k)]
    return trimesh.Trimesh(V, F, process=False)
def suave(P, passo=0.9):
    from scipy.interpolate import splprep, splev
    tck, _ = splprep(P.T, s=len(P) * 0.0015, k=3); L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); return np.stack(splev(np.linspace(0, 1, max(8, int(L / passo))), tck), 1)

def abracadeira(p, d, tipo, fios):
    """Fita da abraçadeira em volta dos fios que cruzam o plano (p, d) e, embaixo, a base adesiva (chapa) ou a alça do suporte."""
    n = np.array([-d[1], d[0]]); pts = []
    for f in fios:
        s = (f.P[:, :2] - p) @ d; t = (f.P[:, :2] - p) @ n; i = np.flatnonzero((s[:-1] * s[1:] <= 0) & (np.abs(t[:-1]) < 5.5) & (f.P[:-1, 2] < -13 if tipo == 'feixe' else f.P[:-1, 2] > -11 if tipo == 'chapa' else f.P[:-1, 2] > -9.5))
        for k in i[:1]: w = s[k] / (s[k] - s[k + 1] + 1e-12); pts.append((t[k] * (1 - w) + t[k + 1] * w, f.P[k, 2] * (1 - w) + f.P[k + 1, 2] * w))
    if len(pts) < 2: return [], len(pts)
    if tipo == 'alça': a = np.sign(-(p @ n)); pts += [(a * 3.4, -(GP.W0 + GP.BASE_T + 3.6)), (a * 3.4, -(GP.W0 + GP.BASE_T + 4.4))]
    q = shapely.MultiPoint(pts).convex_hull.buffer(R_ + .05, 12); an = q.buffer(.8, 12).difference(q); M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2] = [*n, 0], [0, 0, 1], [*d, 0]; M[:3, 3] = [*p, 0]
    if np.linalg.det(M[:3, :3]) < 0: M[:3, 2] *= -1
    import manifold3d as mf
    cs = mf.CrossSection([np.asarray(an.exterior.coords[:-1])] + [np.asarray(i.coords[:-1]) for i in an.interiors], mf.FillRule.EvenOdd); g_ = mf.Manifold.extrude(cs, 2.4).translate((0, 0, -1.2)); b = an.bounds; g_ = g_ + mf.Manifold.cube((2.4, 2.0, 3.0)).translate((b[2] - .5, (b[1] + b[3]) / 2 - 1.0, -1.5)); w = g_.to_mesh(); t = trimesh.Trimesh(np.asarray(w.vert_properties)[:, :3], np.asarray(w.tri_verts)); t.apply_transform(M); out = [('fita', t)]
    if tipo == 'chapa': c = trimesh.creation.box((10, 10, BASE_AD)); c.apply_translation((0, 0, -BASE_AD / 2)); A = np.eye(4); A[:2, 0], A[:2, 1] = n, [-n[1], n[0]]; A[:2, 3] = p; c.apply_transform(A); out.append(('base', c))
    return out, len(pts)

def main():
    ruim = 0; L = []; OUT = os.path.join(AQUI, 'modelos'); so = sys.argv[1:]
    for nome, tit in (('amg', 'AMG GT3'), ('gt', 'GT Edition')):
        if so and nome not in so: continue
        fios, pres = monta(nome); relaxa(nome, fios, pres)
        for f in fios: f.P = suave(f.P)
        X = np.vstack([f.P for f in fios]); dono = np.concatenate([[i] * len(f.P) for i, f in enumerate(fios)]); par = cKDTree(X).query_pairs(D * .8, output_type='ndarray'); par = par[dono[par[:, 0]] != dono[par[:, 1]]]; dmin = np.linalg.norm(X[par[:, 0]] - X[par[:, 1]], axis=1) if len(par) else np.array([D])
        cruz = {}; pontas = [(f.P[0], f.P[-1]) for f in fios]
        def solda(a, b):                                                # os dois pontos estão a menos de 8 mm de um terminal que os dois fios dividem
            return any(np.linalg.norm(p - r) < 1 and np.linalg.norm(X[a] - p) < 8 and np.linalg.norm(X[b] - p) < 8 for p in pontas[dono[a]] for r in pontas[dono[b]])
        for (a, b), d in zip(par, dmin):
            if solda(a, b): continue
            k = (fios[dono[a]].rot, fios[dono[b]].rot); cruz[k] = min(cruz.get(k, (9, None)), (round(float(d), 2), X[a].round(1).tolist()))
        P = GP.volante('GT Edition' if nome == 'gt' else 'AMG GT3'); P = {k: t for k, t in P.items() if not k.startswith('botão')}; raiz = os.path.join(PAI, 'gt-edition', 'modelos') if nome == 'gt' else os.path.join(PAI, 'modelos')
        for x, y in GP.COL: c = trimesh.creation.cylinder(GP.CANTO, GP.VAO, sections=6); c.apply_translation((x, y, -GP.VAO / 2)); P[f'espaçador ({x:.0f}; {y:.0f})'] = c
        P['suporte da Pico'] = trimesh.load(os.path.join(OUT, 'suporte_pico.stl')); P['placa da Pico'] = trimesh.load(os.path.join(OUT, 'pico_chips.stl'))
        for a in ( 'pico_placa', 'pico_usb'): P[a] = trimesh.load(os.path.join(os.path.join(AQUI0, 'modelos'), a + '.stl'))
        for a in ('punho_dir_tras', 'punho_esq_tras'): t = trimesh.load(os.path.join(raiz, *([] if nome == 'gt' else ['punhos']), a + '.stl')); t.apply_translation((0, 0, -2.104) if nome == 'gt' else (151.1, 16.76, -2.104)); P[a] = t
        for x, y in [(s * x, y) for x, y in VOL[nome]['bots'].values() for s in (1, -1)]: h = BT.CORPO - 4; c = trimesh.creation.cylinder(BT.ROSCA_D / 2, h, sections=40); c.apply_translation((x, y, -h / 2)); P[f'botão ({x:.0f}; {y:.0f})'] = c; c = trimesh.creation.cylinder(BT.PORCA_CANTO / 2, BT.PORCA_E, sections=40); c.apply_translation((x, y, -BT.PORCA_E / 2)); P[f'porca do botão ({x:.0f}; {y:.0f})'] = c
        for t in P.values(): t.merge_vertices()
        if VOL[nome]['enc']:
            for s in (1, -1): c = trimesh.creation.box((12, 12.5, 6.5)); c.apply_translation((s * VOL[nome]['enc'][0], VOL[nome]['enc'][1], -3.25)); P[f'botão de girar {"dir" if s > 0 else "esq"}'] = c
        PM = {k: GP.M(t) for k, t in P.items()}; bate = []
        for f in fios:
            m = GP.M(tubo(f.P)); a = m.bounding_box()
            for k, w in PM.items():
                b = w.bounding_box()
                if all(a[i] < b[i + 3] and b[i] < a[i + 3] for i in range(3)):
                    v = (m ^ w).volume()
                    if v > (.9 if k == 'pico_placa' else .4): bate.append((round(v, 1), f.rot, k))
        q = contorno_chapa(nome); fora = [f.rot for f in fios if not all(q.buffer(.2).contains(Point(p[:2])) for p in f.P if p[2] > -20)]
        ab = []; 
        for p, d, t in pres: pc, n = abracadeira(p, d, t, fios); ab += pc; ruim += n < 2; (n < 2) and L.append(f'  FALHA abraçadeira vazia em {p}')
        ruim += len(bate) + len(cruz) + len(fora); comp = sum(np.linalg.norm(np.diff(f.P, axis=0), axis=1).sum() for f in fios) / 1000
        L.append(f'{tit}: {len(fios)} fios, {comp:.1f} m no total, {sum(t == "fita" for t, _ in ab)} abraçadeiras, {sum(t == "base" for t, _ in ab)} bases adesivas; mais fundo a {-X[:, 2].min():.1f} mm da chapa')
        L.append(('  OK    ' if not bate else '  FALHA ') + 'fios × peças do volante, espaçadores e suporte: ' + ('nenhum atravessa' if not bate else ' | '.join(map(str, sorted(bate, reverse=True)[:12]))))
        L.append(('  OK    ' if not cruz else '  FALHA ') + 'fios entre si: ' + ('nenhum atravessa' if not cruz else f'{len(cruz)} pares, ' + ' | '.join(f'{d[0]:.2f} em {d[1]} {a} × {b}' for (a, b), d in sorted(cruz.items(), key=lambda z: z[1])[:10])))
        L.append(('  OK    ' if not fora else '  FALHA ') + 'dentro do contorno da chapa: ' + ('todos' if not fora else ' | '.join(fora)))
        for t in ('fita', 'base'): trimesh.util.concatenate([m for k, m in ab if k == t]).export(os.path.join(OUT, f'fios_{nome}_{t}.stl'))
        json.dump([dict(nome=f.nome, cor=f.cor, liga=f.rot, p=np.round(f.P, 2).tolist()) for f in fios], open(os.path.join(OUT, f'fios_{nome}.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    L.append('RESULTADO: ' + ('sem falhas.' if not ruim else f'{ruim} FALHA(S)')); open(os.path.join(OUT, 'conferencia_fios.txt'), 'w').write('\n'.join(L) + '\n') if not so else None; print('\n'.join(L)); return ruim
if __name__ == '__main__': sys.exit(1 if main() else 0)
