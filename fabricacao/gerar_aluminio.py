#!/usr/bin/env python3
"""Gera os arquivos de corte das 3 pecas de aluminio a partir dos STL do visualizador.

Saida em fabricacao/aluminio/:
  *.dxf / *.svg  -> corte a laser, jato d'agua ou CNC (so a geometria de corte, em mm, 1:1)
  *_A4.pdf       -> gabaritos para imprimir em A4 a 100 % e cortar em casa
  chapa-frontal_A3.pdf -> a chapa frontal inteira numa folha A3 (grafica)

Uso:  pip install trimesh shapely ezdxf matplotlib numpy scipy networkx rtree
      python fabricacao/gerar_aluminio.py
"""
import math
import os

import ezdxf
import matplotlib
import numpy as np
import trimesh
from shapely.geometry import LineString, Polygon, box

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELOS = os.path.join(RAIZ, "viewer", "models")
SAIDA = os.path.join(RAIZ, "fabricacao", "aluminio")

A4 = (210.0, 297.0)
A3 = (297.0, 420.0)


# ---------------------------------------------------------------- geometria
def secao(arquivo, y):
    """Corta o STL no plano Y = y e devolve (contornos externos, furos circulares, recortes)."""
    malha = trimesh.load(os.path.join(MODELOS, arquivo), force="mesh")
    malha.merge_vertices()
    sec = malha.section(plane_origin=[0, y, 0], plane_normal=[0, 1, 0])
    polis = []
    for ent in sec.discrete:
        p = Polygon(np.asarray(ent)[:, [0, 2]])
        if not p.is_valid:
            p = p.buffer(0)
        if not p.is_empty:
            polis.append(p)
    externos, circulos, recortes = [], [], []
    for i, p in enumerate(polis):
        dentro = sum(1 for j, q in enumerate(polis) if j != i and q.area > p.area and q.contains(p.representative_point()))
        if dentro % 2 == 0:
            externos.append(p)
            continue
        c = np.array(p.centroid.coords[0])
        d = np.linalg.norm(np.array(p.exterior.coords) - c, axis=1)
        if d.max() - d.min() < 0.05:  # vertices sobre um circulo
            diam = round(2 * d.max() / 0.05) * 0.05
            circulos.append((round(float(c[0]), 2), round(float(c[1]), 2), round(diam, 2)))
        else:
            recortes.append(p)
    return externos, sorted(circulos), recortes


def espelhar(peca):
    ext, circ, rec = peca["ext"], peca["circ"], peca["rec"]
    from shapely import affinity

    return dict(
        peca,
        ext=[affinity.scale(p, xfact=-1, origin=(0, 0)) for p in ext],
        rec=[affinity.scale(p, xfact=-1, origin=(0, 0)) for p in rec],
        circ=[(-x, z, d) for x, z, d in circ],
        esc=[(-x, z) for x, z in peca["esc"]],
    )


def area(peca):
    a = sum(p.area for p in peca["ext"]) - sum(p.area for p in peca["rec"])
    return a - sum(math.pi * (d / 2) ** 2 for _, _, d in peca["circ"])


# ---------------------------------------------------------------- DXF / SVG
def salvar_dxf(peca, nome):
    doc = ezdxf.new("R2010")
    doc.units = ezdxf.units.MM
    doc.layers.add("CORTE", color=7)
    msp = doc.modelspace()
    for p in peca["ext"] + peca["rec"]:
        msp.add_lwpolyline(list(p.exterior.coords)[:-1], close=True, dxfattribs={"layer": "CORTE"})
    for x, z, d in peca["circ"]:
        msp.add_circle((x, z), d / 2, dxfattribs={"layer": "CORTE"})
    doc.saveas(os.path.join(SAIDA, nome + ".dxf"))


