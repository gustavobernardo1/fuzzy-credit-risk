"""Verificações portáteis da aula. Não abre o notebook de terceiros."""
import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
from src.stage04 import base
from src.stage04.executar import caderno


def tabela(nome):
    return pd.read_csv(base.OUT / (nome+".csv"))


class Aula(unittest.TestCase):
    def test_integridade_e_filtro(self):
        base.verificar()
        original = pd.read_csv

        def conferir(buf):
            self.assertEqual(len(buf.getvalue().splitlines()),24001)
            return original(buf)

        with patch.object(pd,"read_csv",side_effect=conferir):
            d = base.development()
        self.assertNotIn("ID",d)
        self.assertEqual((d.shape,d.Y.sum()),((24000,24),5309))
        self.assertEqual(list(d[base.PAY+base.BILL+base.PAID]),list(d)[5:-1])

    def test_hash(self):
        with patch("src.stage03.protocol.sha",return_value="incorreto"):
            with self.assertRaises(ValueError):
                base.development()

    def test_dobras(self):
        y = base.development().Y.values
        vezes = np.zeros(len(y))
        for k,tr,va in base.dobras(y):
            self.assertFalse(set(tr)&set(va))
            self.assertEqual((len(tr),len(va)),(19200,4800))
            vezes[va]+=1
        self.assertTrue((vezes==1).all())

    def test_entradas(self):
        x = pd.DataFrame([[s,-2,-1,0,1,3] for s in [-2,-1,0,1,8]],columns=base.PAY)
        rs = base.entradas(x)
        self.assertEqual(rs.S.tolist(),[0,0,0,1,8])
        self.assertTrue((rs.R==2).all())

    def test_grade_independente(self):
        g = tabela("grade")
        self.assertEqual((len(g),g.alerta.nunique()),(60,8))
        for r,s,alerta in g.itertuples(index=False,name=None):
            u,v = min(r/4,1),min(s/2,1)
            h = np.array([min(1-u,1-v),min(u,1-v),max(min(1-u,v),min(u,v))])
            a = h*(2-h)
            self.assertAlmostEqual(alerta,a@[1,3,5]/a.sum(),places=9)
        m = g.pivot(index="R",columns="S",values="alerta").values
        self.assertAlmostEqual(m[1,1],3)
        self.assertAlmostEqual(m[3,0],26/11)
        for eixo in (0,1):
            self.assertTrue((np.diff(m,axis=eixo)>=0).all())

    def test_avaliacoes(self):
        df = tabela("dobras_ml")
        self.assertEqual(len(df),15)
        self.assertTrue((df[["VN","FP","FN","VP"]].sum(axis=1)==4800).all())
        np.testing.assert_allclose(df.recall,df.VP/(df.VP+df.FN))
        np.testing.assert_allclose(df.precision,df.VP/(df.VP+df.FP))
        np.testing.assert_allclose(df.ba,(df.recall+df.VN/(df.VN+df.FP))/2)
        np.testing.assert_allclose(df.f1,2*df.VP/(2*df.VP+df.FN+df.FP))
        for _,g in df.groupby("modelo"):
            self.assertEqual(g.VP.sum()+g.FN.sum(),5309)
        for _,grupo in tabela("ajustes").groupby(["modelo","dobra"]):
            self.assertEqual(len(grupo),2)
            self.assertEqual(grupo.escolhido.sum(),1)
            self.assertTrue(grupo.loc[grupo.brier_interno.idxmin(),"escolhido"])

    def test_pares(self):
        pares = tabela("pares")
        rf = tabela("dobras_ml").query("modelo=='RF2'")
        self.assertEqual(pares.dobra.tolist(),rf.dobra.tolist())
        for nome in ["ap","auc"]:
            np.testing.assert_allclose(rf[nome],pares[nome+"_RF2"])
            np.testing.assert_allclose(pares[nome+"_M"]-pares[nome+"_RF2"],pares["delta_"+nome])
            self.assertTrue((pares["delta_"+nome]<0).all())

    def test_dicionario_e_agregados(self):
        self.assertEqual(len(tabela("dicionario")),25)
        self.assertEqual(len(tabela("matriz")),30)
        for _,g in tabela("taxas").groupby("variavel"):
            self.assertEqual((g.n.sum(),g.eventos.sum()),(24000,5309))
        self.assertTrue((tabela("frequencias").groupby("variavel").n.sum()==24000).all())

    def test_notebooks(self):
        fontes = sorted(Path("src/stage04").glob("*.txt"))
        self.assertEqual(len(fontes),3)
        for fonte in fontes:
            nb = json.loads((Path("notebooks/stage04")/fonte.with_suffix(".ipynb").name).read_text("utf8"))
            self.assertEqual(nb["nbformat"],4)
            n = 0
            for c,original in zip(nb["cells"],caderno(fonte)["cells"],strict=True):
                self.assertEqual(c["source"],original["source"])
                self.assertEqual(c["cell_type"],original["cell_type"])
                if c["cell_type"]=="code":
                    n+=1
                    self.assertEqual(c["execution_count"],n)
                    self.assertFalse(any(o["output_type"]=="error" for o in c["outputs"]))
            self.assertTrue(any("image/png" in o.get("data",{}) for c in nb["cells"] for o in c.get("outputs",[])))

    def test_fontes_e_links(self):
        fontes = tabela("fontes")
        bib = (base.OUT/"referencias.bib").read_text("utf8")
        self.assertEqual(set(fontes.chave),set(re.findall(r"@misc\{([^,]+),",bib)))
        self.assertTrue(set(fontes.chave)<=set(tabela("evidencias").fonte))
        self.assertTrue(fontes.chave.is_unique)
        for doc in Path("docs/stage04").glob("*.md"):
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)",doc.read_text("utf8")):
                if not target.startswith(("https://","http://","#")):
                    self.assertTrue((doc.parent/target.split("#")[0]).exists(),(doc,target))
