"""Gera os pacotes MATERIAL_COLEGA_FUZZY.zip e MATERIAL_ESTUDO_E_REUNIAO.zip com conferência de links e SHA-256."""
import hashlib
import posixpath
import re
import zipfile
from pathlib import Path

BASE_FIXOS = """
requirements.txt
scripts/local.ps1
scripts/stage04.ps1
scripts/stage04_fontes.py
scripts/stage04_tabelas.py
tests/test_stage04.py
tests/test_fuzzy.py
tests/test_auditoria_stage04.py
data/metadata/semantics.psv
data/metadata/sources.json
data/metadata/stage02_splits.json
data/metadata/stage02_sources.json
data/interim/stage02_candidates/uci_default_credit_card_dev.txt
experiments/stage03/c1.json
experiments/stage03/c2.json
experiments/stage03/c3.json
experiments/stage03/c3.lock.json
experiments/stage03/c3b.json
experiments/stage04/plano.json
experiments/stage04/registro.json
experiments/stage04/complemento_plano.json
experiments/stage04/complemento_registro.json
docs/stage03/hipoteses.md
docs/stage03/referencias.bib
src/stage03/protocol.py
src/stage03/c3.py
results/stage03/c1/divisoes.csv
results/stage03/c1/resumo.csv
results/stage03/c2/por_R.csv
results/stage03/c3b/contrastes.csv
results/literature/sources_registry.csv
results/dataset_selection/comparison.csv
results/dataset_selection/uci350_consistency_checks.csv
results/tables/profile.csv
results/tables/correlations.csv
results/tables/folds.csv
""".split()

DOCS_COLEGA = [
    "docs/stage04/01_AUDITORIA_NUBANK.md",
    "docs/stage04/02_JUSTIFICATIVA_BASE_UCI.md",
    "docs/stage04/03_ANALISE_DAS_VARIAVEIS.md",
    "docs/stage04/04_FUNDAMENTOS_FUZZY.md",
    "docs/stage04/05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md",
    "docs/stage04/07_MODELO_FUZZY_INICIAL.md",
    "docs/stage04/08_REVISAO_BIBLIOGRAFICA.md",
    "docs/stage04/11_INTRODUCAO_SISTEMAS_FUZZY.md",
    "docs/stage04/11_SISTEMAS_DE_INFERENCIA_FUZZY.md",
    "docs/stage04/MATRIZ_VARIAVEIS_EM_BRANCO.md",
    "docs/stage04/OFICINA.html",
    "docs/stage04/OFICINA_SISTEMAS_FUZZY.html",
]

PADROES_COLEGA = [
    "src/stage04/*.txt",
    "src/stage04/*.py",
    "src/fuzzy/*.txt",
    "src/fuzzy/*.py",
    "results/stage04/*.bib",
    "results/stage04_complemento/*",
    "notebooks/stage04/0[1-6]_*.ipynb",
]

COLEGA = set(BASE_FIXOS + DOCS_COLEGA)
for padrao in PADROES_COLEGA:
    COLEGA.update(p.as_posix() for p in Path(".").glob(padrao) if p.is_file())
for p in Path("results/stage04").glob("*"):
    if p.is_file() and "xgb" not in p.name:
        COLEGA.add(p.as_posix())
COLEGA.discard("notebooks/stage04/02_machine_learning_convencional_xgb.ipynb")

EXTRAS_REUNIAO = """
CONTEXTO_PESQUISA.md
DECISIONS.md
METHODOLOGY.md
RESEARCH_LOG.md
requirements-stage04-xgb.txt
scripts/auditoria_stage04.py
scripts/stage04_zip.py
tests/test_stage04_xgb.py
docs/AGENT_HANDOFF.md
docs/CONTINUIDADE_FUZZY.md
docs/NOTEBOOK_INVENTORY.md
results/literature/evidence_map.csv
results/literature/reproducibility_audit.csv
results/literature/search_history.csv
results/stage03/c1/contrastes.csv
results/stage03/c3b/equivalencia.csv
results/dataset_selection/sensitivity_analysis.csv
""".split()

