"""Repete as três execuções em D: e confronta todas as tabelas deterministas."""
import json
import tempfile
import warnings
from datetime import datetime
from pathlib import Path

from sklearn.exceptions import ConvergenceWarning
from threadpoolctl import threadpool_limits

from . import c1, c2, c3b
from .protocol import OUT, sha


def inventory(root):
    return {p.relative_to(root).as_posix(): sha(p)
            for cycle in ("c1", "c2", "c3b") for p in sorted((root / cycle).glob("*"))
            if p.is_file() and p.name != "tempos.csv"}


def replay():
    before = inventory(OUT)
    with tempfile.TemporaryDirectory(dir=".cache/tmp") as scratch:
        target = Path(scratch)
        for module in (c1, c2, c3b):
            try:
                module.OUT = target
                module.run()
            finally:
                module.OUT = OUT
        after = inventory(target)
        if before != after:
            raise ValueError([k for k in before.keys() | after.keys() if before.get(k) != after.get(k)])
        stamp = dict(data=datetime.now().astimezone().isoformat(), arquivos_iguais=len(before),
                     excluido="c1/tempos.csv", sha256=before)
        (OUT / "reproducao.json").write_text(json.dumps(stamp, indent=2)+"\n", encoding="utf8", newline="\n")
        print(len(before), "arquivos idênticos por SHA-256.")


if __name__ == "__main__":
    warnings.simplefilter("error", ConvergenceWarning)
    with threadpool_limits(limits=1):
        replay()
