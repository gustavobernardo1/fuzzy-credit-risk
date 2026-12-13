"""Consistência matemática e numérica dos cadernos 04-06 (Sugeno e ANFIS)."""
import copy
import json
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from src.fuzzy import anfis as an
from src.fuzzy import sugeno as sg

FONTE03 = Path("src/stage04/03_inferencia_fuzzy_introdutoria.txt")
G = sg.grade()
MAMDANI = pd.read_csv("results/stage04/grade.csv").alerta.to_numpy()
CASOS = np.array([[1, 1], [3, 0], [4, 1]], dtype=float)


def trecho(inicio, fim):
    texto = FONTE03.read_text("utf8")
    return texto[texto.index(inicio):texto.index(fim)]


def fechado_sugeno0(r, s):
    """Fórmula independente do código para as rampas do caderno 03."""
    u, v = min(r/4, 1), min(s/2, 1)
    w = np.array([min(1-u, 1-v), min(1-u, v), min(u, 1-v), min(u, v)])
    return w @ [1, 5, 3, 5] / w.sum()


class Configuracao(unittest.TestCase):
    def test_mesmas_pertinencias_regras_e_centros_do_caderno_03(self):
        escopo = {}
        exec(trecho("termos = {", "conjuncao, implicacao"), escopo)
        self.assertEqual(escopo["termos"], sg.TERMOS)
        self.assertEqual(escopo["regras"], sg.REGRAS)
        for rotulo, (a, b, c, d) in escopo["saida"].items():
            self.assertEqual((b, c), (sg.CONSEQUENTES[rotulo],) * 2)
            self.assertAlmostEqual(b - a, d - c)

    def test_trapezio_igual_ao_do_caderno_03(self):
        escopo = {}
        exec(trecho("def trap", "dominios = "), escopo)
        x = np.linspace(-1, 10, 221)
        for forma in [(0, 0, 0, 4), (0, 4, 5, 5), (0, 2, 9, 9), (1, 2, 2, 3), (0, 1, 3, 6)]:
            np.testing.assert_array_equal(sg.trap(x, *forma), [escopo["trap"](xi, *forma) for xi in x])
        with self.assertRaises(ValueError):
            sg.trap(1, 2, 1, 3, 4)


class SugenoZero(unittest.TestCase):
    def test_exemplos_a_mao(self):
        np.testing.assert_allclose(sg.sugeno0(CASOS), [10/3, 2.5, 4.0], rtol=0, atol=1e-12)
        np.testing.assert_allclose(sg.sugeno0(CASOS, conjuncao=np.multiply), [3.25, 2.5, 4.0], atol=1e-12)

    def test_grade_contra_formula_fechada(self):
        np.testing.assert_allclose(sg.sugeno0(G), [fechado_sugeno0(r, s) for r, s in G], atol=1e-12)

    def test_cobertura_e_normalizacao(self):
        d = sg.sugeno0(G, detalhar=True)
        self.assertEqual(d["W"].shape, (60, 4))
        self.assertTrue((d["W"].sum(axis=1) > 0).all())
        np.testing.assert_allclose(d["Wn"].sum(axis=1), 1, rtol=0, atol=1e-12)
        for w in [[-0.1, 0.5], [0, 0], [np.nan, 1]]:
            with self.assertRaises(ValueError):
                sg.normalizar([w])
        with self.assertRaises(ValueError):
            sg.sugeno0(G, consequentes={**sg.CONSEQUENTES, "alto": np.inf})

    def test_combinacao_convexa_e_monotonia(self):
        X = np.random.default_rng(1).uniform([0, 0], [5, 9], size=(500, 2))
        y = sg.sugeno0(X)
        self.assertTrue(((y >= 1 - 1e-12) & (y <= 5 + 1e-12)).all())
        m = sg.sugeno0(G).reshape(6, 10)
        self.assertTrue((np.diff(m, axis=0) >= -1e-12).all() and (np.diff(m, axis=1) >= -1e-12).all())

    def test_produto_forma_particao_da_unidade(self):
        X = np.random.default_rng(2).uniform([0, 0], [5, 9], size=(300, 2))
        np.testing.assert_allclose(sg.ativacoes(X, conjuncao=np.multiply)[1].sum(axis=1), 1, atol=1e-12)

    def test_caso_particular_da_primeira_ordem(self):
        z = [sg.CONSEQUENTES[c] for _, c in sg.REGRAS]
        theta = np.column_stack([np.zeros(4), np.zeros(4), z])
        np.testing.assert_allclose(sg.sugeno1(G, theta), sg.sugeno0(G), atol=1e-12)

    def test_falta_de_cobertura_e_dominio_interrompem(self):
        lacunar = copy.deepcopy(sg.TERMOS)
        lacunar["R"] = {"pouca": (0, 0, 0, 1), "muita": (3, 4, 5, 5)}
        with self.assertRaises(ValueError):
            sg.sugeno0([[2, 0]], termos=lacunar)
        with self.assertRaises(ValueError):
            sg.sugeno0([[6, 0]])
        with self.assertRaises(ValueError):
            sg.sugeno0([[np.nan, 0]])

    def test_aceita_funcao_como_pertinencia(self):
        termos = copy.deepcopy(sg.TERMOS)
        termos["R"]["pouca"] = lambda x: sg.trap(x, 0, 0, 0, 4)
        np.testing.assert_array_equal(sg.sugeno0(G, termos=termos), sg.sugeno0(G))


