# Plano de Customização, Lista de Peças e Manual de Montagem — Volante AMR GT3 (Versão DIY Econômica)

> **Status:** Planejamento registrado (nenhum arquivo CAD/STEP/STL foi modificado ainda).
> Este documento consolida as alterações planejadas sobre o projeto base **Kodai AMR v1.03** + **KODAI DIY Shifter v1.03**, a lista completa de peças (BOM), a lista completa de parafusos/ferragens e o manual de montagem adaptado.

---

## 1. Alterações Planejadas no Projeto

### 1.1. Peças em Alumínio (Corte CNC / Laser / Jato d'água)
Apenas 3 itens serão cortados em alumínio natural:
1. **`AMR_FrontPlate` (5 mm — 1x):** chapa frontal estrutural (**será modificada** antes do corte).
2. **`AMR_RearPlate` (4 mm — 1x):** placa traseira estrutural (suporte dos shifters, conector USB e furação 70 mm do Quick Release / Hub).
3. **`AMR_Paddle` (4 mm — 2x):** **apenas as abas/borboletas** onde os dedos encostam. O corpo e a alavanca do mecanismo magnético (`Shifter/Body.stl` e `Shifter/Lever.stl`) continuam em impressão 3D termoplástico.

### 1.2. Alterações no Front Plate (`AMR_FrontPlate.step`)
- **Remover todos os furos dos LEDs:** não teremos LEDs RGB indicadores no volante (nem controle de LEDs via SimHub). Os buraquinhos dos LEDs indicadores serão fechados no CAD antes de gerar o arquivo final de corte.
- **Adaptar os furos para 12 botões frontais de rosquear direto na chapa (10 originais + 2 no lugar dos Funky Switches):**
  - No projeto original, os 10 botões são switches táteis SMD (APEM 5GTH965) soldados em uma PCB custom atrás da chapa, com tampas impressas em resina SLA (`AMR Cap Sprue`) apoiadas por cima, e mais 2 Funky Switches 7-vias.
  - **Na nossa versão:** substituímos todos os 10 botões frontais **e** os 2 Funky Switches por **12 botões de pressão momentâneos baratos com rosca e porca** (padrão **12 mm** — `PBS-33B` sem LED ou 12 mm curto com LED 5V embutido), presos diretamente no `Front Plate` de alumínio e ligados com fios simples.
  - *Ação futura no CAD:* medir no `AMR_FrontPlate.step` e nos `SurroundL/R.stl` o espaço disponível para a porca de 12 mm e ajustar os 12 furos do `Front Plate` (e dos `Surrounds`, se necessário).

### 1.3. Elétrica Barata e Simplificada (Sem PCB Custom e Sem LEDs)
- **Eliminar a PCB principal da JLCPCB** (`AMR PCB v1.0` com RP2040 + 77 LEDs WS2812B) e os **módulos PCB 12Pos** (`12Pos Rotary PCB Module`).
- **Microcontrolador barato no interior:** ligar todos os botões (e demais controles mantidos) com fios simples diretamente em uma placa barata (tipo módulo **ESP32** ou equivalente):
  - **Opções recomendadas de placa barata (decidir na etapa de elétrica):**
    | Placa | Conexão com o PC | Vantagens | Pontos de atenção |
    | --- | --- | --- | --- |
    | **ESP32-S2 / ESP32-S3** (ex.: Mini / SuperMini) | **USB-HID nativo** (cabo USB) | Reconhecido direto como Joystick USB no Windows, barato (~R$ 25–40), muitos pinos GPIO | Atenção: o ESP32 clássico (WROOM-32) **não** tem USB-HID nativo |
    | **ESP32 clássico (WROOM-32)** | **Bluetooth (BLE Gamepad)** | Sem fio (se usar bateria), muito barato (~R$ 25–35) | Precisa de bateria + carregador se quiser sem fio; via USB não vira Joystick nativo |
    | **Raspberry Pi Pico (RP2040)** | **USB-HID nativo** (cabo USB) | Muito barato (~R$ 25–35), **26 GPIOs**, suporta firmware pronto **DDC / FreeJoy / SimHub** | Excelente custo-benefício para volante com fio |
    | **Arduino Pro Micro (ATmega32U4)** | **USB-HID nativo** (cabo USB) | Muito barato (~R$ 25–35), biblioteca `Joystick.h` trivial | Menos pinos (18 GPIOs — exige matriz de botões se tiver muitos inputs) |
