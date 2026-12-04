# Plano de Customização e Manual de Montagem — Volante AMR GT3 (Versão DIY Econômica)

> **Status (04/12/2026):** modelo adaptado e conferido no visualizador (`viewer/`), com interferência zero entre todas as peças e componentes.
> As peças adaptadas estão em `viewer/models/`. A pasta `manufacturing/` e os `.step` ainda são os **originais do Kodai AMR v1.03** e **não devem ser enviados para fabricação** nas peças listadas na seção 1.6.
> Lista de compras: [LISTA_DE_PECAS.md](LISTA_DE_PECAS.md). Status de cada componente no modelo: [CHECKLIST_3D.md](CHECKLIST_3D.md).

Base do projeto: **Kodai AMR v1.03** + **KODAI DIY Shifter v1.03**.

---

## 1. O Que Mudou em Relação ao Projeto Original

### 1.1. Sistema de coordenadas do modelo
- `X` = largura do volante (291 mm no total), `Z` = altura, `Y` = profundidade (negativo para o lado do piloto).
- Chapa frontal em `Y = 1..5`, carcaça em `Y = 5..31`, placa traseira em `Y = 27..31`.

### 1.2. Peças em alumínio
| Peça | Espessura | Situação |
| --- | :---: | --- |
| **Chapa Frontal (`Front Plate`)** | **4 mm** | **Adaptada.** Lisa, sem nenhum rebaixo. Liga 5052 ou 6061 |
| **Placa Traseira (`Rear Plate`)** | 4 mm | Original, sem alteração |
| **Abas dos Shifters (`Paddle`)** | 4 mm (2x) | Original, sem alteração |

**Chapa frontal adaptada (`viewer/models/AMR FrontPlate.stl`):**
- Passou de 5 mm com rebaixo fresado de 1 mm para **4 mm lisa**. A face de trás ficou no mesmo lugar, então nada atrás dela mudou de posição.
- **12 furos `Ø 12,2 mm`** para os botões de metal de 12 mm (10 originais + 2 no lugar dos funky switches).
- **3 furos `Ø 7,2 mm`** para a rosca M7 dos encoders EC11 (eram `Ø 18 mm`): os 2 de cima em `(±33; 11,5)` e o central em `(0; −52)`. **Em 04/12/2026 os 2 de cima desceram `7,5 mm`** (estavam em `(±33; 19)`) e ficaram alinhados com a 4ª fileira de botões (`Z = 11,48`), para o capô GT3 maior caber acima dos knobs.
- **9 escareados M3** na face da frente (`Ø 6,6 mm × 90°`, 1,7 mm de profundidade), feitos à mão com broca escareadora.
- Furos de LED e os 2 rasgos dos thumb encoders **fechados**.
- **Recorte do capô GT3 no topo (04/12/2026):** entalhe aberto para cima, centrado em `X = 0`, com fundo em `Z = 48,4`, `74,4 mm` de largura no fundo abrindo para cerca de `80 mm` na borda, cantos de `R 3,2 mm`. Sobram `1,6 mm` de alumínio entre o entalhe e o escareado do parafuso `(0; 43,50)`, que continua igual.
- **Furos dos cantos (04/12/2026):** os 4 passaram de `Ø 2,7` para **`Ø 3,4 mm`**, para o parafuso `M3 × 20` (era `M2.5 × 20`). Posições: `(±117,14; −75,50)` e `(±107,69; −89,00)`.
- Mantidos: 2 janelas dos polegares, 4 furos `Ø 4,3` (grips), 6 furos `Ø 3,2` passantes das molduras.

**Placa traseira (original):** 9 furos M3 escareados por fora (espaçadores), 8 furos M3 dos shifters, 2 rasgos de passagem dos fios, recorte em D `11,4 × 12,2 mm` do conector GX12 e **3 furos `Ø 5,2 mm` em círculo de 70 mm** para o cubo.

