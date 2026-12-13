"""Conferências de D18 sem repetir o ajuste."""
import json
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

from src.stage04 import base
from src.stage04.executar import caderno
from src.stage04.xgb import protocolo as xgb


def ler(nome):
    return pd.read_csv(base.OUT / (nome + "_com_xgb.csv"), float_precision="round_trip")


class ComplementoXGB(unittest.TestCase):
    def test_divisoes_e_reuso(self):
        y = base.development().Y.to_numpy()
        partes, antigo = xgb.conferir(y)
        self.assertEqual(len(partes), 5)
        df = ler("dobras_ml")
        pd.testing.assert_frame_equal(df.iloc[:15][antigo.columns], antigo)
        for k, tr, va, seed, cv in partes:
            self.assertEqual(seed, 20261212+k)
            esperado = StratifiedKFold(3, shuffle=True, random_state=seed)
            for (t, v), (a, b) in zip(cv, esperado.split(tr, y[tr]), strict=True):
                np.testing.assert_array_equal(t, a)
                np.testing.assert_array_equal(v, b)
            grupo = df[df.dobra == k]
            self.assertEqual(sorted(grupo.modelo), ["Log18","RF18","RF2","XGB18","XGB2"])
            self.assertTrue((grupo.FN + grupo.VP == y[va].sum()).all())

    def test_selecao(self):
        df = ler("ajustes")
        self.assertEqual(len(df), 50)
        for _, g in df.groupby(["modelo", "dobra"]):
            self.assertEqual(len(g), 2)
            self.assertEqual(g.escolhido.sum(), 1)
            self.assertTrue(g.loc[g.brier_interno.idxmin(), "escolhido"])

    def test_metricas(self):
        df = ler("dobras_ml")
        self.assertEqual(len(df), 25)
        self.assertTrue(df[xgb.METRICAS].apply(lambda s: s.between(0,1)).all().all())
        self.assertTrue((df[xgb.MATRIZ].sum(axis=1) == 4800).all())
        np.testing.assert_allclose(df.accuracy, (df.VN+df.VP)/4800)
        np.testing.assert_allclose(df.precision, df.VP/(df.VP+df.FP))
        np.testing.assert_allclose(df.recall, df.VP/(df.VP+df.FN))
        np.testing.assert_allclose(df.ba, (df.recall+df.VN/(df.VN+df.FP))/2)
        np.testing.assert_allclose(df.f1, 2*df.VP/(2*df.VP+df.FP+df.FN))
        pd.testing.assert_frame_equal(xgb.consolidar(df), ler("resumo_ml").set_index("modelo"))

    def test_caderno(self):
        path = Path("notebooks/stage04") / xgb.FONTE.with_suffix(".ipynb").name
        cells = json.loads(path.read_text("utf8"))["cells"]
        n = 0
        for cell, fonte in zip(cells, caderno(xgb.FONTE)["cells"], strict=True):
            self.assertEqual(cell["source"], fonte["source"])
            if cell["cell_type"] == "code":
                n += 1
                self.assertEqual(cell["execution_count"], n)
                self.assertFalse(any(o["output_type"] == "error" for o in cell["outputs"]))
        self.assertEqual(sum("image/png" in o.get("data", {}) for c in cells
                             for o in c.get("outputs", [])), 2)