- **Fiação simples:** fios comuns (24–26 AWG) soldados direto nos terminais dos botões/switches (usando matriz de botões com diodos 1N4148 ou ligação direta nos GPIOs + GND comum, dependendo da quantidade final de entradas).

### 1.4. Alterações no Interior (`AMR Enclosure`) e Remoção de Peças 3D
- **Repensar o interior do `Enclosure`:**
  - Sem a PCB original, ganhamos muito espaço interno para acomodar a placa barata (RP2040 Pico / ESP32-S2) com suporte/berço simples e canaletas para os fios.
  - **Fechar os 2 furos laterais dos Thumb Encoders** (removidos nesta versão).
  - **Criar suporte simples para os 3 encoders rotativos frontais EC11** (já que não vamos usar os `RotLightGuards` originais).
  - **Manter os 2 furos dos botões traseiros** (12 mm de rosca).
  - **Manter os 9 espaçadores estruturais metálicos M3×22 mm** entre `Front Plate` e `Rear Plate` (eles garantem a rigidez estrutural do volante sob torque).
- **Peças 3D que deixam de ser necessárias (economia direta na impressão 3D):**
  - ❌ `AMR Cap Sprue.stl` / `AMR Cap Sprue FLAT.stl` (não precisa mais de impressão em resina SLA!)
  - ❌ `Lightguards/` inteira (9 arquivos) — sem LEDs indicadores.
  - ❌ `Thumb Knob.stl` — thumb encoders removidos.
  - ❌ `Funky Knob.stl` — funky switches substituídos por botões de rosca.
  - ❌ `AMR FrontPlate.stl`, `AMR RearPlate.stl` e `AMR Paddle.stl` (serão cortados em alumínio).

### 1.5. Decisões Fechadas vs Pendentes (Antes de Alterar o CAD)
- [x] **Microcontrolador:** **Raspberry Pi Pico (RP2040)** — ligação direta de todas as 25 entradas nos 26 GPIOs (sem matriz, sem diodos, 4 furos M2 para fixação física).
- [x] **Botões (14x total):** **`PBS-33B` 12 mm sem LED** (12 frontais + 2 traseiros).
- [x] **Controles definidos:** 12x botões frontais de rosca (10 + 2 ex-funky), 2x botões traseiros, 3x rotativos frontais (EC11), 2x shifters magnéticos. Thumb encoders removidos.
- [x] **Impressão 3D:** **FDM** em **PETG ou ABS preto** (melhor custo-benefício entre resistência e preço).
- [x] **Grips:** **No Suede / FDM** (tamanho padrão — vai fita de borracha tipo guidão de moto por cima).
- [x] **Corners & FrontSteps:** versão lisa (`Corners/FDM/` e `FrontStepL/R 3D.stl`), ideal para FDM preto sem envelopamento.
- [ ] **Quick Release / Hub:** definir depois (a `Rear Plate` já tem furação padrão 70 mm).

---

## 2. Lista Completa de Peças e Parafusos (BOM)

A lista completa de compras e orçamentos — com checkboxes de controle, quantidades exatas, margem de compra extra, alumínio, impressão 3D (incluindo o que **não** imprimir), eletrônica barata, mecânica dos shifters, parafusos, insertos metálicos e consumíveis — está no documento dedicado:

➡️ **[LISTA_DE_PECAS.md](LISTA_DE_PECAS.md)**

---

## 3. Manual de Montagem Completo (Versão Customizada)

> Adaptado de `docs/AMR Assembly Manual.pdf` e `docs/DIY Shifter Assembly Guide.pdf` para a nossa versão com alumínio + botões de rosca + elétrica barata (sem PCB original e sem LEDs).

