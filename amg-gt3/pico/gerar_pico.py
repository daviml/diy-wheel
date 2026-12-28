"""Suporte da Raspberry Pi Pico para os volantes AMG (o mesmo nos dois), sem cubo: no centro, atrás da chapa, entre os 6 espaçadores M5.
Rode:  ~/.venvs/cad/bin/python amg-gt3/pico/gerar_pico.py     (gera e confere, uns 30 s)

Peça: u = ao longo da Pico (USB em +u), v = de lado, w = para trás da chapa (w = 0 na face da peça que vai na fita).
Volante: centro do volante, X = direita, Y = cima, Z = para o piloto, Z = 0 na face de trás da chapa."""
import json, os, sys
import numpy as np, trimesh, manifold3d as mf
from build123d import Axis, Box, Circle, Cylinder, Pos, Rot, RectangleRounded, chamfer, extrude, export_step, export_stl
AQUI = os.path.dirname(os.path.abspath(__file__)); PAI = os.path.dirname(AQUI); MOD, IMP = os.path.join(AQUI, 'modelos'), os.path.join(AQUI, 'imprimir')
for d in (MOD, IMP): os.makedirs(d, exist_ok=True)

# ───────── decisões (mude aqui) ─────────
CIRCULO = 70.0                 # círculo dos parafusos do motor, medido pelo Davi em 28/12/2026; em 64 a Pico não passa entre os espaçadores
CANTO = 8 / np.sqrt(3)         # espaçador sextavado de 8 mm entre faces: raio até o canto
GIRO = -60.0                   # para onde aponta o USB (0 = direita, −90 = baixo): −60 passa no meio de dois espaçadores, para baixo e à direita
FITA = 1.1                     # fita dupla-face de espuma acrílica (VHB)
BASE_T, BASE_R, BASE_V, FOLGA = 2.0, 33.5, 16.5, 0.6            # base: espessura, raio, meia largura; folga até o espaçador
PICO = dict(c=51.0, l=21.0, t=1.0, fc=47.0, fl=11.4)            # ficha da Raspberry Pi Pico: placa e furos (medida do Davi, na régua: 52 × 20)
TORRE_H, TORRE_D, FURO = 5.0, 4.2, 1.7                         # torres: 5 mm de vão embaixo da placa para a solda; furo para parafuso M2 × 5 autoatarraxante
VAO = 50.0; IMA = 9.0          # espaçador M5 de 50 mm, direto no disco do encoder; altura do suporte do ímã sobre o disco

COL = [(CIRCULO / 2 * np.cos(np.radians(90 + 60 * k)), CIRCULO / 2 * np.sin(np.radians(90 + 60 * k))) for k in range(6)]
g = np.radians(GIRO); R = np.array([[np.cos(g), np.sin(g), 0], [np.sin(g), -np.cos(g), 0], [0, 0, -1.0]])     # (u, v, w) → volante
W0 = FITA
def no_volante(s): return Rot(0, 0, GIRO) * (Rot(180, 0, 0) * (Pos(0, 0, W0) * s))
caixa = lambda u0, u1, v0, v1, w0, w1: Pos((u0 + u1) / 2, (v0 + v1) / 2, (w0 + w1) / 2) * Box(u1 - u0, v1 - v0, w1 - w0)
cil = lambda d, u, v, w0, w1: Pos(u, v, (w0 + w1) / 2) * Cylinder(d / 2, w1 - w0)

