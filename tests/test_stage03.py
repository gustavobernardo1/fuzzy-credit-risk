"""Testes da experiência UCI 350, incluindo equivalências e contraprovas."""
import itertools
import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score

from src.stage03 import protocol, models, metrics, c2, c3
from src.stage03.replay import inventory

ROOT = protocol.OUT


def table(path):
    return pd.read_csv(ROOT / (path + ".csv"))


class Reserva(unittest.TestCase):
    def test_registros_e_coorte(self):
        for c in ["c1", "c2", "c3", "c3b"]:
            self.assertEqual(len(protocol.verify(c)), 64)
        x, y = protocol.development()
        self.assertEqual((x.shape, len(y), y.sum()), ((24000, 18), 24000, 5309))
        self.assertEqual(protocol.FIELDS, [f"X{i}" for i in range(6, 24)] + ["Y"])

    def test_hash_obrigatorio(self):
        with patch.object(protocol, "sha", return_value="falso"), self.assertRaisesRegex(ValueError, "SHA"):
            protocol.development()

    def test_parser_sem_reserva(self):
        original = pd.read_csv

        def check(buf, **kwargs):
            self.assertEqual(len(buf.getvalue().splitlines()), 24001)
            self.assertEqual(kwargs["usecols"], protocol.FIELDS)
            return original(buf, **kwargs)
        with patch.object(protocol.pd, "read_csv", side_effect=check):
            protocol.development()

    def test_dobras_comuns(self):
        _, y = protocol.development()
        locks = table("c1/divisoes").set_index(["seed", "dobra"])
        seen = np.zeros(len(y), dtype=int)
        for seed, k, tr, va in protocol.partitions(y):
            self.assertFalse(np.intersect1d(tr, va).size)
            self.assertEqual(len(tr) + len(va), len(y))
            self.assertEqual(protocol.fingerprint(va), locks.loc[(seed, k), "validacao"])
            self.assertEqual(protocol.fingerprint(tr), locks.loc[(seed, k), "treino"])
            seen[va] += 1
            if k == 5:
                self.assertTrue(np.all(seen == 1))
                seen[:] = 0


class Algebra(unittest.TestCase):
    def test_particao_e_spline(self):
        z = np.linspace(-1, 7, 1201)
        mu = models.partition(z, [0, 2, 5], "fuzzy")
        self.assertTrue(np.all(mu >= 0))
        np.testing.assert_allclose(mu.sum(1), 1)
        np.testing.assert_allclose(mu @ [0, 2, 5], np.clip(z, 0, 5), atol=1e-14)
        np.testing.assert_allclose(mu, models.partition(z, [0, 2, 5], "spline"), atol=1e-14)
        with self.assertRaises(ValueError):
            models.partition(z, [0, 0, 1], "fuzzy")

    def test_empate(self):
        r = np.arange(6)
        e, d = [c2.recurrence(r, a).argmax(1) for a in ("EE", "DE")]
        self.assertEqual(e.tolist(), [0, 0, 1, 1, 2, 2])
        self.assertEqual(np.flatnonzero(e != d).tolist(), [1])

    def test_zero_separado_e_treino_local(self):
        x = np.zeros((200, 18))
        x[:, 12] = np.arange(len(x))
        x[:, 0:6] = -2
        f = models.Features(x[:150])
        expected = np.quantile(np.log1p(np.arange(1, 150)), [.1, .5, .9])
        x[150:, 12] = 1e9
        f.design(x[150:], "fuzzy")
        np.testing.assert_allclose(f.knots, expected)
        v = models.magnitudes(np.array([0., 1., 1e8]), f.knots, "fuzzy")
        np.testing.assert_allclose(v, np.eye(4)[[0, 1, 3]])
        self.assertTrue(np.all(models.summaries(x)[1] == 0))

    def test_regras_sinteticas(self):
        rng = np.random.default_rng(43)
        x = rng.integers(0, 300, size=(512, 18)).astype(float)
        x[:, :6] = rng.integers(-2, 5, size=(512, 6))
        x[:40, 12:] = 0
        feat = models.Features(x)
        a = feat.design(x, "sugeno")
        np.testing.assert_allclose(a, feat.design(x, "tensor"), atol=1e-14)
        m = models.fit(a, rng.integers(2, size=len(x)), "sugeno", 5)
        p, w = models.sugeno(m, feat, x)
        np.testing.assert_allclose(w.sum(1), 1.)
        np.testing.assert_allclose(p, m.predict_proba(a)[:, 1], atol=1e-13)
        np.testing.assert_allclose(c3.design(feat, x, "SR"), c3.design(feat, x, "SR_spline"), atol=1e-14)
        self.assertLessEqual((w > 0).sum(1).max(), 4)

    def test_media_ap_por_permutacao(self):
        y = np.array([1, 0, 0, 1, 0, 1])
        p = np.array([.9, .9, .4, .4, .4, .1])
        truth = []
        for a, b in itertools.product(itertools.permutations(range(2)), itertools.permutations(range(2, 5))):
            truth.append(average_precision_score(y[list(a+b+(5,))], -np.arange(6)))
        self.assertAlmostEqual(c2.ap_uniform(y, p)[0], np.mean(truth), places=14)
        self.assertNotAlmostEqual(np.mean(truth), average_precision_score(y, p))

    def test_bootstrap_com_empates(self):
        y = np.array([0, 1, 1, 0, 1, 0])
        p = np.array([.8, .8, .5, .3, .1, .1])
        w = np.array([[2, 1, 0, 1, 1, 1], [0, 0, 2, 3, 1, 0], [1, 1, 1, 1, 1, 1]])
        expect = [average_precision_score(np.repeat(y, k), np.repeat(p, k)) for k in w]
        np.testing.assert_allclose(metrics.weighted_ap(y, p, w), expect)


