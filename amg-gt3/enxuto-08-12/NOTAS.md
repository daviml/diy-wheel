# AMG GT3 (Turn GT) — versão enxuta

Gerado por `gerar.py` (`~/.venvs/cad/bin/python gerar.py`; `--sem-vistas` pula as imagens). Saída completa da
conferência em `vistas/conferencia.txt`; vistas em `vistas/*.png`.

Fontes: montagem do autor já convertida (`../malha/amg.json/.bin`, posições de montagem), DXF da chapa
(`../originais/Turn GT GT3 Front Plate.dxf`) e STLs soltos dos punhos. Referencial comum: origem no centro do círculo dos
M5 do cubo original, que na montagem fica em (−151,10; −16,76) e está ~1,5 mm acima do centro da chapa. A montagem já
vem com X = direita, Y = cima, Z = para o piloto: só translação, nada espelhado.

Valem as correções de 08/12: cubo curto do Vectra (6 × 64), botão preto de 16 mm, Pico dentro do contorno da chapa.
No AMG os 10 botões ficam, inclusive o que fica sob a base da borboleta (decisão do Davi).

## O que havia no original (conferido na montagem)
- Chapa de 4,5 mm, 292 × 158. Tem 24 furos: 10 × Ø 13,6 de botão, 4 × Ø 5,5 escareados do cubo (M5 × 70 cabeça
  chata que atravessavam chapa + "Hub v1" (caixa de 82 × 82 × 50) + placa traseira), 4 × Ø 4,5 escareados (M4 × 35
  cabeça chata da chapa ao **Shifter Spacer**), 4 × Ø 6 dos punhos e 2 × Ø 6 em (±103,09; 13,68) **sem uso**: ficam sob
  o punho, que é maciço ali, e nenhum parafuso da montagem passa por eles. Não há nenhum outro furo nem recorte de
  botão extra: o "digikey button" é um botão duplicado no mesmo lugar de outro, e o "KFV_40" (conector) e a BU0836A
  ficavam no Hub e na placa traseira.
- **A borboleta NÃO era presa na placa traseira**: o Shifter Spacer (prisma de 31,8 × 25,4 × 25,4) é parafusado direto
  na chapa da frente e o Base Bottom é preso nele (2 × M4 × 35 com porca dentro do Base Bottom). A placa traseira só
  fechava o Hub. Então o calço novo é a própria seção do Shifter Spacer, com a mesma altura de 25,4 mm.
- Os punhos não dependiam da placa traseira: 6 × M5 por par de punho (4 × M5 × 25 + 2 × M5 × 22, com porca). Por punho,
  2 deles atravessam a chapa (furos Ø 6) e 1 (o do meio, em (±138,4; −25,4)) passa fora da borda da chapa, só pelos
  lábios dos dois meios.
- A pá 488 é chapa plana de **3,0 mm** (STL solto 63,1 × 26,6 × 3,0), montada inclinada ~14° na alavanca com
  2 × M3 × 12 cabeça chata.

## Chapa nova (`chapa.stl`, alumínio 4 mm, Z −4…0)
Contorno e 4 recortes das mãos tirados do DXF do autor. Os splines desse DXF vêm espelhados em X em relação aos
círculos: desespelhei e conferi com a malha da montagem (diferença de 67 mm² em 34 248 mm², só tesselação). Chapa lisa:
o chanfro da borda da frente e os escareados saíram. Furo a furo:

| Furo | Antes | Agora |
|---|---|---|
| 10 botões | Ø 13,6 | **Ø 16,3** nos mesmos centros: (±77,07; 38,81), (±109,95; 64,87), (±68,29; −31,37), (±83,48; 16,31), (±78,21; −8,43) |
| Cubo | 4 × Ø 5,5 escareados no padrão de 70 | **fechados**; 6 × **Ø 5,2** em círculo de **64**: (±27,71; ±16,00), (0; ±32,00) |
| Punhos | 4 × Ø 6 | mantidos: (±134,6; 34,35), (±112,8; −72,71) |
| Calço da borboleta | 4 × Ø 4,5 escareados | mantidos, lisos: (±54,84; 14,52), (±62,84; 14,52) |
| Sem uso | 2 × Ø 6 em (±103,09; 13,68) | **fechados** |
| Berço da Pico | — | **novos** 2 × Ø 3,4: (47,0; −35,0) e (47,0; −23,0) |

Nenhum furo novo cai em recorte. Paredes abaixo de 3 mm, todas em furos do original:
- os 2 furos de baixo dos punhos (±112,8; −72,7) ficam a **2,6 mm** da borda (igual ao original);
- os botões de cima (±109,95; 64,87), já com Ø 16,3: **3,2 mm** até a borda e **2,9 mm** até o recorte de cima.

