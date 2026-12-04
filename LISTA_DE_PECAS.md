# Lista Completa de Peças e Materiais (BOM) — Volante AMR GT3 DIY Econômico

> **Uso deste documento:** Checklist completo de compras e orçamentos (Alumínio, Impressão 3D, Eletrônica, Shifters, Parafusos, Insertos e Consumíveis).
> Para as alterações planejadas no CAD e o manual de montagem passo a passo, consulte [PLANO_CUSTOMIZACAO.md](PLANO_CUSTOMIZACAO.md).

### Resumo das Decisões Fechadas
- **Alumínio:** `Front Plate` (**4 mm**, lisa, sem rebaixos — liga 5052 ou 6061), `Rear Plate` (4 mm) e `2x Paddles` (4 mm — apenas as abas) — corte e furação próprios.
- **Impressão 3D:** **FDM** em plástico rígido preto (**PETG ou ABS** — melhor equilíbrio entre resistência e baixo custo).
- **Grips:** **No Suede / FDM** (tamanho padrão, será aplicada fita de borracha tipo guidão de moto por cima).
- **Placa eletrônica:** **Raspberry Pi Pico (RP2040)** — ligação **direta** de todos os botões/encoders nos 26 GPIOs (sem matriz, sem diodos, com 4 furos M2 de fixação).
- **Controles finais (tudo sem LED):**
  - **12x** botões frontais de **metal, 12 mm, cabeça alta, pino de solda**, sem LED (10 originais + 2 no lugar dos funky switches), presos por cima das molduras
  - **3x** rotativos frontais (**EC11** barato, com push)
  - **2x** shifters magnéticos
  - ❌ **Removidos:** 2x thumb encoders, 2x funky switches, 2x botões traseiros (furos da carcaça fechados), PCB original, todos os LEDs, Lightguards e Button Caps SLA.

---

## 1. Peças em Alumínio (Corte e Furação Próprios)

| Status | Peça | Arquivo Base | Material / Espessura | Qtd | Observações |
| :---: | --- | --- | --- | :---: | --- |
| [ ] | **Chapa Frontal (`Front Plate`)** | `fabricacao/aluminio/chapa-frontal.dxf` | Alumínio natural **5052 ou 6061 — 4 mm** | **1** | Versão adaptada: 4 mm lisa, 12 furos `Ø 12,2`, 3 furos `Ø 7,2`, 9 escareados M3 na frente (feitos à mão, fora do DXF). Também em SVG e gabaritos A4/A3. **Não usar o `.step` original** de `manufacturing/` (5 mm, com rebaixo e furação antiga) |
| [ ] | **Placa Traseira (`Rear Plate`)** | `fabricacao/aluminio/placa-traseira.dxf` | Alumínio natural — **4 mm** | **1** | Furação padrão 70 mm (Quick Release) + furos dos shifters + recorte conector USB |
| [ ] | **Abas dos Shifters (`Paddle`)** | `fabricacao/aluminio/aba-do-shifter.dxf` | Alumínio natural — **4 mm** | **2** | Apenas a borboleta/aba onde os dedos encostam (1 esquerda + 1 direita) |

> **Nota:** escarear os furos M3 dos parafusos cabeça chata (`M3 × 10 mm` e `M3 × 16 mm`) com escareador manual.

---

## 2. Peças para Impressão 3D — FDM (PETG ou ABS Preto)

> **Recomendação para a empresa de impressão 3D:**
> - **Material:** **PETG** ou **ABS** preto (mais resistente que PLA comum e muito mais barato que MJF Nylon).
> - **Shifters (`Body.stl` e `Lever.stl`):** camada `≤ 0,20 mm` (ideal `0,12–0,16 mm`), preenchimento `≥ 50–60%`, `4+` perímetros, `4+` camadas topo/base. **Nunca imprimir em resina SLA.**
> - **Demais peças do volante:** camada `0,16–0,20 mm`, preenchimento `30–40%`, `3–4` perímetros.

### 2.1. Lista Exata de Arquivos para Enviar (28 peças; 31 com o jogo reserva das letras)
> Todos os arquivos estão em `fabricacao/impressao-3d/` (19 arquivos, com a quantidade no nome). As 28 peças são o volante completo; pedindo **2 jogos de letras** (recomendado, são minúsculas) o pedido fica com **31 peças**. O zip `fabricacao/volante-amr-gt3_impressao-3d.zip` tem a mesma pasta.