PADROES_REUNIAO = [
    "docs/stage04/*.md",
    "docs/stage04/*.html",
    "src/stage04/xgb/*.py",
    "src/stage04/xgb/*.txt",
    "experiments/stage04/*",
    "results/stage04/*",
    "notebooks/stage04/*.ipynb",
]


def fechar_links(arquivos):
    """Adiciona transitivamente alvos locais referenciados por arquivos Markdown do pacote."""
    vistos = set(arquivos)
    fila = [p for p in vistos if p.endswith(".md")]
    while fila:
        p = fila.pop()
        texto = Path(p).read_text("utf8")
        for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", texto):
            if link.startswith(("http://", "https://", "#")):
                continue
            alvo = posixpath.normpath(posixpath.join(posixpath.dirname(p), link.split("#")[0]))
            if alvo not in vistos:
                if not Path(alvo).is_file():
                    raise ValueError(f"Link inexistente em {p}: {alvo}")
                vistos.add(alvo)
                if alvo.endswith(".md"):
                    fila.append(alvo)
    return vistos


def validar_seguranca(p, b):
    proibidos = ("raw/", "original_notebook", ".venv/", ".cache/", ".git/")
    if (p.startswith(("/", ".")) or any(t in p for t in proibidos)
            or p.endswith((".zip", ".xls", ".pkl")) or len(b) > 1500000):
        raise ValueError(f"Arquivo proibido ou acima do limite: {p} ({len(b)} bytes)")


def gerar(nome, caminhos, texto_comece, n_cadernos):
    itens = {p: Path(p).read_bytes() for p in sorted(caminhos)}
    if sum(p.endswith(".ipynb") for p in itens) != n_cadernos:
        raise ValueError(f"{nome}: quantidade de cadernos {sum(p.endswith('.ipynb') for p in itens)} != {n_cadernos}")
    itens["COMECE_AQUI.md"] = texto_comece.encode("utf8")
    itens = dict(sorted(itens.items()))
    for p, b in itens.items():
        validar_seguranca(p, b)
        if p.endswith(".md"):
            for link in re.findall(r"\[[^\]]*\]\(([^)]+)\)", b.decode("utf8")):
                if link.startswith(("http://", "https://", "#")):
                    continue
                alvo = posixpath.normpath(posixpath.join(posixpath.dirname(p), link.split("#")[0]))
                if alvo not in itens:
                    raise ValueError(f"Link quebrado em {nome} -> {p}: {alvo}")
    itens["SHA256SUMS.txt"] = "".join(
        hashlib.sha256(b).hexdigest() + "  " + p + "\n" for p, b in itens.items()
    ).encode("utf8")
    with zipfile.ZipFile(nome, "w", zipfile.ZIP_DEFLATED, compresslevel=8) as z:
        for p, b in itens.items():
            info = zipfile.ZipInfo(p, date_time=(2026, 12, 12, 0, 0, 0))
            z.writestr(info, b, compress_type=zipfile.ZIP_DEFLATED, compresslevel=8)
    with zipfile.ZipFile(nome) as z:
        assert z.testzip() is None and len(z.namelist()) == len(itens)
        for p, b in itens.items():
            assert z.read(p) == b
    print(nome, len(itens), Path(nome).stat().st_size, hashlib.sha256(Path(nome).read_bytes()).hexdigest())


REUNIAO = set(COLEGA).union(EXTRAS_REUNIAO)
for padrao in PADROES_REUNIAO:
    REUNIAO.update(p.as_posix() for p in Path(".").glob(padrao) if p.is_file())
REUNIAO = fechar_links(REUNIAO)

