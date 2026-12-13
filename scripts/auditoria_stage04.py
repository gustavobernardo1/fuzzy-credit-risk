"""Auditoria dirigida de D18 e D18-XGB. Sem busca e sem gravação de previsões.

Na raiz, após carregar scripts/local.ps1, usar & $python -m scripts.auditoria_stage04
Acrescentar --dobra1 para repetir somente dois reajustes externos já escolhidos.
"""
import ast
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

from src.fuzzy import executar as fuzzy
from src.stage03.protocol import sha
from src.stage04 import base
from src.stage04.executar import caderno
from src.stage04.xgb import protocolo as xgb


def exigir(ok, mensagem):
    if not ok:
        raise ValueError(mensagem)


def verificar():
    fuzzy.verificar()
    exigir(xgb.revisao() == json.loads(xgb.REGISTRO.read_text("utf8"))["revisao"], "Revisão XGB")
    for nome in ("auditoria_registro_v2", "auditoria_registro_v4"):
        registro = json.loads((base.EXP / (nome + ".json")).read_text("utf8"))
        for caminho, h in registro["sha256"].items():
            p = Path(caminho)
            if nome.endswith("v2") and caminho == "scripts/auditoria_stage04.py":
                p = base.EXP / "auditoria_v2.py.txt"
            exigir(sha(p) == h, f"Revisão divergente em {p}")
    for linha in (fuzzy.OUT / "SHA256SUMS.txt").read_text("utf8").splitlines():
        h, caminho = linha.split(maxsplit=1)
        exigir(sha(Path(caminho)) == h, f"Manifesto divergente em {caminho}")


def metricas(y, p):
    """AP por blocos e AUC por contagem de pares, sem funções de métricas."""
    _, grupo = np.unique(-p, return_inverse=True)
    pos = np.bincount(grupo, weights=y)
    neg = np.bincount(grupo, weights=1-y)
    ap = (pos @ (pos.cumsum() / (pos + neg).cumsum())) / pos.sum()
    auc = pos @ (neg.sum() - neg.cumsum() + neg/2) / (pos.sum()*neg.sum())
    vn, fp, fn, vp = np.bincount(2*y + (p >= .5), minlength=4)
    return dict(ap=ap, auc=auc, brier=np.mean((p-y)**2), accuracy=(vn+vp)/len(y),
                ba=(vp/(vp+fn) + vn/(vn+fp))/2, precision=vp/(vp+fp) if vp+fp else np.nan,
                recall=vp/(vp+fn), f1=2*vp/(2*vp+fp+fn), VN=vn, FP=fp, FN=fn, VP=vp)


def divisoes(y):
    partes, _ = xgb.conferir(y)
    externas = StratifiedKFold(5, shuffle=True, random_state=20181213)
    for (tr, va), (k, t, v, seed, cv) in zip(externas.split(np.zeros(len(y)), y), partes, strict=True):
        exigir(np.array_equal(tr, t) and np.array_equal(va, v), "Dobra externa")
        exigir(seed == 20261212 + k, "Semente")
        esperado = StratifiedKFold(3, shuffle=True, random_state=20261212 + k)
        vistos = np.zeros(len(y), dtype=int)
        for (a, b), (i, j) in zip(esperado.split(tr, y[tr]), cv, strict=True):
            exigir(np.array_equal(a, i) and np.array_equal(b, j), "Dobra interna")
            exigir(len(i) == 12800 and len(j) == 6400 and not np.intersect1d(i, j).size,
                   "Sobreposição ou tamanho")
            vistos[tr[j]] += 1
        exigir((vistos[tr] == 1).all() and (vistos[va] == 0).all(), "Cobertura interna")
    print("5 divisões externas e 15 internas conferidas")
    return partes


def construtor():
    # Reutiliza somente imports e a fábrica protegida pelo registro, sem o laço da busca.
    codigo = ["".join(c["source"]) for c in caderno(xgb.FONTE)["cells"] if c["cell_type"] == "code"]
    arvore = ast.parse("\n".join(codigo))
    arvore.body = [n for n in arvore.body if isinstance(n, (ast.Import, ast.ImportFrom))
                   or isinstance(n, ast.FunctionDef) and n.name == "construir"]
    escopo = dict(PAY=base.PAY, BILL=base.BILL, PAID=base.PAID)
    exec(compile(arvore, str(xgb.FONTE), "exec"), escopo)
    return escopo["construir"]


def conferir_dobra(d, y, parte):
    k, tr, va, seed, cv = parte
    exigir(k == 1, "Somente a primeira dobra")
    construir = construtor()
    tabela = pd.read_csv(base.OUT / "dobras_ml_com_xgb.csv", float_precision="round_trip")
    ajustes = pd.read_csv(base.OUT / "ajustes_com_xgb.csv")
    for nome, X, prof in (("XGB2", base.entradas(d), 2), ("XGB18", d[base.PAY+base.BILL+base.PAID], 4)):
        escolhas = ajustes.loc[(ajustes.modelo == nome) & (ajustes.dobra == k) & ajustes.escolhido]
        exigir(escolhas.parametro.tolist() == [str({"modelo__max_depth": prof})], "Profundidade")
        busca = construir(nome, seed, cv)
        exigir(busca.refit and busca.scoring == "neg_brier_score", "Critério")
        modelo = busca.estimator.set_params(modelo__max_depth=prof)
        modelo.fit(X.iloc[tr], y[tr])
        exigir(np.array_equal(modelo.classes_, [0, 1]), "Ordem das classes")
        if nome == "XGB18":
            enc = modelo[0].named_transformers_["estado"]
            for c, categorias in zip(base.PAY, enc.categories_, strict=True):
                exigir(np.array_equal(categorias, np.unique(X.iloc[tr][c])), "Vocabulário")
        p = modelo.predict_proba(X.iloc[va])[:, 1].astype(float)
        exigir(((p >= 0) & (p <= 1)).all(), "Probabilidades")
        linha = tabela.set_index(["modelo", "dobra"]).loc[(nome, k)]
        erros = []
        for chave, valor in metricas(y[va], p).items():
            tol = 0 if chave in xgb.MATRIZ else 1e-10
            np.testing.assert_allclose(valor, linha[chave], rtol=0, atol=tol)
            erros.append(abs(valor - linha[chave]))
        print(nome, "dobra 1, maior erro absoluto nas métricas e contagens", max(erros))


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--dobra1"]):
        raise SystemExit("Argumento inválido")
    verificar()
    d = base.development()
    y = d.Y.to_numpy()
    partes = divisoes(y)
    if sys.argv[1:]:
        conferir_dobra(d, y, partes[0])
