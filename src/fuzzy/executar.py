"""Registro prévio e execução dos cadernos 04-06, sem tocar nos cadernos 01-03.

    python -m src.fuzzy.executar registrar   # uma única vez, antes da primeira execução
    python -m src.fuzzy.executar             # verifica e executa os três cadernos
"""
import json
import sys
from datetime import datetime
from pathlib import Path

import matplotlib

from src.stage03.protocol import sha, versions
from src.stage04 import base

EXP = Path("experiments/stage04")
PLANO = EXP / "complemento_plano.json"
REGISTRO = EXP / "complemento_registro.json"
OUT = Path("results/stage04_complemento")
OUT.mkdir(parents=True, exist_ok=True)
CADERNOS = ["04_sugeno_ordem_zero", "05_sugeno_primeira_ordem", "06_anfis_introdutorio"]


def revisao():
    arquivos = [PLANO, EXP / "registro.json", Path("results/stage04/grade.csv"),
                Path("notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb"),
                Path("tests/test_fuzzy.py")]
    arquivos += sorted(Path("src/fuzzy").glob("*.py")) + sorted(Path("src/fuzzy").glob("*.txt"))
    return dict(sha256={p.as_posix(): sha(p) for p in arquivos},
                ambiente=dict(versions(), matplotlib=matplotlib.__version__))


def verificar():
    base.verificar()     # registro original da Etapa 4, inalterado
    registro = json.loads(REGISTRO.read_text("utf8"))
    if revisao() != registro["revisao"]:
        raise ValueError("Revisão divergente do registro do complemento. Registre outra experiência.")


def registrar():
    base.verificar()
    plano = json.loads(PLANO.read_text("utf8"))
    if sha(Path("results/stage04/grade.csv")) != plano["grade_sha256"]:
        raise ValueError("Grade Mamdani divergente do plano")
    with REGISTRO.open("x", encoding="utf8", newline="\n") as f:
        json.dump(dict(instante=datetime.now().astimezone().isoformat(),
                       git_base=plano["git_base"],
                       revisao=revisao()), f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["registrar"]:
        registrar()
    else:
        from src.stage04.executar import rodar     # mesmo executor de Python puro dos cadernos 01-03
        verificar()
        for nome in CADERNOS:
            rodar(Path("src/fuzzy") / (nome + ".txt"))
