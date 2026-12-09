import sys, os, trimesh, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D = sys.argv[1]
cores = {'base_inferior':'tab:blue','base_superior':'tab:green','alavanca':'tab:red','micro_corpo':'k','micro_alavanca':'m',
         'micro_m2x10_a':'gray','micro_m2x10_b':'gray','micro_porca_a':'darkorange','micro_porca_b':'darkorange',
         'calco_m4_a':'c','calco_m4_b':'c','calco_porca_a':'purple','calco_porca_b':'purple','ima_fixo':'gold','ima_movel':'gold'}
T = {k: trimesh.load(os.path.join(D, k + '.stl')) for k in cores}
def corte(ax, org, n, ia, ib, tit, xl, yl):
    for k, c in cores.items():
        s = T[k].section(plane_origin=org, plane_normal=n)
        if s is None: continue
        for e in s.entities:
            p = s.vertices[e.points]; ax.plot(p[:, ia], p[:, ib], c, lw=1.0)
    ax.set_aspect('equal'); ax.set_title(tit, fontsize=9); ax.grid(alpha=.3); ax.set_xlim(*xl); ax.set_ylim(*yl)
fig, A = plt.subplots(2, 2, figsize=(16, 14))
corte(A[0,0], (0,0,5.0), (0,0,1), 0, 1, 'Planta, corte em Z = 5: os 2 M4 da chapa na vertical (Y ±8) e as porcas M2 por DENTRO da parede', (-14, 22), (-18, 18))
corte(A[0,1], (0,2.0,0), (0,1,0), 0, 2, 'Corte em Y = +2 (furo de regulagem): M2 por fora → micro → parede → porca por dentro', (-14, 34), (-30, 36))
corte(A[1,0], (0,0,0), (1,0,0), 1, 2, 'Corte em X = 0: M4 cabeça chata pela frente da chapa → pé da base (peça única) → porca travante no piso', (-20, 20), (-32, 36))
corte(A[1,1], (9.6,0,0), (1,0,0), 1, 2, 'Corte em X = 9,6 (dentro da parede): sextavado da báscula e canal do rasgo, com o rebaixo de entrada', (-18, 18), (-4, 24))
fig.suptitle('azul base inferior com o pé até a chapa (peça única) · verde base superior · vermelho alavanca · preto micro SS-5GL · cinza M2 · laranja porcas M2 · ciano M4 da chapa · roxo porcas M4', fontsize=10)
plt.tight_layout(); plt.savefig(os.path.join(D, 'corte.png'), dpi=75)
