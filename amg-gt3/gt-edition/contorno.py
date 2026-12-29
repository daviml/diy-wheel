"""Contornos 2D do volante AMG GT Edition: só retas e arcos. Origem no centro do cubo, X = direita, Y = cima, mm, visto pela frente.
Medidas tiradas da foto de referência (28/12/2026): 650 px de largura = 300,4 mm (largura total do volante atual, com os punhos)."""
import numpy as np
from shapely.geometry import Polygon

INSET = 4.2      # quanto a chapa recua dentro do punho (o punho abraça a borda) → chapa com 292,0 de largura, igual à atual
PASSO = 0.3      # o degrau da chapa fica 0,3 para fora da linha onde o punho termina

# ───────── ferramenta: polígono com raio em cada vértice ─────────
def filete(V):
    """V = [(x, y, r)] fechado → lista de trechos ('L', p, q) e ('A', centro, r, p, q, meio)."""
    n = len(V); P = np.array([v[:2] for v in V], float); T = []
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]; r = V[i][2]
        u, w = (a - b) / np.linalg.norm(a - b), (c - b) / np.linalg.norm(c - b)
        ang = np.arccos(np.clip(u @ w, -1, 1))
        if r <= 0 or abs(ang - np.pi) < 1e-6: T.append((b, b, None)); continue
        t = r / np.tan(ang / 2); bis = (u + w) / np.linalg.norm(u + w); cen = b + bis * r / np.sin(ang / 2)
        T.append((b + u * t, b + w * t, (cen, r, cen - bis * r)))
    S = []
    for i in range(n):
        e, s, arco = T[i]
        if arco: S.append(('A', arco[0], arco[1], e, s, arco[2]))
        prox = T[(i + 1) % n][0]; d = P[(i + 1) % n] - P[i]
        assert (prox - s) @ d > -1e-6, f'raio grande demais entre {V[i]} e {V[(i + 1) % n]}: faltam {-(prox - s) @ d / np.linalg.norm(d):.2f} mm'
        if np.linalg.norm(prox - s) > 1e-6: S.append(('L', s, prox))
    return S

def amostra(S, passo=0.25):
    pts = []
    for s in S:
        if s[0] == 'L': pts.append(s[1])
        else:
            _, c, r, p, q, _m = s; a0 = np.arctan2(*(p - c)[::-1]); a1 = np.arctan2(*(q - c)[::-1]); d = (a1 - a0 + np.pi) % (2 * np.pi) - np.pi
            n = max(4, int(abs(d) * r / passo)); pts += [c + r * np.array([np.cos(a0 + d * k / n), np.sin(a0 + d * k / n)]) for k in range(n)]
    return Polygon(np.array(pts))

def poli(V, passo=0.25): return amostra(filete(V), passo)
def esp(V): return [(-x, y, r) for x, y, r in V[::-1]]            # espelha para a esquerda (mantém o sentido)

class Reta:
    def __init__(s, p, q, off=0.0):
        """Reta por p e q, deslocada off para a ESQUERDA de quem vai de p para q."""
        p, q = np.array(p[:2], float), np.array(q[:2], float); s.d = (q - p) / np.linalg.norm(q - p); s.n = np.array([-s.d[1], s.d[0]]); s.p = p + s.n * off
    def x(s, o):
        M = np.array([s.d, -o.d]).T; t = np.linalg.solve(M, o.p - s.p); return s.p + s.d * t[0]
def por_retas(R, raios, fechado=True):
    """Vértice i = reta i × reta i+1, com raio raios[i]."""
    n = len(R) if fechado else len(R) - 1
    return [(*R[i].x(R[(i + 1) % len(R)]), raios[i]) for i in range(n)]

# ───────── linhas onde o punho termina (corte reto, como na foto) ─────────
CORTE_CIMA = ((118.0, 49.0), (139.4, 54.7))     # punho fica abaixo
CORTE_MEIO = ((94.3, 2.8), (100.5, 22.0))       # punho fica à direita
CORTE_BAIXO = ((108.0, -75.0), (102.0, -60.0))  # punho fica à direita

