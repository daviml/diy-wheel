# AMR enxuto: notas (08/12/2026)

Gerado por `gerar.py` (`~/.venvs/cad/bin/python gerar.py`, leva uns 2 min). Ele lê os STLs de `viewer/models/`
(sem alterar nada) e grava aqui os STLs, `pecas.json`, `conferencia.txt` (medidas) e `vistas/*.png`.

Referencial comum: X para a direita, Y para cima, Z para o piloto, chapa em Z −4…0, origem no eixo do cubo.
Conversão a partir do projeto: **novo = (X, Z + 3,5, 1 − Y)** (o eixo do cubo fica em X 0, Z −3,5 do projeto,
e a chapa ia de Y 1 a 5). As posições do shifter e da pá são as mesmas do `viewer/index.html`: corpo e alavanca
em (±75,818; 51,25; 16,805) com inclinação de 7,511°, a esquerda espelhada, e a pá em (±89,326; 54,5; 9,476).
Os punhos da frente usam o `pos` (−125; −104; −63,52).

## Cubo (`cubo_ref.stl`, só referência)
Correção de 08/12: o cubo é o **cubo curto do Vectra** (do `REPOS/diy-dd`). Tem aba Ø 82 × 7 encostada na chapa
(Z −4 a −11), corpo Ø 72 (estimado, a medir), comprimento total 45 mm (Z −4 a −49) e frente furada 6 × 64.
A versão anterior usava 6 × 70 e Ø 86 × 60.

Com o cubo menor, a Pico e o berço poderiam subir uns 2 mm, mas não mudei nada: calço, mecanismo e Pico ficaram
onde estavam.

## Chapa (`chapa.stl`, alumínio 4 mm, 291 × 181)
Tirei o contorno e os recortes das mãos de um corte no meio da espessura do `AMR FrontPlate.stl`. Os furos
foram refeitos como círculos limpos, sem rebaixo e sem escareado.

- **Entalhe do capô GT3: FECHADO** com uma reta entre os dois cantos de cima (Y ≈ 63,5). É um corte a menos
  para fazer à mão e deixa mais material em volta do cubo. Se quiser o contorno da KODAI, troque o
  `convex_hull` em `gerar_chapa`.
- **Ficam (18 furos):**
  - 10 × **Ø 16,3** dos botões pretos de 16 mm (troca de 08/12), nos centros originais. O botão (±70,82; 14,98)
    **saiu** (pedido do Davi, 08/12): ele fica embaixo da base do shifter. O furo foi fechado.
  - 4 × Ø 4,3 dos punhos (M4 × 20, da trás → chapa → inserto M4 no punho da frente);
  - 4 × Ø 3,4 dos cantos (M3 × 20, mesmo esquema).
- **Novos (16 furos):**
  - 6 × Ø 5,2 do cubo, num círculo de **64** centrado no eixo (furação Lotse do cubo curto do Vectra), a
    90°/150°/210°/270°/330°/30°. Não precisou girar. A parede mínima até outro furo é de 26,0 mm, e até a borda,
    de 29,0 mm. O diâmetro e a rosca dos furos do cubo ainda não foram medidos: mantive Ø 5,2 (M5), a conferir.
  - 8 × Ø 3,4 do calço/shifter (M3 × 35), nos centros dos 4 insertos que o Shifter_Body já tem:
    (±71,59; 18,85), (±69,37; 1,99), (±57,71; 20,67), (±55,49; 3,82). A menor parede é de 10,6 mm, até outro furo.
  - 2 × Ø 3,4 do berço da Pico (M3 × 10 + porca), em (±33; −47,5).
- **Fechados (20 furos):**
  - 2 × botão (±70,82; 14,98), que saiu;
  - 3 × Ø 7,2 dos rotativos: (±33; 15) e (0; −48,5);
  - 9 × Ø 3,2 dos espaçadores, com rebaixo Ø 6,2 na frente;
  - 6 × Ø 3,2 dos insertos da carcaça;
  - o entalhe.

  Nenhum furo antigo foi reaproveitado.
- Total de furos na chapa: 34.