| Status | Peça | Arquivo Base | Qtd | Observações |
| :---: | --- | --- | :---: | --- |
| [ ] | **Carcaça, metade esquerda** | `01_carcaca-esquerda_x1.stl` | **1** | `139 × 173 mm`, cabe em mesa comum. Imprimir com a face da frente na mesa |
| [ ] | **Carcaça, metade direita** | `02_carcaca-direita_x1.stl` | **1** | Idem. As duas metades são coladas com super bonder |
| [ ] | **Pino de emenda da carcaça** | `03_pino-da-carcaca_x4.stl` | **4** | `Ø 5 × 12 mm`, alinham as duas metades |
| [ ] | **Capô GT3** | `04_capo-gt3_x1.stl` | **1** | Rebaixo das letras para cima; suporte só sob a aba de baixo. Recebe 2 insertos `M3 × 4 mm` |
| [ ] | **Letras GT3 (brancas)** | `19_letras-gt3-brancas_x1.stl` | **3** (1 jogo) + 3 de reserva | **Branco.** `13,65 × 8,0 × 1,6 mm` cada, traço `1,6 mm`; coladas no rebaixo de `0,8 mm` do capô (folga `0,1` por lado), ficam `0,8 mm` em relevo. Pedir 2 jogos |
| [ ] | **Berço da Pi Pico** | `05_berco-da-pico_x1.stl` | **1** | Torres M2 em `47 × 11,4 mm`; colado na face interna do `Front Plate` com fita 3M VHB |
| [ ] | **Grip Dianteiro Esquerdo** | `08_punho-frente-esquerdo_x1.stl` | **1** | Versão com lábio de 4 mm para a chapa de 4 mm (vai fita de borracha por cima) |
| [ ] | **Grip Traseiro Esquerdo** | `10_punho-tras-esquerdo_x1.stl` | **1** | Tamanho padrão |
| [ ] | **Grip Dianteiro Direito** | `09_punho-frente-direito_x1.stl` | **1** | Versão com lábio de 4 mm para a chapa de 4 mm |
| [ ] | **Grip Traseiro Direito** | `11_punho-tras-direito_x1.stl` | **1** | Tamanho padrão |
| [ ] | **Canto Dianteiro Esquerdo** | `12_canto-frente-esquerdo_x1.stl` | **1** | Versão FDM recuada 1 mm para a chapa de 4 mm. Recebe 2 insertos `M3 × 6 mm` (furo `Ø 4,1 → 3,45`) |
| [ ] | **Canto Traseiro Esquerdo** | `14_canto-tras-esquerdo_x1.stl` | **1** | Igual ao original, com os 2 furos abertos para M3: passante `Ø 3,4` e rebaixo da cabeça `Ø 6,2` |
| [ ] | **Canto Dianteiro Direito** | `13_canto-frente-direito_x1.stl` | **1** | Versão FDM recuada 1 mm para a chapa de 4 mm. Recebe 2 insertos `M3 × 6 mm` (furo `Ø 4,1 → 3,45`) |
| [ ] | **Canto Traseiro Direito** | `15_canto-tras-direito_x1.stl` | **1** | Igual ao original, com os 2 furos abertos para M3: passante `Ø 3,4` e rebaixo da cabeça `Ø 6,2` |
| [ ] | **Moldura Frontal Esquerda** | `06_moldura-frontal-esquerda_x1.stl` | **1** | `FrontStep` + `Surround` unidos em uma peça, com 6 furos `Ø 12,2` e rebaixo `Ø 14 × 2 mm` para o flange do botão de metal; imprimir com a face de trás na mesa |
| [ ] | **Moldura Frontal Direita** | `07_moldura-frontal-direita_x1.stl` | **1** | Idem |
| [ ] | **Rotary Knob** | `16_knob-do-seletor_x3.stl` | **3** | Rebaixo `Ø 12,4 × 2 mm` na base para a bucha M7 e **furo em D** no fundo (chaveta de 3,3 mm que encaixa na face plana do eixo do EC11) |
| [ ] | **Corpo do Shifter** | `17_shifter-corpo_x2.stl` | **2** | **Obrigatório FDM (nunca SLA)** |
| [ ] | **Alavanca do Shifter** | `18_shifter-alavanca_x2.stl` | **2** | **Obrigatório FDM (nunca SLA)** |