## Botões 16 mm (`botoes.stl`, 10 unidades)
Modelo: flange Ø 19 × 2,2 na frente, tampa Ø 13 saltando 4,5, rosca Ø 15,65 nos primeiros 8 mm e corpo Ø 14,8 até
12,9 mm atrás do flange, 2 terminais de 4 mm, porca 19 entre faces × 3 (Z −4…−7). A reserva atrás de cada botão
(terminal + 8 mm de fio) vai até Z −24,9.

- A menor distância entre centros vizinhos é **23,4 mm** (pares (±77,07; 38,81)–(±83,48; 16,31)); os outros pares
  estão a 25,0 mm. O flange Ø 19 pede 19,0 e a porca pede de 19,0 a 21,9 (de face a canto): cabe tudo lado a lado,
  em qualquer giro da porca. Nenhum flange nem porca sai da chapa ou entra em recorte. Nenhum botão precisou mudar
  de lugar.
- A menor parede entre furo de botão e outro furo é **10,3 mm**, do botão (±83,48; 16,31) ao furo M4 do calço.
- **O botão sob a base da borboleta (±83,48; 16,31) foi mantido.** Folgas até o calço / até o mecanismo:
  - flange: 4,5 / 29,3 mm;
  - porca: **0,49** / 22,3 mm;
  - corpo: 2,6 / 16,4 mm;
  - terminal + fio: 3,05 / **4,4 mm**. O mecanismo começa em Z −29,3 e a reserva do fio termina em −24,9.
- **Porca do botão (±78,21; −8,43)**: o canto da porca de 19 bateria no calço. Ela precisa ficar com uma **face plana
  voltada para cima (+Y)**, e aí sobram 0,75 mm. O modelo já está assim.
- **Não conferido:** a medida da porca (19 × 3 é suposição da especificação), o comprimento da rosca e se cabe chave
  ou soquete de 19 entre os botões vizinhos e o calço.

## Cubo (`cubo_ref.stl`, referência)
Cubo curto do Vectra: aba Ø 82 × 7 (Z −11…−4), corpo Ø 72 (estimado) até Z −49, 6 furos M5 em Ø 64. Folgas: mecanismo
**10,7 mm**, calço **6,0 mm**, berço 4,0 mm, Pico 9,6 mm.

## Borboleta (mecanismo "Turn 3d Shifter", as peças do autor sem alteração)
- Arquivos: `borboleta_<lado>_base_inf` (Base Bottom), `_base_sup` (Base Top, braço fixo), `_alavanca` (Lever),
  `_ima_fixo` (no Base Top), `_ima_movel` (na alavanca), `_micro` (D2HW-BR213MR).
- Ficou **na mesma distância da chapa** que no original: face do Base Bottom a 25,4 mm atrás da chapa (Z −29,4), com
  deslocamento de −5,85 mm em Z em relação à montagem. A montagem tinha 0,3 mm de folga solta entre o espaçador e a chapa;
  usei a medida física. Em XY não mudou nada.
- **Pá** (`pa_esq/dir.stl`, metal 4 mm): silhueta da pá original (3 mm), com os mesmos 2 furos Ø 3,5. A face que
  encosta na alavanca ficou no lugar; o milímetro a mais vai para trás, do lado da cabeça dos parafusos.
- **Calço** (`calco_esq/dir.stl`): seção do Shifter Spacer, prisma de 31,8 × 25,4 com 25,4 de altura (Z −29,4…−4),
  2 furos Ø 4,5 a 8 mm um do outro. Tem 3 recortes:
  - rebaixo de 0,6 mm onde o corpo do microswitch encosta (no original o micro invade 0,2 mm o espaçador);
  - cavidade para a porca do botão (±83,48; 16,31): círculo de canto + 0,5, de Z −4 a −8;
  - cavidade para a reserva de fio desse botão: Ø 16,3, de Z −8 a −25,4.

  A cavidade só come o canto do calço: a seção vai de 694 para 669 mm². Sobram poucas lascas abaixo de 3 mm de
  parede: 1,4 mm² no canto da cavidade da porca e cerca de 20 mm² junto ao rebaixo do microswitch. Para imprimir sem
  suporte, deite o calço na face do mecanismo (Z −29,4). Quem sobe dessa face só alarga, e o rebaixo de 0,6 mm vira
  uma ponte curta.
- **Fim de curso** (giro em torno do pino M4 × 40, eixo paralelo a Y, em X = ±51,85, Z = −49,19):
  - Em repouso, a alavanca está apoiada no Base Top (o ímã segura) e encosta nele em 0,3°.
  - Puxando, ela toca o atuador do microswitch a **15,3°** (ponta da pá anda cerca de 17,9 mm) e o batente rígido
    (Base Bottom) a **19,4°** (cerca de 22,7 mm).
  - No batente rígido, as menores folgas são: cubo 11,4 mm, calço 12,9 mm, punho de trás 25,5 mm, chapa 37 mm.
