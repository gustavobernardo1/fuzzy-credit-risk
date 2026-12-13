"""Registro prévio e acesso físico restrito ao desenvolvimento."""
import hashlib
import io
import json
import platform
import sys
from datetime import datetime
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

EXP = Path("experiments/stage03")
OUT = Path("results/stage03")
SRC = Path("src/stage03")
CFG = json.loads((EXP / "c1.json").read_text("utf8"))
KEY = CFG["dataset"]
RAW = Path("data/raw/stage02_candidates") / KEY / "default_of_credit_card_clients.csv"
POS = Path("data/interim/stage02_candidates") / f"{KEY}_dev.txt"
META = Path("data/metadata")
FIELDS = [f"X{i}" for i in range(6, 24)] + ["Y"]


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def fingerprint(idx):
    return hashlib.sha256("".join(f"{j}\n" for j in sorted(idx)).encode()).hexdigest()


def validated_positions():
    lock = json.loads((META / "stage02_splits.json").read_text("utf8"))[KEY]
    source = json.loads((META / "stage02_sources.json").read_text("utf8"))
    info = source["datasets"][KEY]["files"][RAW.name]
    for name in ("raw_sha256", "dev_indices_sha256", "holdout_indices_sha256", "n_dev", "n_total"):
        if CFG[name] != lock[name]:
            raise ValueError(f"Manifestos divergentes em {name}")
    if not (CFG["raw_sha256"] == info["sha256"] == sha(RAW)
            and info["path"] == RAW.as_posix() and lock["seed"] == CFG["seed_reserva"]
            and sha(POS) == CFG["dev_indices_sha256"]):
        raise ValueError("SHA-256, origem ou semente divergente")
    idx = list(map(int, POS.read_text("ascii").splitlines()))
    other = set(range(CFG["n_total"])) - set(idx)
    if (idx != sorted(set(idx)) or len(idx) != CFG["n_dev"]
            or len(other) != lock["n_holdout"] or fingerprint(other) != CFG["holdout_indices_sha256"]):
        raise ValueError("Partição divergente")
    return set(idx)


def development():
    keep = validated_positions()
    # CSV de hash fixo, uma linha física por registro. Descartar antes do parser.
    with RAW.open("rb") as f:
        buf = io.BytesIO()
        buf.write(next(f))
        for i, line in enumerate(f):
            if i in keep:
                buf.write(line)
    buf.seek(0)
    d = pd.read_csv(buf, usecols=FIELDS)
    if (list(d) != FIELDS or len(d) != CFG["n_dev"] or d.isna().any().any()
            or not d.Y.isin([0, 1]).all() or not np.isfinite(d.values).all()
            or not d.iloc[:, :6].isin(range(-2, 10)).all().all()
            or (d.iloc[:, 12:18] < 0).any().any()):
        raise ValueError("Esquema, suporte ou tamanho inválido")
    return d.iloc[:, :-1].to_numpy(dtype=float), d.Y.to_numpy(dtype=int)


def partitions(y, cfg=CFG):
    for seed in cfg["seeds"]:
        splitter = StratifiedKFold(cfg["folds"], shuffle=True, random_state=seed)
        for k, (tr, va) in enumerate(splitter.split(np.zeros(len(y)), y), 1):
            yield seed, k, tr, va


def revision(cycle):
    files = [EXP / "c1.json", SRC / "protocol.py", SRC / "models.py", SRC / "metrics.py",
             SRC / "c1.py", Path("scripts/local.ps1"), Path("requirements.txt"),
             META / "stage02_sources.json", META / "stage02_splits.json"]
    if cycle != "c1":
        files += [EXP / "c1.lock.json", EXP / f"{cycle}.json", SRC / f"{cycle}.py"]
    return {p.as_posix(): sha(p) for p in files}


def versions():
    return {"python": platform.python_version(),
            **{name: version(name) for name in ("numpy", "pandas", "scipy", "scikit-learn")}}


def verify(cycle):
    lock = json.loads((EXP / f"{cycle}.lock.json").read_text("utf8"))
    if lock["sha256"] != revision(cycle) or lock["versoes"] != versions():
        raise ValueError("Código, configuração, ambiente ou manifesto divergente do registro prévio")
    return sha(EXP / f"{cycle}.lock.json")


def register(cycle):
    validated_positions()
    if cycle != "c1":
        verify("c1")
    record = dict(ciclo=cycle, data=datetime.now().astimezone().isoformat(),
                  git_base=CFG["base_git"], sha256=revision(cycle), versoes=versions())
    with (EXP / f"{cycle}.lock.json").open("x", encoding="utf8", newline="\n") as f:
        json.dump(record, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    register(sys.argv[1])
