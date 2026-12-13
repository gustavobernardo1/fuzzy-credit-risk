import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import pandas as pd
from src.data import split, acquire
from src.data.notebook_inventory import RAIZ, ler_notebook, formatar_inventario, RELATORIO, DIRETORIO_ORIGINAL
from src.exploratory.stage01 import diagnostic, SKIP, rates


class Inventory(unittest.TestCase):
    def test_inventory_is_current(self):
        path,b,nb = ler_notebook(RAIZ)
        text = formatar_inventario(path,b,nb)
        self.assertEqual(text, RELATORIO.read_text(encoding="utf8"))
        self.assertEqual(text.count("## Célula "),60)
        self.assertEqual(text.count("**Saída "),31)
        self.assertEqual(text.count("PNG de **"),8)
        self.assertIn("0.9803027167954068",text)
        self.assertIn("por classe real",text)

    def test_modified_notebook_refused(self):
        with tempfile.TemporaryDirectory(dir=".cache/tmp") as tmp:
            root = Path(tmp)
            (root/DIRETORIO_ORIGINAL).mkdir(parents=True)
            (root/DIRETORIO_ORIGINAL/"fake.ipynb").write_bytes(b"{}")
            with self.assertRaisesRegex(ValueError,"SHA-256"):
                ler_notebook(root)

    def test_source_integrity(self):
        files=json.loads(acquire.MANIFEST.read_text())
        self.assertEqual(len(files),5)
        for path,record in files.items():
            self.assertEqual(acquire.sha(Path(path)),record["sha256"])
            acquire.verify_blob(Path(path),record["blob"])
        train,test=[files[f"data/raw/acquisition_{s}.csv"] for s in ("train","test")]
        self.assertEqual(set(train["columns"])-set(test["columns"]),{"target_default","target_fraud"})
        self.assertEqual((train["rows"],test["rows"]),(45000,19592))


class Reserve(unittest.TestCase):
    def test_split(self):
        # Somente elegibilidade e disjunção. Nenhuma métrica de teste.
        d = pd.read_csv(split.RAW, low_memory=False)
        a,b = split.partition(d)
        lock=json.loads(split.LOCK.read_text())
        self.assertFalse(set(a)&set(b))
        self.assertEqual(set(a)|set(b),set(d.target_default.dropna().index))
        self.assertEqual(split.fingerprint(a),lock["dev"])
        self.assertEqual(split.fingerprint(b),lock["holdout"])
        self.assertEqual(d.loc[a,"ids"].tolist(),split.development().ids.tolist())

    def test_invalid_index(self):
        with patch.object(split,"INDEX",split.LOCK),self.assertRaises(ValueError):
            split.development()

    def test_repeated_ids(self):
        with self.assertRaisesRegex(ValueError,"IDs"):
            split.partition(pd.DataFrame(dict(ids=[1,1])))

    def test_corrupt_blob(self):
        with self.assertRaises(ValueError):
            acquire.verify_blob(split.LOCK,"invalid")


class Exploration(unittest.TestCase):
    def test_no_target_in_folds(self):
        f=pd.read_csv("results/tables/folds.csv")
        self.assertFalse(SKIP.intersection(f.variable))
        self.assertTrue((f.groupby("variable").size()==5).all())
        for c in ["auc","ap"]:
            self.assertTrue(f[c].between(0,1).all())

    def test_unknown_levels_use_prior(self):
        out=diagnostic(pd.Series([f"key{i}" for i in range(100)]),pd.Series([0,1]*50))
        self.assertTrue(all(f["auc"]==0.5 and f["ap"]==0.5 for f in out))

    def test_rates_include_missing(self):
        tab=rates(pd.Series([None,"a","a"]),pd.Series([1,0,1]),"toy")
        self.assertEqual(tab["size"].sum(),3)
        self.assertTrue((tab.low<=tab["mean"]).all() and (tab.high>=tab["mean"]).all())

    def test_dictionary_complete(self):
        columns=json.loads(acquire.MANIFEST.read_text())[split.RAW.as_posix()]["columns"]
        cards=Path("DATA_DICTIONARY.md").read_text("utf8")
        matrix=Path("docs/FUZZY_CANDIDATES.md").read_text("utf8")
        for c in columns:
            self.assertEqual(cards.count(f"## {c}\n"),1)
            self.assertEqual(matrix.count(f"| {c} |"),1)

    def test_results_consistent(self):
        m=json.loads(Path("results/metrics/stage01.json").read_text())
        self.assertEqual((m["n"],m["positive"]),(33392,5329))
        self.assertEqual(m["score1_per_score2_max"],1)
        self.assertEqual(m["invalid_clock"],2333)
        self.assertEqual(m["all_issues_equal"],24048)
        self.assertEqual(m["loan_missing_disagree"],0)
