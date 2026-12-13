"""Gera o inventário do notebook original a partir do JSON armazenado."""

import base64
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import struct


RAIZ = Path(__file__).resolve().parents[2]
DIRETORIO_ORIGINAL = Path("references/original_notebook")
RELATORIO = Path("docs/NOTEBOOK_INVENTORY.md")
SHA256_ORIGINAL = "567351a9e58cb004227f9cdf9b26ba88e9f00516d3fd3c8981e3810587caf647"

# Pautas editoriais indexadas pela ordem do original, conferida pelo SHA-256.
RESUMOS_FONTE = {
    1: "Atalho visual para abrir o notebook no Colab.",
    2: "Apresenta o problema da inadimplência, o objetivo de predição e as etapas do trabalho. Inclui uma referência visual externa.",
    3: "Abre a análise exploratória e anuncia a configuração do ambiente e a leitura dos dados.",
    4: "Contém comandos de instalação para as dependências do Basemap e do pyproj.",
    5: "Importa as bibliotecas de análise, visualização e modelagem, configura gráficos em linha, indica a leitura de um CSV e pede a primeira amostra.",
    6: "Apresenta a variável alvo (nula ou booleana na amostra) e introduz a inspeção do esquema.",
    7: "Solicita o esquema do DataFrame, os tipos, a contagem de linhas e a presença de valores por coluna.",
    8: "Comenta a dimensão da base e introduz a medição de valores ausentes por coluna.",
    9: "Calcula a porcentagem de ausentes por coluna e ordena os resultados de forma decrescente.",
    10: "Comenta as colunas com maioria de valores ausentes e introduz a inspeção de cardinalidade.",
    11: "Conta valores distintos por coluna e ordena as cardinalidades.",
    12: "Comenta colunas constantes e categóricas de alta cardinalidade e introduz as estatísticas descritivas.",
    13: "Solicita estatísticas descritivas para as variáveis numéricas.",
    14: "Destaca os infinitos na renda declarada e os negativos no indicador de e-mail e anuncia a contagem dos casos.",
    15: "Conta infinitos em «reported_income» e negativos em «external_data_provider_email_seen_before».",
    16: "Descreve os critérios para descartar colunas e linhas e tratar renda, indicador de e-mail, Facebook, domínios de e-mail, estados e alvo.",
    17: "Remove 15 colunas e as linhas com renda infinita ou alvo ausente. Trata o indicador negativo, domínios e estados, preenche valores do indicador de Facebook e codifica o alvo como 0/1.",
    18: "Explica o preenchimento numérico pela mediana e o preenchimento categórico por amostragem de acordo com as frequências observadas.",
    19: "Define a função de imputação categórica proporcional, com uso da categoria mais frequente para preencher valores restantes.",
    20: "Anuncia a aplicação da imputação nas colunas categóricas e numéricas.",
    21: "Aplica a imputação proporcional às colunas selecionadas e preenche ausentes numéricos pelas medianas.",
    22: "Introduz a conferência dos valores ausentes após a imputação.",
    23: "Conta os valores ausentes em cada coluna da base tratada.",
    24: "Abre a engenharia de atributos e descreve as transformações da hora da solicitação e das etiquetas de perfil.",
    25: "Extrai a hora inteira da solicitação, trata a posição do valor 24 e limpa a representação textual das etiquetas de perfil.",
    26: "Introduz o gráfico da taxa de inadimplência por estado de entrega.",
    27: "Gera barras da média do alvo por estado de entrega, ordenadas pela média.",
    28: "Comenta o gráfico por estado de entrega e introduz o agrupamento pela hora da solicitação.",
    29: "Gera barras da média do alvo por hora da solicitação, em ordem horária.",
    30: "Comenta as primeiras horas da manhã no gráfico e introduz a categoria de madrugada.",
    31: "Agrupa as horas de 0 a 6 na categoria «overnight».",
    32: "Introduz a análise de três variáveis categóricas.",
    33: "Gera três gráficos de barras horizontais da média do alvo por domínio de e-mail, indicador de Facebook e canal de marketing.",
    34: "Comenta os três gráficos categóricos e introduz os gráficos de dispersão para variáveis numéricas.",
    35: "Gera nove dispersões da média do alvo por valor de variáveis numéricas, incluindo limite de crédito, renda, falências e indicadores externos. Contém uma chamada para salvar a figura.",
    36: "Comenta os gráficos numéricos e introduz o uso de coordenadas para mapear os casos de inadimplência.",
    37: "Separa latitude e longitude a partir de «lat_lon», converte as coordenadas para números e aplica arredondamento.",
    38: "Apresenta o Basemap como biblioteca para o mapa.",
    39: "Seleciona os casos com alvo 1 e gera um mapa de pontos com Basemap. Contém uma chamada para salvar a figura.",
    40: "Comenta a distribuição regional no mapa e anuncia a remoção das colunas geográficas.",
    41: "Remove «lat_lon», «latitude» e «longitude» da base tratada.",
    42: "Introduz a contagem por classe da variável alvo.",
    43: "Gera um gráfico de contagem do alvo e solicita as contagens por classe.",
    44: "Comenta as frequências das classes e descreve a expansão das etiquetas de perfil em indicadores.",
    45: "Separa as etiquetas, cria uma coluna indicadora para cada etiqueta distinta e remove a coluna original.",
    46: "Introduz a codificação das variáveis categóricas e a criação de colunas indicadoras.",
    47: "Aplica «LabelEncoder» às colunas selecionadas e expande as categorias em indicadores com «get_dummies».",
    48: "Descreve a divisão em treino e teste, a padronização e a sobreamostragem.",
    49: "Divide e padroniza a base original. Sobreamostra a classe minoritária com reposição, concatena as classes, divide e padroniza a base balanceada e exibe as frequências.",
    50: "Apresenta quatro algoritmos, a comparação com e sem balanceamento por validação cruzada e as quatro métricas.",
    51: "Compara regressão logística, árvore de decisão, Random Forest e XGBoost nos dois conjuntos de treino, com cinco partições por configuração. Calcula a média de acurácia, precisão, revocação e ROC AUC.",
    52: "Comenta a tabela de modelos e introduz a busca de cinco hiperparâmetros de Random Forest.",
    53: "Busca o critério de divisão entre «gini» e «entropy» por ROC AUC, com validação estratificada de cinco partições.",
    54: "Busca o número de árvores de 50 a 450, em passos de 50, por ROC AUC.",
    55: "Busca a profundidade máxima de 1 a 9 por ROC AUC, com 400 árvores.",
    56: "Busca o mínimo de amostras para divisão entre 2, 4, 6 e 8 por ROC AUC.",
    57: "Busca o mínimo de amostras por folha entre 1, 3 e 5 por ROC AUC.",
    58: "Introduz a avaliação final com o conjunto de teste.",
    59: "Treina Random Forest com critério «gini», 400 árvores, divisão mínima de 2 amostras e folha mínima de 1. Avalia o teste balanceado com relatório de classificação, ROC AUC sobre as classes preditas e matriz de confusão normalizada por classe real.",
    60: "Recapitula as etapas e os resultados apresentados e encerra com um convite a comentários.",
}