### 1.3. Peças impressas adaptadas
- **Moldura frontal (`FrontCoverL Metal.stl` / `FrontCoverR Metal.stl`):** `FrontStep` + `Surround` unidos em **uma peça por lado**. **Em 04/12/2026 os furos dos botões passaram de `Ø 17,8` para `Ø 12,2 mm` com rebaixo `Ø 14 × 2 mm`** (fundo em `Y = −2,5`), para o botão de metal ficar preso por cima da moldura e com a cabeça saltada; ficam `3,5 mm` de plástico sob o flange. As molduras antigas (`FrontCoverL/R.stl`) continuam no repositório. Imprimir com a face de trás na mesa.
- **Relevos das molduras iguais nos dois lados (04/12/2026):** a direita passou a ser o espelho da esquerda. Cada lado tem 2 elevações entre os 3 botões de cima, 1 elevação igual entre o 4º e o 5º botão (no lugar da antiga marquinha rebaixada), o 5º sem proteção e o 6º com meia proteção. Saíram os anéis de proteção do 1º e do 4º botão da direita. Todas as elevações vão até `Y = −8`.
- **Capô GT3 (04/12/2026), peça separada, parafusada por trás (sem cola e sem pinos):** `viewer/models/GT3 Hood.stl` (gerado por script a partir do capô anterior).
  - **Chave do entalhe** (`Y = 1..4,85`): mesmo contorno do entalhe da chapa (folga de `0,2 mm`), `0,15 mm` mais curta que a chapa, para os parafusos puxarem o corpo da frente contra a chapa e não a chave contra a carcaça.
  - **Corpo da frente** (`Y = 1..−4,5`, `5,5 mm` à frente da chapa): mesmo topo e mesmos cantos de cima do capô anterior, laterais prolongadas na mesma inclinação (`0,208 mm` por mm) até **`Z = 38`**, cantos de baixo `R 5`. Desce por cima do parafuso central `(0; 43,5)`, com alívio `Ø 7,6 × 0,6 mm` atrás da cabeça. Borda com o **mesmo perfil das molduras** (parede reta, rampa, patamar e raio de `1,5 mm`).
  - **Painel rebaixado `0,6 mm`** no topo plano (toque do Mustang GT3), com o rebaixo das **letras `GT3`** (`51,4 × 8,0 mm` no conjunto, traço `1,6 mm`) `0,8 mm` mais fundo. **Em 04/12/2026 as letras passaram a ser peças brancas impressas à parte** (`viewer/models/GT3 Letters.stl`, 3 peças de `13,65 × 8,0 × 1,6 mm`), coladas no rebaixo com super bonder (folga de `0,1 mm` por lado): ficam `0,8 mm` em relevo sobre o painel e `0,2 mm` além da face do capô. Para caber a letra de `8 mm` (era `6 mm`, pintada), o painel cresceu em `Z` para `43,5..53,9`. Sobram `1,1 mm` entre o rebaixo e a borda do painel e `1,7 mm` de face plana em cima e embaixo.
  - **Fixação:** 2 insertos `M3 × 4 mm` na face de trás em `(±25; 53,8)` (furo cônico `Ø 4,1 → 3,45 mm`, igual ao da alavanca do shifter, `5 mm` de fundo) e **2 parafusos `M3 × 8 mm` abaulados** que entram por trás da aba da carcaça.
  - **Impressão:** rebaixo das letras para cima (face de trás da chave na mesa); as letras brancas vão deitadas, sem suporte. Suporte só sob a aba de baixo do corpo da frente, que fica `~3,85 mm` acima da mesa.
  - `GT3 Inlay.stl` era a tinta da versão pintada no visualizador; não é peça e não é mais carregado.
  - A **carcaça** tem uma **aba plana de 4 mm** rente à face da frente (`Y = 5..9`), agora com **2 furos passantes `Ø 3,4 mm`** em `(±25; 53,8)` para os M3 (eram `Ø 5,3` para pinos colados). Logo atrás da aba há um **alívio `Ø 6,4 mm`** (`Y = 9..12,1`) para a cabeça abaulada do parafuso, que sem ele encostava na prateleira da carcaça; sobram `2 mm` de parede no teto.
