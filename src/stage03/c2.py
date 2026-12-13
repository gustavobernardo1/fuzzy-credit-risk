"""Diagnóstico adaptativo de fronteiras discretas, empates e agrupamento."""
import json
import warnings

import numpy as np
import pandas as pd
from scipy.special import expit
from sklearn.exceptions import ConvergenceWarning
from sklearn.model_selection import GroupKFold
from threadpoolctl import threadpool_limits

from .metrics import differences, rank_scores, save, score, summarize
from .models import Features, categorical, fit, magnitudes, partition, summaries
from .protocol import CFG, EXP, OUT, development, fingerprint, partitions, verify

CFG2 = {**CFG, **json.loads((EXP / "c2.json").read_text("utf8"))}


def ap_uniform(y, p):
    """Esperança condicional da AP sem empates após permutação intrabloco."""
    ranks = rank_scores(p)
    order = np.argsort(-ranks, kind="stable")
    start = np.r_[0, 1 + np.flatnonzero(np.diff(ranks[order]))]
    m = np.diff(np.r_[start, len(y)])
    k = np.add.reduceat(y[order], start)
    h = np.cumsum(k) - k
    inv = np.add.reduceat(1 / np.arange(1, len(y)+1), start)
    term = (h + 1)*inv + (k - 1) / np.maximum(m - 1, 1) * (m - (start + 1)*inv)
    return (k/m * term).sum() / y.sum(), len(start), m.max()


def recurrence(r, arm):
    if arm == "livre":
        return np.eye(6)[r.astype(int)]
    if arm == "no1":
        return partition(r, [0, 1, 5], "fuzzy")
    if arm.startswith("D"):
        return np.eye(3)[np.searchsorted([1, 3.5], r, side="right")]
    return partition(r, CFG["r_knots"], "rigido" if arm.startswith("E") else "fuzzy")


def design(x, feat, arm):
    s, r, p = summaries(x)
    kind = "rigido" if arm.endswith("E") else "fuzzy"
    return np.column_stack([categorical(s), categorical(recurrence(r, arm)),
                            categorical(magnitudes(p, feat.knots, kind))])


def evaluate(x, y, tr, va, seed, k, arms, rows, by_r):
    key = dict(seed=seed, dobra=k)
    r = summaries(x[va])[1]
    preds = {}
    for arm in arms:
        q = {"caudas": [.05, .5, .95], "centro": [.2, .5, .8]}.get(arm)
        feat = Features(x[tr], q)
        mat = design(x[tr], feat, arm)
        model = fit(mat, y[tr], arm, seed)
        p = model.predict_proba(design(x[va], feat, arm))[:, 1]
        preds[seed, k, arm] = p
        ap_u, n, largest = ap_uniform(y[va], p)
        rows.append(dict(**key, modelo=arm, n_val=len(va), eventos=y[va].sum(),
                         escores=n, bloco_max=largest, ap_uniforme=ap_u, **score(y[va], p)))
        rr = categorical(recurrence(np.arange(6), arm))
        effect = (rr - rr[0]) @ model.coef_[0, 5:5+rr.shape[1]]
        for j, delta in enumerate(effect):
            ind = r == j
            by_r.append(dict(**key, modelo=arm, R=j, n=ind.sum(), eventos=y[va][ind].sum(),
                             previsto=p[ind].sum(), erro2=((y[va][ind] - p[ind])**2).sum(),
                             delta_logito=delta))
    return preds


def run():
    verify("c1")
    lock = verify("c2")
    x, y = development()
    out = OUT / "c2"
    out.mkdir(exist_ok=True, parents=True)
    preds, rows, by_r = {}, [], []
    for seed, k, tr, va in partitions(y):
        preds.update(evaluate(x, y, tr, va, seed, k, CFG2["arms"], rows, by_r))
    df = pd.DataFrame(rows)
    old = pd.read_csv(OUT / "c1/dobras.csv")
    for arm, before in [("EE", "rigido"), ("FF", "fuzzy")]:
        def extract(table, name):
            return table[table.modelo == name].set_index(["seed", "dobra"]).sort_index().brier
        if (extract(df, arm)-extract(old, before)).abs().max() > 1e-10:
            raise ValueError("Falha de reprodução de C1")
    save(out, "dobras", df)
    summarize(out, df)
    save(out, "empates", df.groupby("modelo")[["ap", "ap_uniforme", "escores", "bloco_max"]].mean().reset_index())
    save(out, "recorrencia", by_r)
    g = pd.DataFrame(by_r).groupby(["modelo", "R"])
    agg = g[["n", "eventos", "previsto", "erro2"]].sum() / len(CFG["seeds"])
    agg["delta_logito"] = g.delta_logito.mean()
    agg["contrib_brier"] = agg.erro2 / len(y)
    save(out, "por_R", agg.reset_index())
    _, groups = np.unique(x, axis=0, return_inverse=True)
    groups = groups.ravel()
    first = CFG["seeds"][0]
    grouped, info = [], []
    folds = GroupKFold(5, shuffle=True, random_state=first)
    for k, (tr, va) in enumerate(folds.split(x, groups=groups), 1):
        if np.intersect1d(groups[tr], groups[va]).size:
            raise ValueError("Perfis em lados opostos")
        info.append(dict(dobra=k, treino=fingerprint(tr), validacao=fingerprint(va),
                         n_grupos=len(np.unique(groups[va]))))
        evaluate(x, y, tr, va, first, k, ["EE", "DE", "FF", "no1"], grouped, [])
    save(out, "agrupado", grouped)
    save(out, "divisoes_agrupadas", info)
    save(out, "contrastes", differences(df, y, preds, CFG2))
    (out / "execucao.json").write_text(json.dumps({"lock_sha256": lock}, indent=2)+"\n",
                                       encoding="utf8", newline="\n")


if __name__ == "__main__":
    warnings.simplefilter("error", ConvergenceWarning)
    with threadpool_limits(limits=1):
        run()