RESUMOS_FIGURA = {
    27: "Barras da taxa de inadimplência por estado de entrega",
    29: "Barras da taxa de inadimplência por hora",
    33: "Painel de barras para três variáveis categóricas",
    35: "Painel de nove dispersões para variáveis numéricas",
    39: "Mapa de pontos dos casos com alvo 1",
    43: "Barras de contagem por classe na base tratada",
    49: "Barras de contagem por classe após a sobreamostragem",
    59: "Mapa de calor da matriz de confusão normalizada",
}

ROTULOS_CELULA = {"code": "código", "markdown": "Markdown"}
PARAMETROS_BUSCA = {
    53: "criterion",
    54: "n_estimators",
    55: "max_depth",
    56: "min_samples_split",
    57: "min_samples_leaf",
}


def texto(valor):
    """Normaliza os campos multilinha do formato ipynb."""
    return valor if isinstance(valor, str) else "".join(valor)


def sha256(dados):
    return hashlib.sha256(dados).hexdigest()


def inteiro(valor):
    return f"{int(valor):,}".replace(",", ".")


def ler_notebook(raiz):
    caminhos = sorted(
        caminho
        for caminho in (raiz / DIRETORIO_ORIGINAL).glob("*.ipynb")
        if caminho.is_file()
    )
    if len(caminhos) != 1:
        raise ValueError(f"Esperado um notebook original. Encontrados {len(caminhos)}.")
    caminho = caminhos[0]
    dados = caminho.read_bytes()
    hash_encontrado = sha256(dados)
    if hash_encontrado != SHA256_ORIGINAL:
        raise ValueError(f"SHA-256 divergente para {caminho.name}: {hash_encontrado}.")
    return caminho.relative_to(raiz), dados, json.loads(dados)


