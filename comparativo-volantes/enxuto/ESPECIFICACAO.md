# Volante enxuto — especificação comum (08/12/2026)

Objetivo do Davi: o volante mais barato possível de construir. De cada um dos 3 modelos de `comparativo-volantes/`
(AMG GT3 Turn, Audi DTM, AMR) fazer uma versão só com:

- **chapa frontal de alumínio 4 mm** (ele mesmo corta), parafusada **direto no cubo** (6 × M5 em círculo de **64 mm**: cubo curto do Vectra, o mesmo do Lotse; ver nota do cubo abaixo);
- **botões de clique** de metal de 12 mm, presos direto na chapa (furo Ø 12,2). **Nenhum rotativo/encoder.**
- **punhos impressos do próprio modelo**;
- **borboleta com ímã do próprio modelo**: mecanismo impresso, **pá em metal 4 mm cortada por ele** (tem de ser plana);
- **Raspberry Pi Pico** numa caminha (berço) impressa simples, num lugar que caiba atrás da chapa.

Sai tudo o mais: carcaça/caixa traseira, placa traseira, molduras, capô, logos, knobs, guias de luz, PCB, espaçadores.

## Referencial comum (obrigatório, os 3 são mostrados no mesmo visor)
mm. **X = direita do piloto, Y = cima, Z = em direção ao piloto.** Origem = eixo do cubo. Chapa ocupa **Z = −4 … 0**
(face da frente em Z = 0). Tudo que fica atrás tem Z < −4.

## Peças a gerar (STL binário, já na posição de montagem, em `enxuto/<modelo>/`)
1. `chapa.stl` — contorno e recortes das mãos **iguais aos do original**, espessura 4 mm, lisa (sem rebaixo, sem escareado).
   Furos: só os que têm uso → botões Ø 12,2 nos centros originais dos botões; 6 × Ø 5,2 do cubo em círculo de **64**;
   furos de fixação dos punhos (os do original); furos novos do calço da borboleta e do berço da Pico.
   Fechar todos os outros (rotativos, LEDs, carcaça, espaçadores, placa traseira).
2. Punhos do modelo, sem alteração. Se dependiam de peça removida (carcaça, placa traseira) para fechar/fixar, NÃO
   redesenhar: registrar o problema e a folga em `NOTAS.md`.
3. Mecanismo da borboleta com ímã do próprio modelo (corpo, alavanca, ímãs, microswitch), **na mesma distância da chapa
   que tinha no original** (a carcaça removida era o que afastava; a borboleta não pode ficar colada na chapa).
4. `calco_*.stl` — peça NOVA impressa, uma por lado: liga a face de trás da chapa (Z = −4) à face de montagem do
   mecanismo. Simples de imprimir (sem suporte de preferência), parede ≥ 3 mm, parafusos M3 ou M4 passando pela chapa
   (dizer quais, comprimento, e se usa inserto ou porca). Pode aproveitar furos que já existem no mecanismo.
5. Pá da borboleta em metal 4 mm. Se a pá original não for plana de espessura constante, gerar versão plana pela
   silhueta, com os mesmos furos.
6. Botões: malha simples do botão de metal 12 mm em cada furo (flange Ø 13,2 × 2 na frente da chapa, atuador Ø 10
   saltando ~3 mm, corpo Ø 11,6 atravessando, comprimento total 19,7, porca sextavada 14 × 2 atrás). Um STL só.
7. `cubo_ref.stl` — referência: o cubo real do Davi (ver nota), atrás da chapa (Z −49 … −4), com os 6 furos M5 em Ø 64.
8. Pico (51 × 21 × 1 mm + plugue micro-USB de 12 mm numa ponta) e `berco_pico.stl` (peça nova, simples; pode partir de
   `viewer/models/Pico_Cradle.stl`: torres a 47 × 11,4 mm, M2). Achar onde cabe atrás da chapa sem bater em cubo,
   botões (considerar +8 mm de fio atrás de cada botão), mecanismo, calço e punhos, com o plugue USB acessível.
   Fixação na chapa por 2 × M3. Se não couber atrás da chapa, propor a melhor alternativa e explicar.

## `pecas.json` (o visor lê isto)
```json
{"nome": "Audi DTM", "pecas": [
  {"arquivo": "chapa.stl", "rotulo": "Chapa frontal 4 mm", "material": "aluminio", "origem": "cortar"}
]}
```
`material`: aluminio | impresso | punho | botao | aco | ima | pcb | fantasma (cubo de referência).
`origem`: cortar | imprimir | comprar | referencia.

