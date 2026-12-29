# AMG GT Edition (28/12/2026)

Segunda versão do volante AMG, no desenho das fotos de referência (frente e traseira). **Não substitui** a versão atual
(`amg-gt3/`), que segue intacta. No visor (`amg-gt3/visor/server.py`, porta 8768) é a aba **GT Edition** (`#gt`).

Escolhas do Davi: visual limpo, sem logo, texto ou adesivo; chapa e pás em alumínio natural; 12 botões pretos iguais aos do
outro volante, direto na chapa (os 2 de girar saíram em 29/12/2026: caros para dois; o lugar ficou vazio), **sem nenhuma peça impressa em volta**; corpo das borboletas preto; os 6 parafusos do motor à vista.

| | AMG GT3 atual | GT Edition |
|---|---|---|
| Chapa | alumínio 4 mm, 292 × 158 mm, ≈ 255 g | alumínio 4 mm, 292 × 155 mm, ≈ 269 g, só retas e arcos |
| Largura com punhos | 300,4 mm | 300,4 mm |
| Punhos | do autor | novos, 32,4 mm, sem parafuso à vista (M4 por trás em insertos) |
| Botões | 10 × 16 mm | 12 × 16 mm |
| Borboletas | mecanismo da Turn Racing adaptado | o mesmo, 5 mm mais alto na chapa; pá nova e base inferior 5 mm mais curta |
| Fixação no motor | 6 espaçadores M5 × 50 com rosca passante (o cubo do Vectra saiu) | os mesmos, com 6 × M5 × 12 e furos em Ø70 |

## Arquivos

- `contorno.py`: desenho 2D da chapa e dos punhos. `borboleta_anterior.py`: onde o mecanismo do outro volante entra nesta chapa.
  `gerar_gt.py`: chapa, punhos, pás e lista do visor. `conferir_gt.py`: furos, interferências, folgas e curso →
  `modelos/conferencia_gt.txt`. Rodar `gerar_gt.py` e depois `conferir_gt.py`.
- `cortar/`: `chapa_gt_4mm.dxf` (e `.step`) e `pa_gt_3mm_direita_mais.dxf` + `pa_gt_3mm_esquerda_menos.dxf` (cortar 1 de
  cada, alumínio de 3 mm). Pá de 29/12/2026: cheia, só retas, 31,5 × 82,4 mm, com o + ou o − vazado, como no BMW M4 GT3, à vista do piloto pela
  abertura de cima. O escareado dos 2 M3 é na face de trás e não está no DXF. A folha arredondada volta com `PA_DESENHO = 'foto'`.
- **Alcance do dedo (29/12/2026):** a pá ficava a 48 mm do punho, longe (KODAI AMR 26 a 30, Turn GT 43, Innato ≈ 40). O pé da base inferior perdeu 5 mm e
  a base superior aparece no 3D regulada a 9° (rasgo que ela já tinha; `PE_MENOS` e `AJUSTE` em `borboleta_anterior.py`): 32 mm em repouso, 26 no
  clique, 23,5 no batente, e o curso até o clique cai de ≈ 17 para 6 mm. Toda aberta, a regulagem deixa 43 mm. Mais curto que isso, o micro encosta no
  botão do meio (hoje sobram 1,6 mm até os pinos com fio). Base na chapa: 4 × **M4 × 35**. Testar na mão antes de cortar o alumínio.
- `imprimir/`: 4 metades de punho, já em Z = 0. As borboletas saem dos arquivos do outro volante, em `../imprimir/`:
  `base_superior` × 2 e `alavanca` × 2, em preto; **a base inferior é a daqui**, `borboleta_base_inferior_curta.stl` × 2.
- `gangorra/`: mecanismo alternativo, com o braço igual ao da foto. **Guardado, nunca impresso.** Para voltar a ele: `MECANISMO` no
  `gerar_gt.py`. Os furos da borboleta na chapa e na pá são outros.

## Botões de 16 mm (29/12/2026)

Furos de Ø12,3 para Ø16,3. Só o do meio andou: (83,6; 10,6) → (83,7; 10,8). **O braço do meio engrossou 3 mm em cima e 2 embaixo:** com o furo novo no
desenho antigo a tensão calculada ali subia de 126 para 193 MPa (200 N em cada mão, sem contar os punhos), o limite do 5052. Agora dá 127 MPa e a
chapa cede 2,7 mm. As aberturas dos dedos perderam essa altura junto do botão, e **os 4 punhos foram gerados de novo**: não use STL nem DXF de antes desta data.

## Borboleta

O Davi preferiu (28/12/2026) o mecanismo do outro volante, que vem de um projeto já montado de verdade. Montagem, regulagem e
compras: `../imprimir/LEIA-ME.md`. Com a regulagem a 9°: clique a 4,7° e batente a 6,5°, ≈ 5,9 e 8,2 mm na ponta da pá.

Pá antiga (`PA_DESENHO = 'foto'`): a metade de cima vem da foto da traseira com a perspectiva descontada (5,5 %), alongada para 43 mm; **a de baixo é o espelho dela**, a
pedido do Davi, como no AMG GT3. 32 × 86 mm, alumínio de 3 mm, ≈ 17 g. As duas são a mesma peça. 2 × Ø3,5 escareados até Ø6,5 na face
que NÃO encosta na alavanca. Os outros 6 furos são enfeite, como na foto. Alcança as duas aberturas dos dedos.

## Ferragens (volante inteiro, mais os 6 espaçadores M5 × 50 e os 6 × M5 × 12 abaulados)

- Punhos: 8 × M4 × 16 Allen cilíndrica + 8 insertos de latão a quente M4 × 6 × Ø6 (furo Ø5,6 × 7).
- Borboletas: as mesmas do outro volante (M4 × 40, M3, M2 × 10, ímãs Ø12 × 3, SS-5GL), lista em `../imprimir/LEIA-ME.md`.
- 12 botões metálicos de 16 mm, cabeça alta, 1NO, com LED (medidas e compra em `../README.md`): 4 verdes, 4 azuis e 4 vermelhos.
- Para voltar os botões de girar: `ENC` no `gerar_gt.py` e `ENC_GT` no `../pico/fios.py`.
- Depois do corte: escarear os 4 × Ø4,5 das borboletas pela frente até Ø8,2 e quebrar os cantos vivos.

## Em aberto

- Imprimir uma borboleta e testar antes do resto: a versão adaptada (micro, ímãs embutidos, base única) ainda não foi impressa.
- Medir botão, micro, ímã, pino e inserto reais. Eletrônica a definir.