## Borboleta (mecanismo KODAI DIY Shifter, inteiro, sem alteração)
- O corpo e a alavanca são os STLs originais. A esquerda é espelhada, como no viewer. Também entram os ímãs
  Ø 15 × 5 (um no corpo, um na alavanca, por lado) e o Omron SS-5 com as medidas do viewer.
- **A distância à chapa é a original.** A face de apoio do corpo fica em Z −30, ou seja, 26 mm atrás da face
  de trás da chapa: é o lugar que a carcaça (22) mais a placa traseira (4) ocupavam.
- **Pá (`pa_*.stl`):** a original já é plana, com 4 mm constantes, mas tem uma quebra de canto de 0,4 mm em todas
  as arestas: a seção vale 1555 mm² na face e 1660 mm² no meio. Gerei a versão plana pela silhueta do meio,
  extrudada 4 mm, com os mesmos 4 furos. Basta cortar e, se quiser, quebrar os cantos com lixa.

### Calço (`calco_dir.stl` / `calco_esq.stl`, peça nova, um por lado)
- **Forma:** um bloco de Z −4 a −30 (26 mm) com a pegada do casco da face de apoio do corpo, alargada 2 mm.
  Ele fica a 6,35 mm do cubo (da aba Ø 82).
- **Maciço, sem cavidade:** o botão que ficava embaixo dele saiu. Nenhum dos 10 botões restantes cai dentro da
  pegada: o mais próximo fica a 4,26 mm do calço, contando porca e reserva de fio.
- **Passagem dos fios do microswitch:** é o rasgo da placa traseira original, atravessando o calço, mas estreitado
  para Y 6,7 a 14,1 e a 3 mm da borda, para manter as paredes ≥ 3 mm.
  - Sai num **canal** de 6 × 4 mm (Y 7,5 a 13,5, Z −4 a −8), aberto na face que encosta na chapa, que leva os
    fios do rasgo para fora (+X).
- **Fixação:** **4 × M3 × 35** por lado, todos por fora, com a cabeça na frente da chapa (cabeça abaulada ISO 7380
  ou allen).
  - Passam pela chapa (4) e pelo calço (26) e entram 5 mm nos **4 insertos M3 × 6 que o Shifter_Body já tem**.
  - Esses mesmos parafusos prendem o calço na chapa: sem inserto, sem porca, sem parafuso por dentro.
- **Paredes mínimas, em planta:**
  - furo × rasgo: 3,01;
  - furo × canal: 3,65;
  - furo × borda: 3,74;
  - rasgo × borda: 3,00;
  - entre furos: 10,6.
- **Impressão:** com a face do corpo (Z −30) na mesa. Assim o canal e os furos ficam abertos para cima e não
  precisa de suporte.

## Pico e berço
- **Lugar:** abaixo do cubo, centrada em (0; −60), placa paralela à chapa com o lado dos componentes para trás.
  - O berço fica de Z −4 a −10 (base de 3 mm e 4 torres de 3 mm com piloto Ø 1,8 para M2 × 6 autoatarraxante,
    a 47 × 11,4).
  - A placa da Pico fica de Z −10 a −11.
  - O plugue micro-USB (modelado com 12 × 10,5 × 7) aponta para +X: X 26,8 a 38,8, livre atrás da chapa.
- **Fixação:** 2 × M3 × 10, cabeça na frente da chapa e porca M3 atrás da base (Z −7 a −9,4), em (±33; −47,5).
- **Folgas medidas:**

  | Vizinho | Folga |
  |---|---|
  | Cubo | 6,0 mm |
  | Botão mais próximo | 15,95 mm |
  | Calço | 45 mm |
  | Canto | 51,7 mm |
  | Corpo do shifter | 52,6 mm |

  A interseção com a zona reservada dos botões (porca, terminais e fio) é zero.
- Fiz o berço novo em vez de adaptar o `Pico_Cradle.stl`: o original era fixado de outro jeito, e uma base
  plana com 4 torres sai mais simples.

## Punhos (sem alteração)
- São os GripLF/RF/LB/RB FDM e os CornerFL/FR/BL/BR FDM, na posição original.
- **Nada dependia da carcaça nem da placa traseira.** No original, os punhos e cantos de trás não encostam na
  carcaça (sobram 1,0 a 1,5 mm de vão) nem na placa traseira (5 mm), e são maciços, sem lado aberto.
