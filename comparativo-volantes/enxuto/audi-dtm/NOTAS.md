# Audi DTM enxuto — notas (08/12/2026, revisão: cubo real 6 × 64 + botão preto 16 mm + botão sob a borboleta removido)

Gerado por `gerar.py` (`~/.venvs/cad/bin/python gerar.py`; leva alguns minutos porque roda a conferência).
Referencial da especificação: X = direita do piloto, Y = cima, Z = para o piloto, origem no eixo do cubo,
chapa em Z −4…0. Os números abaixo são os que o `gerar.py` imprime.

## De onde saiu cada peça
- **Chapa**: contorno e as 4 aberturas das mãos tirados da seção do `Formula_B1_-_Base_Drawing_without_USB_connector.stl`
  (já tem 4 mm, face lisa: os furos têm o mesmo diâmetro nas duas faces). 281,0 × 153,3 mm. Todos os furos foram refeitos.
- **Punhos**: `handle_front/back_left/right.stl` sem alteração, na posição da tabela `AUDI` do visor, mais um ajuste de
  0,2 mm para os 3 furos casarem com os da chapa. Não dependem da caixa: interseção com `base_no_clutch.stl` = 0,
  e as duas metades só se encostam na chapa (folga entre elas = 4,0 mm = a chapa). Parafuso: do assento da cabeça
  (Z +7) ao assento da porca (Z −14) dá 21 mm + porca → **M3 × 25 continua servindo** com a chapa de 4 mm.
- **Mecanismo**: `shifter_magnet_15x2.stl` separado em suporte + alavanca (é a mesma peça do `shifter.stl` girada 180°
  em Y; a diferença é o bolso do ímã: Ø15,2 × 2,5 nesta, Ø20,4 na padrão — os ímãs 20 × 3 do README são da padrão).
  Lado esquerdo = espelho do direito; conferi que suporte e alavanca são simétricos (desvio 0,001 mm), então o
  esquerdo é **a mesma peça impressa**, só montada girada.
- **Pá**: `paddle_right.stl` tem 5 mm com bordas arredondadas (não é plana de espessura constante) → `pa_*.stl` é a
  silhueta máxima (36,0 × 66,8 mm) extrudada em 4 mm, com os 2 rasgos originais (7,2 × 3,2 mm, 10 mm entre centros).

## Correções na montagem do visor (o visor estava aproximado)
1. **Suporte**: no visor os 2 furos M4 do suporte não batiam com os furos da caixa (Ø6 em X 46 e 58, Y 0). Corrigido
   em (+11,22; +1,69) mm. Na posição original o suporte fica a 0,4 mm do espaçador Ø81 do cubo (`center_hub_spacer_30mm`).
2. **Alavanca**: o anel do pivô (furo Ø5,5) estava 2,7 mm fora do furo do pivô do suporte (Ø6,3). Deixei concêntrico:
   (+1,96; 0; −1,84). Com isso o braço fica 0,97 mm acima do fundo do suporte, e os ímãs ficam a 1,97 mm um do outro.
3. **Pá**: no visor ela atravessava o fundo do suporte. Pela foto `20210701_181046.jpg` (e a `20210621_174209.jpg`) a pá
   fica **atrás** da alavanca (porcas na alavanca, pá de carbono atrás). Posicionei a pá encostada atrás da alavanca,
   com o parafuso na ponta de dentro do rasgo (pá o mais para fora possível): sobra 1,48 mm até o fundo do suporte.

## Cubo real, botão removido e posição do mecanismo (revisão de 08/12)
O cubo é o **cubo curto do Vectra**: aba Ø82 × 7 encostada na chapa (Z −4…−11), corpo Ø72 (estimado) até Z −49,
furação 6 × 64. `cubo_ref.stl` tem essa forma. Na primeira versão (cubo genérico Ø86 × 60) o mecanismo tinha ido 4,5 mm
para fora (por causa do cubo) e 10,13 mm para baixo (por causa do botão (±56,0; 5,5), cujo furo ficava a 5,9 mm do
furo M4 de dentro do suporte).
- **Botão sob a base da borboleta removido** (pedido do Davi): (±55,96; 5,52), um por lado — o flange e o corpo dele caem
  dentro da pegada do suporte/calço na posição original. Furo fechado na chapa. **Ficaram 10 botões.**