class SugenoPrimeira(unittest.TestCase):
    def test_recupera_coeficientes_conhecidos(self):
        theta = np.random.default_rng(3).normal(size=(4, 3))
        est, posto = sg.estimar_afim(G, sg.sugeno1(G, theta))
        self.assertEqual(posto, 12)
        np.testing.assert_allclose(est, theta, rtol=0, atol=1e-10)

    def test_posto_deficiente(self):
        X = G[G[:, 1] == 0]
        t = MAMDANI[G[:, 1] == 0]
        with self.assertWarnsRegex(RuntimeWarning, "norma mínima"):
            theta, posto = sg.estimar_afim(X, t)
        self.assertLess(posto, theta.size)
        np.testing.assert_allclose(theta[[1, 3]], 0, atol=1e-12)
        outro = theta.copy()
        outro[1, 2] += 1
        np.testing.assert_allclose(sg.sugeno1(X, outro), sg.sugeno1(X, theta))
        self.assertFalse(np.allclose(sg.sugeno1(G, outro), sg.sugeno1(G, theta)))

    def test_formas_e_valores_invalidos(self):
        for t in [MAMDANI[:, None], MAMDANI[:-1], np.full(len(G), np.nan)]:
            with self.assertRaises(ValueError):
                sg.estimar_afim(G, t)
        with self.assertRaises(ValueError):
            sg.estimar_afim(G, MAMDANI, ridge=-1)
        with self.assertRaises(ValueError):
            sg.sugeno1(G, np.ones((1, 3)))

    def test_equacoes_normais(self):
        theta, _ = sg.estimar_afim(G, MAMDANI)
        Phi = sg.regressores(G, sg.normalizar(sg.ativacoes(G)[1]))
        residuo = sg.sugeno1(G, theta) - MAMDANI
        np.testing.assert_allclose(Phi.T @ residuo, 0, atol=1e-10)
        np.testing.assert_allclose(Phi @ theta.ravel(), sg.sugeno1(G, theta), atol=1e-12)

    def test_nao_pior_que_ordem_zero_no_mesmo_alvo(self):
        theta, _ = sg.estimar_afim(G, MAMDANI)
        self.assertLessEqual(np.mean((sg.sugeno1(G, theta) - MAMDANI) ** 2),
                             np.mean((sg.sugeno0(G) - MAMDANI) ** 2))

    def test_ridge_pequeno_aproxima_lstsq(self):
        a, _ = sg.estimar_afim(G, MAMDANI)
        b, _ = sg.estimar_afim(G, MAMDANI, ridge=1e-10)
        np.testing.assert_allclose(a, b, atol=1e-6)