def salvar_svg(peca, nome):
    x0, z0, x1, z1 = peca["ext"][0].bounds
    m = 5.0
    w, h = x1 - x0 + 2 * m, z1 - z0 + 2 * m
    linhas = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}mm" height="{h:.2f}mm" viewBox="0 0 {w:.2f} {h:.2f}">',
        '<g fill="none" stroke="#000" stroke-width="0.1">',
    ]
    for p in peca["ext"] + peca["rec"]:
        pts = " ".join(f"{x - x0 + m:.3f},{z1 - z + m:.3f}" for x, z in list(p.exterior.coords)[:-1])
        linhas.append(f'<polygon points="{pts}"/>')
    for x, z, d in peca["circ"]:
        linhas.append(f'<circle cx="{x - x0 + m:.3f}" cy="{z1 - z + m:.3f}" r="{d / 2:.3f}"/>')
    linhas += ["</g>", "</svg>"]
    with open(os.path.join(SAIDA, nome + ".svg"), "w") as f:
        f.write("\n".join(linhas))


# ---------------------------------------------------------------- PDF 1:1
def nova_pagina(tamanho):
    w, h = tamanho
    fig = plt.figure(figsize=(w / 25.4, h / 25.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def br(v):
    return f"{v:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def regua(ax, x, y):
    ax.plot([x, x + 100], [y, y], color="k", lw=0.5)
    for i in range(0, 101, 10):
        ax.plot([x + i, x + i], [y, y + (3 if i % 50 == 0 else 1.5)], color="k", lw=0.5)
    ax.text(x + 50, y - 4.5, "CONFIRA COM UMA REGUA: esta linha tem 100 mm. Se nao tiver, a impressao nao esta em 100 %.",
            ha="center", va="center", fontsize=6.5)


def desenhar(ax, peca, dx, dz, janela=None, rotulos=True):
    """Desenha a peca deslocada de (dx, dz). janela = (x0, z0, x1, z1) em coordenadas da peca."""
    jan = box(*janela) if janela else None

    def linha(geom, **kw):
        if jan is not None:
            geom = geom.intersection(jan)
        if geom.is_empty:
            return
        for g in getattr(geom, "geoms", [geom]):
            if g.geom_type == "LineString":
                xs, zs = g.xy
                ax.plot(np.array(xs) + dx, np.array(zs) + dz, **kw)

    for p in peca["ext"] + peca["rec"]:
        linha(LineString(p.exterior.coords), color="k", lw=0.35)
    esc = set(peca["esc"])
    for x, z, d in peca["circ"]:
        if jan is not None and not jan.contains(box(x - d / 2, z - d / 2, x + d / 2, z + d / 2)):
            if not jan.intersects(box(x - d / 2, z - d / 2, x + d / 2, z + d / 2)):
                continue
        r = d / 2
        t = np.linspace(0, 2 * math.pi, 90)
        linha(LineString(np.c_[x + r * np.cos(t), z + r * np.sin(t)]), color="k", lw=0.35)
        c = r + 1.5
        linha(LineString([(x - c, z), (x + c, z)]), color="k", lw=0.2)
        linha(LineString([(x, z - c), (x, z + c)]), color="k", lw=0.2)
        e = (x, z) in esc
        if e:
            linha(LineString(np.c_[x + 3.3 * np.cos(t), z + 3.3 * np.sin(t)]), color="r", lw=0.35, ls=(0, (2, 1.5)))
        if rotulos and (jan is None or jan.contains(box(x - 0.1, z - 0.1, x + 0.1, z + 0.1))):
            ax.text(x + dx, z + dz - max(r, 3.3 if e else 0) - 2.3, "Ø" + br(d) + (" esc." if e else ""),
                    ha="center", va="center", fontsize=4.5, color="r" if e else "k")


def legenda(ax, peca, x, y, extra=()):
    cont = {}
    for cx, cz, d in peca["circ"]:
        chave = (d, (cx, cz) in set(peca["esc"]))
        cont[chave] = cont.get(chave, 0) + 1
    linhas = [f"{n}x  Ø{br(d)} mm" + ("  + escareado Ø6,6 x 90° (tracejado vermelho)" if e else "") for (d, e), n in sorted(cont.items())]
    linhas += list(extra)
    ax.text(x, y, "\n".join(linhas), ha="left", va="top", fontsize=6.5, linespacing=1.5)


def titulo(ax, pagina, texto, sub):
    w, h = pagina
    ax.text(w / 2, h - 12, texto, ha="center", va="center", fontsize=10, weight="bold")
    ax.text(w / 2, h - 18, sub, ha="center", va="center", fontsize=6.5)


AVISO = "Imprimir em TAMANHO REAL / 100 % (sem \"ajustar a pagina\"). Aluminio 5052 ou 6061, 4 mm. Medidas em mm."


def pdf_frontal(peca):
    x0, z0, x1, z1 = peca["ext"][0].bounds
    extra = ["Recortes: 2 janelas dos polegares e o entalhe do capo GT3 (no topo).",
             "Vista pela FRENTE (lado do piloto). Os 9 escareados sao feitos nesta face."]
    # --- A4 em 2 folhas, com 20 mm de sobreposicao no meio
    with PdfPages(os.path.join(SAIDA, "chapa-frontal_A4_2-folhas.pdf")) as pdf:
        for lado, (ja, jb) in (("ESQUERDA", (x0 - 1, 10.0)), ("DIREITA", (-10.0, x1 + 1))):
            fig, ax = nova_pagina(A4)
            dx, dz = 22 - ja, 62 - z0
            desenhar(ax, peca, dx, dz, janela=(ja, z0 - 1, jb, z1 + 1))
            # linha de emenda X = 0 e marcas de registro
            ax.plot([dx, dx], [dz + z0 - 6, dz + z1 + 6], color="b", lw=0.3, ls=(0, (6, 2, 1, 2)))
            for zz in (-80.0, 0.0, 70.0):
                ax.plot([dx - 4, dx + 4], [dz + zz, dz + zz], color="b", lw=0.3)
                ax.add_patch(plt.Circle((dx, dz + zz), 2.0, fill=False, color="b", lw=0.3))
            ax.text(dx, dz + z1 + 8, "EMENDA (centro da chapa)", ha="center", va="bottom", fontsize=5.5, color="b")
            titulo(ax, A4, f"CHAPA FRONTAL - folha {lado} (1 de 2)" if lado == "ESQUERDA" else f"CHAPA FRONTAL - folha {lado} (2 de 2)",
                   AVISO + " Juntar as 2 folhas sobrepondo a linha azul e os 3 alvos.")
            regua(ax, 55, 40)
            legenda(ax, peca, 22, 30, extra) if lado == "ESQUERDA" else ax.text(
                22, 30, "Tamanho total da chapa: %s x %s mm" % (br(x1 - x0), br(z1 - z0)), fontsize=6.5, va="top")
            pdf.savefig(fig)
            plt.close(fig)
    # --- A3 inteira
    with PdfPages(os.path.join(SAIDA, "chapa-frontal_A3.pdf")) as pdf:
        pag = (A3[1], A3[0])
        fig, ax = nova_pagina(pag)
        desenhar(ax, peca, pag[0] / 2, 75 - z0)
        titulo(ax, pag, "CHAPA FRONTAL - folha A3", AVISO)
        regua(ax, pag[0] / 2 - 50, 52)
        legenda(ax, peca, 20, 42, extra)
        pdf.savefig(fig)
        plt.close(fig)


def pdf_traseira(peca):
    x0, z0, x1, z1 = peca["ext"][0].bounds
    with PdfPages(os.path.join(SAIDA, "placa-traseira_A4.pdf")) as pdf:
        pag = (A4[1], A4[0])
        fig, ax = nova_pagina(pag)
        desenhar(ax, peca, pag[0] / 2, 50 - z0)
        titulo(ax, pag, "PLACA TRASEIRA", AVISO)
        regua(ax, 20, 22)
        legenda(ax, peca, 150, 44, [
            "Recortes: 2 rasgos dos fios dos shifters e o furo em D do conector GX12.",
            "Vista pela face de DENTRO do volante. ATENCAO: os 9 escareados",
            "sao feitos na face OPOSTA (a de fora). Furar por aqui, virar e escarear."])
        pdf.savefig(fig)
        plt.close(fig)


def pdf_abas(peca):
    x0, z0, x1, z1 = peca["ext"][0].bounds
    with PdfPages(os.path.join(SAIDA, "abas-dos-shifters_A4.pdf")) as pdf:
        fig, ax = nova_pagina(A4)
        desenhar(ax, peca, 60 - (x0 + x1) / 2, 160 - (z0 + z1) / 2)
        esp = espelhar(peca)
        desenhar(ax, esp, 150 + (x0 + x1) / 2, 160 - (z0 + z1) / 2)
        ax.text(60, 205, "ABA DIREITA", ha="center", fontsize=7)
        ax.text(150, 205, "ABA ESQUERDA (espelho)", ha="center", fontsize=7)
        titulo(ax, A4, "ABAS DOS SHIFTERS (2 pecas)", AVISO)
        regua(ax, 55, 40)
        ax.text(22, 30, "Tamanho de cada aba: %s x %s mm. Os 2 rasgos de 3,1 mm de largura recebem os parafusos M3.\n"
                        "As duas abas sao a mesma peca virada: no laser, pedir 2 iguais. "
                        "Quebrar os cantos vivos com lima (o original tem chanfro de 0,5 mm)." % (br(x1 - x0), br(z1 - z0)),
                fontsize=6.5, va="top", linespacing=1.5)
        pdf.savefig(fig)
        plt.close(fig)


# ---------------------------------------------------------------- principal
def main():
    os.makedirs(SAIDA, exist_ok=True)
    pecas = {}
    for nome, arq, y in (("chapa-frontal", "AMR FrontPlate.stl", 3.0), ("placa-traseira", "AMR RearPlate.stl", 28.0),
                         ("aba-do-shifter", "AMR Paddle.stl", 2.0)):
        ext, circ, rec = secao(arq, y)
        pecas[nome] = dict(ext=ext, circ=circ, rec=rec, esc=[])
    # escareados: os 9 furos M3 dos espacadores/insertos de baixo (frente) e os 9 dos espacadores (tras)
    esc_frente = [(-78, 60.5), (78, 60.5), (0, 43.5), (-32, -61.5), (32, -61.5), (-84, -76.82), (84, -76.82), (-57.75, -10.87), (57.75, -10.87)]
    esc_tras = [(-78, 60.5), (78, 60.5), (0, 43.5), (-32, -61.5), (32, -61.5), (-69.77, 26.48), (69.77, 26.48), (-57.75, -10.87), (57.75, -10.87)]
    for nome, alvo in (("chapa-frontal", esc_frente), ("placa-traseira", esc_tras)):
        for ax_, az_ in alvo:
            achou = [(x, z) for x, z, d in pecas[nome]["circ"] if abs(x - ax_) < 0.05 and abs(z - az_) < 0.05 and abs(d - 3.2) < 0.01]
            assert len(achou) == 1, (nome, ax_, az_)
            pecas[nome]["esc"].append(achou[0])
    for nome, p in pecas.items():
        salvar_dxf(p, nome)
        salvar_svg(p, nome)
        b = p["ext"][0].bounds
        print(f"{nome}: {b[2] - b[0]:.2f} x {b[3] - b[1]:.2f} mm, area {area(p):.1f} mm2, "
              f"{len(p['circ'])} furos redondos, {len(p['rec'])} recortes, {len(p['esc'])} escareados")
    pdf_frontal(pecas["chapa-frontal"])
    pdf_traseira(pecas["placa-traseira"])
    pdf_abas(pecas["aba-do-shifter"])


if __name__ == "__main__":
    main()