class TabelaHTML(HTMLParser):
    """Conta células de dados e, quando solicitado, lê agregados do HTML."""

    def __init__(self, html, guardar_valores=False):
        super().__init__()
        self.linhas = []
        self.linha = None
        self.celula = None
        self.guardar_valores = guardar_valores
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.linha = []
        elif tag in ("th", "td") and self.linha is not None:
            self.celula = []

    def handle_data(self, data):
        if self.guardar_valores and self.celula is not None:
            self.celula.append(data)

    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.celula is not None:
            self.linha.append((tag, "".join(self.celula).strip()))
            self.celula = None
        elif tag == "tr" and self.linha is not None:
            if any(tipo == "td" for tipo, _ in self.linha):
                self.linhas.append(self.linha)
            self.linha = None

    @property
    def colunas(self):
        return max(sum(tipo == "td" for tipo, _ in linha) for linha in self.linhas)


def tabela_markdown(cabecalho, linhas):
    def formatar(linha):
        return "| " + " | ".join(linha) + " |"

    return "\n".join([formatar(cabecalho), formatar(["---"] * len(cabecalho)),
                      *(formatar(linha) for linha in linhas)])


def resumir_tabela(numero, html):
    tabela = TabelaHTML(html, guardar_valores=numero in (13, 51))
    if numero == 13:
        return (
            f"Estatísticas descritivas de {tabela.colunas} colunas numéricas em "
            f"{len(tabela.linhas)} linhas. "
            "A média e o máximo de «reported_income» estão registrados como "
            "«inf», e o mínimo de «external_data_provider_email_seen_before» é -999."
        )
    if numero == 51:
        linhas = [[valor for _, valor in linha] for linha in tabela.linhas]
        metricas = tabela_markdown(
            ["Configuração", "Acurácia", "Precisão", "Revocação", "ROC AUC"], linhas
        )
        return f"Médias armazenadas para {len(linhas)} configurações.\n\n{metricas}"

    dimensoes = re.search(r"(\d+) rows\s*×\s*(\d+) columns", html)
    if dimensoes:
        linhas, colunas = dimensoes.groups()
        return (
            f"Amostra de {linhas} linhas × {colunas} colunas. O HTML truncado "
            f"tem {tabela.colunas} posições por linha, incluindo a reticência."
        )
    return f"Amostra de {len(tabela.linhas)} linhas × {tabela.colunas} colunas."


def resumir_figura(numero, dados):
    png = base64.b64decode(texto(dados["image/png"]).strip(), validate=True)
    largura, altura = struct.unpack_from(">II", png, 16)
    eixos = re.search(r"with (\d+) Axes>", texto(dados.get("text/plain", "")))
    descricao_eixos = f" Eixos na representação textual: {eixos[1]}." if eixos else ""
    return (
        f"{RESUMOS_FIGURA[numero]}. PNG de **{largura} × {altura} px**, "
        f"{inteiro(len(png))} bytes decodificados.{descricao_eixos} "
        f"SHA-256: «{sha256(png)}»."
    )


