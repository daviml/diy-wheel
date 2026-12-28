# Suporte da Raspberry Pi Pico (28/12/2026)

Uma peça só, igual nos dois volantes AMG. Fica no centro, atrás da chapa, entre os 6 espaçadores M5, porque o Davi não usa cubo: o volante
vai em 6 espaçadores M5 × 50 com rosca passante, nos parafusos do motor (ver `../../na-base/`).

- **Imprimir:** `imprimir/suporte_pico.stl`, 67 × 33 × 7 mm, 4,7 cm³. Deitado, sem suporte de impressão. PETG ou ABS, 4 paredes.
- **Prender no volante:** fita dupla-face de espuma acrílica (VHB, 1,1 mm), pedaço de 44 × 19 mm, chapa limpa com álcool. Nenhum furo na chapa.
  Os 4 encaixes nos cantos abraçam 4 dos 6 espaçadores (0,6 de folga): a peça não gira nem sai do centro mesmo se a fita ceder.
- **Prender a Pico:** 4 parafusos M2 × 5 autoatarraxantes nos furos dela. Sobram 5 mm embaixo da placa para a solda.
- **Fios:** as 4 alças nas laterais são para abraçadeira fina (até 3,5 mm).
- **USB:** sai entre dois espaçadores, para baixo e à direita visto pelo piloto. **Amarrar o cabo num dos espaçadores com abraçadeira**, para um
  puxão não chegar na Pico nem na fita. O plugue vai até ≈ 56 mm do centro; o cabo dobra para trás logo depois.
- **Folgas** (`modelos/conferencia_pico.txt`): 29 mm até o suporte do ímã; 21 mm até a borboleta mais próxima; 3,9 mm da Pico ao espaçador.
  Só com 4 porcas, sem o espaçador, **não cabe**.

**Só vale com os parafusos em círculo de 70 mm.** Em 64 a Pico não passa entre os espaçadores. Medido pelo Davi em 28/12/2026: são 70
mesmo (`CIRCULO` no `gerar_pico.py`). Falta conferir se a placa dele (clone) tem os furos da original: 47 × 11,4 mm, Ø2,1.

## Ligação dos fios (28/12/2026)

A mesma tabela vale para os dois volantes, então o firmware também. Direito e esquerdo são de quem dirige. Pinos conferidos com o desenho oficial da
Raspberry Pi Pico: USB para cima e componentes virados para você, 1 a 20 descem pela esquerda e 21 a 40 sobem pela direita.

| Função | Cor do fio | Lado direito | Lado esquerdo |
|---|---|---|---|
| Botão de cima, por fora | amarelo | GP16 (pino 21) | GP15 (pino 20) |
| Botão de cima, por dentro | laranja | GP17 (pino 22) | GP14 (pino 19) |
| Botão do meio | azul | GP21 (pino 27) | GP10 (pino 14) |
| Botão de baixo, 1º | verde | GP26 (pino 31) | GP8 (pino 11) |
| Botão de baixo, 2º | marrom | GP27 (pino 32) | GP7 (pino 10) |
| Botão de baixo, 3º (só GT Edition) | rosa | GP28 (pino 34) | GP6 (pino 9) |
| Botão de girar, canal A (só GT Edition) | branco | GP18 (pino 24) | GP13 (pino 17) |
| Botão de girar, canal B (só GT Edition) | cinza | GP19 (pino 25) | GP12 (pino 16) |
| Botão de girar, apertar (só GT Edition) | roxo | GP20 (pino 26) | GP11 (pino 15) |
| Borboleta | vermelho | GP22 (pino 29) | GP9 (pino 12) |
| GND do chicote de cima | preto | GND (pino 23) | GND (pino 18) |
| GND do chicote do meio | preto | GND (pino 28) | GND (pino 13) |
| GND do chicote de baixo | preto | GND (pino 33) | GND (pino 8) |

- **Sem resistor:** cada botão liga um GPIO ao GND, com o pull-up interno da Pico ligado no firmware. Apertado = 0.
- **Um GND por chicote, em corrente:** cima: Pico → botão de girar (comum e apertar) → botão de cima por dentro → por fora. Meio: Pico → botão do
  meio → borboleta. Baixo: Pico → 1º → 2º → 3º. No AMG GT3 o de cima começa direto no botão por dentro.
- **Borboleta:** micro SS-5GL, terminais **C** (GND) e **NO** (o do meio, sinal). O NC fica sem uso.
- **Botão de girar (EC11):** do lado de 3 pinos, A, comum (o do meio) e B; do lado de 2 pinos, o de apertar. Se girar ao contrário, inverta A e B.
- **Livres:** GP0 a GP5 (pinos 1, 2, 4 a 7) e os de alimentação. **Nenhum fio vai em 3V3, VSYS ou VBUS.**
- **Material:** fio 26 a 28 AWG, ≈ 2,5 m no AMG GT3 e ≈ 3,5 m na GT Edition (mais uns 20 % de sobra), termorretrátil de 2 mm, abraçadeira de 2,5 mm e
  bases adesivas 10 × 10. Solde os fios na Pico antes de parafusar no suporte.

**3D:** `fios.py` traça os chicotes e confere (`modelos/conferencia_fios.txt`): nenhum fio atravessa peça, espaçador ou outro fio. `pico3d.js` desenha a
Pico (medidas da ficha oficial, componentes posicionados pela foto oficial) e os fios nos dois visores. Clique num fio ou pino para ver o nome.