class ANFIS(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(4)
        self.theta = rng.normal(size=(4, 3))
        self.alvo = rng.normal(size=len(G))
        self.gauss = {"R": {"pouca": [0.5, 2.0], "muita": [4.5, 2.0]},
                      "S": {"fraco": [0.0, 1.5], "forte": [4.0, 3.0]}}

    def test_derivadas_das_pertinencias(self):
        x, h = np.linspace(-1, 10, 57), 1e-6
        for nome, p in [("sigmoide", [1.3, 2.0]), ("sigmoide", [-2.0, 0.7]), ("gaussiana", [2.0, 1.5])]:
            f, df = an.FAMILIAS[nome]
            for j in range(2):
                e = np.eye(2)[j] * h
                num = (f(x, np.add(p, e)) - f(x, np.subtract(p, e))) / (2 * h)
                np.testing.assert_allclose(df(x, p)[j], num, atol=1e-8)
        np.testing.assert_allclose(an.sigmoide(x, [-1.3, 2]), 1 - an.sigmoide(x, [1.3, 2]), atol=1e-15)

    def _gradiente_numerico(self, premissas, familia, theta=None):
        h, num = 1e-6, {}
        for v in premissas:
            for t in premissas[v]:
                num[(v, t)] = []
                for j in range(2):
                    valores = []
                    for sinal in (1, -1):
                        q = copy.deepcopy(premissas)
                        q[v][t] = np.add(q[v][t], sinal * h * np.eye(2)[j])
                        if theta is None:   # erro reduzido: theta ótimo para cada q
                            th, _ = an.consequentes(an.camadas(G, q, None, familia), self.alvo)
                        else:
                            th = theta
                        valores.append(an.gradiente(G, self.alvo, q, th, familia)[1])
                    num[(v, t)].append((valores[0] - valores[1]) / (2 * h))
        return num

    def test_gradiente_por_diferencas_centrais(self):
        for familia, premissas in [("sigmoide", an.PREMISSAS), ("gaussiana", self.gauss)]:
            g, _ = an.gradiente(G, self.alvo, premissas, self.theta, familia)
            for (v, t), num in self._gradiente_numerico(premissas, familia, self.theta).items():
                np.testing.assert_allclose(g[v][t], num, rtol=1e-6, atol=1e-6)

    def test_gradiente_do_problema_reduzido(self):
        """Com theta de mínimos quadrados, o gradiente parcial é o do erro reduzido."""
        theta, _ = an.consequentes(an.camadas(G, an.PREMISSAS), self.alvo)
        g, _ = an.gradiente(G, self.alvo, an.PREMISSAS, theta)
        for (v, t), num in self._gradiente_numerico(an.PREMISSAS, "sigmoide").items():
            np.testing.assert_allclose(g[v][t], num, rtol=1e-5, atol=1e-6)

    def test_epoca_zero_e_um_sugeno_de_primeira_ordem(self):
        termos = {v: {t: (lambda x, p=p: an.sigmoide(x, p)) for t, p in ts.items()}
                  for v, ts in an.PREMISSAS.items()}
        regras = [(r, None) for r in an.REGRAS]
        theta_s, _ = sg.estimar_afim(G, MAMDANI, termos, regras, np.multiply)
        _, theta_a, hist = an.treinar(G, MAMDANI, epocas=0)
        np.testing.assert_allclose(theta_a, theta_s, atol=1e-10)
        np.testing.assert_allclose(an.inferir(G, an.PREMISSAS, theta_a),
                                   sg.sugeno1(G, theta_s, termos, regras, np.multiply), atol=1e-12)
        self.assertEqual(hist[0]["posto"], 12)

    def test_camadas(self):
        L = an.camadas(G, self.gauss, self.theta, "gaussiana")
        np.testing.assert_allclose(L["c3"].sum(axis=1), 1, atol=1e-12)
        np.testing.assert_allclose(L["c5"], L["c4"].sum(axis=1), atol=1e-12)
        np.testing.assert_allclose(L["c2"][:, 1], L["c1"]["R"]["pouca"] * L["c1"]["S"]["forte"])

    def test_larguras_e_estabilidade(self):
        for s in [0, -1, np.inf, np.nan]:
            with self.assertRaises(ValueError):
                an.gaussiana(G[:, 0], [1, s])
        with self.assertRaises(ValueError):
            an.sigmoide(G[:, 0], [0, 1])
        with self.assertRaises(ValueError):
            an.treinar(G, MAMDANI, epocas=-1)
        with np.errstate(over="raise", divide="raise", invalid="raise"):
            np.testing.assert_allclose(an.sigmoide(np.array([-1000., 1000.]), [1, 0]), [0, 1])
            p, _, _ = an.treinar(G, MAMDANI, self.gauss, familia="gaussiana")
            self.assertTrue(all(s >= an.PISO for ts in p.values() for _, s in ts.values()))
            for ts in self.gauss.values():
                for par in ts.values():
                    par[1] = an.PISO
            with self.assertRaisesRegex(ValueError, "sem regra"):
                an.camadas(G, self.gauss, familia="gaussiana")

    def test_treino_hibrido_ajusta_ambos_e_e_deterministico(self):
        p0, t0, _ = an.treinar(G, MAMDANI, epocas=0)
        p1, t1, h1 = an.treinar(G, MAMDANI)
        p2, t2, h2 = an.treinar(G, MAMDANI)
        self.assertEqual(len(h1), 6)
        self.assertTrue(any(not np.allclose(p0[v][t], p1[v][t]) for v in p0 for t in p0[v]))
        self.assertFalse(np.allclose(t0, t1))
        for v in p1:
            for t, (a, _) in p1[v].items():
                self.assertGreaterEqual(a * np.sign(p0[v][t][0]), an.PISO)
                np.testing.assert_array_equal(p1[v][t], p2[v][t])
        L = an.camadas(G, p1, t1)
        np.testing.assert_allclose(L["c3"].sum(axis=1), 1, atol=1e-12, rtol=0)
        np.testing.assert_allclose(an.consequentes(L, MAMDANI)[0], t1)
        self.assertAlmostEqual(np.sqrt(np.mean((L["c5"] - MAMDANI)**2)), h1[-1]["rmse"])
        self.assertLess(h1[-1]["rmse"], h1[0]["rmse"])
        self.assertEqual(h1, h2)
        np.testing.assert_array_equal(t1, t2)
        self.assertEqual(an.PREMISSAS["R"]["pouca"], [-1.0, 2.0])   # o treino não altera o original


class Cadernos(unittest.TestCase):
    def test_registro_e_preservacao(self):
        from src.fuzzy import executar
        from src.stage04 import base
        base.verificar()
        executar.verificar()
        plano = json.loads(executar.PLANO.read_text("utf8"))
        self.assertEqual((plano["anfis"]["epocas"], plano["anfis"]["kappa"]), (5, 0.1))
        self.assertEqual(plano["anfis"]["iniciais"], an.PREMISSAS)
        self.assertEqual(len(list(Path("src/stage04").glob("*.txt"))), 3)

    def test_cadernos_executados(self):
        from src.fuzzy.executar import CADERNOS
        from src.stage04.executar import caderno
        for nome in CADERNOS:
            nb = json.loads((Path("notebooks/stage04") / (nome + ".ipynb")).read_text("utf8"))
            n = 0
            for c, original in zip(nb["cells"], caderno(Path("src/fuzzy") / (nome + ".txt"))["cells"], strict=True):
                self.assertEqual(c["source"], original["source"])
                if c["cell_type"] == "code":
                    n += 1
                    self.assertEqual(c["execution_count"], n)
                    self.assertFalse(any(o["output_type"] == "error" for o in c["outputs"]))
            self.assertTrue(any("image/png" in o.get("data", {}) for c in nb["cells"] for o in c.get("outputs", [])))

    def test_saidas(self):
        out = Path("results/stage04_complemento")
        g0 = pd.read_csv(out / "grade_sugeno0.csv")
        np.testing.assert_allclose(g0.mamdani, MAMDANI)
        np.testing.assert_allclose(g0.sugeno0, sg.sugeno0(G), atol=1e-9)
        g1 = pd.read_csv(out / "grade_sugeno1.csv")
        th = pd.read_csv(out / "sugeno1_coeficientes_mamdani.csv", index_col=0).to_numpy()
        np.testing.assert_allclose(g1.sugeno1, sg.sugeno1(G, th), atol=1e-12)
        h = pd.read_csv(out / "anfis_historico_mamdani.csv")
        self.assertEqual(h.epoca.tolist(), list(range(6)))
        self.assertTrue(np.isfinite(h).all().all())
        self.assertTrue((h.posto == 12).all())
        p = json.loads((out / "anfis_premissas_mamdani.json").read_text("utf8"))
        th = pd.read_csv(out / "anfis_coeficientes_mamdani.csv", index_col=0).to_numpy()
        self.assertAlmostEqual(np.sqrt(np.mean((an.inferir(G, p, th) - MAMDANI)**2)), h.rmse.iloc[-1])


if __name__ == "__main__":
    unittest.main()