INTRO_COLEGA = """# Estudo e Investigação Independente de Sistemas Fuzzy

Extraia a pasta completa antes de abrir os arquivos. Os cadernos já trazem tabelas e figuras executadas e as oficinas HTML funcionam localmente no navegador sem conexão de rede. Não há microdados neste pacote.

## Roteiro recomendado

1. **Leitura principal — introdução aos sistemas fuzzy e implementações:** comece por [11 · Introdução aos Sistemas Fuzzy](docs/stage04/11_INTRODUCAO_SISTEMAS_FUZZY.md), que apresenta de forma concisa os critérios de representação de variáveis, as equações essenciais de Mamdani, Takagi–Sugeno (ordens zero e um), mínimos quadrados e ANFIS híbrido, os exemplos numéricos e a correspondência direta com o código. Como leitura complementar opcional para deduções formais estendidas, consulte [11 · Referência Técnica Complementar](docs/stage04/11_SISTEMAS_DE_INFERENCIA_FUZZY.md).
2. **Inspeção interativa local:** abra no navegador a [oficina comparativa de sistemas fuzzy](docs/stage04/OFICINA_SISTEMAS_FUZZY.html) (e a [oficina original do Mamdani](docs/stage04/OFICINA.html)) para comparar saídas, áreas, pesos normalizados e planos locais em tempo real.
3. **Dados e triagem autônoma de variáveis:** consulte as definições e estatísticas descritivas em [02 · Justificativa da Base UCI](docs/stage04/02_JUSTIFICATIVA_BASE_UCI.md), [03 · Análise das Variáveis](docs/stage04/03_ANALISE_DAS_VARIAVEIS.md) e [caderno 01](notebooks/stage04/01_analise_exploratoria.ipynb). Preencha de forma independente uma cópia da [matriz de avaliação em branco](docs/stage04/MATRIZ_VARIAVEIS_EM_BRANCO.md) ([CSV editável](results/stage04/matriz_em_branco.csv)) **antes** de consultar o rascunho preliminar anterior em [05 · Critérios](docs/stage04/05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md).
4. **Cadernos executados e código editável:**
   - [03 · Inferência Mamdani](notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb) e [relatório 07](docs/stage04/07_MODELO_FUZZY_INICIAL.md) (comparado ao controle `RF2` do [caderno 02](notebooks/stage04/02_machine_learning_convencional.ipynb) nas mesmas duas entradas).
   - [04 · Sugeno de ordem zero](notebooks/stage04/04_sugeno_ordem_zero.ipynb), [05 · Sugeno de primeira ordem](notebooks/stage04/05_sugeno_primeira_ordem.ipynb) e [06 · ANFIS introdutório](notebooks/stage04/06_anfis_introdutorio.ipynb), apoiados nos módulos [`src/fuzzy/sugeno.py`](src/fuzzy/sugeno.py) e [`src/fuzzy/anfis.py`](src/fuzzy/anfis.py).
5. **Contexto metodológico e bibliografia:** consulte [01 · Auditoria do caso legado](docs/stage04/01_AUDITORIA_NUBANK.md), [04 · Recordação de fundamentos](docs/stage04/04_FUNDAMENTOS_FUZZY.md) e [08 · Revisão bibliográfica](docs/stage04/08_REVISAO_BIBLIOGRAFICA.md) ([BibTeX](results/stage04/referencias.bib)).

**Questões abertas para investigação própria.** Quais atributos da UCI 350 possuem subdomínio ordenado com fronteira genuinamente gradual e quais exigem indicadores crisp ou suspensão documental? Como distinguir recorrência de episódios consecutivos versus meses isolados? Como acoplar saídas fuzzy a uma escala calibrada de probabilidade ou avaliá-las frente a controles clássicos de mesma informação e complexidade? Trabalhe sempre em cópias dos cadernos, registre configurações antes de avaliar em dados de desenvolvimento e mantenha a reserva final de 6.000 observações fechada.
"""

INTRO_REUNIAO = Path("COMECE_AQUI.md").read_text("utf8")

gerar("MATERIAL_COLEGA_FUZZY.zip", COLEGA, INTRO_COLEGA, n_cadernos=6)
gerar("MATERIAL_ESTUDO_E_REUNIAO.zip", REUNIAO, INTRO_REUNIAO, n_cadernos=7)
