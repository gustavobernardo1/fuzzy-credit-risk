"""ANFIS mínimo (Jang, 1993): Sugeno de primeira ordem com duas entradas,
duas pertinências diferenciáveis por entrada, quatro regras e aprendizado híbrido.

Camadas
    1  mu_{v,t}(x_v)                       pertinências, adaptativas (premissas)
    2  w_i = prod_v mu_{v, regra_i[v]}      conjunção por produto, fixa
    3  wn_i = w_i / sum_k w_k              normalização, fixa
    4  wn_i f_i, f_i = p_i R + q_i S + r_i  consequentes, adaptativos
    5  y = sum_i wn_i f_i                   soma, fixa

Época híbrida em lote: com as premissas fixas, os consequentes saem por mínimos
quadrados (passo direto). Com os consequentes fixos, o gradiente de
E = 1/2 sum_n (y_n - t_n)^2 atualiza as premissas (passo reverso).
"""
from math import hypot

import numpy as np

from .sugeno import alvos, matriz, mqo, normalizar, planos, regressores, DOMINIO

PISO = 1e-6  # proteção numérica de sigma ou da magnitude da inclinação


def sigmoide(x, p):
    a, c = p
    if not np.isfinite(p).all() or abs(a) < PISO:
        raise ValueError("Centro inválido ou inclinação próxima de zero")
    return np.exp(-np.logaddexp(0.0, -a * (x - c)))


def d_sigmoide(x, p):
    a, c = p
    mu = sigmoide(x, p)
    return np.stack([mu * (1 - mu) * (x - c), -a * mu * (1 - mu)])     # d/da, d/dc


def gaussiana(x, p):
    c, s = p
    if not np.isfinite(p).all() or s < PISO:
        raise ValueError("Centro inválido ou largura gaussiana abaixo do piso")
    return np.exp(-0.5 * ((x - c) / s) ** 2)


def d_gaussiana(x, p):
    c, s = p
    mu = gaussiana(x, p)
    return np.stack([mu * (x - c) / s**2, mu * (x - c) ** 2 / s**3])     # d/dc, d/ds


FAMILIAS = {"sigmoide": (sigmoide, d_sigmoide), "gaussiana": (gaussiana, d_gaussiana)}

# Sigmoides com o centro e a inclinação central das rampas do caderno 03:
# rampa R/4 em [0,4] -> c = 2, a = 4 * (1/4) = 1; rampa S/2 em [0,2] -> c = 1, a = 2.
# Escolha ilustrativa, sem estimação.
PREMISSAS = {"R": {"pouca": [-1.0, 2.0], "muita": [1.0, 2.0]},
             "S": {"fraco": [-2.0, 1.0], "forte": [2.0, 1.0]}}
REGRAS = [("pouca", "fraco"), ("pouca", "forte"), ("muita", "fraco"), ("muita", "forte")]


def camadas(X, premissas, theta=None, familia="sigmoide", regras=REGRAS, dominio=DOMINIO):
    """Passo para a frente. Devolve as saídas das cinco camadas."""
    f, _ = FAMILIAS[familia]
    X = matriz(X, premissas, dominio)
    c1 = {v: {t: f(X[:, j], p) for t, p in ts.items()} for j, (v, ts) in enumerate(premissas.items())}
    c2 = np.column_stack([np.prod([c1[v][t] for v, t in zip(premissas, r, strict=True)], axis=0)
                          for r in regras])
    c3 = normalizar(c2)
    out = dict(X=X, c1=c1, c2=c2, c3=c3)
    if theta is not None:
        fr = planos(X, theta, len(regras))
        c4 = c3 * fr
        out.update(f=fr, c4=c4, c5=c4.sum(axis=1))
    return out


def consequentes(L, t, ridge=0.0):
    """Passo direto: theta por mínimos quadrados com as premissas atuais."""
    theta, posto = mqo(regressores(L["X"], L["c3"]), t, ridge)
    return theta.reshape(L["c3"].shape[1], -1), posto


def gradiente(X, t, premissas, theta, familia="sigmoide", regras=REGRAS, dominio=DOMINIO):
    """dE/d(parâmetros de cada pertinência), com theta fixo.

    dE/dy_n = e_n,  dy/dw_i = (f_i - y)/sum_k w_k,
    dw_i/dmu_{v,t} = produto das demais pertinências da regra i, se regra_i[v] = t.
    """
    _, df = FAMILIAS[familia]
    L = camadas(X, premissas, theta, familia, regras, dominio)
    e = L["c5"] - alvos(t, len(L["X"]))
    soma = L["c2"].sum(axis=1)
    if (soma < np.finfo(float).tiny).any():
        raise ValueError("Ativação insuficiente para derivar com precisão")
    dE_dw = e[:, None] * (L["f"] - L["c5"][:, None]) / soma[:, None]
    nomes = list(premissas)
    grad = {}
    for j, v in enumerate(nomes):
        grad[v] = {}
        for termo, p in premissas[v].items():
            dE_dmu = np.zeros(len(e))
            for i, r in enumerate(regras):
                if r[j] == termo:
                    outros = [L["c1"][u][r[k]] for k, u in enumerate(nomes) if k != j]
                    dE_dmu += dE_dw[:, i] * np.prod(outros, axis=0)
            grad[v][termo] = df(L["X"][:, j], p) @ dE_dmu
    return grad, 0.5 * float(e @ e)


def treinar(X, t, premissas=PREMISSAS, epocas=5, kappa=0.1, familia="sigmoide",
            regras=REGRAS, ridge=0.0, dominio=DOMINIO):
    """Aprendizado híbrido em lote.

    Passo reverso com gradiente normalizado, Delta = -kappa g/||g|| (Jang, 1993,
    com kappa fixo; as heurísticas de ajuste de kappa foram omitidas).
    A linha da época 0 é o Sugeno de primeira ordem com as premissas iniciais.
    """
    if not isinstance(epocas, int) or epocas < 0 or not np.isfinite(kappa) or kappa < 0:
        raise ValueError("Épocas e comprimento do passo devem ser não negativos")
    p = {v: {k: np.array(a, dtype=float) for k, a in ts.items()} for v, ts in premissas.items()}
    X = matriz(X, p, dominio)
    t = alvos(t, len(X))
    historico = []
    for epoca in range(epocas + 1):
        theta, posto = consequentes(camadas(X, p, None, familia, regras, None), t, ridge)
        g, E = gradiente(X, t, p, theta, familia, regras, None)
        norma = hypot(*(x for ts in g.values() for a in ts.values() for x in a))
        if not np.isfinite([norma, E]).all():
            raise ValueError("Gradiente ou erro não finito")
        historico.append(dict(epoca=epoca, rmse=np.sqrt(2 * E / len(t)), norma_gradiente=norma, posto=posto))
        if epoca == epocas or norma <= np.finfo(float).eps or kappa == 0:
            break
        for v in p:
            for termo in p[v]:
                atual = p[v][termo]
                novo = atual - kappa * (g[v][termo] / norma)
                # Passo projetado. Na sigmoide, largura = 1/|a| e o sinal dá a direção.
                if familia == "gaussiana":
                    novo[1] = max(novo[1], PISO)
                elif familia == "sigmoide":
                    sinal = np.sign(atual[0])
                    novo[0] = sinal * max(sinal * novo[0], PISO)
                p[v][termo] = novo
    return p, theta, historico


def inferir(X, premissas, theta, familia="sigmoide", regras=REGRAS, dominio=DOMINIO):
    return camadas(X, premissas, theta, familia, regras, dominio)["c5"]
