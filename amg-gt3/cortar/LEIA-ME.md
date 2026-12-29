# Alumínio — arquivos de corte

Gerados por `../gerar.py` (09/12/2026). Medidas em mm. Os DXF têm só a linha de corte (camada `CORTE`), em escala 1:1.

| Arquivo | Peça | Qtde | Material |
|---|---|---|---|
| `chapa_4mm.dxf` | Chapa frontal, 292 × 158,4 | 1 | Alumínio **4 mm** (6351-T6, 6061 ou 5052), ≈ 255 g |
| `pa_3mm.dxf` | Pá da borboleta (488 espelhada), 101,0 × 26,5 | 2 iguais | Alumínio **3 mm** |
| `chapa_4mm_gabarito_A3.pdf` | Gabarito 1:1 da chapa, 1 folha A3 | | papel |
| `chapa_4mm_gabarito_A4_2folhas.pdf` | O mesmo em 2 folhas A4 em pé, com linha de emenda no centro do cubo | | papel |
| `pa_3mm_gabarito_A4.pdf` | Gabarito 1:1 das duas pás | | papel |

**Gabaritos:** imprimir em 100 %, sem "ajustar à página", e medir a régua de 100 mm do rodapé antes de colar na chapa.
Cada furo tem a cruz do centro para puncionar.

**28/12/2026:** o cubo do Vectra saiu e os 6 furos centrais passaram de Ø64 para **Ø70**, o círculo dos parafusos do motor. Medida confirmada
pelo Davi no mesmo dia. Não use DXF nem gabarito da chapa de antes dessa data.

**29/12/2026:** os 10 furos dos botões passaram de Ø12,3 para **Ø16,3** e 8 deles mudaram um pouco de lugar. Não use DXF nem gabarito da chapa de antes dessa data.

## Chapa frontal (4 mm, lisa)

O DXF usa o contorno e os recortes dos dedos do autor (as curvas originais, em spline). Está **visto pela frente** (lado
do piloto), com a origem no centro do cubo. O contorno externo é simétrico (0,02 mm), mas os 6 furos Ø6 acompanham a
posição exata dos punhos do CAD do autor (deslocamento de 0,10 mm em X), então **mantenha a face do DXF/gabarito como
frente na hora de fazer os 4 escareados**. O autor fresava um chanfro de 1,5 mm na borda da frente: aqui a chapa é lisa
(se quiser, quebre o canto com lima).

26 furos. Coordenadas a partir do centro do cubo (x para a direita, y para cima, vista pela frente):

| Furo | Qtde | Para quê | Onde |
|---|---|---|---|
| **Ø5,5** | 6 | M5 × 12 abaulado → espaçador M5 × 50 no parafuso do motor | círculo de **Ø70**, um às 12 h, de 60° em 60° (medido no motor pelo Davi em 28/12/2026) |
| **Ø4,5**, escareado pela frente até Ø8,2 | 4 | M4 × 40 cabeça chata → base das borboletas | (±58,84; 6,52) e (±58,84; 22,52): 2 de cada lado, na vertical, a 16 mm |
| **Ø16,3** | 10 | botões de metal de 16 mm | (±68,29; −31,38) (±79,60; −9,80) (±83,20; 16,31) (±77,10; 41,00) (±109,80; 65,00) |
| **Ø6** | 4 | M5 dos punhos, cantos (furos do autor) | (±112,8; −72,71) e (±134,6; 34,35) |
| **Ø6** | 2 | M5 dos punhos, **meio da pegada (furo novo)** | (−138,26; −25,36) e (138,35; −25,36) |

As posições exatas estão no DXF e em `../modelos/chapa.json` (os Ø6 seguem os furos dos punhos, que no projeto do
autor não são perfeitamente espelhados: diferença de 0,1 mm).

- **Escareado dos 4 furos Ø4,5:** 90°, pela frente, até a cabeça do M4 ficar rente (boca de ≈ Ø8,2 para DIN 7991 ou até
  Ø8,9 para ISO 10642; sobram 1,80 a 2,15 mm de furo reto na chapa de 4 mm). Faça depois do corte, com escareador ou
  broca de 9–10 mm, testando aos poucos com o parafuso real.
- **O que mudou em relação ao DXF do autor:** saíram os 4 Ø5,5 em Ø70 do cubo dele e entraram 6 (Ø64 no cubo do Vectra; desde 28/12/2026, Ø70 no motor); os 4 M4 das
  borboletas passaram de lado a lado para a vertical; os botões foram de Ø13,6 para Ø16,3; entraram os 2 Ø6 do meio da
  pegada (os punhos do autor têm esse furo e a chapa dele não tinha); saíram 2 Ø6 que ficavam tapados pelos punhos, sem
  parafuso.
- **Menor parede:** os Ø6 dos cantos de baixo ficam a 2,6 mm do recorte dos dedos (é assim no projeto do autor); os Ø6
  novos, a 4,4 mm da borda; os dos botões, a 3,1 mm. Puncione bem antes de furar esses seis.

## Pás (3 mm)

**28/12/2026:** o lado curto da pá virou o espelho do lado longo (63 → 101 mm), a pedido do Davi. Ela ficou simétrica, então as
duas são **a mesma peça**, sem direita nem esquerda. Dois furos Ø3,5 a 10 mm um do outro, escareados até Ø6,5 para M3 cabeça
chata **na face que não encosta na alavanca**.

**Não use o `pa_3mm.dxf` nem o gabarito da pá de antes de 28/12/2026:** os dois furos estavam 1,75 mm fora do lugar, perto demais da
borda, e a pá não montaria. Corrigido, e agora o `gerar.py` compara o DXF com o 3D. O autor chanfra a borda dessa mesma face; é só acabamento.

## Conferência

`../modelos/conferencia_chapa.txt`: furos medidos no modelo, folgas com o cubo e os punhos, e o DXF relido e comparado
com o modelo 3D (diferença de área 0,00 mm²).