def resumir_series(numero, conteudo):
    valores = re.findall(r"^([a-z_][a-z_0-9]*)[ \t]+(\d+(?:\.\d+)?)\s*$", conteudo, re.M)
    if numero == 9:
        positivas = [(coluna, valor) for coluna, valor in valores if float(valor) > 0]
        maiores = "; ".join(f"«{coluna}» {valor.replace('.', ',')}%" for coluna, valor in
                            positivas if float(valor) > 50)
        return (
            f"Percentuais para {len(valores)} colunas. {len(positivas)} têm ausentes "
            f"e {len(valores) - len(positivas)} têm 0%. Acima de 50%: {maiores}."
        )
    if numero == 11:
        constantes = ", ".join(f"«{coluna}»" for coluna, valor in valores if valor == "1")
        maximo = max(int(valor) for _, valor in valores)
        no_maximo = sum(int(valor) == maximo for _, valor in valores)
        return (
            f"Cardinalidade de {len(valores)} colunas. Um valor distinto em {constantes}. "
            f"{no_maximo} colunas atingem o máximo de {inteiro(maximo)} valores distintos."
        )
    return f"{sum(int(valor) for _, valor in valores)} valores ausentes nas {len(valores)} colunas listadas."


def resumir_classes(conteudo):
    contagens = dict(re.findall(r"^([01])[ \t]+(\d+)\s*$", conteudo, re.M))
    total = sum(int(contagem) for contagem in contagens.values())
    return f"Classe 0: {inteiro(contagens['0'])}. Classe 1: {inteiro(contagens['1'])}. Total: {inteiro(total)}."


def resumir_classificacao(conteudo):
    linhas = re.findall(
        r"^\s*(0|1|macro avg|weighted avg)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)\s+(\d+)\s*$",
        conteudo,
        re.M,
    )
    rotulos = {"macro avg": "Média macro", "weighted avg": "Média ponderada"}
    metricas = tabela_markdown(
        ["Classe ou média", "Precisão", "Revocação", "F1", "Suporte"],
        [
            [rotulos.get(grupo, grupo), precisao, revocacao, f1, inteiro(suporte)]
            for grupo, precisao, revocacao, f1, suporte in linhas
        ],
    )
    acuracia, total = re.search(r"\baccuracy\s+(\d+\.\d+)\s+(\d+)", conteudo).groups()
    roc_auc = re.search(r"ROC_AUC Score: (\d+\.\d+)", conteudo)[1]
    return (
        f"Relatório de classificação para {inteiro(total)} casos de teste. "
        f"Acurácia: {acuracia}. ROC AUC: {roc_auc}.\n\n{metricas}"
    )


def resumir_fluxo(numero, conteudo):
    if numero == 4:
        return f"Log de instalação de dependências do Basemap, com {len(conteudo.splitlines())} linhas."
    if numero == 5:
        avisos = len(re.findall(r"\bFutureWarning\b", conteudo))
        return f"{avisos} ocorrências de «FutureWarning» no fluxo de avisos armazenado."
    if numero == 7:
        linhas = re.search(r"RangeIndex: (\d+) entries", conteudo)[1]
        colunas = re.search(r"Data columns \(total (\d+) columns\)", conteudo)[1]
        tipos = re.findall(r"\b(float64|int64|object)\((\d+)\)", conteudo)
        descricao_tipos = ", ".join(f"{quantidade} «{tipo}»" for tipo, quantidade in tipos)
        alvo = re.search(r"\btarget_default\s+(\d+) non-null", conteudo)[1]
        return (
            f"Esquema com {inteiro(linhas)} linhas e {colunas} colunas "
            f"({descricao_tipos}). «target_default» tem {inteiro(alvo)} valores presentes."
        )
    if numero == 15:
        renda = re.search(r"\breported_income:\s*(\d+)", conteudo)[1]
        email = re.search(r"\bexternal_data_provider_email_seen_before:\s*(\d+)", conteudo)[1]
        return f"«reported_income»: {inteiro(renda)} infinitos. Indicador de e-mail externo: {inteiro(email)} negativos."
    if numero == 49:
        return resumir_classes(conteudo)
    if numero == 59:
        return resumir_classificacao(conteudo)

    parametro = PARAMETROS_BUSCA[numero]
    padrao = rf"Melhor resultado: (\d+\.\d+) para \{{'{parametro}': ('(?:gini|entropy)'|\d+)\}}"
    pontuacao, valor = re.search(padrao, conteudo).groups()
    return f"Melhor ROC AUC armazenada: {pontuacao}. «{parametro}» selecionado: «{valor.strip(chr(39))}»."


