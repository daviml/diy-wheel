# AMG GT3 (Turn GT) — projeto próprio

Pasta só do volante AMG GT3 da Turn Racing. Objetivo: **enxugar as peças e deixar simples de construir, gastando pouco**.

> **28/12/2026:** existe uma segunda versão, com chapa de recortes agressivos (AMG GT Edition), em [`gt-edition/`](gt-edition/README.md).
> No visor é a aba **GT Edition**. Nesta versão a pá mudou (espelhada, 63 → 101 mm) e entrou o
> [suporte da Pico](pico/README.md), igual nas duas. **O cubo do Vectra saiu:** o volante vai em
> 6 espaçadores M5 × 50 com rosca passante, nos parafusos do motor, e os 6 furos centrais da chapa passaram de Ø64 para Ø70 (medida
> confirmada pelo Davi). O que está escrito abaixo sobre o cubo é histórico. Ver [`../na-base/`](../na-base/README.md).

## Decisões

**29/12/2026 — botões de 16 mm nos dois volantes** (pedido do Davi; no lugar dos de 12). Medidas em `botao.py`, um desenho só para os dois:

| Medida (mm) | 16 mm, cabeça alta, 1 contato, com LED |
|---|---|
| Furo na chapa / rosca | 16,3 / M16 × 1 |
| Aba / altura total na frente | Ø17,8 / 3,4 |
| Anel de LED / tampa | Ø11,8 / Ø9,1 |
| Atrás da aba até a ponta dos pinos | 21 (17 atrás da chapa) |
| Porca | 21,8 de canto a canto (≈ 19 entre faces) |

