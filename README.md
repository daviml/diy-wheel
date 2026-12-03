# DIY Wheel — Volante AMR GT3 (Kodai AMR v1.03)

Repositório com todos os arquivos de fabricação, eletrônica, firmware, manuais e visualizador 3D interativo para construção do volante **AMR GT3** (291 mm).

![Referência do Volante AMR](reference/amr_1.webp)

## Plano de Fabricação

- **Chapa Frontal e Placa Traseira**: corte em **alumínio natural** (`manufacturing/cnc-aluminio/`)
  - `AMR_FrontPlate.step` (original: **5 mm** com rebaixo fresado). **A versão adaptada é de 4 mm, lisa**, e por enquanto só existe em `viewer/models/AMR FrontPlate.stl`
  - `AMR_RearPlate.step` (espessura: **4 mm**)
  - *(Também incluídos em `.stl` na mesma pasta caso a oficina prefira, além dos `.step` opcionais de `FrontStep`, `Paddle` e Knobs CNC)*
- **Demais peças estruturais, grips, surrounds, cantos, knobs e shifters**: **impressão 3D em plástico rígido preto** (`manufacturing/impressao-3d/`)
  - **Volante (`Wheel/`)**: `Enclosure` (FDM-MJF ou SLA), `Grips` (No Suede / Yes Suede — FDM, MJF, SLA), `Corners`, `Lightguards`, `SurroundL/R`, `FrontStepL/R`, `AMR Cap Sprue`, `Rotary Knob`, `Funky Knob`, `AMR Paddle`
  - **Shifter Magnético (`Shifter/`)**: `Body.stl` e `Lever.stl` (2 unidades de cada — esquerda e direita)

## Estrutura do Repositório

| Pasta | Conteúdo |
| --- | --- |
| `viewer/` | Visualizador 3D interativo em Three.js (`index.html`, `server.py`, modelos STL e vídeo `volante_amr_15s.mp4`) |
| `manufacturing/cnc-aluminio/` | Arquivos `.step` e `.stl` das chapas planas para corte em alumínio (e peças CNC opcionais) |
| `manufacturing/impressao-3d/` | Todos os `.stl` para impressão 3D do volante (`Wheel/`) e dos shifters magnéticos (`Shifter/`) |
| `docs/` | Manuais de montagem (`AMR Assembly Manual.pdf`, `DIY Shifter Assembly Guide.pdf`), desenhos técnicos e listas de materiais (`docs/BOM/`) |
| `pcb/` | Arquivos Gerber, BOM e posicionamento (pick & place) das PCBs (principal + módulo rotativo 12 posições) |
| `decals/` | Adesivos dos botões e rotativos em SVG e PDF (incluindo arquivos `_CUT.pdf` com linhas de corte) |
| `firmware-simhub/` | Firmware RP2040 / DahlDesign DDC 2.12 e perfil SimHub (`KODAI_AMR_1.2.shdevice`) |
| `reference/` | Foto de referência do volante montado |

## Visualizador 3D Local

Para abrir o visualizador 3D interativo (com vista explodida, peças individuais, alternador de material das chapas e gravador de vídeo MP4):

```powershell
python viewer/server.py
```

Depois acesse **http://localhost:8765** no navegador.
