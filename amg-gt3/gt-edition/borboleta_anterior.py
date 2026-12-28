"""Mecanismo de borboleta da GT Edition: o MESMO do outro volante (../borboleta.py, do projeto da Turn Racing), sem mudar nenhuma peça.
Aqui só se diz onde ele fica na chapa da GT e troca-se a pá 488 pela pá da foto (feita no gerar_gt.py).
Escolha do Davi em 28/12/2026: preferiu o que vem de um projeto já montado de verdade. O outro está guardado em gangorra/."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); PAI = os.path.dirname(AQUI); sys.path.insert(0, PAI)
import borboleta as B
from borboleta import MIC
PASTA = '../../../modelos/borboleta/'      # STL do outro volante, visto de gt-edition/modelos/borboleta
XC, YC = 58.838, 19.2                      # origem do mecanismo na chapa (no outro volante: altura 14,5)
M4_XY = [(0.0, -B.CALCO_DY), (0.0, B.CALCO_DY)]      # 2 × M4 × 40 na vertical, a 16 mm
U_PA, DY_PA = 43.195, 5.0                  # 2 × M3 da pá na alavanca: ao longo do braço e ± no eixo de giro

def dados():
    J = json.load(open(os.path.join(PAI, 'modelos', 'borboleta', 'borboleta.json')))
    for l in ('dir', 'esq'): J['T'][l][7] = YC - 16.76
    for p in J['pecas']:
        if p['arq'] in ('pa_dir.stl', 'pa_esq.stl'): p.update(nome=f'Pá {"direita" if "dir" in p["arq"] else "esquerda"} (alumínio de 3 mm, cortada; as duas são iguais)', grupo='Pás GT')
        else: p['arq'] = PASTA + p['arq']
    J['obs'] = 'Gerado por gerar_gt.py a partir do ../modelos/borboleta/borboleta.json'; return J