- O vizinho (±57,19; −25,78) **fica**: só a porca, no pior giro, encosta 0,19 mm na pegada do suporte em projeção
  (flange e corpo ficam fora, e em Z estão 23 mm longe: botão até Z −24,9, suporte a partir de Z −30). Se o Davi
  quiser aplicar o critério ao pé da letra, é o próximo a sair (`TOL_REMOVER` no `gerar.py`).
- Com o cubo real o suporte original fica a 5 mm do corpo Ø72 (o mecanismo todo está em Z < −30, atrás da aba).

**Resultado: mecanismo e pá na posição ORIGINAL — deslocamento 0 em X, Y e Z** (furos M4 do suporte exatamente nos
furos da caixa, (±46; 0) e (±58; 0)); a pá está na altura, no X e na distância da chapa do original.

## Chapa — furo a furo
| Furo | Ø | Posição (X, Y) | Situação |
|---|---|---|---|
| 10 botões | **16,3** (orig. 12,1; botão preto 16 mm) | (±57,19; −25,78) (±59,17; −50,70) (±61,00; 37,33) (±74,09; 58,63) (±98,23; 65,10) | mantidos |
| 2 botões | 12,1 | (±55,96; 5,52) | **fechados** — botão sob a base da borboleta, removido |
| 6 cubo (70) | 5,17 | círculo r 35,0 (medido 34,99), a 30°+60°·k | **fechados** (furação 6 × 70 da caixa) |
| 6 cubo (64, novo) | 5,2 | círculo r 32,0, mesmo centro e mesmos ângulos (30°+60°·k) | cubo curto do Vectra (diâmetro/rosca dos furos do cubo ainda não medidos) |
| 6 punhos | 3,2 | (±125,50; 0,00) (±121,79; 32,00) (±116,26; −50,00) | mantidos (3 por lado) |
| 4 painel/caixa | 3,2 | (±86,16; 61,87) (±52,00; −39,00) | **fechados** — casavam com as torres de inserto da caixa (`base_*.stl`) |
| 4 calço (novo) | 3,2 | (±52,0; −3,5) (±52,0; 3,5) | M3 da chapa para o calço |
| 2 berço Pico (novo) | 3,2 | (±15,00; −47,25) | M3 da chapa para o berço |
Total: 28 furos + 4 aberturas das mãos (o círculo de 70 virou o de 64; 2 botões a menos). Sem rebaixo nem escareado → parafusos de cabeça abaulada na frente.

## Botões (troca para o preto de 16 mm, tipo R13-507) — 10 botões
`botoes.stl`: flange Ø19 × 2,2 na frente, tampa Ø13 saltando 4,5, corpo Ø15,65 até 12,9 atrás do assento do flange
(Z −12,9), 2 terminais 2,9 de largura a 8,5 mm até Z −16,9, porca sextavada 19 entre faces × 3 atrás da chapa
(Z −4…−7; **medida da porca não conferida** — o desenho não dá). Reserva usada nas folgas: porca em qualquer giro
(r 10,97) + corpo/terminal/8 mm de fio (Ø15,65 até Z −24,9). **Os 10 botões cabem nos centros originais**:
- menor distância entre centros vizinhos: **25,00 mm** (3 pares por lado: (61,0; 37,3)×(74,1; 58,6),
  (74,1; 58,6)×(98,2; 65,1), (57,2; −25,8)×(59,2; −50,7)) → parede entre furos 8,7; flanges Ø19 com 6,0 de sobra;
  porcas canto a canto 3,1 de sobra (cabem em qualquer giro).
- menor parede entre o furo Ø16,3 e borda/recorte: **3,35 mm** (borda: (98,2; 65,1) 3,36, (74,1; 58,6) 3,35;
  recortes das mãos: (61,0; 37,3) 3,36, (57,2; −25,8) 3,35, (59,2; −50,7) 3,35, (74,1; 58,6) 3,64, (98,2; 65,1) 3,79).
  O flange (1,35 além do furo) e a porca (canto 2,82 além do furo) ficam inteiros sobre a chapa nessas 3,35 mm.
- menor parede até outro furo: 13,1 mm ((57,2; −25,8) até o M3 do calço).
- Nenhum flange cai sobre o punho da frente.

