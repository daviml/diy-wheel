# Borboletas — arquivos para imprimir

Gerados por `../borboleta.py` (09/12/2026, versão com microswitch SS-5GL e ímãs Ø12 × 3). Cada STL já está **deitado na
posição de imprimir**, com a face de apoio em Z = 0. Os `.step` são as mesmas peças, para quem quiser editar. Medidas em mm.

| Arquivo | Qtde | Tamanho | Como imprimir |
|---|---|---|---|
| `base_inferior.stl` | 2 | 24,4 × 32,9 × 53,5 | Base e calço numa peça só. Em pé, com a face da chapa na mesa. Sem suporte. |
| `base_superior.stl` | 2 | 44,8 × 26,6 × 10,2 | Face do ímã na mesa (bolso virado para baixo). Sem suporte: o teto do bolso é uma ponte de 12 mm. |
| `alavanca.stl` | 2 | 53,3 × 17,3 × 17,6 | Deitada de lado, com o lado do dente na mesa. O furo do eixo fica em pé (sai redondo) e as camadas correm ao longo da alavanca, que é o sentido do esforço. Sem suporte. |

As três peças do mecanismo são iguais nos dois lados (o lado esquerdo é o direito girado, não espelhado). Só a pá
tem direita e esquerda. As pás são de alumínio de 3 mm, cortadas, não impressas.

**Ajuste sugerido:** PETG ou ABS/ASA (PLA amolece no carro ou no sol), bico 0,4, camada 0,2, 4 paredes, 40 % ou mais de
preenchimento; a alavanca e a base superior podem ir a 100 %, são pequenas.

## O que mudou em relação aos arquivos do autor

- **Microswitch Omron SS-5GL (ou SS-01GL)** no lugar do D2HW. Fica por fora da parede da base inferior, preso por
  2 × M2 × 10. As duas porcas M2 ficam **por dentro da carcaça**, embutidas na face interna da parede, em alojamentos que
  não as deixam girar: o parafuso atravessa o micro e a parede e aperta um contra o outro. Os furos dos pinos do D2HW foram fechados.
- **Regulagem do clique:** o furo do lado do eixo da alavanquinha é redondo; o outro é um rasgo de ±0,7 mm. O micro
  bascula no primeiro e a ponta da alavanquinha sobe ou desce ±1,07 mm, mais que a tolerância do micro (±0,8).
- **Dente na alavanca:** ressalto de 1,5 mm embaixo da alavanca, só sobre a ponta da alavanquinha do micro. Sem ele a
  alavanca esmagaria a alavanquinha perto do eixo dela.
- **Batente na base inferior:** ressalto de 1,33 mm no topo da parede. A alavanca para em 15,5° (antes 19,35°).
- **Ímãs embutidos:** bolsos de Ø12,2 para ímã Ø12 × 3, com fundo de 0,75 mm. O ímã fica 0,25 mm (base superior) e
  0,8 mm (alavanca) abaixo da face; no projeto do autor ficava 1,2 a 1,8 mm para fora.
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

- Furo do eixo (Ø4,4) e furos de Ø4,5: o M4 tem que passar solto. Se prender, passar broca de 4,5.
- A alavanca tem 0,2 mm de folga de cada lado dentro da base superior. Se ficar presa, lixar as laterais do cubo dela.
- Alojamentos das porcas M2 (4,2 entre faces): a porca de 4,0 tem que entrar com o dedo. Se prender, limar de leve.
- **Ímãs: conferir a polaridade antes de montar.** Os dois têm que se atrair através do plástico. Eles se seguram
  sozinhos no fundo do bolso; uma gota de cola evita que saiam ao desmontar.

## Compras para os dois lados

| Item | Qtde | Onde vai |
|---|---|---|
| Microswitch **Omron SS-5GL** ou **SS-01GL** (alavanca reta, terminais de solda) | 2 | por fora da parede da base inferior |
| Ímã de neodímio **Ø12 × 3 mm**, N35, sem furo | 4 | 1 na alavanca e 1 na base superior, por lado |
| Parafuso **M2 × 10** Allen cabeça cilíndrica (DIN 912) | 4 | microswitch |
| Porca **M2** comum (DIN 934) | 4 | por dentro da base inferior, embutidas na face interna da parede |
| Parafuso **M4 × 40** Allen cabeça cilíndrica (DIN 912), de preferência meia rosca | 2 | eixo |
| Parafuso **M4 × 40** Allen cabeça chata (DIN 7991) | 4 | chapa → base inferior (atravessa o pé de 25,4 mm) |
| Porca travante **M4** (DIN 985) | 6 | 2 dos eixos + 4 presas no fundo da base inferior (2 por lado, na vertical) |
| Parafuso **M3 × 5** Allen cabeça cilíndrica (DIN 912) | 4 | trava da base superior (não usar M3 × 6: encosta na alavanca) |
| Porca **M3** comum (DIN 934) | 4 | alojamento sextavado da base superior |
| Parafuso **M3 × 12** Allen cabeça chata (DIN 7991) | 4 | pá → alavanca |
| Porca travante **M3** (DIN 985) | 4 | atrás da alavanca |

Nenhuma arruela, nenhum rolamento. Os kits de ímã e de microswitch vêm com 5 a 10 peças: sobram reservas.

A conferência completa, com todos os números, está em `../modelos/borboleta/conferencia.txt`; os cortes que mostram
os M4 da chapa na vertical e as porcas M2 por dentro, em `../modelos/borboleta/corte.png` (refeito por `corte.py`).
