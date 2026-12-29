"""Botão de metal de 16 mm, cabeça alta, momentâneo, com anel de LED: um desenho só para os dois volantes (AMG GT3 e GT Edition).
Medidas do desenho do vendedor (29/12/2026), quadro "16MM · HIGH HEAD · SELF-RESET · With lights":
Pten, https://pt.aliexpress.com/item/1005007168217107.html (preto oxidado). O catálogo da RJS (RJSX02-16, high head, ring) dá a mesma aba, rosca e porca,
mas é o modelo 1NO1NC, com 36 mm atrás da aba: NÃO serve aqui. Comprar o de um contato só (1NO).
z = 0 é a face da FRENTE da chapa (onde a aba apoia); + para o piloto."""
import numpy as np, manifold3d as mf
FURO = 16.3                    # furo na chapa (rosca M16 × 1)
ABA_D, ABA_H = 17.8, 1.6       # aba; 1,6 é a do modelo de cabeça plana do mesmo corpo
ALTURA = 3.4                   # do apoio da aba ao topo da tampa
ANEL_D, ANEL_L = 11.8, 1.35    # anel de luz: diâmetro de fora e largura → tampa de 9,1
TAMPA_D = ANEL_D - 2 * ANEL_L
ROSCA_D = 16.0
CORPO = 17.0                   # fim da rosca/corpo atrás da aba (medido na escala do desenho; A CONFERIR na peça)
FUNDO = 21.0                   # ponta dos pinos atrás da aba (cotado)
PORCA_CANTO, PORCA_E = 21.8, 3.0   # porca sextavada: de canto a canto (cotado; ≈ 18,9 entre faces) e espessura (A CONFERIR)
PINO_NO, PINO_LED = 9.3, 8.5   # distância entre os 2 pinos do contato e entre os 2 do LED (a 90°)
ORING = 0.0                    # montar sem o anel de borracha da frente

def cil(d, z0, z1, x=0, y=0, d2=None, n=96): return mf.Manifold.cylinder(z1 - z0, d / 2, (d2 or d) / 2, n).translate((x, y, z0))
def pecas(esp=4.0):
    """Sólidos com z = 0 na frente da chapa: corpo (aba, rosca), anel (luz), tampa, porca, pinos."""
    corpo = cil(ABA_D, 0, ABA_H - .5) + cil(ABA_D, ABA_H - .5, ABA_H, d2=ABA_D - 1.0) - cil(ANEL_D + .2, .4, 9)
    corpo = corpo + cil(ROSCA_D - .15, -CORPO + .8, .5) + cil(ROSCA_D - 1.6, -CORPO, -CORPO + .8, d2=ROSCA_D - .15)
    for z in np.arange(-CORPO + 1.6, -esp - PORCA_E - .3, 1.0): corpo = corpo - (cil(18, z, z + .45) - cil(ROSCA_D - .9, z - 1, z + 2))        # filetes, só visual
    anel = cil(ANEL_D, .51, ABA_H + .25) - cil(TAMPA_D + .1, 0, 9)
    tampa = cil(TAMPA_D, .51, ALTURA - .4) + cil(TAMPA_D, ALTURA - .4, ALTURA, d2=TAMPA_D - .8)
    porca = mf.Manifold.cylinder(PORCA_E, PORCA_CANTO / 2, PORCA_CANTO / 2, 6).translate((0, 0, -esp - PORCA_E)) - cil(ROSCA_D - .1, -esp - PORCA_E - 1, -esp + 1)
    pinos = mf.Manifold()
    for s in (1, -1):
        pinos = pinos + mf.Manifold.cube((.6, 2.4, FUNDO - CORPO), True).translate((s * PINO_NO / 2, 0, -(FUNDO + CORPO) / 2)) + mf.Manifold.cube((2.0, .6, FUNDO - CORPO), True).translate((0, s * PINO_LED / 2, -(FUNDO + CORPO) / 2))
    return dict(corpo=corpo, anel=anel, tampa=tampa, porca=porca, pinos=pinos)
def espaco(esp=4.0, fio=4.0):
    """Volume que o botão ocupa em qualquer giro: porca de canto, corpo, pinos e fio soldado."""
    return dict(aba=cil(ABA_D, 0, ALTURA), porca=cil(PORCA_CANTO, -esp - PORCA_E, -esp), corpo=cil(ROSCA_D, -CORPO, -esp), pinos=cil(PINO_NO + 2, -FUNDO - fio, -CORPO))
# peça, nome, material no visor e quanto sai na vista explodida
VISOR = [('corpo', 'Botão de 16 mm, cabeça alta — corpo M16 × 1 (furo Ø16,3)', 'botao', 95), ('anel', 'Botão de 16 mm — anel de LED', 'led', 115), ('tampa', 'Botão de 16 mm — tampa', 'botao', 135),
         ('porca', 'Botão de 16 mm — porca M16 (≈ 19 entre faces)', 'aco', -40), ('pinos', 'Botão de 16 mm — 2 pinos do contato (dourados, 9,3) e 2 do LED (8,5)', 'latao', 95)]
# cor do LED de cada par, de cima para baixo (pedido do Davi, 29/12/2026: 3 cores, 4 botões de cada, as mais visíveis). O AMG GT3 usa as 5 primeiras.
LED_CORES = ['verde', 'verde', 'azul', 'azul', 'vermelho', 'vermelho']
def led_cor(y, ys): return LED_CORES[sorted({round(v, 2) for v in ys}, reverse=True).index(round(y, 2))]
