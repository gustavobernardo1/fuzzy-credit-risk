"""Reexecução de C3 com diagnóstico da otimização e o mesmo critério de parada."""
import json
import warnings
import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from threadpoolctl import threadpool_limits

from .c3 import CFG3, design, local_errors
from .metrics import differences, reliability, save, score, summarize
from .models import Features, fit
from .protocol import EXP, OUT, SRC, development, partitions, verify, sha

FIX = json.loads((EXP / "c3b.json").read_text("utf8"))


def gradient(model, matrix, y):
    residual = model.predict_proba(matrix)[:, 1] - y
    grad = (matrix.T @ residual + model.coef_[0] / model.C) / len(y)
    return max(abs(residual.mean()), np.abs(grad).max())


def run():
    verify("c1")
    verify("c3")
    lock = verify("c3b")
    if sha(SRC / "c3.py") != FIX["fonte_c3"] or sha(EXP / "c3.lock.json") != FIX["lock_c3"]:
        raise ValueError("Fonte de C3 divergente")
    x, y = development()
    out = OUT / "c3b"
    out.mkdir(exist_ok=True, parents=True)
    preds, rows, errors = {}, [], []
    oof = {arm: np.full(len(y), np.nan) for arm in CFG3["arms"]}
    old = pd.read_csv(OUT / "c1/dobras.csv").set_index(["seed", "dobra", "modelo"])
    for seed, k, tr, va in partitions(y):
        feat = Features(x[tr])
        key = dict(seed=seed, dobra=k)
        arms = ("SR", "SR_spline")
        matrices = [design(feat, x[tr], a) for a in arms]
        valid = [design(feat, x[va], a) for a in arms]
        key["erro_base"] = max(np.max(np.abs(z[0]-z[1])) for z in (matrices, valid))
        if key["erro_base"] > 1e-12:
            raise ValueError("Bases diferentes")
        probe = [fit(z, y[tr], a, seed) for z, a in zip(matrices, arms)]
        prob = [m.predict_proba(z)[:, 1] for m, z in zip(probe, valid)]
        key["erro_lbfgs"] = np.abs(prob[0]-prob[1]).max()
        key["grad_lbfgs"] = max(gradient(m, z, y[tr]) for m, z in zip(probe, matrices))
        key["iter_a"], key["iter_b"] = [int(m.n_iter_[0]) for m in probe]
        key["grad_newton"] = 0.
        for arm in CFG3["arms"]:
            mat = design(feat, x[tr], arm)
            if arm in ("FF", "RP"):
                model = fit(mat, y[tr], arm, seed)
            else:
                params = dict(CFG3["logit"], solver=FIX["solver"])
                model = LogisticRegression(**params).fit(mat, y[tr])
                key["grad_newton"] = max(key["grad_newton"], gradient(model, mat, y[tr]))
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
        key["erro_spline"] = np.abs(preds[seed, k, "SR"] - preds[seed, k, "SR_spline"]).max()
        errors.append(key)
        save(out, "equivalencia", errors)
        if key["erro_spline"] > CFG3["tol_eq"] or key["grad_newton"] > FIX["limite_gradiente"]:
            raise ValueError("Divergência da spline ou do gradiente em C3b")
    df = save(out, "dobras", rows)
    summarize(out, df)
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
