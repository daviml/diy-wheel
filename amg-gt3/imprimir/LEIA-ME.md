# Arquivos para imprimir (borboletas e punhos)

Borboletas geradas por `../borboleta.py` e punhos por `../gerar.py` (09/12/2026; chapa de **4 mm**, microswitch SS-5GL, ímãs Ø12 × 3). Cada STL já está **deitado na
posição de imprimir**, com a face de apoio em Z = 0. Os `.step` são as mesmas peças, para quem quiser editar. Medidas em mm.

| Arquivo | Qtde | Tamanho | Como imprimir |
|---|---|---|---|
| `base_inferior.stl` | 2 | 24,4 × 32,9 × 53,5 | Base e calço numa peça só. Em pé, com a face da chapa na mesa. Sem suporte. |
| `base_superior.stl` | 2 | 44,8 × 26,6 × 10,2 | Face do ímã na mesa (`Z = 0`, bolso de 3,40 mm virado para baixo). Com **suporte só tocando a mesa** (sai um disquinho inteiro do bolso) ou sem suporte (raspar fiapos da ponte antes de encaixar o ímã). |
| `alavanca.stl` | 2 | 53,3 × 17,3 × 17,6 | Deitada de lado, com o lado do dente na mesa. O furo do eixo fica em pé (sai redondo) e as camadas correm ao longo da alavanca, que é o sentido do esforço. Sem suporte. |
| `punho_dir_tras.stl`, `punho_esq_tras.stl` | 1 de cada | 74,3 × 144,9 × 20,6 | Punho de trás (dedos). **Já orientado em `Z = 0`:** lábio na mesa, curva dos dedos e sextavados M5 para cima. Usar **suporte só tocando a mesa** (apoia o degrau plano de 1,9 mm que fica escondido contra a chapa). |
| `punho_dir_frente.stl`, `punho_esq_frente.stl` | 1 de cada | 74,0 × 144,5 × 13,5 | Punho da frente (palma). **Já orientado em `Z = 0`:** lábio na mesa, curva da palma e rebaixos M5 para cima. Usar **suporte só tocando a mesa** (apoia o degrau plano de 1,9 mm). |

As três peças do mecanismo são iguais nos dois lados (o lado esquerdo é o direito girado, não espelhado). As pás
também são iguais entre si, e são de alumínio de 3 mm, cortadas, não impressas.

**Ajuste sugerido:** PETG ou ABS/ASA (PLA amolece no carro ou no sol), bico 0,4, camada 0,2, 4 paredes, 40 % ou mais de
preenchimento; a alavanca e a base superior podem ir a 100 %, são pequenas.

## Punhos

São os 4 punhos do autor com uma única mudança: **o lábio que abraça a borda da chapa foi rebaixado de 2,9 para 1,9 mm**
em cada metade. No projeto do autor os dois lábios somam 5,84 mm, mais que a chapa: as metades fechavam uma na outra e a
chapa ficava solta entre elas. Agora as duas metades apertam a chapa de 4 mm e sobra 0,2 mm entre os lábios.

- Cada punho leva 3 parafusos M5 **Allen cabeça cilíndrica (DIN 912, cabeça Ø8,5 mm)** que atravessam frente, chapa e trás (**não** usar M5 cabeça abaulada ISO 7380: ela tem Ø9,5 mm e não entra no rebaixo frontal de Ø9,0 mm):
  - **Em cima e no meio da pegada (2 por lado):** **M5 × 25** + **porca travante M5** (DIN 985, 5 mm) no rebaixo sextavado do punho de trás (pilha 18,8 mm; sobra ≈ 1,2 mm de rosca). O furo do meio é novo na chapa (ver `../cortar/LEIA-ME.md`).
  - **Em baixo (1 por lado):** **M5 × 20** + **porca M5 comum** (DIN 934, 4 mm) com uma gota de **trava-rosca** (pilha 15,8 mm; na curva do dedo mínimo a borda rasa do sextavado tem 4,4–4,6 mm, então com M5 × 20 + porca de 4 mm tudo fica 100 % embutido; um M5 × 22 com porca travante sairia ≈ 1,7 mm na borda rasa).
- Se a chapa comprada vier mais grossa que 4,2 mm, os lábios voltam a encostar: nesse caso lixe os lábios ou avise para
  regenerar (`ESP` e `LABIO` no `gerar.py`).
- Impressão: PETG ou ABS/ASA, 4 paredes, 25–40 % de preenchimento. Os 4 arquivos já vêm com o lábio de 1,90 mm em `Z = 0` e a superfície anatômica (palma/dedos) para cima: ative **suporte só tocando a mesa** (fica restrito à face plana escondida que encosta na chapa, deixando a pegada limpa e os rebaixos/sextavados virados para cima).

## O que mudou nas borboletas em relação aos arquivos do autor

