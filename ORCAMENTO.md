# Orçamento — Volante AMR GT3 DIY Econômico

> Preços levantados no **AliExpress em 04/12/2026**, um anúncio por item, com envio para o Brasil.
> As quantidades seguem a coluna "Sugestão Compra" da [LISTA_DE_PECAS.md](LISTA_DE_PECAS.md).
> A lista de peças continua sendo a referência técnica. Este arquivo é só o custo.

## Como ler os preços

- **Promo:** o preço que apareceu na página para a conta do Davi. Quase todos os itens de R$ 6,99 são
  a oferta **"Volte a comprar"**, limitada a **1 unidade por comprador**. Não deu para confirmar se ela vale
  para vários anúncios na mesma compra, nem para duas variações do mesmo anúncio (parafusos e insertos).
- **Cheio:** o preço do anúncio sem a oferta (o valor riscado). É o pior caso.
- **Imposto:** o valor "+ em impostos estimados" que a página mostra para o preço promo. Com o preço cheio
  o imposto sobe junto.
- **Frete:** todos têm **frete grátis**, menos os botões de metal (ver o item 2).

---

## Carrinho montado (04/12/2026) — o preço real

Os 32 itens foram colocados no carrinho do Davi, com as variações desta lista. A única troca foi o **ímã: o pacote de 5
esgotou e entrou o de 10** (R$ 30,69). **No carrinho, a oferta "Volte a comprar" quase não vale:** só o fio
manteve o preço promo. O resto aparece no preço cheio ou com um desconto menor.

| Carrinho | Valor |
| --- | ---: |
| Itens (com os descontos do carrinho) | R$ 562,76 |
| Frete (só os botões) | R$ 22,81 |
| **Estimativa do carrinho** | **R$ 585,57** |
| Impostos estimados (soma do que o carrinho mostra item a item) | ~R$ 141,77 |
| **Total provável no AliExpress** | **≈ R$ 727** |
| + alumínio | R$ 120 |
| **Total sem impressão 3D** | **≈ R$ 847** |

> A tabela de resumo abaixo foi feita com os preços das páginas dos produtos. Ela é otimista: vale o carrinho.
>
> **Troca de 04/12/2026, depois do carrinho:** os parafusos dos cantos passaram de `M2.5 × 20` para `M3 × 20` cilíndrico,
> e o inserto dos cantos passou a ser o `M3 × 6` (item 25). No carrinho, trocar o `M2.5 × 20` pelo `M3 × 20` e tirar o
> inserto M2.5. Os valores do carrinho acima ainda contam os dois itens antigos. A lista passou de 32 para 31 itens.

### Carrinho enxuto (04/12/2026, o Davi tirou os itens pequenos)

Ficaram 10 itens: Pico, botões (14), EC11, SS-5GL, GX12, cabo espiralado, ímã (10), F683ZZ, espaçador M3 × 22 e overgrip.
**R$ 249,35 (já com R$ 22,81 de frete) + ~R$ 56,95 de imposto ≈ R$ 306**, mais o alumínio.

O que saiu e como resolver:

| Saiu | Como resolver |
| --- | --- |
| Parafusos M3, M4 e M5 (o M3 × 20 cilíndrico é medida comum) | Ferragista daí |
| Parafusos M2 × 6 e M2 × 10 | São difíceis de achar em ferragista. Tentar loja de eletrônica ou de modelismo; se não achar, Mercado Livre |
| Sem cabeça M3 × 6 | Não precisa (só reserva) |
| **Arruela M3 × 5 × 0,5** | **Voltar com ela.** A arruela M3 comum tem diâmetro externo de 7 mm, o mesmo do F683ZZ, e raspa na blindagem do rolamento. A do pivô tem que ter no máximo 6 mm |
| Plugue micro-USB | Dispensável: soldar os fios do USB direto nos pontos de teste da Pico (TP2 = D−, TP3 = D+, TP1 = GND, pino 40 = VBUS). Sobram 6 mm entre a Pico e o berço para passar os fios. Conferir se o clone tem esses pontos |
| JST 2 e 4 pinos | Soldar direto (a placa traseira deixa de sair inteira) ou comprar em loja de eletrônica |
| Fio 26 AWG | Cabo de rede velho: tem 8 fios coloridos de 24 AWG |
| Termo-retrátil, estanho | Usar o que já tem |
| Fita VHB | Fita dupla face de espuma da ferragista, ou cola quente no berço |
| **Insertos** (3 tipos, 36 peças) | Ver a análise das porcas na conversa de 04/12: o melhor é pedir ao maker da impressão, ou comprar os 3 pacotes (um por tipo) |

