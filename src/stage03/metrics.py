"""Métricas e reamostragem pareada, sem gravar predições por pessoa."""
import numpy as np
import pandas as pd
from scipy.special import logit
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score

from .protocol import CFG, partitions

METRICS = ["brier", "ap", "auc", "logloss", "cal_a", "cal_b", "media_p"]


def rank_scores(p):
    return np.round(p, CFG["ranking_decimals"])


def score(y, p, full=True):
    if not np.all(np.isfinite(p) & (p >= 0) & (p <= 1)):
        raise ValueError("Previsão inválida")
    r = rank_scores(p)
    res = dict(brier=np.mean((p - y)**2), ap=average_precision_score(y, r))
    if full:
        c = CFG["clip"]
        q = np.clip(p, c, 1 - c)
        a = b = np.nan
        if np.ptp(r) > 0:
            cal = LogisticRegression(penalty=None, tol=1e-10, max_iter=500)
            cal.fit(logit(q)[:, None], y)
            a, b = cal.intercept_[0], cal.coef_[0, 0]
        res.update(auc=roc_auc_score(y, r), logloss=-np.mean(y*np.log(q) + (1-y)*np.log1p(-q)),
                   cal_a=a, cal_b=b, media_p=p.mean())
    return res


def reliability(y, p, arm):
    # Aglutinação sem usar o desfecho, preservando a ordem.
    groups = []
    lo = 0
    for j in range(1, 11):
        hi = j / 10
        if ((p >= lo) & (p < hi)).sum() >= 30:
            groups.append([lo, hi])
            lo = hi
    groups[-1][1] = 1
    for lo, hi in groups:
        sel = (p >= lo) & ((p < hi) if hi < 1 else (p <= 1))
        n, k = sel.sum(), y[sel].sum()
        z, prop = 1.95996398454, k / n
        center = (prop + z*z / (2*n)) / (1 + z*z / n)
        margin = z * np.sqrt(prop*(1-prop)/n + z*z/(4*n*n)) / (1 + z*z/n)
        yield dict(modelo=arm, inicio=lo, fim=hi, n=n, eventos=k, media=p[sel].mean(),
                   taxa=prop, wilson_inf=center-margin, wilson_sup=center+margin)


def weighted_ap(y, p, weights):
    # Cada linha de pesos representa uma amostra bootstrap com multiplicidades.
    ranks = rank_scores(p)
    order = np.argsort(-ranks, kind="stable")
    last = np.flatnonzero(np.r_[np.diff(ranks[order]) != 0, True])
    w = weights[:, order]
    hits = np.cumsum(w * y[order], axis=1)[:, last]
    counts = np.cumsum(w, axis=1, dtype=np.int32)[:, last]
    step = np.diff(hits, axis=1, prepend=0)
    return (step * (hits / np.maximum(counts, 1))).sum(1) / hits[:, -1]


def bootstrap(y, predictions, cfg):
    pars = cfg["bootstrap"]
    rng = np.random.default_rng(pars["seed"])
    arms = sorted({a for pair in cfg["contrasts"] for a in pair})
    folds = list(partitions(y, cfg))
    vals = {a: [] for a in arms}
    rejected = 0
    for start in range(0, pars["B"], 40):
        m = min(40, pars["B"] - start)
        weights = np.array([np.bincount(rng.integers(len(y), size=len(y)), minlength=len(y))
                            for _ in range(m)], dtype=np.int32)
        valid = np.ones(m, dtype=bool)
        for _, _, _, va in folds:
            hits = weights[:, va] @ y[va]
            valid &= (hits > 0) & (hits < weights[:, va].sum(1))
        rejected += int((~valid).sum())
        weights = weights[valid]
        sums = {a: np.zeros((len(weights), 2)) for a in arms}
        for seed, k, _, va in folds:
            w = weights[:, va]
            denom = w.sum(1)
            for arm in arms:
                p = predictions[seed, k, arm]
                sums[arm][:, 0] += (w @ ((y[va] - p)**2)) / denom
                sums[arm][:, 1] += weighted_ap(y[va], p, w)
        for arm in arms:
            vals[arm].append(sums[arm] / len(folds))
    return {a: np.vstack(v) for a, v in vals.items()}, rejected


def differences(df, y, predictions, cfg):
    boot, rejected = bootstrap(y, predictions, cfg)
    rows = []
    for a, b in cfg["contrasts"]:
        delta = boot[a] - boot[b]
        for i, key in enumerate(["brier", "ap"]):
            pair = df.pivot(index=["seed", "dobra"], columns="modelo", values=key)
            values = pair[a] - pair[b]
            rep = values.groupby(level=0).mean()
            low, high = np.quantile(delta[:, i], [0.025, 0.975])
            rows.append(dict(a=a, b=b, metrica=key, delta=values.mean(), inf=low, sup=high,
                             rep_min=rep.min(), rep_max=rep.max(), dobras_favoraveis=int(
                                 (values < 0 if key == "brier" else values > 0).sum()),
                             replicas=len(delta), degeneradas=rejected))
    return pd.DataFrame(rows)


def save(out, name, data):
    df = pd.DataFrame(data)
    df.to_csv(out / f"{name}.csv", index=False, float_format="%.12g", lineterminator="\n")
    return df


def summarize(out, df):
    table = df.groupby("modelo", sort=False)[METRICS].mean().reset_index()
    save(out, "resumo", table)
    save(out, "repeticoes", df.groupby(["modelo", "seed"])[METRICS].mean().reset_index())
    save(out, "dispersao", df.groupby("modelo")[METRICS].std().reset_index())
    print(table.to_string(index=False), flush=True)
