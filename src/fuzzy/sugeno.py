"""Sugeno de ordem zero e de primeira ordem com as entradas R e S do caderno 03.

Tudo é editável: TERMOS (pertinências), REGRAS (antecedentes e rótulo do
consequente), CONSEQUENTES (constantes da ordem zero) e a conjunção.

Notação, para n casos, m regras e d entradas:
    W   (n, m)  ativação w_i de cada regra
    Wn  (n, m)  ativação normalizada w_i / soma_k w_k
    Phi (n, m(d+1))  regressores da primeira ordem
    theta (m, d+1)   linha i = (p_i, q_i, r_i), consequente p_i R + q_i S + r_i
"""
from functools import reduce
from warnings import warn

import numpy as np

# Cópia literal das escolhas ilustrativas do caderno 03 (Mamdani). O teste
# test_fuzzy.Configuracao confere a igualdade com o texto daquele caderno.
TERMOS = {"R": {"pouca": (0, 0, 0, 4), "muita": (0, 4, 5, 5)},
          "S": {"fraco": (0, 0, 0, 2), "forte": (0, 2, 9, 9)}}
REGRAS = [(("pouca", "fraco"), "baixo"), (("pouca", "forte"), "alto"),
          (("muita", "fraco"), "médio"), (("muita", "forte"), "alto")]
# Centros dos triângulos de saída do Mamdani, (0,1,1,2), (2,3,3,4) e (4,5,5,6).
CONSEQUENTES = {"baixo": 1.0, "médio": 3.0, "alto": 5.0}
DOMINIO = {"R": (0, 5), "S": (0, 9)}


def trap(x, a, b, c, d):
    """Trapézio (a,b,c,d), versão vetorial da função trap do caderno 03."""
    if not a <= b <= c <= d:
        raise ValueError("Ordem dos vértices")
    x = np.asarray(x, dtype=float)
    subida = (x >= a).astype(float) if a == b else (x - a) / (b - a)
    descida = (x <= d).astype(float) if c == d else (d - x) / (d - c)
    return np.clip(np.minimum(subida, descida), 0.0, 1.0)


def grau(x, forma):
    """Aceita uma tupla trapezoidal ou qualquer função vetorial de um argumento."""
    mu = np.asarray(forma(x), dtype=float) if callable(forma) else trap(x, *forma)
    if mu.shape != np.shape(x) or not np.all((0 <= mu) & (mu <= 1)):
        raise ValueError("Esperado um grau finito em [0, 1] por entrada")
    return mu


def matriz(X, termos=TERMOS, dominio=DOMINIO):
    """Converte DataFrame, dicionário, par ou matriz em array (n, d) na ordem de termos."""
    nomes = list(termos)
    if hasattr(X, "keys"):
        X = np.column_stack([np.asarray(X[c], dtype=float).ravel() for c in nomes])
    X = np.atleast_2d(np.asarray(X, dtype=float))
    if X.ndim != 2 or not len(X) or X.shape[1] != len(nomes) or not np.isfinite(X).all():
        raise ValueError("Entradas incompatíveis com os termos")
    if dominio is not None:
        for j, c in enumerate(nomes):
            lo, hi = dominio[c]
            if (X[:, j] < lo).any() or (X[:, j] > hi).any():
                raise ValueError(f"{c} fora do domínio {dominio[c]}")
    return X


def antecedentes(regras):
    """Aceita regras (antecedentes, consequente) ou apenas tuplas de antecedentes."""
    return [r[0] if isinstance(r[0], tuple) else r for r in regras]


def ativacoes(X, termos=TERMOS, regras=REGRAS, conjuncao=np.minimum, dominio=DOMINIO):
    """Camadas 1 e 2: graus de pertinência e ativação de cada regra."""
    X = matriz(X, termos, dominio)
    mu = {c: {t: grau(X[:, j], f) for t, f in ts.items()} for j, (c, ts) in enumerate(termos.items())}
    W = np.column_stack([reduce(conjuncao, [mu[c][t] for c, t in zip(termos, ant, strict=True)])
                         for ant in antecedentes(regras)])
    return mu, W


def normalizar(W):
    """Camada 3. Interrompe se nenhuma regra disparar, sem trocar por zero."""
    W = np.asarray(W, dtype=float)
    if W.ndim != 2 or not np.all((0 <= W) & (W <= 1)):
        raise ValueError("Ativações inválidas")
    soma = W.sum(axis=1)
    if not np.isfinite(soma).all() or (soma <= 0).any():
        raise ValueError("Caso sem regra ativa")
    return W / soma[:, None]