## Resumo

| Grupo | Promo | Cheio | Imposto estimado (promo) |
| --- | ---: | ---: | ---: |
| Alumínio (chapa 30×40×4, liga 6351, vendedor local) | R$ 120,00 | R$ 120,00 | — |
| Impressão 3D (28 peças, 31 com as letras reserva) | *aguardando orçamento* | — | — |
| Eletrônica (com o frete dos botões) | R$ 150,83 | R$ 329,50 | R$ 27,09 |
| Mecânica dos shifters | R$ 36,61 | R$ 71,60 | R$ 7,65 |
| Parafusos (sem o M3 × 20, a cotar) | R$ 62,91 | R$ 122,02 | ≈ R$ 13,32 |
| Espaçadores e insertos | R$ 40,24 | R$ 70,74 | ≈ R$ 8,38 |
| Consumíveis (AliExpress) | R$ 38,36 | R$ 136,19 | R$ 8,02 |
| **Subtotal AliExpress** (sem o M3 × 20) | **R$ 328,95** | **R$ 730,05** | **≈ R$ 64,46** |
| **Total sem impressão 3D** (AliExpress + imposto + alumínio, sem o M3 × 20) | **≈ R$ 515** | **≈ R$ 1.000** | |

> O imposto dos dois itens que saíram (M2.5 × 20 e inserto M2.5) não aparece item a item. Foi tirado na mesma
> proporção do grupo (cerca de 21 %), por isso o "≈".

> Faltam ainda: o **preço do M3 × 20 cilíndrico** (item 21); o **orçamento da impressão 3D**; **super bonder, trava-rosca e cola quente**, que valem mais a pena
> numa loja daqui (não foram cotados); e o **cubo**, que entra na etapa da base.

---

## 1. Alumínio

| Status | Item | Qtd | Preço | Onde |
| :---: | --- | :---: | ---: | --- |
| [ ] | Chapa de alumínio **300 × 400 × 4 mm, liga 6351** (pedir têmpera T6). Cabe a frontal, a traseira e as 2 abas | 1 | **R$ 120,00** | Vendedor local em Uberlândia |

## 2. Impressão 3D

| Status | Item | Qtd | Preço | Onde |
| :---: | --- | :---: | ---: | --- |
| [ ] | Pasta `fabricacao/impressao-3d/` (19 arquivos, 28 peças) + 1 jogo reserva das letras GT3 | 31 | *a orçar* | Makers de Uberlândia |

## 3. Eletrônica

