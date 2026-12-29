"""Mecanismo de borboleta da GT Edition: o MESMO do outro volante (../borboleta.py, do projeto da Turn Racing), com o pé da base 5 mm mais curto.
Aqui só se diz onde ele fica na chapa da GT e troca-se a pá 488 pela pá da foto (feita no gerar_gt.py).
Escolha do Davi em 28/12/2026: preferiu o que vem de um projeto já montado de verdade. O outro está guardado em gangorra/."""
import json, os, sys
import numpy as np, trimesh, manifold3d as mf
AQUI = os.path.dirname(os.path.abspath(__file__)); PAI = os.path.dirname(AQUI); sys.path.insert(0, PAI)
import borboleta as B
from borboleta import MIC
PASTA = '../../../modelos/borboleta/'      # STL do outro volante, visto de gt-edition/modelos/borboleta
# Alcance do dedo (29/12/2026): do punho até a pá eram 48 mm (KODAI AMR 26 a 30, Turn GT 43, Innato ≈ 40, tido como longe). Duas coisas aproximam:
PE_MENOS = 5.0                             # o pé maciço da base inferior perde isto (25,4 → 20,4) e tudo chega à chapa; mais que isso, o micro encosta no botão do meio
AJUSTE = 9.0                               # graus: regulagem que a base superior JÁ TEM (rasgo em arco, 2 × M3 × 5); 0 = toda aberta, 9 = 1° antes de tocar no micro
PE_Z = -B.CALCO_H                          # face da chapa no referencial do mecanismo
GIRAM = ('base_superior', 'ima_fixo', 'trava_m3x5_a', 'trava_m3x5_b', 'trava_porca_a', 'trava_porca_b', 'alavanca', 'ima_movel', 'pa_m3x12_a', 'pa_m3x12_b', 'pa_porca_a', 'pa_porca_b')
ENCURTA = ('base_inferior', 'calco_m4_a', 'calco_m4_b')
XC, YC = 58.838, 19.2                      # origem do mecanismo na chapa (no outro volante: altura 14,5)
M4_XY = [(0.0, -B.CALCO_DY), (0.0, B.CALCO_DY)]      # 2 × M4 × 40 na vertical, a 16 mm
U_PA, DY_PA = 43.195, 5.0                  # 2 × M3 da pá na alavanca: ao longo do braço e ± no eixo de giro

_J = json.load(open(os.path.join(PAI, 'modelos', 'borboleta', 'borboleta.json')))
_EIXO = np.array(_J['eixo']['p'], float)
R_AJ = trimesh.transformations.rotation_matrix(np.radians(AJUSTE), [0, 1, 0], _EIXO)
def ajusta(t): t.apply_transform(R_AJ); return t
def _mf(t): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
def _tm(m): g = m.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts))
def grava_pecas(out, imp):
    """Peças do outro volante na posição daqui: as que giram com a regulagem, e as que ficam mais curtas."""
    le = lambda *c: (lambda t: (t.merge_vertices(), t)[1])(trimesh.load(os.path.join(*c)))
    for k in GIRAM: ajusta(le(PAI, 'modelos', 'borboleta', k + '.stl')).export(os.path.join(out, k + '.stl'))
    for k in ENCURTA:                                                   # tira PE_MENOS do trecho reto do pé; no M4, a cabeça continua na frente da chapa (M4 × 40 → M4 × 35)
        m = _mf(le(PAI, 'modelos', 'borboleta', k + '.stl')); assert m.status() == mf.Error.NoError, k; c = PE_Z + 8
        r = m.trim_by_plane((0, 0, 1), c + PE_MENOS) + m.trim_by_plane((0, 0, -1), -c).translate((0, 0, PE_MENOS)); assert len(r.decompose()) == 1, k; _tm(r).export(os.path.join(out, k + '.stl'))
    m = _mf(le(PAI, 'imprimir', 'base_inferior.stl')).trim_by_plane((0, 0, 1), PE_MENOS).translate((0, 0, -PE_MENOS)); _tm(m).export(os.path.join(imp, 'borboleta_base_inferior_curta.stl'))

def dados():
    J = json.loads(json.dumps(_J))
    for l in ('dir', 'esq'): J['T'][l][7] = YC - 16.76; J['T'][l][11] += PE_MENOS
    for k in ('toque', 'clique', 'clique_cedo', 'clique_tarde', 'batente'): J['ang'][k] -= AJUSTE        # ângulos contados do repouso já regulado
    phi = float(np.interp(AJUSTE, *zip(*J['tabela']))); J['tabela'] = [[0.0, phi]] + [[round(a - AJUSTE, 3), p] for a, p in J['tabela'] if a > AJUSTE + 1e-6]
    for p in J['pecas']:
        k = p['arq'][:-4]
        if k in ('pa_dir', 'pa_esq'): p.update(nome=f'Pá {"direita" if k == "pa_dir" else "esquerda"} (alumínio de 3 mm, cortada, símbolo {"+" if k == "pa_dir" else "−"} vazado)', grupo='Pás GT')
        elif k == 'base_inferior': p['nome'] = 'Base inferior (impressa) — pé 5 mm mais curto que o do AMG GT3'
        elif k.startswith('calco_m4'): p['nome'] = 'Base na chapa: M4 × 35 Allen cabeça chata'
        if k not in GIRAM + ENCURTA + ('pa_dir', 'pa_esq'): p['arq'] = PASTA + p['arq']
    J['obs'] = 'Gerado por gerar_gt.py a partir do ../modelos/borboleta/borboleta.json'; return J
