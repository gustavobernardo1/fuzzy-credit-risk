"""Executa D18-XGB e espaça as marcas do gráfico sem refazer os ajustes."""
import base64
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.stage04.base import OUT
from src.stage04.executar import caderno, rodar
from .protocolo import CFG, FONTE, METRICAS, REGISTRO, revisao


def formatar():
    destino = Path("notebooks/stage04") / FONTE.with_suffix(".ipynb").name
    nb = json.loads(destino.read_text("utf8"))
    fontes = caderno(FONTE)["cells"]
    if [c["source"] for c in nb["cells"]] != [c["source"] for c in fontes]:
        raise ValueError("O caderno contém alterações manuais")
    indice, = [i for i,c in enumerate(fontes) if c["cell_type"] == "code"
               and 'mostrar(fig,"diferencas_xgb")' in "".join(c["source"])]

    def mostrar(fig, nome):
        for ax in fig.axes:
            ax.locator_params(axis="x", nbins=4)
        caminho = OUT / (nome + ".png")
        fig.savefig(caminho, dpi=120, bbox_inches="tight")
        plt.close(fig)
        imagem, = nb["cells"][indice]["outputs"]
        imagem["data"]["image/png"] = base64.b64encode(caminho.read_bytes()).decode()

    resultado = pd.read_csv(OUT / "dobras_ml_com_xgb.csv", float_precision="round_trip")
    with plt.rc_context({"axes.spines.top":False, "axes.spines.right":False,
                         "axes.titleweight":"bold"}):
        exec("".join(fontes[indice]["source"]), dict(plt=plt, np=np, resultado=resultado,
             CFG=CFG, METRICAS=METRICAS, mostrar=mostrar))
    destino.write_text(json.dumps(nb, ensure_ascii=False, indent=1)+"\n", "utf8", newline="\n")


if __name__ == "__main__":
    if revisao() != json.loads(REGISTRO.read_text("utf8"))["revisao"]:
        raise ValueError("Revisão divergente")
    if sys.argv[1:] != ["--somente-figura"]:
        rodar(FONTE)
    formatar()