| # | Status | Item (variação a escolher) | Compra | Precisa | Promo | Cheio | Anúncio |
| :---: | :---: | --- | :---: | :---: | ---: | ---: | --- |
| 1 | [ ] | **Raspberry Pi Pico RP2040**, variação **`Micro`** (sem pinos soldados) | 1 | 1 | R$ 6,99 | R$ 33,18 | [1005010043987639](https://pt.aliexpress.com/item/1005010043987639.html) |
| 2 | [ ] | **Botão de metal 12 mm**, `12mm` + `Momentâneo` + `Cabeça alta` + `NO` | 14 | 12 | R$ 44,10 (14 × 3,15) | R$ 51,80 (14 × 3,70) | [4000830670631](https://pt.aliexpress.com/item/4000830670631.html) |
| 2a | | ↳ **frete do botão** (14 un.) | | | **R$ 22,81** | R$ 22,81 | |
| 3 | [ ] | **EC11, 5 peças**, variação **`Half 20mm`** | 5 | 3 | R$ 6,99 | R$ 30,67 | [1005008500548926](https://pt.aliexpress.com/item/1005008500548926.html) |
| 4 | [ ] | **Microswitch SS-5GL, 5 peças**, variação `5pcs` | 5 | 2 | R$ 6,99 | R$ 16,35 | [1005006775995380](https://pt.aliexpress.com/item/1005006775995380.html) |
| 5 | [ ] | **Conector GX12 4 pinos, par macho + fêmea**: `GX12` + `Male and Female` + `4P` | 1 par | 1 par | R$ 6,99 | R$ 16,91 | [1005005892954149](https://pt.aliexpress.com/item/1005005892954149.html) |
| 6 | [ ] | **Cabo USB espiralado 3 m** (USB-C ↔ USB-A, teclado), `3 metros` + `black` | 1 | 1 | R$ 17,99 | R$ 61,88 | [1005010759533356](https://pt.aliexpress.com/item/1005010759533356.html) |
| 7 | [ ] | **Plugue micro-USB macho de soldar, 10 peças**, variação `Micro USB` | 10 | 1 | R$ 6,99 | R$ 15,39 | [1005009709158501](https://pt.aliexpress.com/item/1005009709158501.html) |
| 8 | [ ] | **JST-XH 2 pinos com fio 26 AWG, 5 pares**: `Length 10CM` + `2Pin` | 5 pares | 2 | R$ 6,99 | R$ 8,68 | [1005007460897865](https://pt.aliexpress.com/item/1005007460897865.html) |
| 9 | [ ] | **JST-XH 4 pinos com fio 26 AWG, 5 pares**: `Length 10CM` + `4Pin` | 5 pares | 1 | R$ 6,99 | R$ 11,94 | mesmo anúncio do 8 |
| 10 | [ ] | **Fio de silicone 26 AWG, 10 cores × 3 m**: `10 Colors Wire` + `each 3m-10ft` + `26 AWG` | 30 m | ~4,5 m | R$ 17,00 | R$ 59,89 | [1005009278379044](https://pt.aliexpress.com/item/1005009278379044.html) |

Observações:
- **Pico:** o anúncio é de clone verde no formato da Pico oficial. Antes de parafusar, conferir os furos M2 em
  `47 × 11,4 mm` (o berço foi feito com essa medida). A versão `Micro` casa com o plugue do item 7.
- **Botões (item 2):** nenhum anúncio de botão de 12 mm com cabeça alta deu frete grátis para 14 unidades. Comparação
  (14 unidades com frete, em 04/12/2026):

  | Anúncio | Total | Por botão | Observação |
  | --- | ---: | ---: | --- |
  | **[4000830670631](https://pt.aliexpress.com/item/4000830670631.html)** (escolhido) | **R$ 66,91** | R$ 4,78 | 10 mil+ vendidos, nota 4,9. **Não tem desenho com medidas** |
  | [1005004662205077](https://pt.aliexpress.com/item/1005004662205077.html) (o do projeto) | R$ 127,75 | R$ 9,13 | Tem o desenho usado nas molduras (flange `Ø 13,2 × 2`, rosca 11 mm); frete R$ 83,79 |
  | [1005003460347605](https://pt.aliexpress.com/item/1005003460347605.html) | — | R$ 5,59 a 7,99 | Frete grátis, mas o carrinho só aceita 5 |
  | [1005009763600457](https://pt.aliexpress.com/item/1005009763600457.html), [1005010155278603](https://pt.aliexpress.com/item/1005010155278603.html), [1005005011293921](https://pt.aliexpress.com/item/1005005011293921.html) | — | — | Frete grátis, mas só 1 por comprador no preço da oferta; no preço cheio saem mais caros |

  As fotos do 4000830670631 mostram o mesmo modelo genérico (flange redondo, rosca M12, 2 pinos de solda), mas
  **não dá para garantir as medidas**. Antes de imprimir as molduras, medir o flange (tem que entrar no rebaixo
  `Ø 14 × 2` da moldura) e a rosca. O frete desse anúncio é **R$ 22,81 tanto para 1 quanto para 14 unidades**.
  Então comprar 2 ou 3 primeiro e o resto depois paga o frete duas vezes. Vale mais comprar os 14 de uma vez
  (R$ 66,91) e, se não servirem, pagar R$ 127,75 no anúncio do projeto.
- **EC11 (item 3):** a foto da variação de 20 mm mostra a bucha roscada mais longa que a de 15 mm, mas o anúncio **não tem
  desenho com a medida**. Conferir que a bucha tem 7 mm quando chegar, antes de serrar o eixo.
- **SS-5GL (item 4):** vem com haste (`GL`); a lista já manda tirar a haste. Furação padrão da série SS (9,5 mm).
- **Cabo (item 6):** é cabo de teclado com conector aviador no meio. Corta-se a ponta USB-C e solda-se o plugue GX12;
  conferir com o multímetro que os 4 fios (5V, GND, D+, D−) estão lá.
- **JST (itens 8 e 9):** já vêm crimpados com fio, então **não precisa de alicate de crimpar**.

## 4. Mecânica dos shifters

| # | Status | Item (variação a escolher) | Compra | Precisa | Promo | Cheio | Anúncio |
| :---: | :---: | --- | :---: | :---: | ---: | ---: | --- |
| 11 | [ ] | **Ímã de neodímio 15 × 5 mm N52**: `15X5mm` + `5pcs` | 5 | 4 | R$ 21,99 | R$ 21,99 | [1005009941870173](https://pt.aliexpress.com/item/1005009941870173.html) |
| 12 | [ ] | **Rolamento F683ZZ (3 × 7 × 3), 10 peças**: `F683ZZ-3x7x3mm` + `ABEC-1` + `Prata` | 10 | 4 | R$ 7,63 | R$ 37,42 | [1005006822738732](https://pt.aliexpress.com/item/1005006822738732.html) |
| 13 | [ ] | **Arruela M3 × 5 × 0,5 mm inox, 50 peças**: `50pcs M3x5xThick` + `thick 0.5mm` | 50 | 4 | R$ 6,99 | R$ 12,19 | [1005002046188859](https://pt.aliexpress.com/item/1005002046188859.html) |

- **Ímã:** o pacote de 10 sai R$ 30,69. Com 5 sobra 1 de reserva. Não está na oferta "Volte a comprar" (o preço
  promo é o normal do anúncio). Outro anúncio de rolamento F683zz ([1005004507902763](https://pt.aliexpress.com/item/1005004507902763.html))
  cobra R$ 23,33 de frete; o escolhido tem frete grátis.

## 5. Parafusos

Todos em **aço preto grau 10.9 ou 12.9**, menos onde está escrito.

| # | Status | Medida | Anúncio e variação | Compra | Precisa | Promo | Cheio |
| :---: | :---: | --- | --- | :---: | :---: | ---: | ---: |
| 14 | [ ] | **M3 × 8** abaulado (ISO 7380) | [32969042589](https://pt.aliexpress.com/item/32969042589.html) `M3 (50pcs)` + `8mm` | 50 | 18 | R$ 6,99 | R$ 10,71 |
| 15 | [ ] | **M3 × 10** abaulado (ISO 7380) | mesmo anúncio, `M3 (50pcs)` + `10mm` | 50 | 4 | R$ 6,99 | R$ 10,77 |
| 16 | [ ] | **M5 × 12** abaulado (ISO 7380) | mesmo anúncio, `M5 (10pcs)` + `12mm` | 10 | 3 | R$ 6,99 | R$ 9,36 |
| 17 | [ ] | **M3 × 10** escareado (DIN 7991) | [32968616563](https://pt.aliexpress.com/item/32968616563.html) `M3 (50 peças)` + `10mm` | 50 | 18 | R$ 6,99 | R$ 11,94 |
| 18 | [ ] | **M3 × 16** escareado (DIN 7991) | mesmo anúncio, `M3 (50 peças)` + `16mm` | 50 | 6 | R$ 6,99 | R$ 14,22 |
| 19 | [ ] | **M2 × 10** cilíndrico (DIN 912) | [1005008304550709](https://pt.aliexpress.com/item/1005008304550709.html) `M2 (65set)` + `10mm` | 65 | 4 | R$ 6,99 | R$ 16,03 |
| 20 | [ ] | **M2 × 6** cilíndrico (DIN 912) | mesmo anúncio, `M2 (65set)` + `6mm` | 65 | 4 | R$ 6,99 | R$ 15,65 |
| 21 | [ ] | **M3 × 20** cilíndrico (DIN 912) | mesmo anúncio, variação `M3` + `20mm` (conferir o tamanho do pacote) | a conferir | 4 | *a cotar* | *a cotar* |
| 22 | [ ] | **M4 × 20** cilíndrico (DIN 912) | mesmo anúncio, `M4 (25set)` + `20mm` | 25 | 4 | R$ 6,99 | R$ 19,44 |
| 23 | [ ] | **M3 × 6** sem cabeça (DIN 916), reserva dos knobs | [1005008575430678](https://pt.aliexpress.com/item/1005008575430678.html) `M3 (60pcs)` + `6mm` + `12.9 Carbon Steel` | 60 | 3 | R$ 6,99 | R$ 13,90 |

- O anúncio dos cilíndricos (19 a 22) diz "set": vem **parafuso + porca + arruela**. As porcas sobram.
- **Item 21 a cotar:** o M3 × 20 entrou no lugar do M2.5 × 20 depois do levantamento. Os vizinhos do mesmo anúncio
  custam R$ 6,99 o pacote no promo. Também é medida comum de ferragista.
- Os pacotes são grandes (50–65 peças) porque é o menor que esses anúncios vendem; mesmo assim o pacote custa menos
  que 10 unidades em loja.
- O item 23 é opcional: a trava do knob é o furo em D; o parafuso é só reserva.

## 6. Espaçadores e insertos

| # | Status | Item | Anúncio e variação | Compra | Precisa | Promo | Cheio |
| :---: | :---: | --- | --- | :---: | :---: | ---: | ---: |
| 24 | [ ] | **Espaçador sextavado M3 × 22** inox, fêmea-fêmea | [1005006060540257](https://pt.aliexpress.com/item/1005006060540257.html) `M3` + `22mm (10Pcs)` | 10 | 9 | R$ 18,81 | R$ 18,81 |
| 25 | [ ] | **Inserto M3, Ø 4,2 × 6 mm** | [1005003582355741](https://pt.aliexpress.com/item/1005003582355741.html) `M3(OD4.2mm)` + `Length 6mm 30pcs` | 30 | 18 | R$ 6,99 | R$ 16,25 |
| 26 | [ ] | **Inserto M3, Ø 4,2 × 4 mm** | mesmo anúncio, `M3(OD4.2mm)` + `Length 4mm 50pcs` | 50 | 14 | R$ 6,99 | R$ 16,00 |
| 27 | [ ] | **Inserto M4, Ø 6 × 6 mm** | mesmo anúncio, `M4(OD 6mm)` + `Length 6mm 30pcs` | 30 | 4 | R$ 7,45 | R$ 19,68 |

- O espaçador é o do BOM original, já conferido: 4,6 mm entre faces, entra no alojamento da carcaça.
- O pacote de 30 insertos M3 × 6 cobre os 18 (6 da carcaça, 8 dos corpos dos shifters e 4 dos cantos dianteiros).

## 7. Consumíveis

| # | Status | Item | Anúncio e variação | Promo | Cheio |
| :---: | :---: | --- | --- | ---: | ---: |
| 28 | [ ] | **Termo-retrátil sortido, 328 peças** | [1005008146302901](https://pt.aliexpress.com/item/1005008146302901.html) `328pcs (bags)` + `Mixed-size` | R$ 6,99 | R$ 18,59 |
| 29 | [ ] | **Estanho 0,8 mm com fluxo, 100 g** | [1005006861860224](https://pt.aliexpress.com/item/1005006861860224.html) `0.8mm 100g 1pcs` | R$ 6,99 | R$ 37,58 |
| 30 | [ ] | **Fita 3M VHB 4229P, 10 mm × 3 m × 1 mm** | [1005009972190961](https://pt.aliexpress.com/item/1005009972190961.html) `Width 10mm` + `3M` + `1mm` | R$ 6,99 | R$ 16,81 |
| 31 | [ ] | **Overgrip preto (fita do punho), 6 peças** | [1005007791577870](https://pt.aliexpress.com/item/1005007791577870.html) `dry black` | R$ 17,39 | R$ 63,21 |
| — | [ ] | Super bonder (gel para as letras GT3) | loja local, não cotado | — | — |
| — | [ ] | Trava-rosca azul (média) | loja local, não cotado | — | — |
| — | [ ] | Cola quente | loja local, não cotado | — | — |

- **Estanho:** com a oferta, 20 g, 50 g e 100 g custam o mesmo R$ 6,99; sem a oferta, o de 20 g sai R$ 18,72.
- **Overgrip:** o título do anúncio é "6 Pcs"; conferir no carrinho se a cor `dry black` também vem com 6.
- Se o Davi já tiver estanho e termo-retrátil em casa, tirar os itens 28 e 29.

## 7b. Centro Eletrônico Uberlândia (04/12/2026)

[centroeletronico.com.br](https://www.centroeletronico.com.br/) é catálogo **sem preço** (pedem para ligar: (34) 3232-5804).
O que tem e o que não tem, item a item:

| Item | Tem? | O que é lá |
| --- | :---: | --- |
| Raspberry Pi Pico (ou Pro Micro / Leonardo) | ❌ | Só ESP32 (indisponível) e Mega 2560 |
| Botão de metal 12 mm | ❌ | Só botões de 10 mm, de plástico com bucha de metal |
| EC11 | ⚠️ | Só o módulo "Encoder Rotativo P17" (KY-040): EC11 soldado numa plaquinha, eixo serrilhado em vez de meia-cana. Não encaixa no knob |
| Microswitch | ⚠️ | "Chave Micro Sw 5a c/haste curta 3t" deve ser do tamanho do SS-5 (20 × 10 × 6). Conferir na loja: furos a 9,5 mm |
| GX12 4 pinos | ⚠️ | "Conector Circular 4v Painel Mac+fem". Conferir se a rosca é de 12 mm; se for de 16 mm (GX16), não entra no recorte da placa traseira |
| Cabo espiralado USB | ❌ | Só cabos de microfone e de telefone espiralados |
| Ímã, rolamento, espaçador, inserto | ❌ | — |
| Parafusos M2 a M5 e porcas | ❌ | Só bucha e parafuso de parede |
| Alojamento 2,54 mm (no lugar do JST) | ✅ | Alojamento fêmea 2 e 4 vias com terminal + barra de pinos macho |
| Termo-retrátil | ✅ | Kit 328 peças (1–10 mm) e avulsos |
| Estanho | ✅ | Cobix 60/40 1 mm 250 g; Soft tubinho 1 mm |
| Fita dupla face | ✅ | Espuma Tekbond 19 mm × 1,5 m; acrílica DNI |
| Super bonder | ✅ | Tekbond 793 20 g |
| Cabo micro-USB | ✅ | Vários (para cortar e soldar, se preferir) |

Resumo: lá dá para comprar **só os consumíveis e o conector 2,54 mm**. O que está no carrinho do AliExpress continua lá.

## 8. Comparação com o Mercado Livre (04/12/2026)

Pesquisei no ML os itens em que o AliExpress parecia caro. **O AliExpress ganhou em todos:**

| Item | AliExpress (promo + imposto) | Mercado Livre |
| --- | ---: | --- |
| Parafusos (10 medidas exatas) | R$ 62,91 + ~R$ 13, mais o M3 × 20 a cotar | Kits de 400 a 700 peças por R$ 56 a R$ 113, sem escareado (o M3 × 20 não foi conferido nesses kits); avulso ~R$ 1 a unidade (Ciser M3 × 12, 20 un. por R$ 19,95) |
| Insertos M3 | R$ 6,99 (30 ou 50 un.) | R$ 19,90 (30 un.), R$ 29,90 (50 un.), sem medida de diâmetro |
| Ímã 15 × 5 | R$ 21,99 (5 un., **N52**) | R$ 40 (5 ou 10 un., só **N35**, mais fraco que o do projeto) |
| Espaçador M3 × 22 | R$ 18,81 (10 un.) | R$ 65,90 (20 un.) e só em sextavado de 1/4" (6,35 mm), que **não entra** no alojamento de 5,26 mm |

Kits sortidos do próprio AliExpress (por exemplo [1005007278965396](https://pt.aliexpress.com/item/1005007278965396.html),
R$ 17,17 por bitola) vêm por bitola e só com cabeça abaulada. Seriam 3 kits (abaulado, escareado e cilíndrico), e o
M3 × 20 e o M4 × 20 provavelmente não vêm. Não compensa.

**O que ainda dá para cortar:**
- Parafuso sem cabeça M3 × 6 (item 23), que é só reserva: −R$ 8,50 com imposto.
- Estanho e termo-retrátil, se já tiver em casa: −R$ 17.
- Ferragista em Uberlândia, só para as medidas comuns (M3 × 8, M3 × 10, M3 × 16, M3 × 20, M4 × 20 e M5 × 12, 57 parafusos),
  no lugar de 7 pacotes (~R$ 51 com imposto nos 6 já cotados, mais o M3 × 20): economia estimada de R$ 10 a R$ 30, **não cotada**.
  Só o M2 fica no AliExpress.

Com tudo isso, o total sem a impressão 3D fica perto de **R$ 460 a R$ 480**.

## 9. Fora deste orçamento

- **Cubo / espaçador 70 mm:** etapa da base (rosca M5, até ~Ø 87 mm, uns 60 mm de comprimento).
- **Ferramentas** da seção 8 da LISTA (brocas, escareador, macho M3, chaves Allen etc.).