- Eles continuam presos só pelos parafusos de sempre:
  - M4 × 20: punho de trás → chapa → inserto M4 × 6 no punho da frente;
  - M3 × 20: canto de trás → chapa → inserto M3 × 6 no canto da frente.
- A face de trás dos punhos fica em Z −27,5. A carcaça ia até −26 e a placa traseira até −30.
- Sem a carcaça, a lateral de dentro dos punhos de trás fica à vista, mas nada fica solto. **Não precisa mudar nada.**
- Os arquivos originais já se cruzam um pouco: punho da frente × punho de trás dá 1,6 mm³ no lado direito e
  0,07 mm³ no esquerdo. Isso vem do próprio modelo (a mesma conta nos STLs de `viewer/models` dá o mesmo
  resultado), não é efeito da montagem nova.

## Conferência (detalhes em `conferencia.txt`)
- **Peças novas:** chapa, 2 calços, berço e 2 pás. Todas são estanques e de corpo único.
- **Interferência na montagem em repouso:** zero em todos os 276 pares (cubo e botões incluídos), menos os
  2 pares de punho do item acima, que já vêm assim do original.
- **Pá em repouso:**
  - a face da frente fica a **49,5 mm da face de trás da chapa** e a 23,5 mm de onde ficava a placa traseira,
    igual ao original;
  - a menor distância até o **punho de trás é 31,5 mm**; pelo Davi, o original tinha 31,7, então é a mesma
    geometria. Em Z puro, da face de trás do punho até a pá, são 26 mm.
- **Fim de curso a 12°**, girando no eixo do pivô no sentido de puxar:
  - a ponta da pá anda 9,0 mm (o Davi tinha 8,7);
  - a alavanca não bate no corpo (folga 0,52 mm);
  - pá e alavanca não batem em punho, cubo, calço, chapa nem botão.
  - **Ponto de atenção:** a alavanca encosta no pino do SS-5 a ~1,5° e na **caixa** do SS-5 a ~8,5°. A 12° ela
    entraria 44 mm³ na caixa do microswitch. Então o batente real é o próprio microswitch, por volta de 8,5°
    (e o pino já foi até o fim antes disso), a não ser que o curso de 12° venha de outro batente que não está
    nos STLs. Isso é do mecanismo original, não da versão enxuta. Vale conferir no guia da KODAI
    (`docs/DIY Shifter Assembly Guide.pdf`), que eu não li.
- **Folgas do mecanismo:**

  | Par | Folga |
  |---|---|
  | Mecanismo × cubo | 13,1 mm |
  | Mecanismo × botão mais próximo | 19,7 mm |
  | Calço × cubo | 6,35 mm |
  | Calço × botão | 4,26 mm |

- **Recorte das mãos com os punhos montados:**
  - o original é 49,4 × 105,8 mm;
  - o livre fica em 43,1 × 105,5 mm (78% da área);
  - larguras livres: 37 mm em Y −40 e −20, 34,6 mm em Y +20 e só **13 mm em Y 0** (a saliência do punho).
    Isso é igual ao original, já que os punhos não mudaram.
- **Vistas em `vistas/`:** frente, trás, lado e baixo, com e sem punhos. Olhei todas. Nada está fora do lugar
  nem espelhado errado: na vista de trás o X aparece invertido, como deve, e o plugue da Pico aparece à esquerda.

## Problemas e dúvidas para o Davi
1. **Curso do shifter:** veja o ponto de atenção do fim de curso, logo acima. Pelo modelo, o SS-5 vira batente a ~8,5°.
2. **Paredes do calço:** resolvido com a retirada do botão (±70,82; 14,98). O calço ficou maciço, todas as
   paredes ficaram ≥ 3 mm (mínima 3,00) e o furo M3 (±69,37; 1,99) não encosta em mais nada.