### Ferramentas Necessárias
- Ferro de solda (com controle de temperatura: ~240 °C para PLA/PETG, ~270 °C para MJF Nylon) + estanho
- Jogos de chaves Allen métricas (1,5 mm, 2 mm, 2,5 mm, 3 mm)
- Alicate de corte, descascador de fios, multímetro (para testar continuidade e pinagem USB!)
- Termo-retrátil, cola quente e trava-rosca azul (opcional)
- Escareador (se as chapas de alumínio não vierem escareadas) e macho de rosca (se for usar knobs 3D com grub screw)

---

### Fase 1 — Preparação das Peças 3D e Insertos Metálicos
1. **Rebarbar e testar encaixes** das peças impressas antes de aquecer qualquer inserto.
2. **Instalar Heat Inserts** (ferro a 240–270 °C, empurrar reto e segurar rente à superfície por alguns segundos enquanto esfria):
   - **`Enclosure`:** instalar os insertos `M3 × 4,2 OD × 6L` nos furos de fixação do `Front Plate`, `Rear Plate` e suporte da placa eletrônica.
   - **`Grips` frontais (FL e FR):** 2x `M4 × 6,0 OD × 6L` em cada grip frontal (4 no total).
   - **`Corners` frontais (FL e FR):** 2x `M2.5 × 4,0 OD × 6L` em cada canto frontal (4 no total).
   - **`Shifter Body` (2x):** 4x `M3 × 4,2 OD × 6L` nos 4 furos inferiores de cada corpo (8 no total).
   - **`Shifter Lever` (2x):** 2x `M3 × 4,2 OD × 4L` nas laterais do pivô + 4x `M3 × 4,2 OD × 4L` nos furos de fixação do paddle em cada alavanca (12 no total).
3. **Encaixar 7x espaçadores sextavados `M3 × 22 mm`** nos alojamentos do `Enclosure` (podem entrar com leve pressão).

---

### Fase 2 — Montagem dos Shifters Magnéticos (Repetir 2x: Esquerdo e Direito)
1. **Soldar os fios no microswitch Omron SS-5** antes de montar:
   - Usar pinos **`C` (Comum)** e **`NO` (Normalmente Aberto)**.
   - Comprimento de fio recomendado: **~170 mm** (isolar com termo-retrátil).
2. **Montar o pivô da alavanca (`Lever` no `Body`):**
   - Montar o conjunto `M3 × 10 mm Button Head` + arruela `M3 × 5 × 0,5 mm` + rolamento `F683zz` em um lado da alavanca, rosquear levemente e pressionar o rolamento até ficar rente ao plástico.
   - Repetir no outro lado e apertar ambos igualmente até eliminar folgas mantendo movimento livre.
3. **Fixar o microswitch:**
   - Prender com **2x `M2 × 10 mm Cap Head`** (rosca direta no plástico — **não apertar demais**).
   - Dica do manual: os furos têm leve folga proposital; segure a alavanca acionada enquanto aperta para igualar o curso (*travel*) nos dois shifters.
4. **Instalar os ímãs `15 × 5 mm N52`:**
   - Encaixar 2 ímãs por shifter nos alojamentos (conferir polaridade para que se **atraiam** fechando o shifter em repouso).
5. **Fixar o Paddle de alumínio (4 mm):**
   - Prender `AMR_Paddle` na `Lever` usando **4x `M3 × 8 mm Button Head`** em cada shifter.

---

### Fase 3 — Montagem da Placa Traseira (`AMR_RearPlate`, Alumínio 4 mm)
1. **Fixar os 2 Shifters** na `Rear Plate` com **4x `M3 × 8 mm Button Head`** em cada shifter (8 no total), passando os fios pelos canais de ocultação.
2. **Instalar o Hub / Quick Release (70 mm)** no centro da `Rear Plate` usando **3x `M5 × 12 mm Button Head`** (ou conforme furação do seu QR).
3. **Instalar o Conector USB (GX12-4 / Weipu SF12)** no recorte da `Rear Plate`:
   - Soldar os 4 fios (Vermelho = `5V`, Branco = `D−`, Verde = `D+`, Preto = `GND`) respeitando exatamente a mesma numeração de pinos (1–4) no volante e no cabo.
   - Trançar levemente os fios `D−` e `D+`, isolar com termo-retrátil e **testar continuidade e ausência de curto com multímetro antes de ligar no PC**.
   - Comprimento interno do fio USB: **~80 mm**.

