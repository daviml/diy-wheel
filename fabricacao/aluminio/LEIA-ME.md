# Chapas de alumínio — volante AMR GT3

**Material:** alumínio 5052 ou 6061, **4 mm** nas três peças. Medidas em milímetros, escala 1:1.

| Peça | Qtd. | Tamanho (mm) | Furos redondos | Recortes |
| --- | :---: | --- | --- | --- |
| Chapa frontal | 1 | 291,0 × 180,9 | 4 × Ø2,7 · 15 × Ø3,2 · 4 × Ø4,3 · 3 × Ø7,2 · 12 × Ø12,2 | 2 janelas dos polegares + entalhe do capô no topo |
| Placa traseira | 1 | 204,9 × 140,8 | 17 × Ø3,2 · 3 × Ø5,2 | 2 rasgos dos fios + furo em D do conector |
| Aba do shifter | 2 | 41,4 × 73,2 | nenhum | 2 rasgos de 3,1 mm + 2 janelas |

## Para cortar a laser, jato d'água ou CNC

Enviar os `.dxf` (ou os `.svg`, se a empresa preferir): `chapa-frontal`, `placa-traseira` e `aba-do-shifter` (pedir **2** abas iguais; a esquerda é a mesma peça virada).

- Os arquivos têm só a linha de corte, na camada `CORTE`. Os furos redondos são círculos de verdade; o contorno é polilinha fechada.
- Pedir compensação da largura do corte, para os furos saírem na medida.
- **Os escareados não estão no DXF.** São feitos depois, à mão, com broca escareadora de 90° até `Ø 6,6 mm`: 9 na face da frente da chapa frontal e 9 na face de fora da placa traseira. As posições estão marcadas em vermelho nos PDF.

## Para imprimir em A4 e cortar em casa

Imprimir em **tamanho real (100 %)**, sem "ajustar à página", e conferir a régua de 100 mm impressa em cada folha.

- `chapa-frontal_A4_2-folhas.pdf`: a chapa não cabe em uma A4. São 2 folhas com 20 mm de sobreposição; juntar alinhando a linha azul e os 3 alvos.
- `chapa-frontal_A3.pdf`: a mesma chapa inteira em uma folha A3 (gráfica).
- `placa-traseira_A4.pdf`: vista pela face de dentro. Os escareados vão na face oposta.
- `abas-dos-shifters_A4.pdf`: as duas abas, direita e esquerda.

Cada furo tem a cruz do centro e o diâmetro escrito. Colar o papel na chapa, puncionar os centros, furar e só depois recortar o contorno.

## Como foram gerados

`python fabricacao/gerar_aluminio.py` corta os STL de `viewer/models/` no meio da espessura. Se a chapa mudar no visualizador, rodar de novo.
