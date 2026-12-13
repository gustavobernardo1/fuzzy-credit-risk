"""Compila as fichas com metadados do enunciado, saídas históricas e desenvolvimento."""
import re
from pathlib import Path
import pandas as pd
from src.data.notebook_inventory import ler_notebook, texto, RAIZ

SCALES = {
    "N":"categorias nominais discretas, sem ordem ou unidade",
    "B":"binária nominal, sem gradação ou unidade",
    "M":"magnitude numérica ordenada, tratada como contínua. Unidade e escala de razão a confirmar",
    "S":"índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos",
    "Q":"quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração",
    "H":"hora discreta com minutos e segundos, circular se válida, sem ordem linear global",
    "G":"par de números com estrutura espacial, sem ordem unidimensional ou unidade confirmada",
    "T":"conjunto de rótulos nominais, sem ordem total ou unidade",
}
ORIGIN = {"?":"fonte específica desconhecida", "P":"provedor, conforme descrição ou prefixo",
          "Y":"rótulo do desafio, apuração desconhecida", "X":"origem e instante desconhecidos",
          "F":"fluxo digital inferido", "R":"autodeclaração documentada"}


def number(x):
    return f"{x:.12g}".replace(".",",")


def compile_cards():
    meta = pd.read_csv("data/metadata/semantics.psv",sep="|").set_index("variavel")
    profile = pd.read_csv("results/tables/profile.csv").set_index("variable")
    nb=ler_notebook(RAIZ)[2]["cells"]
    info=texto(nb[6]["outputs"][0]["text"])
    known=dict(re.findall(r"(?m)^\s*\d+\s+(\w+)\s+(\d+) non-null",info))
    if list(meta.index)!=list(profile.index) or list(known)!=list(meta.index):
        raise ValueError("Dicionário e esquemas divergentes")
    cards=["""# Dicionário de aquisição • 43 campos

**Fato documentado.** As definições resumem [o enunciado de terceiros](https://github.com/luanprates/nubank-challenge/blob/677e743a85f11e95c3748cd2613fd4ef847cfcca/questions.md). Correspondências aproximadas estão sinalizadas. Apenas os dois alvos faltam no teste público. O enunciado situa as entradas na aquisição em geral. Não há registro individual do instante de medição.

**Limitação comum a cada ficha.** Para todos os campos, o processo preciso de coleta, a construção ou fórmula e a geração artificial são desconhecidos além do que se explicita. Nenhuma margem de erro individual foi documentada. A imprecisão de cada observação é desconhecida. Nenhuma sentinela foi confirmada. Os candidatos a códigos especiais são hipóteses. Valores faltantes não recebem automaticamente pertinência ou zero. As unidades monetárias e periodicidades não estão estabelecidas.

**Resultado computacional.** NA histórico vem da saída 7 do notebook (45.000 linhas). Demais estatísticas usam somente desenvolvimento (33.392). K conta valores brutos distintos não nulos. Os limites são empíricos, com finitos, retirados os negativos do indicador de e-mail e extraída só a hora de HH:MM:SS. NA e infinitos são contados separadamente. Detalhes em [perfil](results/tables/profile.csv), [taxas](results/tables/rates.csv) e [faltantes](results/tables/missing.csv).

**Evidência experimental.** AUC e AP são médias de validação univariada exploratória, não medidas de ganho incremental. O traço significa teste omitido por papel, cardinalidade ou privacidade. **Hipótese** designa leitura e ressalvas. **Decisão metodológica** designa a [triagem A–E](docs/FUZZY_CANDIDATES.md). A ausência de predicado justificável favorece o controle clássico ou a exclusão.
"""]
    matrix=["| Variável | Classe | AUC / AP | Justificativa e controle |","|---|---|---|---|"]
    for name,m in meta.iterrows():
        p=profile.loc[name]
        metric="—" if pd.isna(p.auc) else f"{p.auc:.3f} / {p.ap:.3f}".replace(".",",")
        limits="" if pd.isna(p["min"]) else f" Faixa analisada de {number(p['min'])} a {number(p['max'])}."
        when={"X":"bloqueada","Y":"desfecho indisponível para predição"}.get(m.origem,"aquisição presumida, a verificar")
        cards.append(f"""## {name}

- **Definição** — {m.definicao}. Origem — {ORIGIN[m.origem]}. Tempo — {when}.
- **Domínio e escala** — {m.dominio}. Tipo lido {p['dtype']}, {SCALES[m.escala]}.{limits}
- **Observação** — NA histórico {45000-int(known[name])}. No desenvolvimento, K = {p.distinct}, NA = {p.missing}, infinitos = {p.inf}. AUC / AP = {metric}.
- **Interpretação e limites** — {m.leitura}
- **Triagem {m.classe}** — {m.proposta}
""")
        matrix.append(f"| {name} | {m.classe} | {metric} | {m.proposta} |")
    Path("DATA_DICTIONARY.md").write_text("\n".join(cards),encoding="utf8",newline="\n")
    pre=Path("src/exploratory/fuzzy_intro.md").read_text("utf8")
    Path("docs/FUZZY_CANDIDATES.md").write_text(pre.rstrip()+"\n\n"+"\n".join(matrix)+"\n",encoding="utf8",newline="\n")


if __name__=="__main__":
    compile_cards()
