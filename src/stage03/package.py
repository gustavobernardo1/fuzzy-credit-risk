"""Monta uma entrega local por lista positiva e verifica todos os bytes e links."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

from .protocol import EXP, OUT, SRC, META, verify, sha
from .replay import inventory
from .report import DOC, build

TARGET = Path("RESULTADOS_CIENTIFICOS_ETAPA_03.zip")


def diary():
    log = Path("RESEARCH_LOG.md")
    if log.exists():
        header = "## 12/12/2026 • Etapa 3 • São Paulo"
        body = log.read_text("utf8").split(header, 1)[1].split("\n## ", 1)[0].strip()
        body = re.sub(r"\]\((results/|docs/|DECISIONS.md)", r"](../../\1", body)
        (DOC/"diario.md").write_text("# Diário científico • etapa 3\n\n"+header+"\n\n"+body+"\n",
                                      encoding="utf8", newline="\n")


def members():
    files = [Path(p) for p in ("DECISIONS.md", "requirements.txt", "scripts/local.ps1",
                               "scripts/stage03.ps1", "tests/test_stage03.py")]
    files += [META / f"stage02_{n}.json" for n in ("sources", "splits")]
    files += [DOC / n for n in ("RELATORIO.md", "RELATORIO.html", "REPRODUCAO.md", "diario.md",
                               "hipoteses.md", "evidencias.md", "matematica.md", "fontes.md", "referencias.bib")]
    files += [SRC / f"{n}.py" for n in ("protocol", "models", "metrics", "c1", "c2", "c3",
                                        "c3b", "figures", "report", "replay", "package")]
    files += [EXP / (c+s) for c in ("c1", "c2", "c3", "c3b") for s in (".json", ".lock.json")]
    hashes = json.loads((OUT/"reproducao.json").read_text("utf8"))["sha256"]
    if len(hashes) != 33 or hashes != inventory(OUT):
        raise ValueError("Tabelas sem reprodução verificada")
    files += [OUT / p for p in hashes]
    files += [OUT / "reproducao.json", OUT / "c1/tempos.csv"]
    files += [OUT / "figuras" / (s+".png") for s in ("contrastes", "calibracao", "recorrencia")]
    return sorted(files, key=lambda p: p.as_posix())


def package():
    for c in ("c1", "c2", "c3", "c3b"):
        verify(c)
    build()
    diary()
    files = members()
    included = {p.resolve() for p in files}
    for f in files:
        if f.suffix in (".md", ".html"):
            pattern = r'!?\[[^\]]*\]\(([^)]+)\)' if f.suffix == ".md" else r'href="([^"]+)"'
            for target in re.findall(pattern, f.read_text("utf8")):
                if not target.startswith(("https://", "http://", "#")):
                    if (f.parent/target.split("#")[0]).resolve() not in included:
                        raise ValueError(f"Link externo ao pacote em {f}: {target}")
    manifest = {p.as_posix(): sha(p) for p in files}
    scratch = Path(".cache/tmp") / ("etapa03-"+datetime.now().strftime("%Y%m%d%H%M%S%f")+".zip")
    with ZipFile(scratch, "x", ZIP_DEFLATED, compresslevel=9) as z:
        for f in files:
            z.write(f, arcname=f.as_posix())
        z.writestr("SHA256SUMS.txt", "".join(f"{v}  {k}\n" for k,v in manifest.items()))
    with ZipFile(scratch) as z:
        if z.testzip() or len(z.namelist()) != len(manifest)+1:
            raise ValueError("ZIP inválido")
        for file, expected in manifest.items():
            if hashlib.sha256(z.read(file)).hexdigest() != expected:
                raise ValueError(file)
    scratch.replace(TARGET)
    print(TARGET, len(manifest)+1, "itens", TARGET.stat().st_size, "bytes", sha(TARGET))


if __name__ == "__main__":
    package()
