"""Contraprovas da auditoria, sem ajuste a dados de clientes."""
from copy import deepcopy
from itertools import product
from math import exp
import unittest

import numpy as np
import pandas as pd

from src.fuzzy import anfis as an
from src.fuzzy import sugeno as sg
from src.stage04 import base


G = np.array(list(product(range(6), range(10))), dtype=float)


def desenho(p, familia):
    """Referência escalar independente das camadas e dos regressores vetoriais."""
    def grau(x, par):
        a, b = par
        if familia == "sigmoide":
            return 1 / (1 + exp(-a * (x - b)))
        return exp(-((x - a) / b)**2 / 2)

    linhas = []
    for r, s in G:
        w = [grau(r, p["R"][i]) * grau(s, p["S"][j])
             for i, j in product(("pouca", "muita"), ("fraco", "forte"))]
        linhas.append([wi * x / sum(w) for wi in w for x in (r, s, 1)])
    return np.array(linhas)


def diferencas(familia, reduzido):
    # Premissas deliberadamente não complementares para testar o denominador.
    p = {"R": {"pouca": [-1.2, 1.8], "muita": [.8, 2.3]},
         "S": {"fraco": [-1.7, .9], "forte": [2.1, 1.4]}}
    if familia == "gaussiana":
        p = {"R": {"pouca": [.1, 2.2], "muita": [4., 1.8]},
             "S": {"fraco": [.4, 1.9], "forte": [3.8, 3.1]}}
    rng = np.random.default_rng(20261212)
    t = rng.normal(size=len(G))
    fixo = rng.normal(size=12) / 5

    def avaliar(q):
        A = desenho(q, familia)
        beta = np.linalg.lstsq(A, t, rcond=None)[0] if reduzido else fixo
        e = A @ beta - t
        return beta, e @ e / 2

    beta, perda = avaliar(p)
    grad, E = an.gradiente(G, t, p, beta.reshape(4, 3), familia)
    np.testing.assert_allclose(E, perda, rtol=1e-12)
    h = 1e-6
    erros = []
    for v in p:
        for termo in p[v]:
            for j in range(2):
                a, b = deepcopy(p), deepcopy(p)
                a[v][termo][j] += h
                b[v][termo][j] -= h
                num = (avaliar(a)[1] - avaliar(b)[1]) / (2*h)
                g = grad[v][termo][j]
                np.testing.assert_allclose(g, num, atol=1e-6, rtol=1e-5)
                erros.append(abs(g - num))
    return max(erros)


class Auditoria(unittest.TestCase):
    def test_calendario_e_sentinela(self):
        self.assertEqual(base.PAY, ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"])
        casos = [[s, *hist] for s in range(-2, 10)
                 for hist in product((-2, -1, 0, 1, 9), repeat=5)]
        d = pd.DataFrame(casos, columns=base.PAY)
        d["Y"] = 1
        x = base.entradas(d)
        self.assertEqual(list(x), ["R", "S"])
        np.testing.assert_array_equal(x, [[sum(i > 0 for i in h), max(s, 0)] for s, *h in casos])

    def test_ativacao_e_media(self):
        np.testing.assert_array_equal(G, sg.grade())
        u, v = np.minimum(G / [4, 2], 1).T
        w = np.array([np.minimum(i, j) for i in (1-u, u) for j in (1-v, v)]).T
        d = sg.sugeno0(G, detalhar=True)
        np.testing.assert_array_equal(w, d["W"])
        self.assertTrue((w.sum(1) >= 1).all())
        np.testing.assert_allclose(d["Wn"].sum(1), 1, rtol=0, atol=1e-12)
        np.testing.assert_allclose(d["y"], w @ [1, 5, 3, 5] / w.sum(1), atol=1e-12)
        for invalida in ([[0, 0]], [[-.1, .9]], [[np.nan, .4]]):
            with self.assertRaises(ValueError):
                sg.normalizar(np.array(invalida))

    def test_identificabilidade_condicional(self):
        # Com S=0, as regras 2 e 4 ficam inativas.
        x = G[G[:, 1] == 0]
        A = sg.regressores(x, sg.normalizar(sg.ativacoes(x)[1]))
        self.assertEqual(np.linalg.matrix_rank(A), 4)
        b = np.zeros((4, 3))
        b[1, 2] = 1
        np.testing.assert_array_equal(sg.sugeno1(x, b), 0)
        self.assertEqual(sg.sugeno1([[0, 2]], b)[0], 1)
        A = sg.regressores(G, sg.normalizar(sg.ativacoes(G)[1]))
        self.assertEqual(np.linalg.matrix_rank(A), 12)

    def test_camadas_no_centro(self):
        # R=2 e S=1 dão quatro pesos iguais. Planos R, S, R+S e 4.
        th = [[1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 4]]
        L = an.camadas([[2, 1]], an.PREMISSAS, th)
        for termos in L["c1"].values():
            for mu in termos.values():
                np.testing.assert_allclose(mu, .5)
        for k in ("c2", "c3"):
            np.testing.assert_allclose(L[k], [[.25]*4])
        np.testing.assert_allclose(L["c4"], [[.5, .25, .75, 1]])
        self.assertAlmostEqual(L["c5"][0], 2.5)

    def test_gradientes_independentes(self):
        for familia, reduzido in product(("sigmoide", "gaussiana"), (False, True)):
            with self.subTest(familia=familia, reduzido=reduzido):
                diferencas(familia, reduzido)

    def test_passo_e_reajuste(self):
        t = pd.read_csv("results/stage04/grade.csv").alerta.to_numpy()
        p = deepcopy(an.PREMISSAS)
        b = np.linalg.lstsq(desenho(p, "sigmoide"), t, rcond=None)[0]
        g, _ = an.gradiente(G, t, p, b.reshape(4, 3))
        norma = np.linalg.norm([a for ts in g.values() for a in ts.values()])
        novo, theta, h = an.treinar(G, t, epocas=1, kappa=.1)
        self.assertEqual(len(h), 2)
        for v in p:
            for termo in p[v]:
                np.testing.assert_allclose(novo[v][termo], p[v][termo] - .1*g[v][termo]/norma,
                                           rtol=0, atol=1e-10)
        A = desenho(novo, "sigmoide")
        self.assertGreater(np.linalg.norm(theta.ravel() - b), 1e-8)
        np.testing.assert_allclose(A.T @ (A @ theta.ravel() - t), 0, atol=1e-10)

    def test_estabilidade(self):
        with np.errstate(divide="raise", invalid="raise", over="raise"):
            for s in (-1., 0.):
                with self.assertRaises(ValueError):
                    an.gaussiana(np.array([0.]), [0., s])
            p, _, h = an.treinar(G, np.ones(len(G)), epocas=1)
            self.assertLess(h[-1]["rmse"], 1e-12)
            for v in p:
                for t in p[v]:
                    np.testing.assert_array_equal(p[v][t], an.PREMISSAS[v][t])
            with self.assertRaises(ValueError):
                an.camadas([[5, 9]], {v: {t: [0., .001] for t in ts}
                                     for v, ts in p.items()}, familia="gaussiana")
