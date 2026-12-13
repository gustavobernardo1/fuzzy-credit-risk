"""Registro adicional. A revisão de D17 permanece imutável."""
import json
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

from src.stage04 import base
from src.stage03.protocol import fingerprint, sha

PLANO = base.EXP / "xgb_plano.json"
REGISTRO = base.EXP / "xgb_registro.json"
CFG = json.loads(PLANO.read_text("utf8"))
FONTE = Path(__file__).parent / "02_machine_learning_convencional_xgb.txt"
MATRIZ = ["VN", "FP", "FN", "VP"]
METRICAS = ["auc", "ap", "brier", "accuracy", "ba", "precision", "recall", "f1"]


def revisao():
    base.verificar()
    for chave in ("git_base", "raw_sha256", "dev_indices_sha256", "seeds", "folds", "internas"):
        if CFG[chave] != base.PLAN[chave]:
            raise ValueError(chave)
    arquivos = [PLANO, base.EXP / "registro.json", Path("requirements-stage04-xgb.txt"),
                Path(__file__), FONTE, base.OUT / "dobras_ml.csv", base.OUT / "ajustes.csv",
                base.OUT / "resumo_ml.csv"]
    return dict(git_base=CFG["git_base"], xgboost=version("xgboost"),
                sha256={p.resolve().relative_to(Path.cwd()).as_posix(): sha(p) for p in arquivos})


def divisoes(y):
    for k, tr, va in base.dobras(y):
        seed = CFG["base_interna_e_xgb"] + k
        cv = StratifiedKFold(CFG["internas"], shuffle=True, random_state=seed)
        yield k, tr, va, seed, list(cv.split(np.zeros(len(tr)), y[tr]))


def assinaturas(partes):
    def par(t, v):
        return dict(treino=fingerprint(t), validacao=fingerprint(v))
    return [dict(dobra=k, seed=seed, externa=par(tr, va),
                 internas=[par(tr[t], tr[v]) for t, v in cv])
            for k, tr, va, seed, cv in partes]


def consolidar(df):
    grupos = df.groupby("modelo")
    return grupos[METRICAS].mean().join(grupos[MATRIZ].sum())


def conferir(y):
    registro = json.loads(REGISTRO.read_text("utf8"))
    partes = list(divisoes(y))
    if revisao() != registro["revisao"] or assinaturas(partes) != registro["divisoes"]:
        raise ValueError("Revisão ou divisões divergentes de D18")
    anterior = pd.read_csv(base.OUT / "dobras_ml.csv", float_precision="round_trip")
    anterior["accuracy"] = (anterior.VN + anterior.VP) / anterior[MATRIZ].sum(axis=1)
    resumo = pd.read_csv(base.OUT / "resumo_ml.csv", index_col="modelo")
    pd.testing.assert_frame_equal(consolidar(anterior)[resumo.columns], resumo, atol=1e-14, rtol=0)
    for k, _, va, _, _ in partes:
        g = anterior[anterior.dobra == k]
        if (sorted(g.modelo) != ["Log18", "RF18", "RF2"]
                or not (g[MATRIZ].sum(axis=1) == len(va)).all()
                or not (g.FN + g.VP == y[va].sum()).all()):
            raise ValueError("Contagens históricas incompatíveis")
    return partes, anterior


if __name__ == "__main__":
    revisada = revisao()
    partes = list(divisoes(base.development().Y.to_numpy()))
    with REGISTRO.open("x", encoding="utf8", newline="\n") as f:
        json.dump(dict(instante=datetime.now().astimezone().isoformat(), revisao=revisada,
                       divisoes=assinaturas(partes)), f, indent=2)
        f.write("\n")