- **Microswitch Omron SS-5GL (ou SS-01GL)** no lugar do D2HW. Fica por fora da parede da base inferior, preso por
  2 × M2 × 10. As duas porcas M2 ficam **por dentro da carcaça**, embutidas na face interna da parede, em alojamentos que
  não as deixam girar: o parafuso atravessa o micro e a parede e aperta um contra o outro. Os furos dos pinos do D2HW foram fechados.
- **Regulagem do clique:** o furo do lado do eixo da alavanquinha é redondo; o outro é um rasgo de ±0,7 mm. O micro
  bascula no primeiro e a ponta da alavanquinha sobe ou desce ±1,07 mm, mais que a tolerância do micro (±0,8).
- **Dente na alavanca:** ressalto de 1,5 mm embaixo da alavanca, só sobre a ponta da alavanquinha do micro. Sem ele a
  alavanca esmagaria a alavanquinha perto do eixo dela.
- **Batente na base inferior:** ressalto de 1,33 mm no topo da parede. A alavanca para em 15,5° (antes 19,35°).
- **Ímãs embutidos:** bolsos de Ø12,2 para ímã Ø12 × 3, com fundo de 0,60 mm na base superior (bolso de 3,40 mm → ímã **0,40 mm abaixo da face**, compensando eventual barriga da ponte sem suporte) e 0,75 mm na alavanca (bolso de 3,81 mm → ímã **0,81 mm abaixo da face**); no projeto do autor ficava 1,2 a 1,8 mm para fora.
- **Base inferior e calço numa peça só:** o calço (Shifter Spacer) deixou de existir como peça. O contorno de fora da
  base inferior desce reto 25,4 mm até a chapa e os arredondados do fundo da base foram preenchidos, então a parede é
  lisa de cima a baixo. Por dentro nada mudou. O recorte do botão e a aba sob o microswitch sumiram: os terminais de
  solda ficam soltos ao lado do bloco, a 25 mm da chapa. A peça é igual nos dois lados.
- **Parafusos da chapa na vertical:** os 2 M4 ficam um acima do outro, a 16 mm (no autor: lado a lado a 8 mm, cabeças
  coladas). Mudam os furos da base inferior e da chapa; cada porca tem o próprio alojamento sextavado.

## Montagem do microswitch

1. Com a base inferior ainda aberta (sem base superior nem alavanca), coloque com uma pinça as duas porcas M2 nos
   alojamentos sextavados da face de **dentro** da parede (o do furo de regulagem é um sextavado alongado). O sextavado
   continua 2,6 mm para dentro da cavidade, abrindo o canto arredondado e o piso: desça a porca nesse rasgo e empurre
   para o fundo. Se ela cair, segure com a ponta de uma chave até o parafuso pegar.
2. Solde os fios antes de montar: terminal **C** (comum, o do lado do eixo da alavanquinha) e terminal **NO** (o do meio).
   O terceiro terminal (NC) fica sem uso.
3. Encoste o micro na parede, alavanquinha para cima, ponta para o lado do dente da alavanca, e passe os 2 M2 × 10.
4. Aperte o parafuso do furo redondo até quase firmar. Deixe o do rasgo no meio do curso.
5. **Regule:** puxe a borboleta devagar até o batente. O clique deve vir pouco antes de bater (uns 2 mm na ponta da pá).
   Se bater sem clicar, suba o lado do rasgo; se clicar cedo demais, desça. Aperte os dois.

## Depois de imprimir, antes de montar

- Remova o suporte raso (1,9 mm) da face plana dos 4 punhos e passe uma lixa apoiada na mesa para assentar 100 % reto na chapa.
- Se imprimiu a `base_superior` sem suporte, limpe qualquer fio solto no fundo do bolso Ø12,2 (há um furinho central de Ø3,2 mm para sacar o ímã) com estilete ou broca de 12 mm girada na mão.
- Furo do eixo (Ø4,4) e furos de Ø4,5: o M4 tem que passar solto. Se prender, passar broca de 4,5.
- A alavanca tem 0,2 mm de folga de cada lado dentro da base superior. Se ficar presa, lixar as laterais do cubo dela.
- Alojamentos das porcas M2 (4,2 entre faces): a porca de 4,0 tem que entrar com o dedo. Se prender, limar de leve.
- Nos 4 parafusos **M3 × 5** de trava da base superior, pingue uma gota de trava-rosca médio ao finalizar o ajuste (usam porca M3 comum com ≈ 3 fios engatados; nunca troque por M3 × 6, que raspa na alavanca).
- **Ímãs: conferir a polaridade antes de montar.** Os dois têm que se atrair através do plástico. Eles se seguram
  sozinhos no fundo do bolso; uma gota de cola evita que saiam ao desmontar.

## Ordem de montagem na chapa