def resumir_saida(numero, saida):
    tipo = saida["output_type"]
    if tipo == "stream":
        resumo = resumir_fluxo(numero, texto(saida["text"]))
        return f"«{tipo}» / «{saida['name']}». {resumo}"

    dados = saida["data"]
    if "image/png" in dados:
        resumo = resumir_figura(numero, dados)
    elif "text/html" in dados:
        resumo = resumir_tabela(numero, texto(dados["text/html"]))
    elif numero == 43:
        resumo = resumir_classes(texto(dados["text/plain"]))
    else:
        resumo = resumir_series(numero, texto(dados["text/plain"]))
    formatos = ", ".join(f"«{formato}»" for formato in sorted(dados))
    return f"«{tipo}» / {formatos}. {resumo}"


def formatar_inventario(caminho, dados, notebook):
    celulas = notebook["cells"]
    tipos = Counter(celula["cell_type"] for celula in celulas)
    saidas = [saida for celula in celulas for saida in celula.get("outputs", [])]
    tipos_saida = Counter(saida["output_type"] for saida in saidas)
    figuras = sum("image/png" in saida.get("data", {}) for saida in saidas)
    celulas_com_saida = sum(bool(celula.get("outputs")) for celula in celulas)
    linhas = [
        "# Inventário do notebook original",
        "",
        f"- Arquivo: «{caminho.as_posix()}»",
        f"- SHA-256 verificado: «{sha256(dados)}»",
        f"- Tamanho: {inteiro(len(dados))} bytes",
        f"- Formato Jupyter: {notebook['nbformat']}.{notebook['nbformat_minor']}",
        f"- Células: {len(celulas)} ({tipos['markdown']} Markdown e {tipos['code']} de código)",
        f"- Saídas armazenadas: {len(saidas)} em {celulas_com_saida} células "
        f"({tipos_saida['stream']} fluxos, {tipos_saida['execute_result']} resultados "
        f"de expressões e {tipos_saida['display_data']} exibições, com {figuras} PNGs)",
        "- O campo «execution_count» está nulo nas células de código.",
        "",
        "A numeração começa em 1 e segue a ordem do JSON. As dimensões e os hashes "
        "das figuras vêm dos bytes dos PNGs armazenados. Cada hash de fonte usa o "
        "texto concatenado da célula em UTF-8. As amostras tabulares são representadas "
        "por suas dimensões. As métricas conservam as casas decimais armazenadas.",
    ]
    for numero, celula in enumerate(celulas, 1):
        fonte = texto(celula["source"])
        rotulo = ROTULOS_CELULA[celula["cell_type"]]
        linhas.extend([
            "",
            f"## Célula {numero} · {rotulo}",
            "",
            f"**Fonte ({len(fonte.splitlines())} linhas).** {RESUMOS_FONTE[numero]}",
            "",
            f"SHA-256 da fonte: «{sha256(fonte.encode('utf-8'))}».",
            "",
        ])
        if celula.get("outputs"):
            for indice, saida in enumerate(celula["outputs"], 1):
                linhas.extend([f"**Saída {indice}.** {resumir_saida(numero, saida)}", ""])
        else:
            linhas.append("**Saídas armazenadas.** Nenhuma.")
    return "\n".join(linhas).rstrip().replace("«", chr(96)).replace("»", chr(96)) + "\n"


def main():
    try:
        caminho, dados, notebook = ler_notebook(RAIZ)
        inventario = formatar_inventario(caminho, dados, notebook)
        destino = RAIZ / RELATORIO
        destino.write_text(inventario, encoding="utf-8", newline="\n")
    except (OSError, ValueError) as erro:
        raise SystemExit(f"Falha ao gerar o inventário: {erro}") from erro
    print(f"Inventário gerado em {RELATORIO.as_posix()}.")


if __name__ == "__main__":
    main()