## Calço (`calco_dir/esq.stl`, novo) — bloco maciço
Sem o botão embaixo, o calço voltou a ser um bloco simples: X 40,2…63,8 × Y −8,5…8,5 × Z −30…−4 (lado dir.), com um
recorte cilíndrico r 42 de Z −4 a −12 em volta da aba do cubo (r 41). Liga a chapa (Z −4) à face de montagem do
suporte (Z −30 = profundidade do fundo da caixa original). Imprime em pé sobre a face Z −30, sem suporte.
- Chapa → calço: **2 × M3 × 10 ISO 7380** pela frente da chapa, em **inserto M3** (furo Ø4 × 8) em (±52,0; ±3,5).
- Suporte → calço: **2 × M4 × 10 DIN 912** por dentro do suporte (cabeça no rebaixo Ø7,4 original, sobra 1,5 mm de
  cabeça dentro do suporte, 4 mm longe do anel da alavanca) em **inserto M4** (furo Ø5,6 × 10) nos furos originais
  (±46; 0) e (±58; 0). Apertar antes de pôr a alavanca.
- Paredes: 3,0 mm em volta dos insertos M3 e M4 (mínimo); todos os parafusos por fora.

## Microswitch (`microswitch.stl` = bloco)
O suporte tem 2 furos Ø2,4 cegos (5 mm) **a 10 mm entre si**, eixo X, na parede de dentro. Modelei um bloco
20 × 10 × 6,4 mm (tamanho tipo KW11) encostado na parede (0,3 mm de folga), furos a 2,2 mm do topo, base no mesmo plano
do batente. Parafusos M2,5 × 10 (README). **Não conferido**: o microswitch comum tem furos a 9,5 mm (aqui 10 mm) e a
posição dos furos no corpo varia; o braço da alavanca no fim de curso sobe só 1,0–1,6 mm na região do switch e fica a
1,9 mm do corpo em repouso → precisa de um microswitch com alavanca/haste que saia ~1–2 mm do corpo. Testar com a peça na mão.

## Pico (`pico.stl` + `berco_pico.stl`)
**Deitada (51 × 21 paralela à chapa) não cabe atrás da chapa**: procurei em toda a chapa um retângulo de 57 × 27
(berço) longe do cubo, das porcas/fios dos botões, dos calços e das metades de trás dos punhos — nenhuma posição
serve (o topo central tem só 2 mm entre o cubo e a borda; o fundo central, 13 mm).
**Solução: Pico em pé, abaixo do cubo, no centro** (placa no plano XZ, eixo longo em X, componentes para baixo):
- berço = parede vertical 57 × 25,5 × 3 (Y −47,5…−44,5) com 4 torres Ø5 × 4 (47 × 11,4, furo Ø1,8 para M2 × 5
  autoatarraxante) e 2 blocos com **inserto M3** (furo Ø4 × 8) para **2 × M3 × 10** vindos da frente da chapa;
  imprime deitado sobre a face de cima (Y −44,5), sem suporte;
- Pico: X −25,5…25,5, Y −52,5…−51,5, Z −6,5…−27,5; **plugue micro-USB para a direita** (X 25,5…37,5), acessível por
  baixo/trás; o cabo sai na direção do botão (59,2; −50,7), cuja porca fica ~10 mm adiante da ponta do plugue — dobrar o cabo para baixo.
- folga até o cubo (aba Ø82): **3,5 mm**. Com o cubo real a Pico **continua em pé**: deitada ela precisaria de
  ~27 mm entre o cubo e a borda da chapa; sobram 4 mm em cima (aba r41 × borda Y 45) e 15 mm embaixo (borda Y −56).

## Conferência (saída do `gerar.py`)
- Estanques e corpo único: chapa, calço dir/esq, berço, pá dir/esq — ok.
- **Interferência (manifold3d, todos os 19 STLs, 171 pares): 0.**
- Curso (lado dir.; esq. é espelho): puxando, a alavanca gira **4,89°** até bater no próprio suporte (fundo da parede
  do switch) → ponta da pá anda ~6,5 mm (raio 76). Soltando, os ímãs a levam **1,55°** para trás até encostar no fundo
  do suporte. Em +4,84° e −1,50° não há interferência com nada (chapa, cubo, calço, punhos, botões, switch).
- Pá em repouso: face da frente em Z −57,03 → **53,0 mm da face de trás da chapa**, **38,0 mm da face de trás do punho**
  (Z −19; é também a menor distância 3D pá × punho). Pá de 4 mm vai até Z −61,03 (a original de 5 mm ia até −62,03).