# ───────── silhueta (punho + chapa aparente), metade direita, de cima para baixo (horário) ─────────
SIL = [(35.5, 44.4, 14), (77.5, 72.3, 12), (130.0, 79.0, 15), (142.3, 51.0, 60), (150.2, 12.0, 90), (150.2, -24.0, 90), (145.0, -53.0, 40), (134.0, -77.4, 20), (80.0, -76.5, 9), (35.5, -44.4, 18)]
# aberturas (sentido horário), já no tamanho que a mão encontra
AB1 = [(76.5, 44.2, 5), (118.1, 57.0, 5), (118.1, 23.3, 11), (81.5, 24.9, 4), (74.6, 32.5, 10)]
AB2 = [(72.0, -7.3, 3.5), (93.5, 0.6, 14), (121.7, -9.0, 14), (120.8, -52.4, 14), (96.5, -60.9, 3.5), (70.6, -12.2, 4)]

# 29/12/2026: braço do meio 3 mm mais largo em cima e 2 embaixo, para o furo de 16,3 do botão (a tensão calculada volta à do furo de 12,3)
MEIO_BAIXO = (96.5, 1.7)      # borda de baixo do braço do meio na chapa: reta de AB2[0] até aqui

def silhueta(): return poli(SIL + esp(SIL))
def punho_2d(ext=0.0):
    """Região do punho direito; ext > 0 avança para dentro da chapa além dos cortes (usado para o punho terminar em face reta)."""
    q = silhueta().difference(poli(AB1)).difference(poli(AB2))
    for (a, b) in (CORTE_CIMA, CORTE_MEIO, CORTE_BAIXO):
        r = Reta(a, b, ext); G = 400                                # lado do punho = à direita de a → b
        q = q.intersection(Polygon([r.p - r.d * G, r.p + r.d * G, r.p + r.d * G - r.n * G, r.p - r.d * G - r.n * G]))
    return q if q.geom_type == 'Polygon' else max(q.geoms, key=lambda g: g.area)

def chapa_vertices():
    """Contorno de fora e as duas aberturas da direita da chapa (o resto é espelho)."""
    s = SIL; cC, cM, cB = (Reta(*c, PASSO) for c in (CORTE_CIMA, CORTE_MEIO, CORTE_BAIXO)); I = -INSET
    # indo no sentido horário, a esquerda é o lado de fora: deslocamento negativo = para dentro
    R = [Reta((0, 44.4), s[0]), Reta(s[0], s[1]), Reta(s[1], s[2]), Reta(s[2], s[3]), cC, Reta(s[2], s[3], I), Reta(s[3], s[4], I), Reta(s[4], s[5], I),
         Reta(s[5], s[6], I), Reta(s[6], s[7], I), Reta(s[7], s[8], I), cB, Reta(s[7], s[8]), Reta(s[8], s[9]), Reta(s[9], (0, -44.4))]
    fora = por_retas(R, [14, 12, 15, 1.0, 2.0, 22, 80, 80, 40, 13, 2.0, 1.0, 9, 18], fechado=False)
    # nas aberturas (também no sentido horário) a chapa fica à esquerda: deslocamento positivo = abertura maior
    a = AB1; A1 = [Reta(a[0], a[1]), Reta(a[1], a[2]), cC, Reta(a[1], a[2], INSET), Reta(a[2], a[3], INSET), cM, Reta(a[2], a[3]), Reta(a[3], a[4]), Reta(a[4], a[0])]
    v1 = por_retas(A1, [4.6, 1.0, 1.5, 14, 1.5, 1.0, 4, 10, 5])
    b = AB2; b0 = MEIO_BAIXO
    A2 = [Reta(b[0], b0), cM, Reta(b[1], b[2], INSET), Reta(b[2], b[3], INSET), Reta(b[3], b[4], INSET), cB, Reta(b[3], b[4]), Reta(b[4], b[5]), Reta(b[5], b[0])]
    v2 = por_retas(A2, [1.0, 1.5, 17, 17, 1.5, 1.0, 3.0, 4, 3.5])
    return fora + esp(fora), [v1, v2, esp(v1), esp(v2)]
