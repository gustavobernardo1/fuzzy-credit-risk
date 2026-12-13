"""Acesso de desenvolvimento, registro e utilidades visuais."""
import io
import json
from datetime import datetime
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from src.stage03.protocol import (CFG, RAW, validated_positions, fingerprint,
                                  partitions, sha, versions)

EXP = Path("experiments/stage04")
OUT = Path("results/stage04")
OUT.mkdir(parents=True, exist_ok=True)
PLAN = json.loads((EXP / "plano.json").read_text("utf8"))
PAY = ["PAY_0"] + [f"PAY_{i}" for i in range(2, 7)]
BILL = [f"BILL_AMT{i}" for i in range(1, 7)]
PAID = [f"PAY_AMT{i}" for i in range(1, 7)]
NAMES = ["ID", "LIMIT_BAL", "SEX", "EDUCATION", "MARRIAGE", "AGE"] + PAY + BILL + PAID + ["Y"]


def development():
    """Mesmo filtro físico de C1, agora com campos descritivos adicionais."""
    for key in ["raw_sha256", "dev_indices_sha256"]:
        if PLAN[key] != CFG[key]:
            raise ValueError(key)
    keep = validated_positions()
    with RAW.open("rb") as f:
        initial = next(f)
        buf = io.BytesIO(initial + b"".join(row for i, row in enumerate(f) if i in keep))
    d = pd.read_csv(buf)
    if list(d) != ["ID"] + [f"X{i}" for i in range(1,24)] + ["Y"]:
        raise ValueError("Cabeçalho")
    d.columns = NAMES
    if (len(d) != CFG["n_dev"] or not d.ID.is_unique or not np.isfinite(d.values).all()
            or not d.Y.isin([0,1]).all() or not d[PAY].isin(range(-2,10)).all().all()
            or (d[PAID] < 0).any().any() or (d.LIMIT_BAL <= 0).any()):
        raise ValueError("Coorte ou domínio")
    return d.drop(columns="ID")


def entradas(d):
    # O zero de S é uma sentinela construída, não a interpretação de PAY_0=0.
    return pd.DataFrame({"R": (d[PAY[1:]] > 0).sum(axis=1), "S": d.PAY_0.clip(lower=0)})


def dobras(y):
    anterior = pd.read_csv("results/stage03/c1/divisoes.csv")
    for seed, k, tr, va in partitions(y, PLAN):
        a = anterior.loc[(anterior.seed == seed) & (anterior.dobra == k)].iloc[0]
        if fingerprint(tr) != a.treino or fingerprint(va) != a.validacao:
            raise ValueError("Divisão diferente de C1")
        yield k, tr, va


def revisao():
    arquivos = [EXP/"plano.json", Path("experiments/stage03/c1.json"),
                Path("src/stage03/protocol.py"), Path("results/stage03/c1/divisoes.csv"),
                Path("data/metadata/stage02_sources.json"), Path("data/metadata/stage02_splits.json"),
                Path("scripts/local.ps1"), Path("requirements.txt")]
    arquivos += sorted(Path("src/stage04").glob("*.py"))
    arquivos += sorted(Path("src/stage04").glob("*.txt"))
    return dict(sha256={p.as_posix():sha(p) for p in arquivos},
                ambiente=dict(versions(), matplotlib=matplotlib.__version__))


def verificar():
    registro = json.loads((EXP/"registro.json").read_text("utf8"))
    if revisao() != registro["revisao"]:
        raise ValueError("Revisão divergente. Preserve o original e registre outra experiência.")


if __name__ == "__main__":
    validated_positions()
    with (EXP/"registro.json").open("x", encoding="utf8", newline="\n") as f:
        json.dump(dict(instante=datetime.now().astimezone().isoformat(),
                       git_base=PLAN["git_base"], revisao=revisao()), f, indent=2)
        f.write("\n")