1. Faça os 4 escareados de 90° nos furos Ø4,5 pela **frente** da chapa, testando até a cabeça do M4 × 40 chato ficar rente (pela ISO 10642 a cabeça pode vir entre Ø8,0 e Ø8,9 mm; sobram ≈ 1,8–2,1 mm de parede reta na chapa de 4 mm).
2. **Instale e aperte os 10 botões de 16 mm ANTES de parafusar as borboletas:** nos 4 botões próximos ao centro `(±79,6; −9,8)` e `(±77,1; +41,0)` a porca M16 traseira passa a ≈ 1 mm da parede da `base_inferior` — cabe sem encostar, mas a chave não entra depois que a borboleta estiver no lugar. Monte os botões **sem o O-ring grosso** na frente para sobrar rosca M16 na chapa de 4 mm.
3. Nos **2 botões centrais `(±83,2; +16,3)`**, dobre os fios soldados a 90° com termo-retrátil (a 25–29,5 mm atrás da chapa ficam o corpo do microswitch e a cabeça do M2 × 10).
4. Parafuse as duas borboletas pela frente da chapa (`4 × M4 × 40` cabeça chata), monte os punhos (`4 × M5 × 25` + `2 × M5 × 20`) e rosqueie os 6 espaçadores M5 × 50 nos parafusos do motor e fixe o conjunto neles (`6 × M5 × 12`).

## Compras para os dois lados

| Item | Qtde | Onde vai |
|---|---|---|
| Microswitch **Omron SS-5GL** ou **SS-01GL** (alavanca reta, terminais de solda) | 2 | por fora da parede da base inferior |
| Ímã de neodímio **Ø12 × 3 mm**, N35, sem furo | 4 | 1 na alavanca e 1 na base superior, por lado |
| Parafuso **M2 × 10** Allen cabeça cilíndrica (DIN 912) | 4 | microswitch |
| Porca **M2** comum (DIN 934) | 4 | por dentro da base inferior, embutidas na face interna da parede |
| Parafuso **M4 × 40** Allen cabeça cilíndrica (DIN 912), de preferência meia rosca | 2 | eixo |
| Parafuso **M4 × 40** Allen cabeça chata (DIN 7991) | 4 | chapa de 4 mm → base inferior (atravessa o pé de 25,4 mm) |
| Porca travante **M4** (DIN 985) | 6 | 2 dos eixos + 4 presas no fundo da base inferior (2 por lado, na vertical) |
| Parafuso **M3 × 5** Allen cabeça cilíndrica (DIN 912) | 4 | trava da base superior (não usar M3 × 6: encosta na alavanca) |
| Porca **M3** comum (DIN 934) | 4 | alojamento sextavado da base superior |
| Parafuso **M3 × 12** Allen cabeça chata (DIN 7991) | 4 | pá → alavanca |
| Porca travante **M3** (DIN 985) | 4 | atrás da alavanca |

Nenhuma arruela, nenhum rolamento. Os kits de ímã e de microswitch vêm com 5 a 10 peças: sobram reservas.

## Compras do resto do volante

| Item | Qtde | Onde vai |
|---|---|---|
| Parafuso **M5 × 12** Allen cabeça abaulada (ISO 7380) | 6 | chapa → espaçadores |
| **Espaçador sextavado M5 × 50 fêmea-fêmea, rosca passante**, de metal | 6 | no lugar do cubo: um lado no parafuso do motor, o outro recebe o M5 × 12 |
| Parafuso **M5 × 25** Allen cabeça cilíndrica (DIN 912, cabeça Ø8,5) | 4 | punhos: em cima e no meio da pegada |
| Porca travante **M5** (DIN 985, altura 5 mm) | 4 | punhos de trás: em cima e no meio da pegada |
| Parafuso **M5 × 20** Allen cabeça cilíndrica (DIN 912, cabeça Ø8,5) | 2 | punhos: em baixo (fica 100 % embutido na curva do dedo mínimo) |
| Porca **M5** comum (DIN 934, altura 4 mm) + trava-rosca médio | 2 | punhos de trás: em baixo (com M5 × 20 não sobra ponta para fora) |
| Botão de metal **16 mm**, cabeça alta, anel de LED, momentâneo, 3–6 V, **corpo curto 1NO de 4 pinos de solda** (21 mm da aba à ponta dos pinos; **não** usar modelo longo 1NO1NC nem chicote/soquete plugável nos 2 botões do meio) | 10 | furos Ø16,3 da chapa (apertar antes das borboletas, sem O-ring grosso) |

A conferência completa, com todos os números, está em `../modelos/borboleta/conferencia.txt`; os cortes que mostram
os M4 da chapa na vertical e as porcas M2 por dentro, em `../modelos/borboleta/corte.png` (refeito por `corte.py`).