- **Carcaça (`AMR Enclosure L.stl` + `AMR Enclosure R.stl`):** laterais dos thumb encoders lisas por fora e por dentro (o bloco interno de 7 mm onde ficava o encoder foi removido; a parede segue com 3 mm), 2 furos traseiros fechados e alívios na antiga moldura de apoio da PCB atrás dos botões (em 04/12/2026 o de `(±79,15; 36,61)` foi preenchido a pedido, deixando a nervura entre sextavados reta com `3,5 mm`; o de `(±66,25; −23,22)` saiu junto com a nervura removida). **Cortada ao meio em `X = 0` (04/12/2026): duas metades de `139 × 172 mm`, que cabem em mesa comum.** Por dentro, 2 blocos de emenda rentes à face da frente (em cima `Z = 46,5..56,5`, embaixo `Z = −77,5..−68`, `±9 mm` em X, `Y = 5..24`), com 4 furos `Ø 5,3 × 6,5 mm` por metade em `(Y; Z) = (13; 51,2)`, `(20; 51,2)`, `(13; −72,6)` e `(20; −72,6)`. **4 pinos impressos `Ø 5 × 12 mm`** (`Enclosure Pin.stl`) + super bonder. O corte passa pelo meio do alojamento sextavado do espaçador `(0; 43,50)`; o capô GT3, parafusado nas duas metades (1 M3 em cada), serve de tala em cima. **Limpeza de 04/12/2026:** removidos os apoios da PCB e dos lightguards que ficaram sem uso — postes em `(±101,3; 58,2)`, `(±60,7; 57,5)`, `(±78,8; 22,8)`, `(±53,5; 17,5)`, `(±51,5; −21)`, `(±57,7; −56)` e `(±20,7; −52)` com suas nervuras, e as 2 orelhas do antigo thumb encoder em cada parede lateral. Ficam paredes, alojamentos sextavados, bossas dos insertos e blocos de emenda (`51,5 cm³` por metade). Sobrou no lugar do poste `(±78,8; 22,8)` uma **nervura reta de reforço** da parede ao sextavado `(±70; 26,5)`: `3 mm` de largura, `Y = 10,1..18,1` (`51,7 cm³` por metade).
- **Grips dianteiros (`GripLF FDM.stl` / `GripRF FDM.stl`):** lábio que abraça a chapa reduzido de 5 para 4 mm.
- **Knob dos rotativos (`Rotary Knob.stl`):** rebaixo `Ø 12,4 × 2 mm` na base para a bucha M7 do EC11. **Furo em D (04/12/2026):** chaveta no fundo do furo, dos `7,2` aos `10,5 mm` de profundidade, com a face plana a `1,6 mm` do centro, do mesmo lado do furo do parafuso. Trava o giro na face plana do eixo; o parafuso `M3 × 6` fica só de reserva.
- **Berço da Pi Pico (`Pico_Cradle.stl`):** peça nova. Torres M2 em `47 × 11,4 mm`, furo `Ø 1,8 mm` passante.
- **Cantos (04/12/2026), parafuso trocado de `M2.5 × 20` para `M3 × 20` cilíndrico:** nos traseiros (`CornerBL/BR FDM.stl`) o furo passante foi de `Ø 2,7` para `Ø 3,4` e o rebaixo da cabeça de `Ø 5,75` para `Ø 6,2`, com o assento no mesmo lugar (`Y = 16`). Nos dianteiros (`CornerFL/FR FDM.stl`) o furo do inserto passou a ser o do `M3 × 6 mm` (cônico `Ø 4,1 → 3,45 mm` de `Y = 1` a `−5`, igual ao do capô), com piloto `Ø 3,0` até o mesmo fundo de antes (`Y = −6`). Paredes de pelo menos `5,3 mm` em volta dos furos; só na saída do rebaixo, onde a borda de trás é arredondada, a parede fica fina (`0,7 mm`, era `0,9`).
- **Sem alteração de geometria:** grips traseiros, corpos e alavancas dos shifters.