### 2.2. Peças 3D DESCARTADAS (NÃO enviar para orçamento!)
- ❌ `AMR FrontPlate.stl`, `AMR RearPlate.stl`, `AMR Paddle.stl` → serão em **alumínio**.
- ❌ `AMR Cap Sprue.stl` e `AMR Cap Sprue FLAT.stl` → substituídos por **botões de rosca**.
- ❌ Toda a pasta `Lightguards/` (9 arquivos) → **sem LEDs indicadores**.
- ❌ `Thumb Knob.stl` → **thumb encoders removidos**.
- ❌ `Funky Knob.stl` → **funky switches substituídos por botões de rosca**.
- ❌ Todas as variantes não escolhidas (`SLA/`, `MJF/`, `Yes Suede/`) e as carcaças originais de `manufacturing/` (`AMR Enclosure.stl` e `AMR EnclosureSplit L/R.stl`).
- ❌ Arquivos sem uso em `viewer/models/`: `FrontCoverL/R.stl` (molduras da versão com `PBS-33B`), `FrontStepL/R 3D`, `SurroundL/R`, `Lightguards`, `Funky Knob`, `Thumb Knob`, `GT3 Inlay` (tinta da versão antiga do capô) e os punhos `MJF` (não são mais usados nem no visualizador, que agora mostra os punhos FDM que vão para impressão).

---

## 3. Eletrônica (Placa, Botões, Encoders, Switches e Cabos)

### Contagem de Entradas (Total: 20 pinos; o clique dos 3 EC11 não é ligado)
- `12x` botões frontais + `2x` shifters = **14 pinos**
- `3x` encoders rotativos EC11 (`A` + `B` de cada) = **6 pinos** *(+ 3 pinos se usar o botão push `SW` de cada EC11)*

### 3.1. Placa / Microcontrolador (Definida)
| Status | Componente | GPIOs | Conexão PC | Qtd | Estimativa | Observações |
| :---: | --- | :---: | --- | :---: | :---: | --- |
| [ ] | **Raspberry Pi Pico (RP2040)** *(versão USB-C ou Micro-USB)* | **26 livres** | USB-HID nativo | **1** | R$ 20 – 35 | **Mais fácil de instalar e soldar:** tem 4 furos M2 nos cantos, fileira simples de pinos, vários pinos GND espalhados e lê todas as 20 entradas **direto sem matriz e sem diodos** |

### 3.2. Botões, Encoders, Switches e Conexão USB
| Status | Componente | Especificação | Qtd Exata | Sugestão Compra | Observações |
| :---: | --- | --- | :---: | :---: | --- |
| [ ] | **Botões de Metal (Frontais)** | **Metal 12 mm, cabeça alta (*High Head*), pino de solda (*Welding Foot*)**, momentâneo NA, sem LED, 2 terminais. Medidas do anúncio: flange `Ø 13,2 × 2`, atuador `Ø 10`, rosca M12 de `11 mm`, pinos de `4,5 mm` | **12** | **14** | ~R$ 3,14 a unidade no AliExpress em 04/12/2026 (+ imposto). **Comprar 2 ou 3 primeiro** para medir (flange, rosca, altura da cabeça) e sentir o clique antes de imprimir as molduras |
| [ ] | **Rotativos Frontais** | Encoder rotativo **EC11 eixo 20 mm half shaft** (eixo D 6 mm, **rosca M7 de 7 mm**, 20 pulsos, com push) | **3** | 4 | Serrar **3 mm** da ponta do eixo (fica com 17 mm) e testar com o knob: ele deve ficar a uns `2,5 mm` da chapa, livre da porca M7. Só tirar mais 1 mm se o knob ficar alto demais (com 16 mm ele fica a `1,5 mm` da chapa e a porca entra `0,5 mm` no rebaixo `Ø 12,4` do knob; só serve porca de até `10,7 mm` entre faces). O de 15 mm tem rosca de 5 mm e **não prende** na chapa de 4 mm. **Conferir no desenho do anúncio que a bucha roscada tem 7 mm**: existe EC11 genérico de 20 mm com bucha de 5 mm |
| [ ] | **Microswitches dos Shifters** | **Omron SS-5** (ou genérico com passo de furação **9,5 mm**) | **2** | 4 | Remover haste se houver; usar pinos `C` e `NO` |
| [ ] | **Conector USB de Painel** | **GX12-4 pinos** (macho + fêmea) | **1** | 1 | Encaixa no recorte da `Rear Plate` |
| [ ] | **Cabo USB Espiralado** | Cabo USB-A 4 vias (dados + energia) | **1** | 1 | Precisa ter os 4 fios (`5V`, `GND`, `D+`, `D−`) |
| [ ] | **Plugue USB macho de soldar** | Micro-USB (ou USB-C, igual ao da Pico comprada), corpo curto, até 12 mm para fora da placa | **1** | 2 | Vai encaixado na Pico; recebe os 4 fios do GX12 |
| [ ] | **Conector JST-XH 2,54 mm (par macho + fêmea com terminais)** | 2 vias (shifters) e 4 vias (USB) | **2 de 2 vias + 1 de 4 vias** | kit sortido | Deixam a placa traseira sair inteira ao abrir o volante |
| [ ] | **Fios Flexíveis** | Fio cabinho **26 AWG** (cores variadas) | ~4,5 m | 10 m | Ligação direta: 1 fio por entrada + 1 fio GND comum em cadeia (sem diodos!) |