def sugeno0(X, termos=TERMOS, regras=REGRAS, consequentes=CONSEQUENTES,
            conjuncao=np.minimum, dominio=DOMINIO, detalhar=False):
    """Média ponderada sum_i w_i z_i / sum_i w_i com consequentes constantes z_i."""
    mu, W = ativacoes(X, termos, regras, conjuncao, dominio)
    z = np.array([consequentes[r[1]] for r in regras], dtype=float)
    if z.shape != (len(regras),) or not np.isfinite(z).all():
        raise ValueError("Esperada uma constante finita por regra")
    Wn = normalizar(W)
    y = Wn @ z
    return dict(mu=mu, W=W, Wn=Wn, z=z, y=y) if detalhar else y


def regressores(X, Wn):
    """Phi[k] = (wn_1 x, wn_1, ..., wn_m x, wn_m), com x = (R, S) e termo constante."""
    Xa = np.column_stack([X, np.ones(len(X))])
    return (Wn[:, :, None] * Xa[:, None, :]).reshape(len(X), -1)


def alvos(t, n):
    t = np.asarray(t, dtype=float)
    if t.shape != (n,) or not np.isfinite(t).all():
        raise ValueError("Esperado um vetor com um alvo finito por caso")
    return t


def mqo(Phi, t, ridge=0.0):
    """Mínimos quadrados sem formar Phi.T @ Phi. Posto do desenho original."""
    t = alvos(t, len(Phi))
    if not np.isfinite(Phi).all() or not np.isfinite(ridge) or ridge < 0:
        raise ValueError("Desenho ou penalização inválida")
    n = Phi.shape[1]
    if ridge:
        posto = np.linalg.matrix_rank(Phi)
        Phi = np.vstack([Phi, np.sqrt(ridge) * np.eye(n)])
        t = np.r_[t, np.zeros(n)]
    theta, _, rank, _ = np.linalg.lstsq(Phi, t, rcond=None)
    if not ridge:
        posto = rank
    if posto < n:
        criterio = "regularização" if ridge else "norma mínima"
        warn(f"Posto {posto}/{n}. Coeficientes não identificáveis. Solução por {criterio}.",
             RuntimeWarning, stacklevel=2)
    if not np.isfinite(theta).all():
        raise ValueError("Coeficientes não finitos")
    return theta, posto


def estimar_afim(X, t, termos=TERMOS, regras=REGRAS, conjuncao=np.minimum,
                 dominio=DOMINIO, ridge=0.0):
    """Antecedentes fixos, consequentes afins estimados por mínimos quadrados."""
    X = matriz(X, termos, dominio)
    _, W = ativacoes(X, termos, regras, conjuncao, None)
    Phi = regressores(X, normalizar(W))
    theta, posto = mqo(Phi, t, ridge)
    return theta.reshape(len(antecedentes(regras)), X.shape[1] + 1), posto


def planos(X, theta, n_regras):
    """Uma linha de coeficientes por regra, sem repetir planos por broadcasting."""
    theta = np.asarray(theta, dtype=float)
    if theta.shape != (n_regras, X.shape[1] + 1) or not np.isfinite(theta).all():
        raise ValueError("Esperado um plano finito por regra")
    with np.errstate(over="raise", invalid="raise"):
        return np.column_stack([X, np.ones(len(X))]) @ theta.T


def sugeno1(X, theta, termos=TERMOS, regras=REGRAS, conjuncao=np.minimum,
            dominio=DOMINIO, detalhar=False):
    """y = sum_i wn_i (p_i R + q_i S + r_i)."""
    X = matriz(X, termos, dominio)
    mu, W = ativacoes(X, termos, regras, conjuncao, None)
    Wn = normalizar(W)
    f = planos(X, theta, len(regras))
    y = (Wn * f).sum(axis=1)
    return dict(mu=mu, W=W, Wn=Wn, f=f, y=y) if detalhar else y


def grade():
    """Os 6 x 10 pares inteiros de R e S, na ordem do caderno 03 (R externo)."""
    R, S = np.meshgrid(np.arange(6), np.arange(10), indexing="ij")
    return np.column_stack([R.ravel(), S.ravel()]).astype(float)