### 1.4. Controles e eletrônica
- **12x botões de metal 12 mm**, cabeça alta, pino de solda, sem LED (trocados em 04/12/2026 no lugar dos `PBS-33B`). Presos por cima das molduras: a rosca de `11 mm` atravessa a moldura (`3,5 mm`) e a chapa (`4 mm`) e sobram `3,5 mm` para a porca.
- **3x encoders `EC11` de eixo 20 mm** (rosca M7 de 7 mm), com **3 mm serrados da ponta do eixo** (testar com o knob antes de tirar mais). O de 15 mm tem rosca de 5 mm e não prende na chapa de 4 mm.
- **2x shifters magnéticos** com microswitch `Omron SS-5`.
- **Raspberry Pi Pico (RP2040)** com ligação direta: 1 fio por entrada + GND comum, sem matriz e sem diodos. São 20 entradas em 26 GPIOs (o clique dos encoders não é ligado). Mapa de pinos e fios na seção 1.8.
- **Conector `GX12-4`** na placa traseira + cabo espiral USB. Por dentro, rabicho com plugue micro-USB encaixado na Pico e 3 conectores JST-XH (2 shifters + USB) para abrir o volante.

### 1.5. Removido do projeto original
- PCB principal (`AMR PCB v1.0`), módulos `12Pos Rotary`, todos os LEDs e `Lightguards`.
- Tampas de botão em resina (`AMR Cap Sprue`), 2 funky switches (`Funky Knob`), 2 thumb encoders (`Thumb Knob`).
- 2 botões traseiros (os furos da carcaça foram fechados).

### 1.6. De onde pegar cada arquivo
| Peça | Arquivo correto |
| --- | --- |
| Chapa frontal | `viewer/models/AMR FrontPlate.stl` *(falta gerar DXF/STEP de corte)* |
| Moldura frontal L/R | `viewer/models/FrontCoverL Metal.stl` / `FrontCoverR Metal.stl` |
| Carcaça (2 metades) + 4 pinos | `viewer/models/AMR Enclosure L.stl` / `R.stl` + `Enclosure Pin.stl` |
| Capô GT3 | `viewer/models/GT3 Hood.stl` |
| Letras GT3 (brancas) | `viewer/models/GT3 Letters.stl` |
| Grips dianteiros | `viewer/models/GripLF FDM.stl` / `GripRF FDM.stl` |
| Knob dos rotativos | `viewer/models/Rotary Knob.stl` |
| Berço da Pico | `viewer/models/Pico_Cradle.stl` |
| Placa traseira e paddles | `manufacturing/cnc-aluminio/` (originais) |
| Cantos | `viewer/models/CornerFL FDM.stl` / `CornerFR FDM.stl` / `CornerBL FDM.stl` / `CornerBR FDM.stl` |
| Grips traseiros e shifters | `manufacturing/impressao-3d/` (originais) |

Os arquivos `FrontStepL/R 3D.stl` e `SurroundL/R.stl` de `viewer/models/` ficaram sem uso depois da união.

### 1.7. Pendências antes de fabricar
- [ ] **Medir 1 botão de metal e 1 `EC11` reais com paquímetro.** As medidas do modelo vêm de anúncios: botão com flange `Ø 13,2 × 2`, rosca de 11 mm e cabeça cerca de 2 mm acima do flange (essa altura não está cotada no desenho); rosca do EC11 de 7 mm.
- [x] **Arquivos de fabricação gerados (04/12/2026):** `fabricacao/impressao-3d/` (19 STL, 28 peças) e `fabricacao/aluminio/` (DXF, SVG e gabaritos em PDF das 3 chapas).
- [ ] **Cubo / Quick Release:** definir o modelo. Os 3 parafusos M5 entram por dentro do volante, então o cubo precisa ter rosca M5.
- [ ] **Firmware:** o que está em `firmware-simhub/` é o da PCB original (matriz e LEDs) e não serve para a Pico com fio direto.
- [x] **Ligação do USB na Pico:** rabicho com plugue micro-USB de soldar (seção 1.8).
- [x] **Impressão da carcaça:** resolvida com o corte em duas metades (`139 × 172 mm` cada), frente plana na mesa.

---

### 1.8. Fiação (desenhada no visualizador, grupo "Fiação e conectores JST")

Fio 26 AWG, 1 fio por entrada + GND em cadeia. Sem matriz, sem diodos e sem o clique dos encoders. Fios **soldados direto na Pico**. São 20 entradas.

Lados: "direita" e "esquerda" são os do piloto. Botões numerados de cima para baixo (1 = o mais alto e mais de fora, 6 = o mais baixo).

