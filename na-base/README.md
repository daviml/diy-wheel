# Volantes na base (28/12/2026)

3D único com a base do Davi (motor de hoverboard Ø136, disco e ímã do encoder, caixa, grampos e mesa) e três volantes no clique:
**Lotse**, **AMG GT3** e **AMG GT Edition**. Rodar `python3 na-base/server.py` e abrir http://localhost:8769/na-base/ (`#lotse`, `#amg`, `#gt`).

- **O que separa o volante do motor:** porcas M5 (1 a 20 em cada parafuso; hoje o Lotse usa 4), porcas + espaçador de 25, ou **espaçador de 50 com rosca
  passante, sem porcas: o escolhido para os AMG** (28/12/2026; entrou no lugar do cubo do Vectra).
- **Parafuso do motor:** M5 × 50 no total, cabeça dentro do motor; descontando o disco (11) e a tampa (3 a 5, a medir) saem 34 a 36 mm. O 3D
  avisa quando ele não alcança. Só com porcas ele chega a uns 29 mm de vão, e os AMG precisam de 46: não serve. O espaçador de 50 só serve se a rosca for passante: o parafuso entra 36 mm nele.
- **Batida:** cada peça do volante é comparada com o motor, faixa a faixa de raio (1 mm), com pontos a cada ~3 mm da malha. O que bate fica
  vermelho. "Mínimo com folga" deixa 3 mm. O motor gira junto com o volante; a caixa e os grampos ficam parados e a folga
  até eles vale para a volta inteira. Borboletas em repouso, que é a posição mais funda.
- **Pico:** no centro, atrás da chapa, com o suporte de `../amg-gt3/pico/`. Aparece nos dois AMG.
- **Como abre:** o Lotse com as 4 porcas de hoje; os AMG com os 6 espaçadores de 50. Os furos das chapas dos AMG já estão em Ø70.

**Altura das porcas (28/12/2026):** o Davi comparou e o vão real com 4 porcas é o que o 3D mostrava com 3 de 4 mm: **12 mm, ou 3 mm cada**. É o
valor com que o 3D abre; no campo "4 porcas juntas medem" dá para pôr a medida do paquímetro.

| Volante | 4 porcas (12 mm) | Só porcas | 8 porcas + espaçador 25 (49 mm) | Espaçador 50 |
|---|---|---|---|---|
| Lotse | passa a 1 mm da peça do ímã | 4 bastam | passa | passa |
| AMG GT3 e GT Edition | borboletas entram 31 mm | parafuso curto | passa a 6 mm | **passa a 7 mm** |

O que importa é a **pilha de 24 a 26 mm** antes do espaçador: 8 porcas de 3, 6 de 4 ou 1 espaçador liso (sem rosca, furo 5) de 25 mm, que é mais
simples. Assim o parafuso entra 10 a 12 mm no espaçador roscado.

Os AMG são lidos direto de `../amg-gt3/` (`volantes.js`). A base e o Lotse vêm do 3D do `diy-dd`, copiados para `modelos/` pelo
`exportar.py`; rodar de novo só se a base mudar.

**Medido (28/12/2026):** parafusos do motor em círculo de 70 mm. **A medir:** altura das 4 porcas, quanto o parafuso sai do disco.
