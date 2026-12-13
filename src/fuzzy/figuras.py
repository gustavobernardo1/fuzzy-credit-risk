"""Figuras pequenas usadas pelos cadernos 04-06. Sem cálculo fuzzy aqui."""
import numpy as np
import matplotlib.pyplot as plt


def exibir(fig, caminho, png=None):
    """Incorpora a figura pelo executor da Etapa 4 ou pelo kernel interativo."""
    fig.savefig(caminho, dpi=120, bbox_inches="tight")
    plt.close(fig)
    if png is not None:
        png(caminho)
    else:
        from IPython.display import Image, display
        display(Image(filename=str(caminho)))


def mapa(ax, valores, titulo, fmt="{:.2f}", cmap="viridis", vmin=None, vmax=None):
    """Tabela colorida dos 6 x 10 pares (linhas R = 0..5, colunas S = 0..9)."""
    m = np.asarray(valores, dtype=float).reshape(6, 10)
    im = ax.imshow(m, origin="lower", cmap=cmap, vmin=vmin, vmax=vmax, aspect="auto")
    for (r, s), v in np.ndenumerate(m):
        ax.text(s, r, fmt.format(v), ha="center", va="center", fontsize=6.5,
                color="white" if im.norm(v) < 0.5 else "black")
    ax.set(title=titulo, xlabel="S", ylabel="R", xticks=range(10), yticks=range(6))
    return im