| Controle | GPIO | Pino da Pico | Cor no modelo |
|---|---|---|---|
| Botões direita R1, R2 | GP0, GP1 | 1, 2 | Amarelo |
| Botões direita R3, R4, R5, R6 | GP2, GP3, GP4, GP5 | 4, 5, 6, 7 | Amarelo |
| GND dos botões da direita (fim da cadeia, sai do R6) | GND | 3 | Preto |
| Encoder direito A / B | GP6 / GP7 | 9 / 10 | Verde / Branco |
| GND do encoder direito (pino do meio) | GND | 8 | Preto |
| Encoder esquerdo B / A | GP8 / GP9 | 11 / 12 | Branco / Verde |
| GND do encoder esquerdo | GND | 13 | Preto |
| Botões esquerda L6, L5, L4, L3 | GP10, GP11, GP12, GP13 | 14, 15, 16, 17 | Azul |
| GND dos botões da esquerda (sai do L6) | GND | 18 | Preto |
| Botões esquerda L2, L1 | GP14, GP15 | 19, 20 | Azul |
| Encoder central A / B | GP16 / GP17 | 21 / 22 | Verde / Branco |
| GND do encoder central | GND | 23 | Preto |
| Shifter esquerdo (sinal) | GP18 | 24 | Laranja |
| GND do shifter esquerdo | GND | 28 | Preto |
| Shifter direito (sinal) | GP26 | 31 | Laranja |
| GND do shifter direito | GND | 38 | Preto |

Livres: GP19, GP20, GP21, GP22, GP27 e GP28.

**GND em cadeia:** em cada lado, um fio curto liga o terminal de fora de um botão ao do botão seguinte (R1→R2→…→R6) e só o último vai para a Pico.

**Microswitch SS-5:** usar os terminais `COM` e `NO` (conferir a gravação no corpo). Os 2 fios passam pelo rasgo da placa traseira.

**USB:** os 4 fios do GX12 vão a um **plugue micro-USB macho de soldar** encaixado no conector da própria Pico (Vermelho = `5V`, Branco = `D−`, Verde = `D+`, Preto = `GND`). Se a Pico comprada for USB-C, o plugue é USB-C.

**Conectores para abrir o volante** (a placa traseira sai inteira com os shifters e o GX12): 3 pares JST-XH no meio dos cabos — 2 vias em cada shifter e 4 vias no USB.

**Comprimento de corte** (medido no modelo, já com 30 mm de folga; cabos que cruzam para a placa traseira com folga para abrir):

| Fio | Qtd. | Corte (mm) |
|---|---|---|
| Sinal dos botões 1, 2, 3, 4, 5, 6 (igual nos dois lados) | 2 de cada | 195, 175, 160, 135, 115, 110 |
| GND entre botões 1→2, 2→3, 3→4, 4→5, 5→6 | 2 de cada | 45, 45, 50, 60, 45 (descascar e soldar) |
| GND do botão 6 até a Pico | 2 | 100 |
| Encoders direito e esquerdo (A, GND, B) | 6 | 125 |
| Encoder central (A, GND, B) | 3 | 135 |
| Shifter: microswitch → JST (2 fios por lado) | 4 | 80 |
| Shifter: JST → Pico (2 fios por lado) | 4 | 100 |
| USB: GX12 → JST (4 fios, trançar `D−` com `D+`) | 4 | 80 |
| USB: JST → plugue da Pico | 4 | 50 |

Total: cerca de 4,5 m de fio. No modelo os trechos GX12 → JST e JST → plugue aparecem curtos (15 a 20 mm), porque o GX12 fica a 30 mm da Pico; o corte acima já inclui a sobra para a placa traseira abrir.

**O que o modelo confere:** nenhum fio atravessa carcaça, berço, chapas, espaçadores, cabeças dos M5 ou GX12, e os 3 JST e o plugue USB cabem sem encostar. **O que ele não confere:** fio é flexível, então a rota real é a mão; o comprimento do plugue micro-USB foi considerado 12 mm para fora da Pico (há 21,9 mm livres até a primeira nervura da carcaça, e os fios ainda precisam de uns 8 mm para dobrar) — medir o plugue comprado.

---

## 2. Lista de Peças e Parafusos

Está no documento dedicado: ➡️ **[LISTA_DE_PECAS.md](LISTA_DE_PECAS.md)**

---

## 3. Manual de Montagem

