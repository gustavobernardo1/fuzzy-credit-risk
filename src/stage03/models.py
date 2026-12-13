"""Desenhos compactos, bases clássicas e inferência Sugeno sobre o logito."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import helmert
from scipy.special import expit
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression

from .protocol import CFG


def onehot(s):
    return np.eye(6)[np.minimum(s, 3).astype(int) + 2]


def tensor(a, b):
    return (a[:, :, None] * b[:, None, :]).reshape(len(a), -1)


def partition(x, knots, kind):
    a, m, b = knots
    if not a < m < b:
        raise ValueError("Nós colapsados")
    z = np.clip(x, a, b)
    if kind == "rigido":
        return np.eye(3)[np.searchsorted([(a + m) / 2, (m + b) / 2], z, side="left")]
    if kind == "spline":
        return BSpline([a, a, m, b, b], np.eye(3), 1, extrapolate=False)(z)
    if kind == "quadratico":
        t = (z - a) / (b - a)
        return np.column_stack([(1 - t)**2, 2 * t * (1 - t), t**2])
    if kind != "fuzzy":
        raise ValueError(kind)
    left = np.maximum(0, (m - z) / (m - a))
    right = np.maximum(0, (z - m) / (b - m))
    return np.column_stack([left, 1 - left - right, right])


def categorical(b):
    return b @ helmert(b.shape[1]).T


def summaries(x):
    s = onehot(x[:, 0])
    r = (x[:, 1:6] > 0).sum(1).astype(float)
    p = x[:, 12:18].sum(1)
    return s, r, p


def magnitudes(p, knots, kind):
    pos = p > 0
    q = partition(np.log1p(p), knots, kind)
    return np.column_stack([~pos, pos[:, None] * q])


def grid_design(a, b, interaction):
    u, v = categorical(a), categorical(b)
    return np.column_stack([u, v, tensor(u, v)]) if interaction else np.column_stack([u, v])


class Features:
    def __init__(self, train, quantiles=None):
        _, r, p = summaries(train)
        pos = p[p > 0]
        self.knots = np.quantile(np.log1p(pos), CFG["p_quantiles"] if quantiles is None else quantiles)
        self.scales = {}
        for name, value in [("r", r), ("p", pos), ("log", np.log1p(pos))]:
            self.scales[name] = (value.mean(), value.std())
        history = self.history(train)
        self.hist_mean = history.mean(0)
        self.hist_sd = np.where(history.std(0) > 0, history.std(0), 1)

    @staticmethod
    def history(x):
        money = x[:, 6:18]
        return np.sign(money) * np.log1p(np.abs(money))

    def zscore(self, value, name):
        mean, sd = self.scales[name]
        return (value - mean) / sd

    def bases(self, r, p, kind):
        return partition(r, CFG["r_knots"], kind), magnitudes(p, self.knots, kind)

    def design(self, x, arm):
        s, r, p = summaries(x)
        state = categorical(s)
        if arm == "estado":
            return state
        if arm == "boost":
            return np.column_stack([s, r, np.log1p(p), p == 0])
        if arm in ("log_amplo", "boost_amplo", "boost_mais"):
            hist = (self.history(x) - self.hist_mean) / self.hist_sd
            codes = [onehot(c) for c in x[:, :6].T]
            if arm == "log_amplo":
                codes = [categorical(c) for c in codes]
            extra = [r, np.log1p(p), p == 0] if arm == "boost_mais" else []
            return np.column_stack(codes + [hist] + extra)
        if arm in ("bruto", "log", "so_R", "so_P"):
            rr = self.zscore(r, "r")
            pp = self.zscore(p, "p") if arm == "bruto" else self.zscore(np.log1p(p), "log")
            amount = np.column_stack([p == 0, pp * (p > 0)])
            if arm == "so_R":
                rr = categorical(partition(r, CFG["r_knots"], "fuzzy"))
            if arm == "so_P":
                amount = categorical(magnitudes(p, self.knots, "fuzzy"))
            return np.column_stack([state, rr, amount])
        kinds = {"sugeno": "fuzzy", "tensor": "spline", "grade": "rigido"}
        a, b = self.bases(r, p, kinds.get(arm, arm))
        return np.column_stack([state, grid_design(a, b, arm in kinds)])


def fit(design, y, arm, seed):
    if arm.startswith("boost"):
        return HistGradientBoostingClassifier(random_state=seed, **CFG["boost"]).fit(design, y)
    return LogisticRegression(**CFG["logit"]).fit(design, y)


def rule_table(model):
    # Avaliar a parte sem estado nos 12 vértices, incluindo intercepto.
    vertices = grid_design(np.repeat(np.eye(3), 4, axis=0), np.tile(np.eye(4), (3, 1)), True)
    coef = model.coef_[0]
    constants = (model.intercept_[0] + vertices @ coef[5:]).reshape(3, 4)
    offsets = categorical(np.eye(6)) @ coef[:5]
    return constants, offsets


def sugeno(model, features, x):
    s, r, p = summaries(x)
    a, b = features.bases(r, p, "fuzzy")
    activation = tensor(a, b)
    coverage = activation.sum(1)
    if np.any(activation < 0) or not np.allclose(coverage, 1, rtol=0, atol=1e-12):
        raise ValueError("Cobertura inválida")
    c, offsets = rule_table(model)
    score = activation @ c.ravel() / coverage + s @ offsets
    return expit(score), activation
