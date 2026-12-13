"""Bloco inicial compartilhado pelos três cadernos."""
INICIO = '''from pathlib import Path
import os, sys
raiz = next(p for p in (Path.cwd(), *Path.cwd().parents) if (p/"experiments/stage04/plano.json").exists())
os.chdir(raiz)
if str(raiz) not in sys.path:
    sys.path.insert(0, str(raiz))
sys.dont_write_bytecode = True
os.environ["MPLCONFIGDIR"] = str(raiz/".cache/mpl")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from src.stage04.base import development, entradas, dobras, OUT, PLAN, PAY, PAID, BILL, verificar
verificar()
plt.rcParams.update({"axes.spines.top":False, "axes.spines.right":False,
                     "figure.facecolor":"white", "axes.titleweight":"bold"})
def mostrar(fig, nome):
    caminho = OUT / (nome + ".png")
    fig.savefig(caminho, dpi=120, bbox_inches="tight")
    plt.close(fig)
    if "_png" in globals():
        _png(caminho)
    else:
        from IPython.display import Image, display
        display(Image(filename=str(caminho)))
d = development()
y = d.Y.to_numpy()
print("Desenvolvimento", len(y), "eventos", y.sum(), "taxa", round(y.mean(), 5))'''