> Adaptado de `docs/AMR Assembly Manual.pdf` e `docs/DIY Shifter Assembly Guide.pdf`.

### Ferramentas
- Ferro de solda com controle de temperatura (cerca de 240 °C para insertos em PETG) + estanho.
- Chaves Allen métricas (1,5 / 2 / 2,5 / 3 mm), sendo a de 2 mm **com ponta esférica** (parafusos do capô GT3).
- Brocas para alumínio `Ø 3,2 / 3,4 / 4,3 / 5,2 / 7,2 mm` e broca escalonada até 13 mm (furos dos botões e do GX12), se as chapas forem furadas em casa.
- Broca escareadora 90° para M3 e macho M3 (rosca do parafuso de trava dos knobs).
- Serrinha de metal e lima (corte do eixo dos EC11).
- Alicate de corte, descascador de fios e multímetro.
- Termo-retrátil, fita 3M VHB e trava-rosca azul.

### Fase 1 — Preparação
1. **Chapa frontal:** escarear os 9 furos M3 pela face da frente até a cabeça do parafuso chato ficar rente. Posições: `(±78,00; 60,50)`, `(0; 43,50)`, `(±32,00; −61,50)`, `(±84,00; −76,82)` e `(±57,75; −10,87)`.
2. **Placa traseira:** escarear os 9 furos M3 dos espaçadores pela face de fora.
3. **Encoders EC11:** serrar **3 mm** da ponta do eixo de cada um (o eixo fica com 17 mm a partir do corpo) e tirar a rebarba com lima. Testar com o knob e a porca M7 no lugar: o knob deve ficar a uns `2,5 mm` da chapa, sem roçar na porca. Só tirar mais 1 mm se ficar alto demais.
4. **Rebarbar e testar o encaixe** de todas as peças impressas antes de aquecer qualquer inserto.
5. **Instalar os insertos a quente** (empurrar reto e segurar rente até esfriar):
   - **Carcaça:** 6x `M3 × 6 mm` na face que encosta na chapa frontal, em `(±128,45; 58,72)`, `(±65,69; −61,98)` e `(±84,00; −76,82)`.
   - **Grips dianteiros:** 2x `M4 × 6 mm` em cada (4 no total).
   - **Cantos dianteiros:** 2x `M3 × 6 mm` em cada (4 no total), na face que encosta na chapa.
   - **Corpo do shifter:** 4x `M3 × 6 mm` na base de cada (8 no total; 18 insertos `M3 × 6 mm` somando carcaça e cantos).
   - **Alavanca do shifter:** 6x `M3 × 4 mm` em cada: 2 no pivô + 4 da aba (12 no total).
   - **Capô GT3:** 2x `M3 × 4 mm` na face de trás, em `(±25; 53,8)` (14 insertos `M3 × 4 mm` no total).
6. **Encaixar 7 espaçadores `M3 × 22 mm`** nos alojamentos sextavados da carcaça.

### Fase 2 — Shifters magnéticos (2x)
1. **Soldar 2 fios de cerca de 170 mm no microswitch `Omron SS-5`**, nos pinos `C` e `NO`, e isolar com termo-retrátil.
2. **Montar o pivô:** parafuso `M3 × 10 mm` abaulado + arruela `M3 × 5 × 0,5 mm` + rolamento `F683zz` de um lado da alavanca; repetir do outro lado. Apertar os dois por igual até sumir a folga, mantendo o movimento livre.
3. **Fixar o microswitch** com 2x `M2 × 10 mm` (rosca direta no plástico, sem apertar demais). Os furos têm folga proposital: segurar a alavanca acionada enquanto aperta, para igualar o curso nos dois shifters.
4. **Encaixar 2 ímãs `Ø 15 × 5 mm`** por shifter (um no corpo, um na alavanca), conferindo a polaridade para que se **atraiam** em repouso.
5. **Prender a aba de alumínio** na alavanca com 4x `M3 × 8 mm` abaulados.