## Conferência obrigatória antes de terminar
- Peças novas (chapa, calços, berço, pá plana): estanques, corpo único.
- **Interferência zero** entre todas as peças (booleana com manifold3d), incluindo cubo de referência e botões.
  Alavanca/pá: conferir também no fim de curso.
- Medir e anotar: distância da pá em repouso até a face de trás do punho e até a chapa; menor folga mecanismo × cubo,
  mecanismo × botão mais próximo, Pico × vizinhos; dimensões do recorte livre para os dedos (com o punho montado).
- Renderizar vistas (frente, trás, lado, de baixo) em PNG e OLHAR as imagens para pegar peça fora do lugar/espelhada.

## Entregar em `enxuto/<modelo>/`
STLs, `pecas.json`, `NOTAS.md` (pt-BR: o que mudou na chapa furo a furo, parafusos novos, medidas da conferência,
problemas e dúvidas para o Davi, lista do que imprimir/cortar/comprar) e o gerador `gerar.py` reexecutável.

## Regras
- Python: `~/.venvs/cad/bin/python` (trimesh, manifold3d, shapely, matplotlib). Node 22 + `ferramentas/` (conv.mjs lê STEP).
- Escrever SÓ dentro de `comparativo-volantes/enxuto/<modelo>/`. Não tocar em `viewer/`, `fabricacao/`, `visor/`,
  nos arquivos originais nem nas pastas dos outros modelos. Arquivos temporários: no diretório de scratch informado.
- Sem git (nada de add/commit). Não assumir medida que dá para medir no STL. Não inventar: o que não der para
  conferir vai em `NOTAS.md` como não conferido.

## Cubo real (correção de 08/12/2026, informada pelo Davi)
O cubo é o **cubo curto do Vectra** (formato Lowv curto) do projeto `REPOS/diy-dd` (`viewer/index.html`, bloco `lowv`):
aba da frente **Ø 82 × 7 mm** encostada na chapa, corpo **Ø 72** (estimado, a medir), comprimento total **45 mm**,
frente já furada **6 × 64 mm** (a furação do Lotse). Nada de 6 × 70 nem Ø 86 × 60. Diâmetro/rosca dos 6 furos do cubo
ainda não medidos: manter Ø 5,2 na chapa (M5) e anotar como a conferir.

## Botão (troca de 08/12/2026, pedida pelo Davi) — substitui o item 6 e todo "Ø 12,2"
Botão de pressão **preto de 16 mm** (tipo R13-507), em TODOS os furos de botão. Medidas do desenho do anúncio:
- furo no painel **Ø 16,3**; rosca Ø 15,65; corpo abaixo da rosca Ø 14,8;
- flange redondo **Ø 19 × 2,2** apoiado na frente da chapa; tampa (atuador) Ø 13, saltando **4,5** acima do flange;
- **12,9** do assento do flange até o fundo do corpo; comprimento total 19,6 (os 2 terminais de solda saem ainda ~4 mm
  além do fundo, a 8,5 mm um do outro, largura 2,9);
- porca sextavada atrás da chapa: o desenho não dá a medida; usar **19 mm entre faces (≈ 21,9 entre cantos) × 3** e
  anotar como NÃO conferido.
Material no pecas.json: `botao` (o visor pinta de preto). Manter os centros dos botões. Reserva atrás de cada botão:
fundo do corpo + 4 mm de terminal + 8 mm de fio.
Conferir e relatar por modelo: menor distância entre centros de botões vizinhos (flange Ø 19 e porca cabem lado a lado?),
menor parede entre furo Ø 16,3 e borda/recorte/outro furo, e refazer cavidades/folgas do calço e do berço que dependiam
do botão antigo de 12 mm. Se algum botão não couber no centro original, NÃO mover por conta própria: listar quais,
por quanto, e a menor mudança que resolveria.

## Botão sob a base da borboleta: REMOVER no AMR e no Audi; MANTER no AMG (08/12/2026, pedido do Davi)
**No AMG GT3 o botão fica** (o Davi viu no visor que ali não atrapalha tanto): 10 botões, calço desviando dele.
O botão de cada lado que fica atrás/embaixo do suporte (calço + corpo) da borboleta sai: fechar o furo na chapa e tirar o
botão. Com isso o calço deixa de precisar de cavidade para botão (vira peça maciça e simples, com paredes ≥ 3 mm e
todos os parafusos por fora) e o mecanismo pode voltar à posição original se era esse botão que o empurrava.
Critério de "embaixo do suporte": o botão cuja projeção (flange Ø 19, porca ou reserva de fio) cai dentro da pegada do
calço ou do corpo do mecanismo na posição ORIGINAL do mecanismo. Informar no relatório quais botões saíram (coordenadas)
e quantos ficaram.