- Medidas da pá em repouso: até a **face de trás do punho**, 46,3 / 46,5 mm (menor distância 3D; em Z, o punho
  termina em −24,5 e a pá começa em −60,0); até a **chapa**, 56,0 mm.

## Punhos (`punho_<lado>_frente/tras.stl`, sem alteração)
STLs soltos do autor, encaixados na montagem só por translação (erro médio 0,07–0,08 mm). A malha do punho
esquerdo de trás dentro da montagem está quebrada e tem pouca resolução, por isso não usei a da montagem.

**Problema (já existe no original):** os lábios dos dois meios ocupam a mesma faixa ao redor da chapa e, na montagem do
autor, se sobrepõem 1 mm. Com os lábios encostados, o vão para a chapa fica em 5,82 mm. Com a chapa de 4 mm sobram
**1,82 mm**; com a original de 4,5 sobravam 1,32. Ou seja, o punho aperta lábio contra lábio, não aperta a chapa. A
chapa fica só guiada pelos M5 nos furos Ø 6 e pode **bater em Z**.

No modelo, o meio da frente está apoiado na face da frente da chapa e o de trás está encostado nele pelo lábio: a face
do punho de trás fica em Z −5,82, 1,82 mm atrás da chapa. Sugestões, sem redesenhar:
- 2 arruelas M5 DIN 125 (1 mm cada) entre a chapa e o punho de trás em cada um dos 4 parafusos que atravessam a chapa
  (os lábios ficam 0,18 mm abertos e o parafuso passa a apertar a chapa); ou
- lixar cerca de 1,9 mm do lábio de um dos meios.

Não conferido na peça real.

Recorte livre para os dedos, com o punho montado (projeção do recorte menos a sombra do punho):

| Recorte | Na chapa | Livre | Área livre |
|---|---|---|---|
| Superior esquerdo | 38,7 × 37,3 mm | 31,0 × 33,0 mm | 785 mm² |
| Superior direito | 38,7 × 37,3 mm | 30,4 × 32,7 mm | 765 mm² |
| Inferior esquerdo | 51,6 × 74,5 mm | 42,7 × 67,2 mm | 2 046 mm² |
| Inferior direito | 51,6 × 74,5 mm | 42,2 × 66,7 mm | 2 007 mm² |

## Pico e berço (`pico.stl`, `berco_pico.stl`)
Não há lugar para a Pico **deitada** atrás da chapa:
- o pescoço central da chapa vai só de Y −43 a +43 e é tomado pela aba Ø 82 do cubo;
- o resto é cercado por botões, reservas de fio, mecanismo e recortes;
- na primeira versão ela ficava abaixo do cubo, fora do contorno: corrigido.

Solução: **Pico em pé**, perpendicular à chapa (placa no plano YZ, comprimento ao longo de Z), no crescente inferior
direito entre a aba do cubo e o botão (68,29; −31,37):
- placa em X 47–48, Y −39,5…−18,5, Z −12…−63;
- componentes virados para o cubo;
- plugue micro-USB na ponta de trás (Z −64…−76), saindo para trás do volante, acessível por trás.

O berço é um "L" com 2 partes:
- pé de 3 mm apoiado na chapa, X 41,5–55, Y −40,5…−17,5, com 2 × M3, 6,6 mm dentro do contorno;
- parede de 3 mm em X 52–55 com 4 torres Ø 5 × 4 (furos de 47 × 11,4, Ø 1,8 para M2 autoatarraxante).

Imprime deitado na face de fora da parede (X = 55), sem suporte.

Folgas da Pico: cubo 9,6 mm, chapa 8,0 mm, botões com reserva 10,6 mm, mecanismo 16,6 mm, calço 20,3 mm, pá 48,5 mm.
Folgas do berço: botões com reserva **2,3 mm**, cubo 4,0 mm.

A parede da Pico fica a 2,3 mm da reserva de fio do botão (68,29; −31,37) e a cerca de 2 mm da porca dele. Dá para
apertar a porca, mas com pouco espaço para a chave.

## Conferência
- **Estanqueidade:** todas as 27 peças são estanques e status NoError no manifold3d. As peças novas (chapa, calços,
  pás, berço) são de corpo único; `botoes.stl` tem 10 corpos, um por botão.
- **Interferência** (booleana manifold3d, todas contra todas, incluindo cubo, botões, Pico e berço):
  - zero entre as peças, **com uma exceção que veio do original**: microswitch × Base Bottom, 18,7 mm³ (lâmina de
    0,32 mm). É o encaixe do micro no bolso do Base Bottom e já está assim na montagem do autor. Não mexi porque as duas
    peças são do autor. Se não entrar na peça impressa, lixar o bolso.
  - Contatos de face com espessura numérica < 0,005 mm, que não são interferência: chapa × punho dir. da frente e
    punho dir. frente × trás (lábio com lábio).