- **Comprar:** [Pten, preto oxidado](https://pt.aliexpress.com/item/1005007168217107.html), **16mm(1NO)**, **Self-reset(1NO)**, **3-6V**, com LED: 4 verdes, 4 azuis e 2 vermelhos aqui; 4 de cada na GT Edition. Visto a R$ 12,69 cada a partir de 10
  (29/12/2026). **Não** serve o modelo 1NO1NC: tem 36 mm atrás da aba.
- **Botões que andaram** (para a porca não bater na base da borboleta nem no punho): (77,07; 38,81) → (77,10; 41,00); (78,21; −8,43) → (79,60; −9,80);
  (83,48; 16,31) → (83,20; 16,31); (109,95; 64,87) → (109,80; 65,00). O de baixo ficou no lugar. Mínimo de 0,97 da porca até a base.
- **Resistência calculada** (placa de 4 mm, 200 N em cada mão, sem contar os punhos): cede 3,3 mm em vez de 3,1; tensão máxima igual, 134 MPa.
- **A conferir na peça antes de cortar:** espessura da porca (usei 3) e fim da rosca (17 atrás da aba); não estão cotados.
- DXF e gabarito da chapa de antes desta data não servem para o botão de 16.

**09/12/2026 (noite) — chapa de 4 mm e acerto do que impedia construir.** Tudo abaixo sai de `gerar.py` e está
conferido em `modelos/conferencia_chapa.txt`:

- **Chapa de 4 mm, lisa** (o autor: 4,5 com chanfro fresado), feita a partir do DXF do autor. A face de trás ficou no
  lugar (cubo e borboletas encostam nela); a da frente recuou 0,5.
- **Furos:** 6 × Ø5,5 em Ø64 (cubo), 4 × Ø4,5 escareados (borboletas), **10 × Ø12,3** (botão de metal de 12 mm; eram
  Ø13,6) e 6 × Ø6 dos punhos: os 4 dos cantos e **2 novos no meio da pegada**. No projeto do autor os punhos têm esse
  furo e a chapa não; e a chapa dele tinha 2 Ø6 tapados pelos punhos, sem parafuso, que foram fechados.
- **Punhos com o lábio rebaixado e já orientados para imprimir** (`imprimir/punho_*.stl`): os lábios do autor somam
  5,84 mm e fechavam um no outro antes de apertar a chapa. Agora têm 1,90 cada: apertam a chapa de 4 mm e sobra 0,2 mm
  entre eles. Os 4 arquivos em `imprimir/` já estão em `Z = 0` com o lábio na mesa e a curva anatômica (palma/dedos) para
  cima. Fixação: 4 × M5 × 25 + porca travante M5 (cima e meio) e **2 × M5 × 20 + porca M5 comum com trava-rosca** (em
  baixo, para não sobrar ponta onde apoia o dedo mínimo).
- **Arquivos de corte** em `cortar/`: DXF da chapa e da pá e gabaritos PDF 1:1 (A3 e 2 × A4).
- **`alavanca.stl` fechado:** o OCC não malha 3 chanfros dos furos da pá (herdados do STEP do autor) e o STL saía com
  buracos; o `borboleta.py` agora fecha esses chanfros e confere que a malha é estanque.
- Com a chapa de 4 mm: M5 × 10 do cubo pega 6 mm de rosca; M4 × 40 das borboletas continua servindo (sobram 3,76 além
  da porca).

O texto das decisões anteriores, abaixo, ainda fala em chapa de 4,5 mm: vale o que está aqui.

**09/12/2026 — chapa direto no cubo do Vectra.** Saem o cubo do autor (Hub v1, 82 × 82 × 50), a placa traseira, os
4 × M5 × 70 cabeça chata com porcas e arruelas, o conector KFV_40 e a BU0836A com espaçadores e porcas (ficava dentro
do Hub v1; a eletrônica fica para depois). Entra o **cubo curto do Vectra**, o mesmo do `diy-dd` e do enxuto:
aba Ø82 × 7 encostada atrás da chapa, corpo Ø72, 45 mm, **frente 6 × M5 em Ø64** (volante) e **base 6 × Ø70**.

- **Chapa refurada** (`modelos/chapa.stl`): contorno, furos e chanfro da frente iguais aos do autor (refeita por fatias
  da malha; o chanfro ficou em degraus de 0,25 mm). Os 4 furos escareados Ø5,5 em Ø70 do cubo antigo foram
  **fechados** e entraram **6 × Ø5,5 em círculo de 64**, um às 12 h. Como a chapa será cortada nova, os furos velhos
  simplesmente não existem nela (um furo novo fica a 3 mm de onde era um velho).
- **Fixação:** 6 × M5 × 10 cabeça abaulada (ISO 7380) pela frente, rosqueados na aba do cubo (4,5 de chapa + 5,5 de rosca
  nos 7 mm da aba).
- **Conferência** (`gerar.py`): chapa, cubo e parafusos sem interferência entre si nem com o que ficou na montagem;
  menor folga do cubo até a borboleta: 6,0 mm (Shifter Spacer), 6,4 (Base Top), 6,5 (alavanca).

**Correção (09/12):** com o oco de Ø60 do modelo do `diy-dd`, os furos M5 em Ø64 rasgavam 0,5 mm para dentro do oco.
A face da frente do cubo agora tem furo do meio de Ø52 nos 7 mm da aba (parede de 3,5 mm por dentro dos furos);
o Ø82 de fora continua. Furos da chapa e do cubo conferidos: mesmos 6 centros.

**Cubo real (09/12, fotos do anúncio): Lowv 01, Ø82 × 54, frente 6 × M5 em Ø64.** Compatível com a chapa refurada
(mesmos 6 furos em Ø64, um às 12 h). O modelo agora tem duas peças: núcleo de alumínio (`cubo_vectra.stl`, Ø78, face da
frente com recorte em estrela: 6 ressaltos por dentro dos furos e 6 rasgos entre eles), capa preta com frisos
(`cubo_capa.stl`, Ø82 × 54); o fio da buzina foi tirado. Mesmo com Ø82 em todo o
comprimento, a menor folga até a borboleta é 5,7 mm (Base Bottom/Base Top) e 6,0 mm (Shifter Spacer).

**A medir no cubo real:** o recorte da face (o modelo usa círculo Ø57, ressaltos até Ø50, rasgos até Ø68); a profundidade
e a medida da rosca dos 6 furos da frente (supõe M5 × 8); o lado da base (o modelo mantém 6 × Ø70 com defasagem de 30° e
um furo grande de Ø56 no meio, ≈ 70 % do Ø78 do núcleo, com 4,25 mm de parede até os furos de Ø70 — a confirmar).

**09/12/2026 — borboletas 1:1 com peças fáceis de comprar** (`borboleta.py`, saída em `modelos/borboleta/` e
`imprimir/`). O micro e os ímãs do autor foram trocados por modelos comuns do AliExpress e as peças impressas foram
redesenhadas em volta deles:

- **Microswitch Omron SS-5GL / SS-01GL** (datasheet da série SS): corpo 19,8 × 6,4 × 9,5, dois furos de Ø2,35 a 9,5 mm,
  alavanquinha de inox com a ponta a 14,5 mm do primeiro furo, clique com a ponta a 8,8 ± 0,8 mm acima dos furos. O
  D2HW-BR213MR do autor não se acha no AliExpress (e o sólido dele no CAD nem era o modelo com alavanquinha).
- **Fixação:** 2 × M2 × 10 por fora, com as porcas M2 **por dentro da carcaça**, embutidas na face interna da parede
  (alojamento de 2,2 mm; o parafuso aperta o micro contra a parede e não aparece na cavidade). Um furo é redondo e o outro é
  um rasgo de ±0,7: o micro bascula e a ponta da alavanquinha sobe ou desce ±1,07 mm, o que cobre a tolerância do clique.
- **Dente na alavanca** (1,5 mm) que toca só a ponta da alavanquinha. Sem ele, depois do clique a alavanca apertaria a
  lâmina perto do eixo dela.
- **Curso:** encosta no micro a 10,0°, clica a 13,7° (16,1 mm na ponta da pá) e bate no batente a 15,5° (18,2 mm). O
  batente é um ressalto de 1,33 mm na base inferior; o do autor só segurava a 19,35°.
- **Ímãs: neodímio Ø12 × 3 N35, embutidos.** Bolsos de Ø12,2 com fundo de 0,60 na base superior (0,40 mm abaixo da face,
  com margem para ponte de impressão) e 0,75 na alavanca (0,81 mm abaixo da face; no autor ficava até 1,8 mm para fora).
  Os ímãs ficam a 1,47 mm um do outro; força calculada ≈ 1,14 kgf, contra ≈ 1,25 kgf do 7/16" × 3/16" do autor.
- **Parafusos, sem arruela nem rolamento:** eixo M4 × 40 cabeça cilíndrica + porca travante; trava da base superior
  2 × M3 × 5 + porca M3 comum (M3 × 6 encostaria na alavanca); fixação na chapa 2 × **M4 × 40** cabeça chata + porca travante
  presa no alojamento sextavado da base, **na vertical, a 16 mm um do outro** (o autor punha os dois lado a lado a 8 mm,
  com as cabeças de Ø8 coladas; base e chapa foram refuradas e os furos antigos fechados; o M4 × 35 do autor entra só 3,3 mm na porca e não chega ao nylon); pá
  2 × M3 × 12 cabeça chata + porca travante. As "arruelas" que apareciam no visor eram o anel de nylon das porcas.
- **Base inferior e calço numa peça só (09/12, noite):** o calço deixou de ser peça. O contorno de fora da base desce
  reto 25,4 mm até a chapa (24,4 × 32,9 × 53,5 no total), com os arredondados do fundo preenchidos; por dentro nada
  mudou. Sem o recorte do botão e sem a aba sob o micro: os terminais ficam soltos ao lado do bloco. No volante o pé
  encosta na chapa (o autor deixava 0,32 mm de vão) e a base assenta reta (no CAD do autor estava 0,78° torta).
- **Mesmas peças nos dois lados:** o mecanismo esquerdo é o direito girado 180°, não espelhado. As pás também são
  iguais desde 28/12/2026 (488 espelhada, 101 mm), de alumínio de 3 mm, cortadas.
- **Folgas** (todas em `modelos/borboleta/conferencia.txt`, sem falhas): furos M4 Ø4,4/4,5; M3 Ø3,2/3,5; M2 Ø2,4;
  alavanca 0,2 por lado dentro da base superior; no batente o conjunto móvel fica a 6,2 mm do cubo.

**A conferir com a peça na mão:** a posição do eixo da alavanquinha do micro e a altura livre da ponta (tirei do desenho
do datasheet e das cotas de clique; o datasheet só dá o máximo de 13,6); se vier uma cópia (KW11/KW12), medir a altura
do clique. O rasgo de regulagem existe para absorver essas diferenças. Conferir também o diâmetro real do ímã (bolso de
12,2) e o botão de 12 mm ao lado do micro (o conjunto fixo passa a 3,7 mm do botão antigo do autor).

## Compras

**Substituído em 29/12/2026 pelo de 16 mm (ver Decisões).** Botões de 09/12/2026: 10 × botão de metal 12 mm, **cabeça alta**, anel de LED, 3–6 V, momentâneo.
Escolhido: [T-Button Switches Store, item 1005007561966074](https://pt.aliexpress.com/item/1005007561966074.html),
variação **GTHX-R** (GTHX = cabeça alta; HX = cabeça plana), **3-6V**, **5 pcs**, **Momentary reset** — comprar
2 pacotes. Preço visto: R$ 21,03 o pacote de 5 (R$ 16,29 com o desconto de novo usuário), frete grátis, mais
impostos estimados. Alternativa: [Beisais, item 1005007611442937](https://pt.aliexpress.com/item/1005007611442937.html)
("cabeça estendida", Red, 3-9V, 12mm, Self Reset) a R$ 9,23 cada com 10 ou mais, frete grátis.
Furo da chapa para esses botões: Ø12,3 (já está assim no modelo e no DXF). **Atenção na compra e montagem:** usar modelo
de **corpo curto (4 pinos de solda, ≤ 21 mm atrás da chapa)**, sem soquete/chicote plugável nos 2 botões centrais
`(±83,5; +16,3)` (o microswitch começa a 25 mm atrás da chapa), montar sem o O-ring grosso na frente e **apertar os 10
botões na chapa antes de parafusar as borboletas**.

## O que tem nesta pasta

Tudo do AMG GT3 fica aqui (mudado de `comparativo-volantes/` em 09/12/2026):

| Pasta / arquivo | O que é |
|---|---|
| `originais/` | Arquivos do autor (STEP, STL, F3Z, DXF da chapa, PDF da página). Mesmo conteúdo do zip `turn-amg-gt3-diy-sim-racing-wheel-model_files.zip` (conferido arquivo por arquivo). |
| `malha/amg.bin` + `amg.json` | Montagem completa convertida em malha (136 peças, posições do autor), feita por `../comparativo-volantes/ferramentas/conv.mjs`. Lida pelo visor daqui, pelo `gerar.py`, pelo enxuto e pelo visor do comparativo. |
| `modelos/` | Peças novas deste projeto (chapa de 4 mm, punhos de lábio rebaixado em `punhos/`, cubo do Vectra, parafusos do cubo), geradas por `gerar.py`, com `conferencia_chapa.txt`. |
| `cortar/` | DXF da chapa (4 mm) e da pá (3 mm), gabaritos PDF 1:1 e `LEIA-ME.md` com a tabela de furos. |
| `borboleta.py` | Borboletas 1:1: peças impressas alteradas, microswitch, ímãs, parafusos, conferência de folgas. |
| `modelos/borboleta/` | Saída do `borboleta.py` para o visor (STL no referencial do mecanismo + `borboleta.json`), `conferencia.txt` e `corte.png`. |
| `imprimir/` | STL das borboletas (e STEP) e dos 4 punhos, com `LEIA-ME.md` (orientação, ajustes, lista de compras completa). |
| `visor/` | Visor só do AMG (porta 8768). |
| `enxuto-08-12/` | Primeira versão enxuta, feita no comparativo de 08/12 (chapa 4 mm no cubo curto, botões de 16 mm, calço no lugar do Shifter Spacer), com `NOTAS.md` e o próprio `gerar.py`. Serve de referência; continua aparecendo no visor `comparativo-volantes/visor/enxuto.html`. |

Para reconverter a montagem (dentro de `comparativo-volantes/ferramentas/`, depois de `npm install`):

```bash
node conv.mjs "../../amg-gt3/originais/Turn GT GT3 Complete Assembly.step" ../../amg-gt3/malha/amg
```

## Gerar as peças

```bash
~/.venvs/cad/bin/python amg-gt3/gerar.py
```

Borboletas (leva uns 4 minutos; grava STL, JSON do visor, arquivos de impressão e a conferência):

```bash
~/.venvs/cad/bin/python amg-gt3/borboleta.py
```

## Visor

```bash
python3 amg-gt3/visor/server.py
```

Abra http://localhost:8768/amg-gt3/visor/.
three.js vem do CDN, precisa de internet.

- **Explodir:** cada peça sai pelo caminho de montagem, em camadas ao longo do eixo do volante: botões e parafusos
  de cabeça chata para a frente; punhos para fora; atrás da chapa a BU0836A, os espaçadores das borboletas, o cubo,
  o conector e a placa traseira; as borboletas abrem por partes (base, alavanca, ímãs, microswitch, parafusos no
  próprio eixo). Os deslocamentos estão na função `explodeOffset` do `visor/index.html`.
- **Clique numa peça** para ver nome, grupo e medidas; a lista de grupos liga e desliga cada conjunto.
- **Puxar borboleta:** o controle leva do repouso ao batente (15,5°) e mostra quando encosta no micro, quando clica e
  quando bate; "Puxar" anima ida e volta; dá para mexer um lado só. O botão "Borboleta" aproxima no mecanismo.
- Peças impressas (mecanismo, punhos) em preto; micro, ímãs e parafusos nas cores reais.