- Menores folgas: mecanismo × cubo **5,0 mm**; calço × cubo (aba) **1,0 mm**; mecanismo × botão 16,1 mm (5,9 mm
  contando porca e terminal + 8 mm de fio); calço × reserva dos botões **6,3 mm**; Pico+berço × cubo **3,5 mm**,
  × botões/reserva 11,7 mm, × calço 37,9 mm, × suporte 32,0 mm, × punhos ≥ 50 mm; Pico × chapa 2,5 mm.
- Recorte dos dedos com o punho montado (o punho da frente acompanha a borda da abertura e não invade):
  abertura de cima 41,9 × 46,5 mm (maior círculo Ø38,3); de baixo 43,1 × 57,7 mm (maior círculo Ø39,9).
- Vistas renderizadas (frente, trás, lado, baixo, iso) e olhadas: nada espelhado nem fora do lugar; os renders ficaram
  no scratch (rodar `gerar.py --so-vistas DIR` para refazer).

## Problemas e dúvidas para o Davi
1. Botões removidos: (±55,96; 5,52). O (±57,19; −25,78) ficou por 0,19 mm (só a porca no pior giro, em projeção) —
   confirmar se quer mantê-lo.
2. Corpo do cubo Ø72 é estimado (a medir); folga do mecanismo até ele: 5,0 mm. Da aba Ø82: calço 1,0 mm (por projeto),
   Pico 3,5 mm. Diâmetro/rosca dos 6 furos do cubo (6 × 64) não medidos: a chapa usa Ø5,2 (M5).
3. Botão de 16 mm: **parede de alumínio de 3,35 mm** entre 5 dos furos e a borda/recortes das mãos (antes eram ~5,4 com
   o de 12 mm). Cabe, mas é um filete fino para cortar à mão — cortar o furo com cuidado (ou serra-copo) e lixar.
   Nenhum botão precisou sair do centro original.
4. Porca do botão 19 × 3 **não conferida** (o anúncio não dá).
5. **Pivô não conferido**: furo do suporte Ø6,3, anel da alavanca Ø5,5 × 22,75. Entendi os "6 × M6 × 8 ISO 7380"
   do README como 2 por mecanismo, um de cada lado, rosqueando no anel. Os "tubos de alumínio 8 × 6 × 26" do README
   não cabem nesses furos — não sei onde iam (talvez na versão sem ímã ou no cubo).
6. Parafusos da pá: a alavanca tem furo Ø3,5 com rebaixo Ø5,9 × 1,5 na frente (cabe cabeça DIN 912 M3, não porca).
   Sugiro **M3 × 12 DIN 912 pela frente da alavanca + porca atrás da pá**. O README fala em M3 × 8 escareado; não há
   escareado no STL da pá.
7. Microswitch: ver acima (furos a 10 mm, curso pequeno).
8. A placa original do README é de 3 mm; o STL/esta versão é de 4 mm. Os punhos e o M3 × 25 aceitam os 4 mm.
9. Parafusos do cubo (6 × M5 em Ø64): chapa de 4 mm + aba do cubo de 7 mm; comprimento/rosca dependem dos furos do
   cubo (não conferido).
10. Altura relativa pá × alavanca (pá atrás) foi tirada de foto; se estiver invertido a pá fica 5 mm mais perto da chapa.

## Lista
**Cortar (alumínio 4 mm):** chapa (1), pá dir. (1), pá esq. (1).

**Imprimir:** punho frente esq./dir., punho trás esq./dir. (4); suporte da borboleta ×2 e alavanca ×2 (mesmo arquivo
espelhado — pode imprimir 2× o `borboleta_*_dir.stl`); calço ×2; berço da Pico ×1.

**Comprar:**
- 10 botões pretos de 16 mm tipo R13-507 (com porca);
- 4 ímãs Ø15 × 2 mm (2 por lado);
- 2 microswitches de alavanca (furos M2,5, ver item 5) + 4 × M2,5 × 10;
- Raspberry Pi Pico + cabo micro-USB; 4 × M2 × 5 autoatarraxante;
- 6 × M3 × 25 DIN 912 + 6 porcas M3 (punhos);
- 6 × M3 × 10 ISO 7380 + 6 insertos M3 (4 calço + 2 berço);
- 4 × M4 × 10 DIN 912 + 4 insertos M4 (suporte → calço);
- 4 × M6 × 8 ISO 7380 (pivô, 2 por lado);
- 4 × M3 × 12 DIN 912 + 4 porcas M3 (pá → alavanca);
- 6 × M5 (cubo, furação 64; comprimento conforme o cubo) + porcas se o cubo não for rosqueado.