- **Fim de curso:** já dado acima. Nem a alavanca nem a pá batem em chapa, cubo, punhos, botões, Pico ou berço,
  tanto ao tocar o microswitch quanto no batente rígido.
- **Vistas** (`vistas/frente, tras, tras_sem_cubo, lado_dir, baixo, iso_tras.png`): olhei todas. Nada fora do lugar
  nem espelhado: punhos e mecanismos simétricos, Pico dentro do contorno.

## Parafusos e fixações
- **Cubo:** 6 × M5 cabeça abaulada ou allen, pela frente (a chapa é lisa). O comprimento depende da rosca/furo do cubo
  do Vectra, **não medido**.
- **Punhos:** iguais ao original, 4 × M5 × 25 + 2 × M5 × 22 + porcas M5 por par. O empilhamento não muda, porque fecha
  lábio com lábio. Mais as arruelas sugeridas acima.
- **Calço:** 4 × M4 × 35 allen DIN 912, pela frente; a cabeça abaulada M4 (Ø 7,6) fica com só 0,4 mm entre as duas
  cabeças vizinhas. Vão na porca M4 que já é do projeto, no bolso do Base Bottom. A ponta fica 5,6 mm abaixo da face
  do Base Bottom, dentro da porca (o bolso vai de 1,95 a 7,05 mm); no original era 4,8 mm. O comprimento da cabeça
  é sem escareado.
- **Pá:** 2 × M3 × **14** cabeça chata DIN 7991 por pá (era M3 × 12; a pá ficou 1 mm mais grossa). Escarear a pá de
  metal a 90° na face de trás. As porcas M3 já estão na alavanca.
- **Pivô e microswitch:** iguais ao original, M4 × 40 + porca, e 2 × M3 × 5 + porca por micro.
- **Berço:** 2 × M3 × 10 cabeça abaulada pela frente + porca M3 em cima do pé. A Pico vai com 4 × parafuso M2 × 5
  autoatarraxante.

## Lista
- **Cortar** (alumínio/aço 4 mm): `chapa.stl` (1), `pa_esq.stl` e `pa_dir.stl` (2, escarear os furos M3).
- **Imprimir:** 4 punhos, 2 × (Base Bottom, Base Top, Lever), 2 calços, 1 berço da Pico.
- **Comprar:**
  - 10 botões pretos 16 mm (R13-507);
  - 4 ímãs de disco Ø 11 × 4,75 mm (medidos na malha, provavelmente 7/16" × 3/16");
  - 2 microswitches Omron D2HW-BR213MR;
  - 1 Raspberry Pi Pico + cabo micro-USB;
  - parafusos M5/M4/M3/M2 da lista acima, porcas M5/M4/M3 e 8 arruelas M5.

## Dúvidas para o Davi / não conferido
1. **Folga de 1,82 mm do punho na chapa de 4 mm** (já havia 1,32 com a de 4,5): arruelas, lixar o lábio ou aceitar?
2. **O curso até o microswitch parece grande** (15° / cerca de 18 mm na ponta da pá). O modelo do micro pode estar com o
   atuador numa posição que não é a real, e o curso de atuação dele não está no modelo. Conferir com a peça real.
3. **Porca do botão de 16 mm** (19 × 3) é suposição. A do botão (±78,21; −8,43) tem de ficar com a face para cima
   (0,75 mm até o calço), e a cavidade do calço deixa 0,49 mm à porca do botão (±83,48; 16,31). Com porca maior,
   aumentar a cavidade em `gerar.py` (`BOT_PORCA_AF`).
4. **O corpo do cubo Ø 72 é estimado**, e o diâmetro e a rosca dos furos do cubo não foram medidos: mantive Ø 5,2.
5. **Pico em pé:** o plugue USB sai por trás, a Z −76, ou seja 27 mm além do fim do cubo (Z −49). Dá para levar o cabo
   até a base, mas ele fica exposto atrás do volante. Alternativa, se preferir: tirar a Pico de trás da chapa e prendê-la
   num berço no calço. Não fiz porque o calço fica no caminho do fio dos botões e do mecanismo.
6. **Botões de cima** (±109,95; 64,87): com o furo de 16,3, sobram 2,9 mm até o recorte e 3,2 até a borda. Na chapa
   de alumínio de 4 mm deve aguentar, mas é a parede mais fina dos botões.
7. Não conferido: o encaixe real da pá de 4 mm no braço da alavanca (só a pá cresceu, para trás) e o acesso da chave
   às porcas dos botões vizinhos ao calço e ao berço.