class Entregas(unittest.TestCase):
    def test_resultados_pareados(self):
        for cycle, count in [("c1", 17), ("c2", 10), ("c3b", 6)]:
            raw = table(cycle+"/dobras")
            self.assertEqual(len(raw), 15*count)
            self.assertFalse(raw.duplicated(["seed", "dobra", "modelo"]).any())
            avg = raw.groupby("modelo")[metrics.METRICS].mean()
            summary = table(cycle+"/resumo").set_index("modelo").sort_index()
            np.testing.assert_allclose(avg, summary, atol=2e-11, equal_nan=True)
            for v in table(cycle+"/contrastes").itertuples():
                self.assertAlmostEqual(avg.loc[v.a, v.metrica]-avg.loc[v.b, v.metrica], v.delta, 10)
                self.assertEqual((v.replicas, v.degeneradas), (1000, 0))
                self.assertLess(v.inf, v.sup)

    def test_diagnosticos(self):
        d = table("c1/diagnosticos")
        self.assertTrue((d.nulas == 0).all())
        self.assertLess(d.filter(regex="^erro_").values.max(), 1e-6)
        e = table("c3b/equivalencia")
        self.assertLess(e.erro_spline.max(), 1e-6)
        self.assertLess(e.erro_base.max(), 1e-12)
        self.assertLess(e.grad_newton.max(), 1e-8)
        np.testing.assert_allclose(table("c1/regras").groupby(["seed","dobra"]).massa.sum(), 4800)
        for cycle in ["c1", "c3b"]:
            self.assertTrue((table(cycle+"/calibracao").groupby("modelo").n.sum() == 24000).all())

    def test_decomposicao(self):
        agg = table("c2/por_R").groupby("modelo")
        self.assertTrue((agg.n.sum() == 24000).all())
        np.testing.assert_allclose(agg.contrib_brier.sum(), table("c2/resumo").set_index("modelo").sort_index().brier)
        self.assertEqual(table("c2/divisoes_agrupadas").n_grupos.sum(), 24000-854)

    def test_reproducao(self):
        path = ROOT/"reproducao.json"
        if path.is_file():
            self.assertEqual(inventory(ROOT), json.loads(path.read_text("utf8"))["sha256"])

    def test_links_e_bibliografia(self):
        root = Path("docs/stage03")
        for path in root.glob("*.md"):
            for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", path.read_text("utf8")):
                if not target.startswith(("https://", "http://", "#")):
                    self.assertTrue((path.parent / target.split("#")[0]).exists(), target)
        ids = re.findall(r"^@\w+\{(\w+),", (root/"referencias.bib").read_text("utf8"), re.M)
        self.assertEqual(len(set(ids)), 10)
        for key in ids:
            self.assertIn("## "+key+" ", (root/"fontes.md").read_text("utf8"))
