# AMG GT3 (Turn GT) — projeto próprio

Pasta só do volante AMG GT3 da Turn Racing. Objetivo: **enxugar as peças e deixar simples de construir, gastando pouco**.

## Decisões

**09/12/2026 — chapa direto no cubo do Vectra.** Saem o cubo do autor (Hub v1, 82 × 82 × 50), a placa traseira, os
4 × M5 × 70 cabeça chata com porcas e arruelas, o conector KFV_40 e a BU0836A com espaçadores e porcas (ficava dentro
do Hub v1; a eletrônica fica para depois). Entra o **cubo curto do Vectra**, o mesmo do `diy-dd` e do enxuto:
aba Ø82 × 7 encostada atrás da chapa, corpo Ø72, 45 mm, **frente 6 × M5 em Ø64** (volante) e **base 6 × Ø70**.

- **Chapa refurada** (`modelos/chapa.stl`): contorno, furos e chanfro da frente iguais aos do autor (refeita por fatias
  da malha; o chanfro ficou em degraus de 0,25 mm). Os 4 furos escareados Ø5,5 em Ø70 do cubo antigo foram
  **fechados** e entraram **6 × Ø5,5 em círculo de 64**, um às 12 h. Como a chapa será cortada nova, os furos velhos
  simplesmente não existem nela (um furo novo fica a 3 mm de onde era um velho).
- **Fixação:** 6 × M5 × 10 cabeça abaulada (ISO 7380) pela frente, rosqueados na aba do cubo (4,5 de chapa + 5,5 de rosca
  nos 7 mm da aba).
- **Conferência** (`gerar.py`): chapa, cubo e parafusos sem interferência entre si nem com o que ficou na montagem;
  menor folga do cubo até a borboleta: 6,0 mm (Shifter Spacer), 6,4 (Base Top), 6,5 (alavanca).

**Correção (09/12):** com o oco de Ø60 do modelo do `diy-dd`, os furos M5 em Ø64 rasgavam 0,5 mm para dentro do oco.
A face da frente do cubo agora tem furo do meio de Ø52 nos 7 mm da aba (parede de 3,5 mm por dentro dos furos);
o Ø82 de fora continua. Furos da chapa e do cubo conferidos: mesmos 6 centros.

**Cubo real (09/12, fotos do anúncio): Lowv 01, Ø82 × 54, frente 6 × M5 em Ø64.** Compatível com a chapa refurada
(mesmos 6 furos em Ø64, um às 12 h). O modelo agora tem duas peças: núcleo de alumínio (`cubo_vectra.stl`, Ø78, face da
frente com recorte em estrela: 6 ressaltos por dentro dos furos e 6 rasgos entre eles), capa preta com frisos
(`cubo_capa.stl`, Ø82 × 54); o fio da buzina foi tirado. Mesmo com Ø82 em todo o
comprimento, a menor folga até a borboleta é 5,7 mm (Base Bottom/Base Top) e 6,0 mm (Shifter Spacer).

**A medir no cubo real:** o recorte da face (o modelo usa círculo Ø57, ressaltos até Ø50, rasgos até Ø68); a profundidade
e a medida da rosca dos 6 furos da frente (supõe M5 × 8); o lado da base (o modelo mantém 6 × Ø70 com defasagem de 30° e
um furo grande de Ø56 no meio, ≈ 70 % do Ø78 do núcleo, com 4,25 mm de parede até os furos de Ø70 — a confirmar).

## Compras

**Botões (09/12/2026):** 10 × botão de metal 12 mm, **cabeça alta**, anel de LED, 3–6 V, momentâneo.
Escolhido: [T-Button Switches Store, item 1005007561966074](https://pt.aliexpress.com/item/1005007561966074.html),
variação **GTHX-R** (GTHX = cabeça alta; HX = cabeça plana), **3-6V**, **5 pcs**, **Momentary reset** — comprar
2 pacotes. Preço visto: R$ 21,03 o pacote de 5 (R$ 16,29 com o desconto de novo usuário), frete grátis, mais
impostos estimados. Alternativa: [Beisais, item 1005007611442937](https://pt.aliexpress.com/item/1005007611442937.html)
("cabeça estendida", Red, 3-9V, 12mm, Self Reset) a R$ 9,23 cada com 10 ou mais, frete grátis.
Furo da chapa para esses botões: Ø12,3 (hoje o modelo tem Ø13,6, do autor).

## O que tem nesta pasta

Tudo do AMG GT3 fica aqui (mudado de `comparativo-volantes/` em 09/12/2026):

| Pasta / arquivo | O que é |
|---|---|
| `originais/` | Arquivos do autor (STEP, STL, F3Z, DXF da chapa, PDF da página). Mesmo conteúdo do zip `turn-amg-gt3-diy-sim-racing-wheel-model_files.zip` (conferido arquivo por arquivo). |
| `malha/amg.bin` + `amg.json` | Montagem completa convertida em malha (136 peças, posições do autor), feita por `../comparativo-volantes/ferramentas/conv.mjs`. Lida pelo visor daqui, pelo `gerar.py`, pelo enxuto e pelo visor do comparativo. |
| `modelos/` | Peças novas deste projeto (chapa refurada, cubo do Vectra, parafusos do cubo), geradas por `gerar.py`. |
| `visor/` | Visor só do AMG (porta 8768). |
| `enxuto-08-12/` | Primeira versão enxuta, feita no comparativo de 08/12 (chapa 4 mm no cubo curto, botões de 16 mm, calço no lugar do Shifter Spacer), com `NOTAS.md` e o próprio `gerar.py`. Serve de referência; continua aparecendo no visor `comparativo-volantes/visor/enxuto.html`. |

Para reconverter a montagem (dentro de `comparativo-volantes/ferramentas/`, depois de `npm install`):

```bash
node conv.mjs "../../amg-gt3/originais/Turn GT GT3 Complete Assembly.step" ../../amg-gt3/malha/amg
```

## Gerar as peças

```bash
~/.venvs/cad/bin/python amg-gt3/gerar.py
```

## Visor

```bash
python3 amg-gt3/visor/server.py
```

Abra http://localhost:8768/amg-gt3/visor/.
three.js vem do CDN, precisa de internet.

- **Explodir:** cada peça sai pelo caminho de montagem, em camadas ao longo do eixo do volante: botões e parafusos
  de cabeça chata para a frente; punhos para fora; atrás da chapa a BU0836A, os espaçadores das borboletas, o cubo,
  o conector e a placa traseira; as borboletas abrem por partes (base, alavanca, ímãs, microswitch, parafusos no
  próprio eixo). Os deslocamentos estão na função `explodeOffset` do `visor/index.html`.
- **Clique numa peça** para ver nome, grupo e medidas; a lista de grupos liga e desliga cada conjunto.
