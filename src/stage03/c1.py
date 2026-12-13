"""Ciclo 1. Execução determinista das comparações especificadas no registro."""
import json
import warnings
from time import perf_counter

import numpy as np
from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits

from .metrics import differences, reliability, save, score, summarize
from .models import Features, fit, rule_table, sugeno, summaries
from .protocol import CFG, OUT, development, fingerprint, partitions, verify


def checks(features, model, x, p, key, rules, offsets):
    direct, act = sugeno(model, features, x)
    c, shift = rule_table(model)
    for j, value in enumerate(c.ravel()):
        w = act[:, j]
        rules.append(dict(**key, i=j//4, j=j%4, consequente=value, massa=w.sum(),
                          n_ativo=(w > 0).sum(), n_efetivo=w.sum()**2 / (w @ w) if w.any() else 0))
    for j, value in enumerate(shift):
        offsets.append(dict(**key, estado=j-2, deslocamento=value))
    spread = np.sqrt(np.maximum(0, act @ (c.ravel()**2) - (act @ c.ravel())**2))
    return dict(**key, erro_inferencia=np.abs(direct - p).max(), nulas=int((act.sum(1) <= 0).sum()),
                ativas_media=(act > 0).sum(1).mean(), ativas_max=(act > 0).sum(1).max(),
                dispersao_media=spread.mean(), dispersao_p95=np.quantile(spread, .95),
                **{f"p{j}": v for j, v in zip((10, 50, 90), np.expm1(features.knots))})


def run():
    revision = verify("c1")
    x, y = development()
    out = OUT / "c1"
    out.mkdir(parents=True, exist_ok=True)
    predictions, metrics, stress, times, splits, rules, offsets, tests = {}, [], [], [], [], [], [], []
    oof = {a: np.full(len(y), np.nan) for a in CFG["arms"]}
    for seed, k, tr, va in partitions(y):
        key = dict(seed=seed, dobra=k)
        splits.append(dict(**key, n_treino=len(tr), n_val=len(va), eventos_val=y[va].sum(),
                           treino=fingerprint(tr), validacao=fingerprint(va)))
        train, valid = x[tr], x[va]
        features = Features(train)
        for arm in CFG["arms"]:
            start = perf_counter()
            dim = 0
            if arm == "prior":
                p = np.full(len(va), y[tr].mean())
            else:
                design = features.design(train, arm)
                dim = design.shape[1]
                model = fit(design, y[tr], arm, seed + 100*k)
                p = model.predict_proba(features.design(valid, arm))[:, 1]
                if arm == "sugeno":
                    diag = checks(features, model, valid, p, key, rules, offsets)
                    p = sugeno(model, features, valid)[0]
            times.append(dict(**key, modelo=arm, segundos=perf_counter() - start))
            predictions[seed, k, arm] = p
            if seed == CFG["seeds"][0]:
                oof[arm][va] = p
            base = score(y[va], p)
            metrics.append(dict(**key, modelo=arm, colunas=dim, **base))
            for factor in CFG["stress"]:
                alt = valid.copy()
                alt[:, 12:18] *= factor
                if arm == "prior":
                    q = p
                elif arm == "sugeno":
                    q = sugeno(model, features, alt)[0]
                else:
                    q = model.predict_proba(features.design(alt, arm))[:, 1]
                d = np.abs(p - q)
                new = score(y[va], q, full=False)
                stress.append(dict(**key, modelo=arm, fator=factor, abs_media=d.mean(),
                                   abs_p95=np.quantile(d, .95), abs_p99=np.quantile(d, .99),
                                   abs_max=d.max(), fracao=(d > 1e-10).mean(),
                                   d_brier=new["brier"]-base["brier"], d_ap=new["ap"]-base["ap"]))
        for a, b in [("fuzzy", "spline"), ("sugeno", "tensor")]:
            diag[f"erro_{b}"] = np.abs(predictions[seed, k, a] - predictions[seed, k, b]).max()
        if max(v for name, v in diag.items() if name.startswith("erro")) > CFG["tol_eq"]:
            raise ValueError("Equivalência numérica violada")
        tests.append(diag)
        print(seed, k, "concluída", flush=True)
    for name, rows in [("divisoes", splits), ("estresse", stress), ("tempos", times),
                       ("regras", rules), ("estados", offsets), ("diagnosticos", tests)]:
        save(out, name, rows)
    df = save(out, "dobras", metrics)
    summarize(out, df)
    save(out, "calibracao", [v for a, p in oof.items() for v in reliability(y, p, a)])
    s, r, p = summaries(x)
    audit = dict(lock_sha256=revision, n=len(y), eventos=int(y.sum()), n_P_zero=int((p == 0).sum()),
                 n_R_zero=int((r == 0).sum()), n_sem_fluxos=int((x[:, 6:] == 0).all(1).sum()),
                 n_perfis_repetidos=int(len(y) - len(np.unique(x, axis=0))),
                 n_menos2_fatura_positiva=int(((s[:, 0] == 1) & (x[:, 6] > 0)).sum()))
    (out / "execucao.json").write_text(json.dumps(audit, indent=2)+"\n", encoding="utf8", newline="\n")
    save(out, "contrastes", differences(df, y, predictions, CFG))


if __name__ == "__main__":
    warnings.simplefilter("error", ConvergenceWarning)
    with threadpool_limits(limits=1):
        run()
