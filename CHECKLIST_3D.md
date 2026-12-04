# Checklist de Componentes no Modelo 3D — Volante AMR GT3

> Controle de todos os componentes do projeto (peças estruturais, eletrônica, mecânica dos shifters, insertos e parafusos) e o status de cada um no visualizador 3D (`viewer/`).
> Para compras e especificações completas, consulte [LISTA_DE_PECAS.md](LISTA_DE_PECAS.md) e [PLANO_CUSTOMIZACAO.md](PLANO_CUSTOMIZACAO.md).

---

## 1. Peças em Alumínio (Corte Próprio)

- [x] **1x Chapa Frontal (`AMR FrontPlate.stl` — 4 mm, lisa, sem rebaixos)** — ocupa `Y = 1..5` (face de trás no mesmo lugar da original); 12 furos `Ø 12,2 mm` (botões de metal de 12 mm), 3 furos `Ø 7,2 mm` (rosca M7 dos EC11, em `(±33; 11,5)` e `(0; −52)`), **9 escareados M3 feitos à mão na face da frente** (`Ø 6,6 × 90°`), rasgos dos thumb encoders e furos de LED fechados
- [x] **1x Placa Traseira (`AMR RearPlate.stl` — 4 mm)** — furação 70 mm (QR), shifters e recorte GX12-4
- [x] **2x Abas dos Shifters (`AMR Paddle.stl` — 4 mm)** — borboleta esquerda e direita

---

## 2. Peças em Impressão 3D — FDM (PETG / ABS Preto)

- [x] **2x Metades da Carcaça (`AMR Enclosure L.stl` / `AMR Enclosure R.stl`)** — cortada em `X = 0`, `139 × 173 mm` cada, coladas com super bonder; laterais dos thumb encoders lisas por fora e por dentro (bloco interno de reforço removido, parede com 3 mm), 2 furos traseiros fechados e apoios sem uso removidos
- [x] **4x Pinos de Emenda (`Enclosure Pin.stl`)** — `Ø 5 × 12 mm`, em furos `Ø 5,3 × 6,5 mm` nos blocos de cima e de baixo
- [x] **1x Capô GT3 (`GT3 Hood.stl`)** — encaixa no entalhe da chapa, preso por 2x `M3 × 8 mm` por trás da aba da carcaça em 2 insertos `M3 × 4 mm`
- [x] **3x Letras GT3 brancas (`GT3 Letters.stl`)** — `13,65 × 8,0 × 1,6 mm` cada, coladas no rebaixo de `0,8 mm` do painel do capô (folga `0,1` por lado), `0,8 mm` em relevo
- [x] **1x Berço Isolante da Pi Pico (`Pico_Cradle.stl`)** — centralizado em `X = 0, Z = -15 mm` na face interna do `FrontPlate` (fita 3M VHB + 4 torrezinhas M2 em `47 × 11,4 mm`, furo `Ø 1,8` passante de 5,5 mm)
- [x] **2x Molduras Frontais (`FrontCoverL Metal.stl` / `FrontCoverR Metal.stl`)** — `FrontStep` + `Surround` unidos em uma peça só por lado (`Y = -8..+1`, imprime com a face de trás na mesa), 6 furos `Ø 12,2 mm` por lado com rebaixo `Ø 14 × 2 mm` (fundo em `Y = −2,5`) para o flange do botão de metal
- [x] **4x Grips FDM (`GripLF/LB/RF/RB FDM.stl`, os mesmos da impressão)** — esquerdo/direito, dianteiro/traseiro *(os 2 dianteiros com o lábio que abraça a chapa reduzido de 5 para 4 mm)*
- [x] **4x Cantos (`CornerFL/BL/FR/BR FDM.stl`)** — esquerdo/direito, dianteiro/traseiro; furos para `M3 × 20 mm` (traseiros `Ø 3,4` com rebaixo `Ø 6,2`, dianteiros com furo de inserto `M3 × 6 mm`)
- [x] **3x Rotary Knobs (`Rotary Knob.stl`)** — knobs dos 3 encoders rotativos frontais *(com rebaixo inferior `Ø 12,4 × 2,0 mm` sobre a bucha M7 e furo em D; base a `2,5 mm` da chapa, com o eixo de 17 mm batendo no fundo do furo)*
- [x] **2x Corpos dos Shifters (`Shifter_Body.stl`)** — esquerdo e direito
- [x] **2x Alavancas dos Shifters (`Shifter_Lever.stl`)** — esquerda e direita

---

## 3. Eletrônica

