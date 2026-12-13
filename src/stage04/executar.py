"""Materializa e executa apenas os três notebooks de Python puro, em ordem."""
import base64
import contextlib
import io
import json
import re
from pathlib import Path

from .base import verificar
from .comum import INICIO


def caderno(path):
    partes = re.split(r"^# %% (md|inicio|code)\n",path.read_text("utf8"),flags=re.M)
    cells = []
    for i,(modo,fonte) in enumerate(zip(partes[1::2],partes[2::2])):
        tipo = "markdown" if modo=="md" else "code"
        if modo=="inicio":
            fonte = INICIO
        cell = dict(cell_type=tipo,metadata={},id=f"etapa04-{i:02d}",source=fonte.strip().splitlines(True))
        if tipo=="code":
            cell.update(outputs=[],execution_count=None)
        cells.append(cell)
    kernel = dict(name="python3",language="python",display_name="Python 3")
    return dict(nbformat=4,nbformat_minor=5,metadata=dict(kernelspec=kernel),cells=cells)


def rodar(path):
    destino = Path("notebooks/stage04")/path.with_suffix(".ipynb").name
    nb = caderno(path)
    if destino.exists():
        antigo = json.loads(destino.read_text("utf8"))
        if [c["source"] for c in antigo["cells"]] != [c["source"] for c in nb["cells"]]:
            raise ValueError(f"Preserve a edição manual de {destino} antes de regenerar")
    destino.parent.mkdir(parents=True,exist_ok=True)
    if not destino.exists():
        destino.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+"\n","utf8",newline="\n")
    nb = json.loads(destino.read_text("utf8"))
    escopo = {"__name__":"__main__"}
    contador = 0
    for cell in nb["cells"]:
        if cell["cell_type"]!="code":
            continue
        out = []
        def imagem(p):
            out.append(dict(output_type="display_data",metadata={},
                            data={"image/png":base64.b64encode(p.read_bytes()).decode()}))
        escopo["_png"] = imagem
        contador += 1
        with contextlib.redirect_stdout(io.StringIO()) as stream:
            exec(compile("".join(cell["source"]),f"{destino}#{contador}","exec"),escopo)
        if stream.getvalue():
            out.insert(0,dict(output_type="stream",name="stdout",text=stream.getvalue().splitlines(True)))
        cell.update(outputs=out,execution_count=contador)
    destino.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+"\n","utf8",newline="\n")
    print(destino,contador,"células executadas",flush=True)


if __name__=="__main__":
    verificar()
    for nome in ("01_analise_exploratoria","02_machine_learning_convencional","03_inferencia_fuzzy_introdutoria"):
        rodar(Path("src/stage04")/(nome+".txt"))