### Fase 3 — Placa traseira
1. **Fixar os 2 shifters** com 4x `M3 × 8 mm` abaulados cada, por dentro da placa, passando os fios pelos rasgos.
2. **Fixar o cubo** com 3x `M5 × 12 mm` abaulados, por dentro da placa. *(Depende da definição do cubo, seção 1.7.)*
3. **Instalar o conector `GX12-4`** no recorte em D e soldar 4 fios de cerca de 80 mm (Vermelho = `5V`, Branco = `D−`, Verde = `D+`, Preto = `GND`), com a mesma numeração de pinos no volante e no cabo. Trançar `D−` com `D+`, isolar e **testar continuidade e ausência de curto com multímetro**.

### Fase 4 — Chapa frontal
1. **Fixar os 2 espaçadores livres** em `(±57,75; −10,87)` com 2x `M3 × 10 mm` chatos, pela frente. **Fazer antes das molduras, porque elas cobrem esses parafusos.**
2. **Colar o berço da Pico** com fita VHB na face de trás da chapa, centrado em `X = 0`, `Z = −15 mm`.
3. **Grips:** montar as metades dianteira e traseira abraçando a chapa, com 2x `M4 × 20 mm` por lado, entrando pelo grip traseiro.
4. **Cantos:** montar da mesma forma, com 2x `M3 × 20 mm` cilíndricos por lado, entrando pelo canto traseiro.
5. **Posicionar a carcaça** contra a face de trás da chapa e prender com 7x `M3 × 10 mm` chatos pela frente: 5 nos espaçadores e 2 nos insertos de baixo.
6. **Molduras frontais:** prender cada `FrontCover` com 3x `M3 × 16 mm` chatos, que atravessam a chapa e pegam em 2 insertos da carcaça e 1 espaçador.
7. **Botões:** passar os 12 botões de metal pela frente (o flange assenta no rebaixo da moldura) e apertar as porcas por trás da chapa. Os botões passam a prender também as molduras: para tirar uma moldura é preciso soltar as porcas. A porca do 3º botão de cima `(±79,15; 36,61)` fica a cerca de 1 mm da parede da carcaça: ali usar alicate de bico ou chave fina.
8. **Encoders:** encaixar os 3 `EC11` por trás, com o corpo encostado na chapa, e apertar a porca M7 pela frente.
9. **Capô GT3:** só depois de apertar o parafuso central da chapa `(0; 43,50)` (passo 5), porque o capô cobre a cabeça dele. Encaixar a chave do capô no entalhe da chapa e, por dentro da carcaça (placa traseira ainda fora), passar 2x `M3 × 8 mm` abaulados pelos furos da aba nos insertos do capô. Não dá para entrar reto por trás: a parede de trás da carcaça cobre esse ponto. Usar a chave Allen de 2 mm de ponta esférica, inclinada uns `18–25°` para baixo, entrando pela abertura da placa traseira.
   - **Para tirar o capô:** tirar a placa traseira e soltar os 2 M3 por dentro.

### Fase 5 — Elétrica e testes (antes de fechar)
1. **Parafusar a Pico no berço** com 4x `M2 × 6 mm`.
2. **Ligar as entradas** (1 fio por entrada + GND comum em cadeia): 12 botões, 2 shifters, 3 encoders (só `A`, `B` e GND; o clique não é ligado). Seguir o mapa de pinos e os cortes da seção 1.8.
3. **Ligar o USB:** soldar o plugue micro-USB no rabicho, encaixar na Pico e unir ao GX12 pelo JST-XH de 4 vias.
4. **Gravar o firmware.** *(A definir, seção 1.7.)*
5. **Testar todas as entradas no PC** (`joy.cpl` no Windows) **antes** de fechar a placa traseira.

### Fase 6 — Fechamento
1. **Acomodar os fios** dos shifters e do USB sem esmagar nenhum contra os espaçadores.
2. **Fechar a placa traseira** com 9x `M3 × 10 mm` chatos, um em cada espaçador.
3. **Knobs:** abrir rosca M3 no furo lateral de cada knob, alinhar o furo em D com a face plana do eixo, encaixar até o eixo bater no fundo do furo (fica **2,5 mm de folga até a chapa** com o eixo de 17 mm) e travar com o parafuso `M3 × 6 mm` sem cabeça sobre a face plana do eixo.
4. **Enrolar a fita de borracha** nos grips.
5. **Teste final** de todas as entradas depois do aperto. Só então aplicar trava-rosca azul nos parafusos dos espaçadores.
