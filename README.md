# DIY Wheel — Volante AMR GT3 (Kodai AMR v1.03)

Repositório com todos os arquivos de fabricação, eletrônica, firmware, manuais e visualizador 3D interativo para construção do volante **AMR GT3** (291 mm).

![Referência do Volante AMR](reference/amr_1.webp)

## Plano de Fabricação

Esta é a versão econômica do AMR: chapas de alumínio de 4 mm, o resto em FDM, 12 botões de metal de 12 mm, 3 encoders EC11 e Raspberry Pi Pico com fio direto (sem PCB, sem LED).

- **Tudo o que vai para fabricar está em `fabricacao/`:**
  - `fabricacao/aluminio/`: DXF, SVG e gabaritos PDF 1:1 da chapa frontal, da placa traseira e da aba do shifter (alumínio 5052 ou 6061, **4 mm**)
  - `fabricacao/impressao-3d/`: 19 arquivos STL numerados, 28 peças (PETG ou ABS preto; as letras `GT3` em branco)
- **Lista de compras:** [LISTA_DE_PECAS.md](LISTA_DE_PECAS.md). **Alterações e montagem passo a passo:** [PLANO_CUSTOMIZACAO.md](PLANO_CUSTOMIZACAO.md).
- `manufacturing/` guarda os arquivos **originais** da KODAI (chapa frontal de 5 mm com rebaixo, furação da PCB e dos LEDs). Servem de referência; **não enviar para fabricação**.
- Ainda não existe firmware para a Pico com fio direto: o de `firmware-simhub/` é o da PCB original.

## Estrutura do Repositório

| Pasta | Conteúdo |
| --- | --- |
| `viewer/` | Visualizador 3D interativo em Three.js (`index.html`, `server.py`, modelos STL e vídeo `volante_amr_15s.mp4`) |
| `fabricacao/` | Arquivos prontos para fabricar esta versão: alumínio (DXF, SVG, PDF) e impressão 3D (STL numerados) |
| `manufacturing/cnc-aluminio/` | Originais da KODAI: `.step` e `.stl` das chapas e peças CNC opcionais (referência) |
| `manufacturing/impressao-3d/` | Originais da KODAI: `.stl` do volante (`Wheel/`) e dos shifters magnéticos (`Shifter/`) (referência) |
| `docs/` | Manuais de montagem (`AMR Assembly Manual.pdf`, `DIY Shifter Assembly Guide.pdf`), desenhos técnicos e listas de materiais (`docs/BOM/`) |
| `pcb/` | Arquivos Gerber, BOM e posicionamento (pick & place) das PCBs (principal + módulo rotativo 12 posições) |
| `decals/` | Adesivos dos botões e rotativos em SVG e PDF (incluindo arquivos `_CUT.pdf` com linhas de corte) |
| `firmware-simhub/` | Firmware RP2040 / DahlDesign DDC 2.12 da PCB original e perfil SimHub (`KODAI_AMR_1.2.shdevice`) |
| `reference/` | Foto de referência do volante montado |

## Visualizador 3D Local

Para abrir o visualizador 3D interativo (com vista explodida, peças individuais, alternador de material das chapas e gravador de vídeo MP4):

```powershell
python viewer/server.py
```

Depois acesse **http://localhost:8765** no navegador.