- [x] **12x Botões de metal 12 mm, cabeça alta, pino de solda (frontais, sem LED)** — flange `Ø 13,2 × 2`, rosca de `11 mm`; presos por cima das molduras, com a porca atrás do `FrontPlate` *(os 2 traseiros foram removidos do projeto)*
- [x] **1x Raspberry Pi Pico (RP2040)** — `51 × 21 mm`, 4 furos M2 (`47 × 11,4 mm`), encaixada no `Pico_Cradle.stl`
- [x] **3x Encoders Rotativos EC11 (eixo `20 mm` Half Shaft **serrado em 3 mm** → 17 mm, como no 3D, rosca M7 de `7 mm`, 5 pinos c/ push)** — corpo `11,8 × 12,0 × 6,5 mm` + rosca M7×0,75 + porca M7 + eixo D 6 mm encaixados na `FrontPlate` atrás dos 3 `Rotary Knobs`
- [x] **2x Microswitches Omron SS-5** — `19,8 × 6,4 × 10,2 mm` (furação `9,5 mm`, pin plunger + 3 terminais de solda), encaixados nos 2 `Shifter Body`
- [x] **1x Conector USB de Painel GX12-4** — corpo metálico `M12 × 1,0` + flange `Ø 15 mm` + isolador baquelite + 4 pinos/copos de solda + arruela/porca M12 no recorte da `Rear Plate`

---

## 4. Mecânica dos Shifters Magnéticos (Par Completo)

- [x] **4x Ímãs de Neodímio N52 (`Ø 15 × 5 mm`)** — 2 por shifter (1 no `Body` em `Z = -9,0..-4,0` + 1 na `Lever` em `Z = -1,75..+3,25`)
- [x] **4x Rolamentos com Flange `F683zz` (`3 × 7 × 3 mm`, flange `Ø 8,1 × 0,8 mm`)** — 2 por shifter (pivô da alavanca em `Y = -3,4` e `Y = +24,4`)
- [x] **4x Arruelas Finas M3 (`M3 × 5 mm OD × 0,5 mm`)** — 2 por shifter (latão, entre parafuso pivô e pista interna do rolamento `F683zz`)

---

## 5. Espaçadores Estruturais e Insertos Metálicos

- [x] **9x Espaçadores Sextavados `M3 × 22 mm`** — inox, `4,6 mm` entre faces, entre `Front Plate` e `Rear Plate` (7x nos alojamentos da `Enclosure` + 2x livres em `±57,75, -10,87`)
- [x] **18x Heat Inserts M3 longos (`M3 × 4,2 OD × 6 mm`)** — latão (6x nos pontos reais usados da `Enclosure` + 8x nos 2 `Shifter Body` + 4x nos `Corner` frontais FL/FR, 2 em cada)
- [x] **14x Heat Inserts M3 curtos (`M3 × 4,2 OD × 4 mm`)** — latão (6x por `Shifter Lever`: 2 pivô + 4 paddle + 2x no capô GT3)
- [x] **4x Heat Inserts M4 (`M4 × 6,0 OD × 6 mm`)** — latão (2x em cada `Grip` frontal FL/FR)

---

## 6. Parafusos (Allen Preto Oxidado / Inox — 100% medidas comerciais padrão)

- [x] **18x `M3 × 8 mm` Abaulada (*Button Head*)** — 8x paddles + 8x shifters na `Rear Plate` + 2x capô GT3 (por trás da aba da carcaça)
- [x] **18x `M3 × 10 mm` Chata/Escareada (*Countersunk*)** — 9x `Rear Plate` (todos os 9 espaçadores) + 9x `Front Plate` (7 espaçadores + 2 insertos inferiores da `Enclosure`)
- [x] **4x `M3 × 10 mm` Abaulada (*Button Head*)** — 2x por shifter (pivô dos rolamentos `F683zz`)
- [x] **6x `M3 × 16 mm` Chata/Escareada (*Countersunk*)** — 3x cada lado (`FrontCover` + `Front Plate` → 2 insertos da carcaça + 1 espaçador)
- [x] **4x `M2 × 10 mm` Cilíndrica (*Cap Head*)** — 2x por shifter (microswitches `Omron SS-5`)
- [x] **4x `M2 × 6 mm` Cilíndrica (*Cap Head*)** — fixação da Raspberry Pi Pico nas 4 torrezinhas do `Pico_Cradle.stl`
- [x] **4x `M3 × 20 mm` Cilíndrica (*Cap Head*, DIN 912)** — 2x cada lado (`Corners` no `Front Plate`: furo `Ø 3,4` na chapa e no canto traseiro, inserto `M3 × 6 mm` no canto dianteiro)
- [x] **4x `M4 × 20 mm` Cilíndrica (*Cap Head*)** — 2x cada lado (`Grips` no `Front Plate` — *ajustado de 22 mm p/ 20 mm padrão comercial*)
- [x] **3x `M5 × 12 mm` Abaulada (*Button Head*)** — fixação do Hub / Quick Release 70 mm na `Rear Plate` *(a placa só tem 3 furos, a 120° em círculo de 70 mm)*
- [x] **3x `M3 × 6 mm` Sem cabeça (*Grub / Set Screw*)** — reserva dos 3 `Rotary Knobs` (o giro é travado pelo furo em D)
