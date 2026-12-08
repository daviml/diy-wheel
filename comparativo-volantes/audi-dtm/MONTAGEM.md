# Audi DTM — como as peças foram posicionadas no visor

Referencial: origem no furo central da caixa traseira (`base_*.stl` já vem nele), frente do volante = +Z, mm.
Os outros STLs vêm centrados na mesa de impressão (125, 105). As matrizes estão na tabela `AUDI` de
`../visor/index.html`.

## Encaixe conferido por furo
- **Placa frontal** (`Formula_B1_-_Base_Drawing_without_USB_connector.stl`): os 6 furos do cubo (círculo de 70 mm)
  batem com os da caixa; placa apoiada na borda da caixa (Z −2,5 a 1,5).
- **Manoplas**: a metade da frente encosta na face da placa; a de trás é a mesma forma **girada 180° no eixo X**
  (não espelhada). Assim os 3 furos M3 × 25 das duas metades batem com os da placa (erro ~1 mm).
- **Logo**: centrado na placa. **Espaçador do cubo 30 mm**: atrás da caixa, no eixo.

## Mecanismo (versão dual clutch: `base_dual_clutch.stl`)
`shifter.stl` e `clutch.stl` trazem duas peças cada, impressas juntas; `../ferramentas/split.mjs` separou em
`../visor/modelos/audi-mecanismo/` (suporte + alavanca).
- **Suporte**: base plana encostada atrás da caixa (Z −28,5 a −60,5, confirmado pelas versões `*_magnet_15x2.stl`,
  que já vêm nessa profundidade). Furo do pivô perto da caixa e da ponta interna.
- **Alavanca**: anel no furo do pivô (eixo vertical), braço saindo **para trás** do pivô, como na foto de baixo
  do autor (`images/20210701_175604.jpg`).
- **Borboletas**: câmbio = `paddle_left/right` (67 mm), embreagem = `paddle_clutch_left/right` (34 mm),
  parafusadas atrás da ponta da alavanca; os 2 rasgos batem com os 2 furos da alavanca (10 mm entre eles).

## Aproximado / ausente
- Altura do câmbio (furos em Y ≈ −1,7) e da embreagem (≈ −35) foram medidas na foto `20210621_174209.jpg`.
- Se a borboleta fica na frente ou atrás do braço da alavanca não dá para ver nas fotos (diferença de ~5 mm).
- **Botões** não vêm nos arquivos: o visor desenha botões genéricos nos 12 furos da placa.
- Não usados: `paddle_big.stl` (versão sem embreagem), `button_strip_small.stl`, `base_no/single_clutch.stl`.
- O cubo rosqueado das fotos (Thrustmaster) não está nos arquivos.
- O zip original dizia "part 1 of 2"; a parte 2 não veio.