def suporte():
    s = extrude(Circle(BASE_R) & RectangleRounded(2 * BASE_R + 4, 2 * BASE_V, 3), BASE_T)
    for x, y in COL:                                                        # encaixes: 4 dos 6 espaçadores mordem os cantos da base
        u, v = (R.T @ np.array([x, y, 0]))[:2]; s -= cil(2 * (CANTO + FOLGA), u, v, -1, 20)
    s = chamfer(s.faces().sort_by(Axis.Z)[-1].edges(), 0.4)
    for u in (-1, 1):
        for v in (-1, 1): s += cil(TORRE_D, u * PICO['fc'] / 2, v * PICO['fl'] / 2, BASE_T - 0.1, BASE_T + TORRE_H) + cil(TORRE_D + 1.6, u * PICO['fc'] / 2, v * PICO['fl'] / 2, BASE_T - 0.1, BASE_T + 1.2)
    for u in (-1, 1):
        for v in (-1, 1): s -= cil(FURO, u * PICO['fc'] / 2, v * PICO['fl'] / 2, 0.8, 30)
    for u in (-11, 11):                                                     # 4 alças para prender os fios com abraçadeira
        for v in (-1, 1): s += caixa(u - 4, u + 4, v * 14.6 - 1.3, v * 14.6 + 1.3, BASE_T - 0.1, BASE_T + 5) - caixa(u - 2, u + 2, v * 14.6 - 3, v * 14.6 + 3, BASE_T, BASE_T + 3)
    ss = s.solids(); assert len(ss) == 1 and ss[0].is_valid; return ss[0]

def pico():
    z = BASE_T + TORRE_H; c, l, t = PICO['c'] / 2, PICO['l'] / 2, PICO['t']; placa = caixa(-c, c, -l, l, z, z + t)
    for u in (-1, 1):
        for v in (-1, 1): placa -= cil(2.1, u * PICO['fc'] / 2, v * PICO['fl'] / 2, 0, 30)
    paraf = None
    for u in (-1, 1):
        for v in (-1, 1): q = cil(3.6, u * PICO['fc'] / 2, v * PICO['fl'] / 2, z + t, z + t + 1.3) + cil(1.6, u * PICO['fc'] / 2, v * PICO['fl'] / 2, z + t - 5, z + t + .1); paraf = q if paraf is None else paraf + q
    chips = caixa(-3.5, 3.5, -3.5, 3.5, z + t, z + t + .9) + caixa(9, 13, -7, -2.5, z + t, z + t + 1.8) + caixa(5.5, 8.5, 1.5, 7, z + t, z + t + .8)
    pinos = None
    for i in range(20):
        for v in (-1, 1): q = cil(1.7, -24.13 + 2.54 * i, v * 8.89, z - 1.2, z + t + .5); pinos = q if pinos is None else pinos + q
    return dict(pico_placa=placa, pico_chips=chips, pico_soldas=pinos, pico_usb=caixa(c - 5, c + 1.3, -4, 4, z + t, z + t + 2.7), pico_plugue=caixa(c + 1.3, c + 21, -5.5, 5.5, z + t + 1.35 - 4, z + t + 1.35 + 4) + Pos(c + 26, 0, z + t + 1.35) * Rot(0, 90, 0) * Cylinder(2.1, 10), pico_parafusos=paraf)

def malha(s, arq): export_stl(s, arq, tolerance=0.01, angular_tolerance=0.15); t = trimesh.load(arq); t.merge_vertices(); return t
def M(t):
    m = mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
    return m if m.status() == mf.Error.NoError and m.volume() > 0 else M(t.convex_hull)
def volante(nome):
    """Peças do volante (menos chapa, cubo e parafusos do cubo) no referencial daqui."""
    G = nome == 'GT Edition'; raiz = os.path.join(PAI, 'gt-edition', 'modelos') if G else os.path.join(PAI, 'modelos'); P = {}; C = np.array([151.10, 16.76, -2.104])
    J = json.load(open(os.path.join(raiz, 'borboleta', 'borboleta.json')))
    for lado in ('dir', 'esq'):
        T = np.array(J['T'][lado], float).reshape(4, 4)
        for p in J['pecas']:
            if p['lado'] in ('ambos', lado) and 'fio' not in p['arq']: t = trimesh.load(os.path.join(raiz, 'borboleta', p['arq'])); t.merge_vertices(); t.apply_transform(T); t.apply_translation(C); P[os.path.basename(p['arq']) + ' ' + lado] = t
    if G: bots = [(p['pos'][0], p['pos'][1]) for p in json.load(open(os.path.join(raiz, 'gt.json')))['pecas'] if p['arq'] in ('autor_botao_corpo.stl', 'encoder_corpo.stl')]
    else: bots = [(f['x'], f['y']) for f in json.load(open(os.path.join(raiz, 'chapa.json')))['furos'] if f['tipo'] == 'botao']
    for x, y in bots: t = trimesh.creation.cylinder(8.75, 20, sections=48); t.apply_translation((x, y, -10)); P[f'botão ({x:.0f}; {y:.0f})'] = t      # espaço do botão, Ø17,5 × 20
    return P

