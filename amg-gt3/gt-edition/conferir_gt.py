"""Confere a GT Edition já gerada: furos, bordas, DXF, interferências e folgas. Rode depois do gerar_gt.py (menos de 1 min)."""
from gerar_gt import *
L, FALHAS = [], []
ANT = MECANISMO == 'anterior'; BRACO, BASE_ = ('alavanca', 'base_inferior') if ANT else ('braco', 'base')
def ok(c, t): L.append(('  OK    ' if c else '  FALHA ') + t); FALHAS.extend([] if c else [t])
def mm(x): return f'{x:.2f}'.replace('.', ',')
def le(*c): t = trimesh.load(os.path.join(*c)); t.merge_vertices(); return t
def M(t, nome):
    m = mf_t(t)
    if m.status() != mf.Error.NoError or m.volume() <= 0:
        m = mf_t(t.convex_hull); L.append(f'   ({nome}: malha aberta, conferida pelo casco convexo)')
    return m
def main():
    G = json.load(open(os.path.join(MOD, 'gt.json'))); F = furos(); D = json.load(open(os.path.join(MOD, 'dxf.json'))); fora, ab = chapa_vertices()
    q = poli(fora, 0.05); 
    for a in ab: q = q.difference(poli(a, 0.05))
    ch = M(le(MOD, 'chapa.stl'), 'chapa'); b = ch.bounding_box()
    L.append('1. CHAPA'); ok(len(ch.decompose()) == 1 and abs(b[3] - b[0] - 292) < 0.05, f'1 corpo, {mm(b[3]-b[0])} × {mm(b[4]-b[1])} × {mm(b[5]-b[2])} mm (largura igual à da chapa atual: 291,96), ≈ {ch.volume()*2.7/1000:.0f} g em alumínio')
    ok(D['dif'] < 2 and D['aneis'] == 5 and D['circulos'] == len(F), f'chapa_gt_4mm.dxf relido: contorno + 4 aberturas + {D["circulos"]} furos; diferença para o desenho {D["dif"]:.2f} mm²')
    for t in FURO:
        bd = min(q.boundary.distance(Point(x, y)) - d / 2 for x, y, d, k in F if k == t); ok(bd >= 2.8, f'{sum(k == t for *_, k in F)} × Ø{mm(FURO[t])} ({t}): {mm(bd)} de alumínio até a borda mais próxima')
    e = min(((np.hypot(F[i][0]-F[j][0], F[i][1]-F[j][1]) - (F[i][2]+F[j][2])/2), F[i][3], F[j][3]) for i in range(len(F)) for j in range(i)); ok(e[0] >= 3, f'menor alumínio entre dois furos: {mm(e[0])} ({e[1]} × {e[2]})')
    atual = sorted((round(f['x'], 2), round(f['y'], 2), f['d']) for f in json.load(open(os.path.join(PAI, 'modelos', 'chapa.json')))['furos'] if f['tipo'] == 'motor'); novo = sorted((round(x, 2), round(y, 2), d) for x, y, d, k in F if k == 'motor')
    ok(len(novo) == 6 and np.abs(np.array(atual) - np.array(novo)).max() < 0.02, f'furação do motor idêntica à da chapa do AMG GT3: 6 × Ø5,5 em Ø{CIRCULO:g}, mesmas posições')
    # peças da montagem, com posição
    S = {}
    for i, p in enumerate(G['pecas']):
        if p['arq'] == 'chapa.stl' or p.get('ref'): continue
        m = M(le(MOD, p['arq']), p['arq']); m = esp_m(m) if p['esp'] else m; m = m.translate(p['pos']); S[f"{p['arq'][:-4]}@{p['pos'][0]:g};{p['pos'][1]:g}{'e' if p['esp'] else ''}"] = m
    real = {k: M(le(MOD, f'real_botao_{k}.stl'), k) for k in ('corpo', 'porca')}
    for x, y in lados(BOTOES): S[f'botao_corpo@{x:g};{y:g}'] = real['corpo'].translate((x, y, ZF)); S[f'botao_porca@{x:g};{y:g}'] = real['porca'].translate((x, y, ZT))
    autor = {f'botão do autor@{x:g};{y:g}': cil(17.5, ZF - 18.12, ZF + 5, x, y) for x, y in lados(BOTOES)}
    C = (151.10, 16.76, 0); cubo = {k: M(le(PAI, 'modelos', k + '.stl'), k).translate(C) for k in ('espacadores',)}
    fixo, movel, bat = {}, {}, {}
    for lado in ('dir', 'esq'):
        T, bj = T_borb(lado); a = np.radians(bj['ang']['batente']); pe = np.array(bj['eixo']['p']); Ry = trimesh.transformations.rotation_matrix(a, [0, 1, 0], pe)
        for p in bj['pecas']:
            if p['lado'] not in ('ambos', lado) or 'fio' in p['arq']: continue
            t = le(MOD, 'borboleta', p['arq']); n = f"{os.path.basename(p['arq'])[:-4]} {lado}"
            tb = t.copy().apply_transform(Ry); t.apply_transform(T); tb.apply_transform(T)
            if p['move'] == 'alavanca': movel[n] = M(t, n); bat[n] = M(tb, n)
            else: fixo[n] = M(t, n)
    L.append('2. INTERFERÊNCIAS'); 
    def cruza(A, B, lim=0.6):
        r = []
        for a, x in A.items():
            ba = x.bounding_box()
            for b_, y in B.items():
                bb = y.bounding_box()
                if a != b_ and all(ba[i] < bb[i+3] and bb[i] < ba[i+3] for i in range(3)):
                    v = (x ^ y).volume()
                    if v > lim: r.append(f'{a} × {b_}: {v:.1f} mm³')
        return r
    ig = lambda r: [t for t in r if not (('insertos' in t and ('punho_' in t or 'parafusos_punho' in t)))]
    for nome, r in (('chapa × tudo', cruza({'chapa': ch}, {**S, **cubo, **fixo, **movel, **bat})), ('acabamentos, punhos e botões entre si', ig(cruza(S, S))),
                    ('acabamentos, punhos e botões × espaçadores', [t for t in cruza(S, cubo) if 'parafusos_cubo' not in t]), ('acabamentos, punhos e botões × borboletas (repouso e puxadas até o batente)', cruza(S, {**fixo, **movel}) + cruza(S, {k + ' (batente)': v for k, v in bat.items()})),
                    ('espaçadores × borboletas', cruza(cubo, {**fixo, **movel}) + cruza(cubo, bat))):
        ok(not r, nome + ': ' + ('nenhuma' if not r else ' | '.join(sorted(set(r))[:8])))
    pas = {k: v for k, v in movel.items() if k.startswith(('pa_dir', 'pa_esq'))}; pab = {k + ' (batente)': v for k, v in bat.items() if k in pas}; resto = {k: v for k, v in movel.items() if k not in pas}
    lig = lambda r: [t for t in r if not ('pa_porca' in t and 'pa_m3x12' in t)]
    r = cruza(pas, fixo) + cruza(pab, fixo) + cruza(pas, resto); ok(not r, 'pá nova × mecanismo (repouso e batente), alavanca, parafusos e porcas: ' + ('nenhuma' if not r else ' | '.join(r)))
    for l in ('dir', 'esq'): g = pas[f'pa_{l} {l}'].min_gap(movel[f'{BRACO} {l}'], 2); ok(g < 0.03, f'pá {l}: encosta na alavanca (folga {mm(g)})')
    L.append('3. FOLGAS')
    def folga(A, B, ate=40):
        r = (ate, '', '')
        for a, x in A.items():
            ba = x.bounding_box()
            for b_, y in B.items():
                bb = y.bounding_box(); s = max(max(ba[i] - bb[i+3], bb[i] - ba[i+3]) for i in range(3))
                if s < r[0]: g = x.min_gap(y, r[0]); r = min(r, (g, a, b_))
        return r
    bt = {k: v for k, v in S.items() if k.startswith(('botao_corpo', 'botao_porca', 'encoder_corpo'))}; pu = {k: v for k, v in S.items() if k.startswith('punho_')}
    for t, A, B, lim in (('botões e encoder × parte fixa da borboleta', bt, fixo, 1.5), ('espaço do botão do outro volante (Ø17,5) × borboleta', autor, {**fixo, **movel, **bat}, 1.0), ('botões e encoder × parte móvel (repouso)', bt, movel, 5), ('botões e encoder × parte móvel (batente)', bt, bat, 5), ('botões e encoder × espaçadores', bt, cubo, 5), ('pá nova × base da borboleta (repouso)', pas, fixo, 1.0), ('pá nova × base da borboleta (batente)', pab, fixo, 1.0), ('borboleta × espaçadores', {**fixo, **movel, **bat}, cubo, 5), ('pá e alavanca (batente) × punho', bat, pu, 15), ('pá e alavanca (repouso) × punho', movel, pu, 15)):
        g = folga(A, B); ok(g[0] >= lim, f'{t}: {mm(g[0])} mm ({g[1]} × {g[2]})')
    for l in ('dir', 'esq'): g = S[f'punho_{l}_frente@0;0'].min_gap(S[f'punho_{l}_tras@0;0'], 2); a_, b_ = ch.min_gap(S[f'punho_{l}_frente@0;0'], 2), ch.min_gap(S[f'punho_{l}_tras@0;0'], 2); ok(0.1 < g < 0.3 and max(a_, b_) < 0.02, f'punho {l}: as metades encostam na chapa ({mm(a_)} e {mm(b_)}) e sobra {mm(g)} entre os lábios')
    x = [v for k, v in S.items() if k.startswith('punho_')]; bx = [v.bounding_box() for v in x]; ok(abs(max(b[3] for b in bx) - min(b[0] for b in bx) - 300.4) < 0.6, f'largura total com punhos: {mm(max(b[3] for b in bx) - min(b[0] for b in bx))} (atual: 300,40); espessura do punho {mm(max(b[5] for b in bx) - min(b[2] for b in bx))} (atual: 34,3)')
    L.append('4. MECANISMO DA BORBOLETA (um lado; o outro é o mesmo girado)')
    T, bj = T_borb('dir'); pe = np.array(bj['eixo']['p']); me = np.array(bj['micro']['eixo_p']); A = bj['ang']; pp = {os.path.basename(p['arq'])[:-4]: (p['move'], le(MOD, 'borboleta', p['arq'])) for p in bj['pecas'] if p['lado'] != 'esq'}
    fx = {k: M(t, k) for k, (m, t) in pp.items() if m == 'fixo'}; pior = (9, '', '', 0); cr = []
    for th in np.linspace(0, A['batente'], 9):
        phi = np.interp(th, *zip(*bj['tabela'])); Ra = trimesh.transformations.rotation_matrix(np.radians(th), [0, 1, 0], pe); Rm = trimesh.transformations.rotation_matrix(np.radians(phi), bj['micro']['eixo_d'], me)
        mv = {k: M(t.copy().apply_transform(Ra), k) for k, (m, t) in pp.items() if m == 'alavanca'}; lam = {'micro_alavanca': M(pp['micro_alavanca'][1].copy().apply_transform(Rm), 'micro_alavanca')}
        cr += [f'{t} a {th:.1f}°' for t in cruza(mv, fx, 0.15) + cruza(lam, {k: v for k, v in fx.items() if k.startswith('base')}, 0.1) + cruza(mv, lam, 0.15)]
        for k, v in mv.items():
            for k2, w in fx.items():
                if k2 not in ('pino', 'eixo_m4x40', 'eixo_porca') and not (k == BRACO and k2.startswith('base')):
                    g = v.min_gap(w, 9); pior = min(pior, (g, k, k2, th))
    ok(not cr, 'braço, pá, ímãs e parafusos móveis × base, micro e fixadores, em 9 posições do curso: ' + ('nenhuma interferência' if not cr else ' | '.join(cr[:6])))
    fi = [t for t in cruza(fx, fx, 0.3) if not ('porca' in t and any(m in t for m in ('_m2', '_m3', '_m4', 'm4x20')))]; ok(not fi, 'peças fixas entre si (parafusos nos furos, porcas nos alojamentos, micro na cava): ' + ('nenhuma interferência' if not fi else ' | '.join(fi[:8])))
    ok(True, f'menor folga entre peças móveis e fixas (fora o apoio do braço e o eixo): {mm(pior[0])} ({pior[1]} × {pior[2]}, a {pior[3]:.1f}°)')
    vs = lambda th: M(pp[BRACO][1].copy().apply_transform(trimesh.transformations.rotation_matrix(np.radians(th), [0, 1, 0], pe)), 'braço'); a0, a1 = min(vs(0).min_gap(w, 2) for k, w in fx.items() if k.startswith('base')), (vs(A['batente'] + 0.6) ^ fx[BASE_]).volume() - (vs(A['batente']) ^ fx[BASE_]).volume()
    ok(a0 < (0.15 if ANT else 0.03) and a1 > 0.5, f'em repouso o braço fica a {mm(a0)} da base{" (igual ao outro volante; a base superior é regulável)" if ANT else ""}; passando 0,6° do batente ele entra na base ({a1:.1f} mm³): o batente é a base, não o micro')
    pf_ = np.radians(bj['tabela'][-1][1]); mi = bj['micro']; MICRO_FIM = mi['h_eixo'] + mi['alav_r'] * np.sin(pf_) + mi['alav_desl'] * np.cos(pf_)
    ok(MICRO_FIM > BG.MIC['ttp'], f'curso: encosta {mm(A["toque"])}°, clica {mm(A["clique"])}° (micro na tolerância: {mm(A["clique_cedo"])} a {mm(A["clique_tarde"])}), batente {mm(A["batente"])}°; ponta da pá: clique a {mm(G["braco_pa"] * np.radians(A["clique"]))} mm, fim a {mm(G["braco_pa"] * np.radians(A["batente"]))} mm; alavanquinha no fim em {mm(MICRO_FIM)} (limite do micro {mm(BG.MIC["ttp"])})')
    L.append('5. IMPRESSÃO')
    for f in sorted(os.listdir(IMP)):
        if f.endswith('.stl'): t = le(IMP, f); ok(t.is_watertight and abs(t.bounds[0, 2]) < 1e-3, f'{f}: {" × ".join(mm(v) for v in t.extents)}, {t.volume/1000:.1f} cm³, fechado, apoiado em Z = 0')
    L.append(''); L.append('RESULTADO: ' + ('sem falhas.' if not FALHAS else f'{len(FALHAS)} FALHA(S)')); open(os.path.join(MOD, 'conferencia_gt.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L)); return len(FALHAS)
if __name__ == '__main__': sys.exit(1 if main() else 0)
