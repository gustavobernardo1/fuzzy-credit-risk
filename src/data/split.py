"""Reserva determinística de teste. A interface da exploração só retorna desenvolvimento."""
import hashlib
import json
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from .acquire import MANIFEST, sha

RAW = Path("data/raw/acquisition_train.csv")
LOCK = Path("data/metadata/split.json")
INDEX = Path("data/interim/development.txt")
SEED = 20181212
TARGET = "target_default"
PROFILE = ["score_1", "score_2", "score_3", "risk_rate", "income", "n_defaulted_loans",
           "n_accounts", "n_issues", "n_bankruptcies", "last_amount_borrowed",
           "last_borrowed_in_months", "ok_since"]


def check(condition, label):
    if not condition:
        raise ValueError(label)


def fingerprint(seq):
    return hashlib.sha256("".join(f"{i}\n" for i in sorted(seq)).encode()).hexdigest()


def source():
    record = json.loads(MANIFEST.read_text("utf8"))[RAW.as_posix()]
    check(sha(RAW) == record["sha256"], "SHA-256 da base")
    return record


def partition(df):
    check(df.ids.is_unique and df.ids.notna().all(), "IDs repetidos/ausentes")
    check(df.profile_phone_number.is_unique, "Reavaliar agrupamento por telefone")
    x = df.drop(columns=["ids", "profile_phone_number", TARGET, "target_fraud"])
    check(not x.duplicated().any(), "Agrupar covariáveis idênticas antes de prosseguir")
    check(not df.loc[df.income.notna()].duplicated(PROFILE).any(), "Perfis financeiros repetidos")
    eligible = df[TARGET].dropna()
    check(set(eligible.unique()) == {True, False}, "Rótulo inválido")
    a,b = train_test_split(eligible.index, stratify=eligible.astype(int),
                           test_size=0.20, random_state=SEED)
    return sorted(a), sorted(b)


def freeze():
    record = source()
    df = pd.read_csv(RAW, low_memory=False)
    dev, hold = partition(df)
    missing = df.index[df[TARGET].isna()]
    check(not set(dev).intersection(hold) and
          set(dev).union(hold) == set(df.index[df[TARGET].notna()]), "Partições inválidas")
    check(df.loc[dev+hold,"income"].notna().all(), "Revisar grupo financeiro sem renda")
    other = pd.read_csv("data/raw/acquisition_test.csv", usecols=["ids"])
    info = dict(seed=SEED, raw=record["sha256"], n=len(df), n_dev=len(dev),
                n_holdout=len(hold), n_unlabeled=len(missing), dev=fingerprint(dev),
                holdout=fingerprint(hold), unlabeled=fingerprint(missing),
                shared_ids_public_test=len(set(df.ids).intersection(other.ids)),
                identical_x=int(df.drop(columns=["ids","profile_phone_number",TARGET,"target_fraud"]).duplicated().sum()),
                identical_rows=int(df.duplicated().sum()),
                missing_income=int(df.income.isna().sum()),
                profile_duplicates=int(df.duplicated(PROFILE).sum()),
                label_counts={str(k): int(v) for k,v in df[TARGET].value_counts().items()})
    if LOCK.exists():
        check(json.loads(LOCK.read_text()) == info, "Reserva congelada divergente")
    else:
        with LOCK.open("x", newline="\n") as out:
            out.write(json.dumps(info, indent=2) + "\n")
    INDEX.parent.mkdir(exist_ok=True, parents=True)
    if not INDEX.exists():
        with INDEX.open("x", newline="\n") as out:
            out.writelines(f"{i}\n" for i in dev)
    check(sha(INDEX) == info["dev"], "Índices incorretos")
    print(info)


def development():
    info = json.loads(LOCK.read_text())
    check(source()["sha256"] == info["raw"] and sha(INDEX) == info["dev"], "Bloqueio de integridade")
    keep = {int(i)+1 for i in INDEX.read_text().splitlines()}
    data = pd.read_csv(RAW, skiprows=lambda i: i != 0 and i not in keep, low_memory=False)
    check(len(data) == info["n_dev"] and data[TARGET].notna().all(), "Linhas ou rótulos divergentes")
    return data


if __name__ == "__main__":
    freeze()
