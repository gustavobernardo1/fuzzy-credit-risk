"""Testes de integridade, isolamento de reservas e consistência documental da Etapa 2."""
import json
import re
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from src.dataset_selection.acquire_finalists import MANIFEST, sha256_file
from src.dataset_selection.audit_finalists import INTERIM_DIR, SPLIT_LOCK, fingerprint_indices
from src.dataset_selection.build_comparison import CRITERIA, WEIGHT_PROFILES

DOCS_STAGE02 = [
    Path("docs/DATASET_SELECTION_STUDY.md"),
    Path("docs/DATASET_COMPARISON_MATRIX.md"),
    Path("docs/FUZZY_SEMANTIC_POTENTIAL.md"),
    Path("docs/LITERATURE_REVIEW_PRELIMINARY.md"),
    Path("docs/DATASET_FINALISTS_AUDIT.md"),
    Path("docs/DATASET_SELECTION_RECOMMENDATION.md"),
]


class Stage02Integrity(unittest.TestCase):
    def test_sources_manifest_hashes(self):
        self.assertTrue(MANIFEST.exists(), "Manifesto stage02_sources.json ausente")
        data = json.loads(MANIFEST.read_text("utf-8"))
        self.assertIn("uci_default_credit_card", data["datasets"])
        self.assertIn("uci_south_german_credit", data["datasets"])
        self.assertIn("fico_heloc", data["access_impediments"])

        for ds in data["datasets"].values():
            for finfo in ds["files"].values():
                p = Path(finfo["path"])
                self.assertTrue(p.exists(), f"Arquivo ausente: {p}")
                self.assertEqual(sha256_file(p), finfo["sha256"], f"SHA-256 divergente: {p}")
                for ext in finfo.get("extracted", {}).values():
                    ep = Path(ext["path"])
                    self.assertTrue(ep.exists(), f"Extraído ausente: {ep}")
                    self.assertEqual(sha256_file(ep), ext["sha256"], f"SHA-256 extraído divergente: {ep}")

    def test_splits_frozen_and_disjoint(self):
        self.assertTrue(SPLIT_LOCK.exists(), "stage02_splits.json ausente")
        splits = json.loads(SPLIT_LOCK.read_text("utf-8"))

        for key, expected_total in [("uci_default_credit_card", 30000), ("uci_south_german_credit", 1000)]:
            meta = splits[key]
            self.assertEqual(meta["n_total"], expected_total)
            self.assertEqual(meta["n_dev"] + meta["n_holdout"], expected_total)
            dev_file = INTERIM_DIR / f"{key}_dev.txt"
            self.assertTrue(dev_file.exists())
            self.assertEqual(sha256_file(dev_file), meta["dev_indices_sha256"])

            dev_idx = [int(x) for x in dev_file.read_text("utf-8").splitlines() if x.strip()]
            self.assertEqual(len(dev_idx), meta["n_dev"])
            self.assertEqual(len(set(dev_idx)), meta["n_dev"])
            hold_idx = sorted(set(range(expected_total)) - set(dev_idx))
            self.assertEqual(len(hold_idx), meta["n_holdout"])
            self.assertEqual(fingerprint_indices(hold_idx), meta["holdout_indices_sha256"])

    def test_comparison_and_sensitivity_outputs(self):
        comp = pd.read_csv("results/dataset_selection/comparison.csv")
        sens = pd.read_csv("results/dataset_selection/sensitivity_analysis.csv")
        vc = pd.read_csv("results/dataset_selection/variable_candidates.csv")

        self.assertEqual(len(comp), 14)
        self.assertEqual(len(sens), 14)
        self.assertGreaterEqual(len(vc), 25)
        for c in CRITERIA:
            self.assertTrue(comp[c].between(0.0, 5.0).all(), f"Fora da escala 0-5 em {c}")

        for pname, wmap in WEIGHT_PROFILES.items():
            self.assertTrue(np.isclose(sum(wmap.values()), 1.0, atol=1e-9))
            scol = f"score_{pname}"
            self.assertTrue(comp[scol].notna().all())

    def test_stage02_docs_and_relative_links(self):
        link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
        for doc in DOCS_STAGE02:
            self.assertTrue(doc.exists(), f"Documento ausente: {doc}")
            text = doc.read_text("utf-8")
            self.assertGreater(len(text), 1500, f"Documento muito curto: {doc}")
            for target in link_re.findall(text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                clean = target.split("#")[0]
                resolved = (doc.parent / clean).resolve()
                self.assertTrue(resolved.exists(), f"Link quebrado em {doc}: {target} -> {resolved}")


if __name__ == "__main__":
    unittest.main()