3. **Botão de 16 mm:** o fim da rosca (Ø 15,65 até Z −8, depois Ø 14,8) é estimado, porque o desenho não dá. A
   porca de 19 × 3 também NÃO foi conferida. Os terminais foram modelados em X, mas a orientação real depende de
   como o botão for apertado.
   - **Os botões não cabem com folga lado a lado na fileira de cima (3 por lado):**
     - os pares (±113,79; 60,11)–(±96,47; 50,11) e (±96,47; 50,11)–(±79,15; 40,11) estão a 20,00 mm entre centros;
     - os flanges Ø 19 cabem (sobra 1,0 mm), e a parede de chapa entre os furos é de 3,70 mm (abaixo de 4);
     - **as porcas de 19 entre faces só cabem com as faces viradas uma para a outra (1,0 mm de folga).** Canto
       contra canto, elas se sobrepõem 1,94 mm. Os três estão alinhados (mesma reta a 30°), então dá para
       apertar as três porcas com uma face perpendicular a essa reta. No `botoes.stl` as porcas estão com o canto
       nessa direção e se sobrepõem.
     - O par de baixo, (±66,25; −19,72)–(±63,43; −41,19), está a 21,65: flange sobra 2,65, porca face a face
       sobra 2,65, canto a canto −0,28.
     - **A menor mudança que resolveria (não aplicada):** afastar os botões da ponta (±113,79; 60,11) e de baixo
       da fileira, (±79,15; 40,11), 2,4 mm cada um ao longo da reta, para 22,4 entre centros (porca livre em
       qualquer giro, parede de chapa 6,1). Para o par de baixo, basta 0,8 mm. As posições movidas não foram conferidas contra calço, punho e pá. Ou usar uma porca menor (17 entre
       faces cabe em qualquer giro com 20 entre centros: 19,6 entre cantos).
   - Sem o botão (±70,82; 14,98), o flange mais próximo de uma cabeça de M3 × 35 fica a cerca de 9,6 mm.
4. **Fios do microswitch:** o caminho dentro do corpo, das patas do SS-5 até o rasgo da base, não foi conferido.
   As patas e os fios não estão modelados. Os fios saem pelo rasgo e pelo canal do calço, para o lado de fora.
5. **Cabo USB:** sai da Pico para +X, atrás da chapa. Não verifiquei por onde ele passa no cubo ou no quick
   release (isso depende do cubo).
6. **Comprimento do M5 do cubo:** diâmetro e rosca dos 6 furos do cubo ainda não medidos. Para 4 mm de chapa,
   provavelmente M5 × 10 a 12.
7. **Microswitch:** está modelado como caixa + pino, com as medidas do viewer. Os furos M2 do SS-5 estão no
   modelo, mas os parafusos M2 × 10 não.

## O que fazer

### Cortar (alumínio 4 mm)
- 1 × `chapa.stl` (DXF não gerado: dá para tirar do corte em Z −2 do STL)
- 2 × pá (`pa_esq`/`pa_dir`, uma é o espelho da outra)

### Imprimir
- 2 × punho da frente (GripLF/RF FDM)
- 2 × punho de trás (GripLB/RB FDM)
- 4 × cantos (CornerFL/FR/BL/BR FDM)
- 2 × Shifter_Body e 2 × Shifter_Lever (um de cada espelhado)
- 2 × calço
- 1 × berço da Pico

### Comprar
- **Eletrônica:**
  - 10 × botão preto 16 mm (tipo R13-507)
  - 1 × Raspberry Pi Pico
  - 2 × Omron SS-5
  - 4 × ímã N52 Ø 15 × 5
  - 4 × rolamento F683ZZ e 4 × arruela M3 fina (pivô, do original)
- **Parafusos:**
  - 6 × M5 do cubo
  - 8 × M3 × 35
  - 2 × M3 × 10 + 2 porcas M3 (berço)
  - 4 × M2 × 6 autoatarraxante (Pico)
  - 4 × M4 × 20 + 4 insertos M4 × 6 (punhos)
  - 4 × M3 × 20 + 4 insertos M3 × 6 (cantos)
- **Insertos:**
  - 8 × M3 × 6 nos corpos dos shifters
  - 8 × M3 × 4 nas alavancas para a pá, mais 8 × M3 × 8 de parafuso
  - 4 × M3 × 4 no pivô, mais os parafusos do pivô (M3 × 10, como no viewer)
- **Microswitch:** 2 × M2 × 10 por microswitch

Saíram: carcaça, pinos da carcaça, placa traseira, molduras, capô, letras e inlay GT3, knobs, guias de luz,
espaçadores M3 × 22 e o berço original.
