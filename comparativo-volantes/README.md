# Comparativo de volantes: AMG GT3 × Audi DTM × meu AMR

Pasta à parte do projeto do AMR: nada aqui é lido pelo `viewer/` nem pelos arquivos de fabricação.
Junta três volantes num visor 3D só, na mesma escala (mm), para comparar tamanho, pegada e mecanismo.

| Volante | Origem | Licença | O que tem aqui |
|---|---|---|---|
| **AMG GT3** (Turn GT) | Turn Racing (página do modelo no PDF em `../amg-gt3/originais/`), baixado de graça | ver a página do autor | **`../amg-gt3/`** (projeto próprio desde 09/12): originais, malha e o enxuto |
| **Audi DTM** | Thingiverse 4891321, por stanoba (remix do Formula B1) | CC BY-NC-SA | `audi-dtm/` — STLs de cada peça, fotos, README e LICENSE originais |
| **Meu AMR** | `../viewer/` deste repositório | — | `visor/modelos/diy.glb` — cena montada exportada do viewer |

## Abrir o visor

```bash
python3 comparativo-volantes/visor/server.py
```

Abra http://localhost:8767/comparativo-volantes/visor/ (o servidor serve a raiz do repo, porque o AMG fica em `../amg-gt3/`). O three.js vem do CDN (jsdelivr, 0.187.0), então precisa de internet.
Botões: os três juntos ou um de cada vez, vistas Frente/Trás/Lado/Baixo, girar, explodir, e a lista de peças
para mostrar/ocultar.

## Como cada um foi montado

- **AMG GT3** — veio com a montagem completa (`Turn GT GT3 Complete Assembly.step`). `ferramentas/conv.mjs`
  converte o STEP em malha (`../amg-gt3/malha/amg.bin` + `amg.json`), separada pelos subconjuntos do CAD
  (placa frontal, placa traseira, grips, cubo, shifters, espaçador, parafusos). Posições são as do autor.
- **Audi DTM** — os STLs vêm soltos, na posição de impressão. As posições estão na tabela `AUDI` do
  `visor/index.html` (uma matriz por peça). Detalhes e o que é aproximado em `audi-dtm/MONTAGEM.md`.
- **Meu AMR** — snapshot do viewer do projeto (volante reto, sem explosão), exportado com `GLTFExporter`
  e comprimido com meshopt (58,6 MB → 10,6 MB). **Não se atualiza sozinho**: ver abaixo.

## Atualizar o AMR depois de mudar o projeto

1. Rode o viewer do projeto (`python3 viewer/server.py`, porta 8765) e o deste visor (porta 8767).
2. No console do navegador, na aba do viewer do AMR:
   ```js
   const v = window.__viewer; v.applyExplodePercent(0); const g = v.cadRoot.parent; g.rotation.set(0,0,0); g.updateMatrixWorld(true);
   const { GLTFExporter } = await import('three/addons/exporters/GLTFExporter.js');
   const buf = await new GLTFExporter().parseAsync(g, { binary: true, onlyVisible: true });
   await fetch('http://localhost:8767/comparativo-volantes/visor/modelos/diy-bruto.glb', { method: 'PUT', body: buf });
   ```
3. Comprima e troque o arquivo:
   ```bash
   npx @gltf-transform/cli meshopt comparativo-volantes/visor/modelos/diy-bruto.glb comparativo-volantes/visor/modelos/diy.glb
   rm comparativo-volantes/visor/modelos/diy-bruto.glb
   ```

## Ferramentas (`ferramentas/`, Node 22)

- `conv.mjs` — STEP → malha do visor (`npm install` antes; usa `occt-import-js`).
- `split.mjs` — separa um STL em corpos soltos (usado para tirar suporte e alavanca de `shifter.stl`/`clutch.stl`).
- `comps.mjs` — lista os corpos de cada STL com a caixa envolvente.
- `raster.mjs` — vista ortográfica de STLs em PNG, para medir furos e conferir encaixes.

## Versão enxuta (`enxuto/`, 08/12/2026)

Os mesmos três volantes reduzidos ao mais barato de construir: **chapa frontal de alumínio 4 mm** parafusada direto no
cubo curto do Vectra (6 × 64), **botões pretos de 16 mm**, punhos impressos do próprio modelo, borboleta com ímã do
próprio modelo sobre um **calço impresso** (no lugar da carcaça) e a Pico num berço simples. Sem carcaça, placa traseira,
molduras nem rotativos.

- `enxuto/ESPECIFICACAO.md` — regras comuns (referencial, peças, cubo, botão).
- `enxuto/<modelo>/` — STLs já na posição de montagem, `pecas.json`, `NOTAS.md` (furos, parafusos, folgas, pendências)
  e `gerar.py` (regenera tudo com `~/.venvs/cad/bin/python`).
- Visor: http://localhost:8767/comparativo-volantes/visor/enxuto.html (mesmo `visor/server.py`).
- O enxuto do AMG GT3 mudou para `../amg-gt3/enxuto-08-12/` (09/12/2026); o visor enxuto lê de lá.
- `chapas-frontais-mesma-escala.png` — as três chapas originais lado a lado, grade de 20 mm.