def main():
    L, F = [], []
    def ok(c, t): L.append(('  OK    ' if c else '  FALHA ') + t); F.extend([] if c else [t])
    mm = lambda x: f'{x:.2f}'.replace('.', ',')
    s = suporte(); imp = malha(s, os.path.join(IMP, 'suporte_pico.stl')); export_step(s, os.path.join(IMP, 'suporte_pico.step'))
    V = {'suporte_pico': malha(no_volante(s), os.path.join(MOD, 'suporte_pico.stl'))}
    for k, p in pico().items(): V[k] = malha(no_volante(p), os.path.join(MOD, k + '.stl'))
    fita = extrude(RectangleRounded(44, 19, 2), FITA); V['fita'] = malha(no_volante(Pos(0, 0, -FITA) * fita), os.path.join(MOD, 'fita.stl'))
    L.append('SUPORTE DA PICO'); e = imp.extents; ok(imp.is_watertight and abs(imp.bounds[0, 2]) < 1e-3, f'suporte_pico.stl: {mm(e[0])} × {mm(e[1])} × {mm(e[2])} mm, {imp.volume/1000:.1f} cm³, fechado, apoiado na mesa, sem suporte de impressão')
    m = {k: M(t) for k, t in V.items()}; conj = {k: v for k, v in m.items() if k != 'fita'}
    col = {f'espaçador {i+1}': mf.Manifold.cylinder(VAO, CANTO, CANTO, 6).translate((x, y, -VAO)) for i, (x, y) in enumerate(COL)}
    gs = min((conj['suporte_pico'].min_gap(c, 9), k) for k, c in col.items()); ok(0.3 <= gs[0] <= 1.0, f'suporte × espaçadores: {mm(gs[0])} de folga (encaixa sem girar)')
    gp = min((conj[p].min_gap(c, 20), p, k) for k, c in col.items() for p in conj if p != 'suporte_pico'); ok(gp[0] > 2, f'Pico, parafusos e plugue × espaçadores: {mm(gp[0])} ({gp[1]} × {gp[2]})')
    for a, b in (('pico_placa', 'suporte_pico'), ('pico_soldas', 'suporte_pico'), ('pico_plugue', 'suporte_pico')): v = (m[a] ^ m[b]).volume(); d = m[a].min_gap(m[b], 9); ok(v < 0.05, f'{a} × suporte: ' + (f'volume comum {v:.2f} mm³' if v >= .05 else f'não se cruzam ({mm(d)})'))
    fundo = max(-t.bounds[0, 2] for k, t in V.items() if k != 'pico_plugue'); ok(VAO - IMA - fundo > 10, f'atrás da Pico: a peça mais funda fica a {mm(fundo)} da chapa e o suporte do ímã começa a {mm(VAO - IMA)}: sobram {mm(VAO - IMA - fundo)} (só com as 4 porcas de hoje, 12 mm, não cabe)')
    for nome in ('AMG GT3', 'GT Edition'):
        r = (99, '', '')
        for k, t in volante(nome).items():
            q = M(t)
            for a, b in conj.items(): r = min(r, (b.min_gap(q, r[0]), a, k))
        ok(r[0] > 5, f'{nome}: peça do volante mais perto da Pico a {mm(r[0])} ({r[1]} × {r[2]})')
    ok(True, f'plugue do USB vai até {mm(np.hypot(*V["pico_plugue"].vertices[:, :2].T).max())} do centro, para baixo e à direita (visto pelo piloto)')
    L.append('RESULTADO: ' + ('sem falhas.' if not F else f'{len(F)} FALHA(S)')); open(os.path.join(MOD, 'conferencia_pico.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); return len(F)
if __name__ == '__main__': sys.exit(1 if main() else 0)
