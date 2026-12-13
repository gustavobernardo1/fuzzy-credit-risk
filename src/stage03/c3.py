"""Indagar se a omissão do estado nas interações oculta erros locais."""
import json
import warnings

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits

from .metrics import differences, reliability, save, score, summarize
from .models import Features, fit, categorical, summaries, tensor
from .protocol import CFG, EXP, OUT, development, partitions, verify

CFG3 = {**CFG, **json.loads((EXP / "c3.json").read_text("utf8"))}


def design(feat, x, arm):
    s, r, p = summaries(x)
    a, b = feat.bases(r, p, "spline" if arm == "SR_spline" else "fuzzy")
    if arm == "SR_rigido":
        a = np.eye(3)[np.searchsorted([1, 3.5], r, side="right")]
    blocks = {"S": categorical(s), "R": categorical(a), "P": categorical(b)}
    main = np.column_stack(list(blocks.values()))
    if arm == "FF":
        return main
    return np.column_stack([main, tensor(blocks[arm[0]], blocks[arm[1]])])


def local_errors(x, y, predictions):
    s, r, _ = summaries(x)
    for arm, p in predictions.items():
        for j in range(6):
            for k in range(3):
                mask = (s[:, j] == 1) & (np.minimum(r, 2) == k)
                if mask.sum() >= 50:
                    obs, pred = y[mask].mean(), p[mask].mean()
                    yield dict(modelo=arm, S=j-2, R=k, n=mask.sum(), eventos=y[mask].sum(),
                               taxa=obs, media=pred, erro=pred-obs, abs_ponderado=abs(pred-obs)*mask.sum())


def run():
    verify("c1")
    lock = verify("c3")
    x, y = development()
    out = OUT / "c3"
    out.mkdir(exist_ok=True, parents=True)
    preds, rows, errors = {}, [], []
    oof = {arm: np.full(len(y), np.nan) for arm in CFG3["arms"]}
    old = pd.read_csv(OUT / "c1/dobras.csv").set_index(["seed", "dobra", "modelo"])
    for seed, k, tr, va in partitions(y):
        feat = Features(x[tr])
        for arm in CFG3["arms"]:
            mat = design(feat, x[tr], arm)
            model = fit(mat, y[tr], arm, seed)
            p = model.predict_proba(design(feat, x[va], arm))[:, 1]
            preds[seed, k, arm] = p
            if seed == CFG3["seeds"][0]:
                oof[arm][va] = p
            stats = score(y[va], p)
            rows.append(dict(seed=seed, dobra=k, modelo=arm, colunas=mat.shape[1], **stats))
            if arm in ("FF", "RP"):
                source = "fuzzy" if arm == "FF" else "sugeno"
                if abs(stats["brier"] - old.loc[(seed, k, source), "brier"]) > 1e-10:
                    raise ValueError("Divergência de C1")
        diff = np.abs(preds[seed, k, "SR"] - preds[seed, k, "SR_spline"]).max()
        if diff > CFG3["tol_eq"]:
            raise ValueError("Divergência da spline")
        errors.append(dict(seed=seed, dobra=k, erro_spline=diff))
    df = save(out, "dobras", rows)
    summarize(out, df)
    save(out, "equivalencia", errors)
    save(out, "calibracao", [v for a, p in oof.items() for v in reliability(y, p, a)])
    cells = save(out, "celulas", list(local_errors(x, y, oof)))
    totals = cells.groupby("modelo")[["n", "abs_ponderado"]].sum()
    totals["erro_medio"] = totals.abs_ponderado / totals.n
    save(out, "erros_locais", totals.reset_index())
    save(out, "contrastes", differences(df, y, preds, CFG3))
    (out / "execucao.json").write_text(json.dumps({"lock_sha256": lock}, indent=2)+"\n",
                                       encoding="utf8", newline="\n")


if __name__ == "__main__":
    warnings.simplefilter("error", ConvergenceWarning)
    with threadpool_limits(limits=1):
        run()