---

### Fase 4 — Montagem dos Botões e Controles
1. **No `AMR_FrontPlate` (Alumínio 5 mm):**
   - Instalar os **10 botões momentâneos de rosca** diretamente nos furos do `Front Plate` e apertar as porcas por trás.
   - Soldar os fios nos terminais dos 10 botões (se usar matriz de botões, soldar os diodos `1N4148` junto aos terminais).
2. **No `Enclosure` (se mantidos os controles opcionais):**
   - **Botões traseiros (2x, 12 mm):** prender com suas porcas no `Enclosure` (fios ~100 mm).
   - **Rotativos frontais (3x EC11):** instalar nos suportes adaptados do `Enclosure` (fios dos rotativos ~90 mm).

---

### Fase 5 — Elétrica, Firmware e Testes (Antes de Fechar o Volante!)
1. **Fixar o microcontrolador** (ESP32-S2/S3, RP2040 Pico ou Pro Micro) no berço interno do `Enclosure` (com parafusos ou fita dupla-face espuma / cola quente).
2. **Conectar todas as entradas:**
   - 10 botões frontais
   - 2 shifters magnéticos
   - Controles opcionais (botões traseiros, encoders, rotativos, funky switches)
   - Cabo USB (ou alimentação/bateria se for ESP32 BLE)
3. **Gravar o firmware** (ex.: Arduino/ESP-IDF USB-HID, DDC/FreeJoy no RP2040 ou BLE Gamepad no ESP32).
4. **Testar 100% dos botões e shifters no PC** usando o *Configurar Controladores de Jogo USB* do Windows (`joy.cpl`) ou *VKB Button Tester* **antes** de parafusar as chapas.

---

### Fase 6 — Montagem Final do Volante
1. **Grips no `Front Plate`:**
   - *(Se versão `Yes Suede`, colar a camurça/alcântara 0,8–1,2 mm antes com cola de contato para couro).*
   - Montar as metades dianteiras e traseiras dos `Grips` abraçando o `Front Plate` com **2x `M4 × 22 mm Cap Head`** em cada lado (4 no total).
2. **Corners no `Front Plate`:**
   - Montar os 4 `Corners` abraçando o `Front Plate` com **2x `M2.5 × 22 mm Cap Head`** em cada lado (4 no total).
3. **Espaçadores extras no `Front Plate`:**
   - Fixar os **2x espaçadores `M3 × 22 mm`** restantes diretamente no `Front Plate` usando **2x `M3 × 8 mm Button Head`**.
4. **Unir `Front Plate` ao `Enclosure`:**
   - Organizar bem os fios para não esmagar nenhum cabo nos espaçadores metálicos.
   - Prender o `Front Plate` no `Enclosure` usando **7x `M3 × 10 mm Countersunk`**.
5. **Fechar a `Rear Plate` no `Enclosure`:**
   - Acomodar os fios dos shifters e USB sem dobrar/esmagar.
   - Fixar a `Rear Plate` com **7x `M3 × 10 mm Countersunk`** no contorno + **2x `M3 × 10 mm Countersunk`** nos últimos 2 espaçadores centrais.
6. **Acabamento Frontal (`Surrounds`, `FrontSteps` e `Knobs`):**
   - Fixar `SurroundL/R` e `FrontStepL/R` usando **3x `M3 × 16 mm Countersunk`** em cada lado (6 no total).
   - Se mantidos: instalar `Rotary Knobs` (3x com `M3 × 4 mm grub screw`) e `Funky Knobs` (2x com `M2.5 × 3 mm grub screw`).
   - Aplicar adesivos (`decals/`) se desejar.
7. **Teste final:** refazer o teste de todos os botões/shifters após o aperto final para garantir que nenhum fio soltou ou entrou em curto ao fechar.