---

## 4. Mecânica dos Shifters Magnéticos (Par Completo — 2x)

| Status | Componente | Especificação | Qtd (Par) | Sugestão Compra | Onde vai |
| :---: | --- | --- | :---: | :---: | --- |
| [ ] | **Ímã de Neodímio** | Disco **Ø 15 × 5 mm N52** | **4** | 6 | 2 por shifter (corpo + alavanca) |
| [ ] | **Rolamento com Flange** | **F683zz** (`3 × 7 × 3 mm`) | **4** | 6 | 2 por shifter (pivô/eixo da alavanca) |
| [ ] | **Arruela Fina M3** | **M3 × 5 mm OD × 0,5 mm** (máx. 6 mm OD — latão ou aço) | **4** | 10 | 2 por shifter (entre parafuso e rolamento) |

---

## 5. Lista Completa de Parafusos (Volante + Par de Shifters)

> Todos recomendados em **aço carbono preto (oxidado)** ou **inox**, cabeça Allen (sextavado interno).

| Status | Medida | Tipo de Cabeça | Qtd Exata | Sugestão Compra | Onde vai |
| :---: | --- | --- | :---: | :---: | --- |
| [ ] | **M3 × 8 mm** | Abaulada Allen (*Button Head*) | **18** | 25 | 8x abas (paddles) nas alavancas + 8x corpos dos shifters na `Rear Plate` + 2x capô GT3 (por trás da aba da carcaça) |
| [ ] | **M3 × 10 mm** | Chata/Escareada Allen (*Countersunk*) | **18** | 25 | 9x `Rear Plate` (um em cada espaçador) + 9x `Front Plate`: 7 nos espaçadores + 2 nos insertos de baixo da carcaça, em `(±84; −76,8)`. Todos em escareado `Ø 6,6 × 90°` feito à mão |
| [ ] | **M3 × 10 mm** | Abaulada Allen (*Button Head*) | **4** | 8 | 2x por shifter — pivô dos rolamentos `F683zz` |
| [ ] | **M3 × 16 mm** | Chata/Escareada Allen (*Countersunk*) | **6** | 10 | 3x cada lado — atravessam a `Moldura Frontal` e o `Front Plate`: 2 pegam em insertos da carcaça, em `(±128,5; 58,7)` e `(±65,7; −62,0)`, e 1 no espaçador de `(±69,8; 26,5)`. O escareado fica na moldura, não na chapa |
| [ ] | **M2 × 10 mm** | Cilíndrica Allen (*Cap Head*) | **4** | 10 | 2x por shifter — fixação dos microswitches `Omron SS-5` |
| [ ] | **M2 × 6 mm** | Cilíndrica Allen (*Cap Head*) | **4** | 10 | Fixação da Raspberry Pi Pico nas 4 torrezinhas do `Pico_Cradle.stl` |
| [ ] | **M3 × 20 mm** | Cilíndrica Allen (*Cap Head*, DIN 912) | **4** | 8 | 2x cada lado — entram pelo canto traseiro, atravessam a chapa e prendem no inserto do canto dianteiro *(medida padrão comercial; engata 4 mm no inserto)* |
| [ ] | **M4 × 20 mm** | Cilíndrica Allen (*Cap Head*) | **4** | 8 | 2x cada lado — entram pelo punho traseiro, atravessam a chapa e prendem no inserto do punho dianteiro *(medida padrão comercial; engata 4 mm no inserto)* |
| [ ] | **M5 × 12 mm** | Abaulada Allen (*Button Head*) | **3** | 6 | Fixação do cubo na `Rear Plate`, por dentro do volante. A placa tem só 3 furos (a 120°, círculo de 70 mm) |
| [ ] | **M3 × 6 mm** | Sem cabeça (*Grub / Set Screw*) | **3** | 6 | Reserva dos 3 `Rotary Knobs`: quem trava o giro é o furo em D do knob; o parafuso só impede o knob de sair do eixo |

---

## 6. Insertos Metálicos e Espaçadores Estruturais (Para FDM)

