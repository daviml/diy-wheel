# Checklist de Componentes no Modelo 3D — Volante AMR GT3

> Controle de todos os componentes do projeto (peças estruturais, eletrônica, mecânica dos shifters, insertos e parafusos) e o status de cada um no visualizador 3D (`viewer/`).
> Para compras e especificações completas, consulte [LISTA_DE_PECAS.md](LISTA_DE_PECAS.md) e [PLANO_CUSTOMIZACAO.md](PLANO_CUSTOMIZACAO.md).

---

## 1. Peças em Alumínio (Corte Próprio)

- [x] **1x Chapa Frontal (`AMR FrontPlate.stl` — 5 mm)** — furos de LED fechados e 12 furos adaptados para botões `PBS-33B`
- [x] **1x Placa Traseira (`AMR RearPlate.stl` — 4 mm)** — furação 70 mm (QR), shifters e recorte GX12-4
- [x] **2x Abas dos Shifters (`AMR Paddle.stl` — 4 mm)** — borboleta esquerda e direita

---

## 2. Peças em Impressão 3D — FDM (PETG / ABS Preto)

- [x] **1x Carcaça (`AMR Enclosure.stl`)** — paredes laterais dos thumb encoders lisas e **2 furos traseiros opcionais fechados**
- [x] **1x Berço Isolante da Pi Pico (`Pico_Cradle.stl`)** — centralizado em `X = 0, Z = -15 mm` na face interna do `FrontPlate` (fita 3M VHB + 4 torrezinhas M2)
- [x] **2x FrontSteps (`FrontStepL 3D.stl` / `FrontStepR 3D.stl`)** — adaptados para os botões `PBS-33B`
- [x] **2x Surrounds (`SurroundL.stl` / `SurroundR.stl`)** — adaptados para os botões `PBS-33B`
- [x] **4x Grips (`GripFL/BL/FR/BR`)** — esquerdo/direito, dianteiro/traseiro
- [x] **4x Cantos (`CornerFL/BL/FR/BR FDM.stl`)** — esquerdo/direito, dianteiro/traseiro
- [x] **3x Rotary Knobs (`Rotary Knob.stl`)** — knobs dos 3 encoders rotativos frontais
- [x] **2x Corpos dos Shifters (`Shifter_Body.stl`)** — esquerdo e direito
- [x] **2x Alavancas dos Shifters (`Shifter_Lever.stl`)** — esquerda e direita

---

## 3. Eletrônica

- [x] **12x Botões de Rosca `PBS-33B` 12 mm (frontais, sem LED)** — modelados e encaixados no `FrontPlate` *(os 2 traseiros foram removidos do projeto)*
- [x] **1x Raspberry Pi Pico (RP2040)** — `51 × 21 mm`, 4 furos M2 (`47 × 11,4 mm`), encaixada no `Pico_Cradle.stl`
- [ ] **3x Encoders Rotativos EC11** — corpo `12 × 12 mm` + rosca M7/porca + eixo D 6 mm atrás dos 3 `Rotary Knobs`
- [ ] **2x Microswitches Omron SS-5** — `19,8 × 6,4 × 10,2 mm`, 1 dentro de cada `Shifter Body`
- [ ] **1x Conector USB de Painel GX12-4** — conector circular metálico no recorte da `Rear Plate`

---

## 4. Mecânica dos Shifters Magnéticos (Par Completo)

- [ ] **4x Ímãs de Neodímio N52 (`Ø 15 × 5 mm`)** — 2 por shifter (1 no `Body` + 1 na `Lever`)
- [ ] **4x Rolamentos com Flange `F683zz` (`3 × 7 × 3 mm`)** — 2 por shifter (pivô da alavanca)
- [ ] **4x Arruelas Finas M3 (`M3 × 5 mm OD × 0,5 mm`)** — 2 por shifter (entre parafuso e rolamento)

---

## 5. Espaçadores Estruturais e Insertos Metálicos

- [ ] **9x Espaçadores Sextavados `M3 × 22 mm`** — aço, entre `Front Plate` e `Rear Plate`
- [ ] **30x Heat Inserts M3 longos (`M3 × 4,2 OD × 6 mm`)** — latão (até 22x no `Enclosure` + 8x nos 2 `Shifter Body`)
- [ ] **12x Heat Inserts M3 curtos (`M3 × 4,2 OD × 4 mm`)** — latão (6x por `Shifter Lever`: 2 pivô + 4 paddle)
- [ ] **4x Heat Inserts M2.5 (`M2.5 × 4,0 OD × 6 mm`)** — latão (2x em cada `Corner` frontal FL/FR)
- [ ] **4x Heat Inserts M4 (`M4 × 6,0 OD × 6 mm`)** — latão (2x em cada `Grip` frontal FL/FR)

---

## 6. Parafusos (Allen Preto Oxidado / Inox)

- [ ] **18x `M3 × 8 mm` Abaulada (*Button Head*)** — 8x paddles + 8x shifters na `Rear Plate` + 2x espaçadores no `Front Plate`
- [ ] **16x `M3 × 10 mm` Chata/Escareada (*Countersunk*)** — 7x `Rear Plate` + 7x `Front Plate` + 2x fechamento dos espaçadores centrais
- [ ] **4x `M3 × 10 mm` Abaulada (*Button Head*)** — 2x por shifter (pivô dos rolamentos `F683zz`)
- [ ] **6x `M3 × 16 mm` Chata/Escareada (*Countersunk*)** — 3x cada lado (`Surrounds` + `FrontSteps` no `Front Plate`)
- [ ] **4x `M2 × 10 mm` Cilíndrica (*Cap Head*)** — 2x por shifter (microswitches `Omron SS-5`)
- [ ] **4x `M2 × 5–6 mm` Cilíndrica/Abaulada** — fixação da Raspberry Pi Pico nas 4 torrezinhas do `Pico_Cradle.stl`
- [ ] **4x `M2.5 × 22 mm` Cilíndrica (*Cap Head*)** — 2x cada lado (`Corners` no `Front Plate`)
- [ ] **4x `M4 × 22 mm` Cilíndrica (*Cap Head*)** — 2x cada lado (`Grips` no `Front Plate`)
- [ ] **3x `M5 × 12 mm` Abaulada (*Button Head*)** — fixação do Hub / Quick Release 70 mm na `Rear Plate` *(ou 6x conforme o QR)*
- [ ] **3x `M3 × 4 mm` Sem cabeça (*Grub / Set Screw*)** — fixação dos 3 `Rotary Knobs` nos encoders EC11