| Status | Item | Especificação | Qtd Exata | Sugestão Compra | Onde vai |
| :---: | --- | --- | :---: | :---: | --- |
| [ ] | **Espaçador Sextavado M3** | **M3 × 22 mm** fêmea-fêmea, inox 304, sextavado de **4,6 mm entre faces / 5,2 mm entre cantos** (o do link do BOM original: `aliexpress.com/item/1005006060540257.html`, variação `M3` + `22mm (10Pcs)`) | **9** | 10 | Estrutura interna entre `Front Plate` e `Rear Plate`. O alojamento da carcaça tem `5,26 mm` entre faces: entra o de 4,6 (justo nos cantos) e o de 5,0; **o de 5,5 mm não entra** |
| [ ] | **Heat Insert M3 longo** | **M3 × 4,2 mm OD × 6 mm L** (latão) | **18** | 20 | 6x no `Enclosure` (4 dos parafusos das molduras + 2 dos parafusos de baixo da chapa frontal) + 8x nos 2 `Shifter Body` (4 por shifter) + 4x nos `Corner` frontais (2 em cada, FL e FR) |
| [ ] | **Heat Insert M3 curto** | **M3 × 4,2 mm OD × 4 mm L** (latão) | **14** | 20 | 6x por `Shifter Lever` (2 pivô + 4 fixação do paddle) + 2x no capô GT3 |
| [ ] | **Heat Insert M4** | **M4 × 6,0 mm OD × 6 mm L** (latão) | **4** | 10 | 2x em cada `Grip` frontal (FL e FR) |

---

## 7. Consumíveis e Acabamento

| Status | Item | Observações |
| :---: | --- | --- |
| [ ] | **Fita de borracha / overgrip para guidão** | Para enrolar nos `Grips` (tamanho padrão `No Suede`) |
| [ ] | **Estanho para solda + fluxo** | Soldagem dos botões, encoders, microswitches, placa e conector USB |
| [ ] | **Espaguete termo-retrátil** (2 mm e 4 mm) | Isolação de todos os terminais e pinos USB |
| [ ] | **Trava-rosca azul** (média resistência) | Para travar os parafusos dos espaçadores M3×22 mm após testes finais |
| [ ] | **Fita 3M VHB** | Colar o berço da Pico na face de trás da chapa frontal |
| [ ] | **Super bonder (cianoacrilato)** | Colar as duas metades da carcaça, os 4 pinos e as 3 letras `GT3` no capô (nas letras, de preferência em gel, uma gota no fundo do rebaixo) |
| [ ] | **Cola quente** | Organização e alívio de tensão dos fios |
| [ ] | **Cubo / espaçador 70 mm** *(comprar junto com a base, não agora)* | Precisa de **rosca M5** em 3 furos a 120° num círculo de 70 mm, diâmetro de até `~94 mm` junto à placa e uns 60 mm de comprimento |
| [ ] | *(Opcional)* **Adesivos dos rotativos** | Arquivos em `decals/` (SVG e PDF). Conferir o tamanho com o knob impresso antes de mandar cortar. Os **adesivos dos botões não servem**: foram feitos para as tampas originais da KODAI, e o botão de metal de 12 mm tem a cabeça lisa de `Ø 10 mm` |

---

## 8. Ferramentas (não entram na compra de peças)

> Lista completa no manual de montagem: [PLANO_CUSTOMIZACAO.md](PLANO_CUSTOMIZACAO.md), seção 3.

| Status | Ferramenta | Para quê |
| :---: | --- | --- |
| [ ] | **Brocas para alumínio `Ø 3,2 / 3,4 / 4,3 / 5,2 / 7,2 mm`** | Furos das chapas, se a furação for feita em casa com os gabaritos A4/A3 |
| [ ] | **Broca escalonada até 13 mm** (ou broca de `12,2 mm`) | Os 12 furos dos botões e o furo em D do conector GX12 (lima para acertar a face reta) |
| [ ] | **Broca escareadora 90°** | Os 18 escareados `Ø 6,6` das duas chapas |
| [ ] | **Macho M3** | Rosca do furo lateral dos 3 knobs (parafuso de reserva) |
| [ ] | **Ferro de solda com temperatura ajustável** (ponta cônica ou ponta de inserto) | Soldas e cravar os 36 insertos a quente |
| [ ] | **Serrinha de metal + lima** | Cortar 3 mm do eixo dos EC11 e rebarbar as chapas |
| [ ] | **Chaves Allen 1,5 / 2 / 2,5 / 3 mm** (a de 2 mm com ponta esférica) | Todos os parafusos; a esférica alcança os do capô GT3 |
| [ ] | **Alicate de corte, descascador e multímetro** | Fiação e teste de continuidade |
