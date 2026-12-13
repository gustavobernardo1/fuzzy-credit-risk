# Representações fuzzy na análise de risco de crédito

Investigação sobre a representação fuzzy de variáveis na análise de risco de crédito. O objetivo é identificar em quais situações essa representação é matematicamente adequada, possui significado financeiro e pode contribuir para a análise preditiva. Os modelos implementados permitem explorar essas questões. A vantagem de uma representação sobre outra permanece uma questão empírica em aberto.

**Sistemas de inferência** · [Introdução aos sistemas fuzzy](docs/stage04/11_INTRODUCAO_SISTEMAS_FUZZY.md)

**Consulta rápida** · [Variáveis](docs/stage04/03_ANALISE_DAS_VARIAVEIS.md) · [Cadernos](notebooks/stage04/) · [Resultados](docs/stage04/06_RESULTADOS_CONVENCIONAIS.md) · [Auditoria matemática e computacional](docs/stage04/AUDITORIA_MATEMATICA_COMPUTACIONAL.md)

## Da concessão ao comportamento de clientes

### Base atribuída ao Nubank Data Challenge 2018

O arquivo de treino contém 45.000 registros e 43 campos, com 6.661 eventos, 35.080 negativos e 3.259 respostas ausentes. O arquivo externo tem 19.592 registros sem rótulo. A [auditoria da base e do notebook](docs/stage04/01_AUDITORIA_NUBANK.md) identificou dois problemas independentes.

**Documentação dos dados.** A coincidência entre cópias do CSV não autentica a origem institucional nem esclarece a geração dos registros. Faltam definição operacional e horizonte suficientes para a inadimplência, construção dos escores e unidade e período verificáveis para a renda. Entre os 33.392 casos de desenvolvimento, a renda declarada apresentou 51 infinitos. Sua correlação de Spearman com a estimada foi 0,00176 em 33.341 pares finitos. `n_issues` e `n_accounts` coincidiram em 24.048 de 24.560 pares. As consultas mensais superaram as anuais em 13.890 de 22.182 pares. Só haveria contradição se as janelas fossem aninhadas e contassem os mesmos eventos na mesma data de corte.

**Avaliação original.** Houve imputação global, seleção informada pelo alvo e ajuste de escala fora das dobras internas. A sobreamostragem antes da divisão permitiu vazamento entre treino e avaliação. As 8.841 ocorrências positivas no teste para apenas 6.650 origens possíveis implicam pelo menos 2.191 repetições excedentes no próprio teste. A sobreposição exata com o treino é desconhecida. A ROC-AUC usou classes binárias. Os **98% de acurácia** reportados não sustentam uma estimativa confiável de generalização. Consulte a [auditoria por célula](docs/NOTEBOOK_AUDIT.md).

Corrigir a validação ainda deixaria sem fundamento financeiro expressões como “renda alta”. Essa limitação motivou a troca para esta investigação, sem invalidar outros usos da base.

### Escolha da UCI Default of Credit Card Clients

[I-Cheng Yeh, UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) · [DOI 10.24432/C55S3H](https://doi.org/10.24432/C55S3H) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) para os dados. O estudo utiliza renomeações, subconjuntos, variáveis derivadas e agregações.

São **30.000 registros de clientes de cartão em Taiwan**, cada um com identificador, 23 preditores e resposta binária `Y`. O histórico cobre abril a setembro de 2005. O evento é a inadimplência indicada pelo fornecedor (`Y = 1`) no mês seguinte, outubro. A regra detalhada de dias de mora não está estabelecida.

Na [triagem de 14 bases](docs/DATASET_SELECTION_STUDY.md), pesaram a procedência verificável, o acesso aos dados e o calendário explícito de estados e fluxos. A South German Credit já trazia 17 de 20 campos categóricos ou discretizados. Restrições de acesso limitaram a auditoria de outras alternativas. A [justificativa da escolha](docs/stage04/02_JUSTIFICATIVA_BASE_UCI.md) registra os critérios e suas limitações.

Na concessão, avalia-se uma solicitação na entrada. Aqui se estuda o comportamento de contas existentes. A mudança preserva a questão central sobre representação de variáveis, embora altere o contexto de aplicação. A adequação desse recorte permanece em avaliação.

### Uso na literatura

Os registros abaixo documentam o uso acadêmico da base. A [revisão](docs/stage04/08_REVISAO_BIBLIOGRAFICA.md) e o [catálogo de fontes](results/stage04/fontes.csv) discriminam o acesso e as evidências. Os estudos não asseguram a mesma preparação dos dados ou comparabilidade de métricas.

| Artigos publicados | Uso documentado |
|---|---|
| Yeh e Lien (2009), [The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients](https://doi.org/10.1016/j.eswa.2007.12.020) | Artigo associado pela UCI. Compara seis métodos e descreve 25.000 casos, enquanto o depósito contém 30.000. |
| Bhandary e Ghosh (2025), [Credit Card Default Prediction: An Empirical Analysis on Predictive Performance Using Statistical and Machine Learning Methods](https://doi.org/10.3390/jrfm18010023) | Comparam métodos estatísticos e de aprendizado de máquina nos 30.000 registros. |
| Li et al. (2026), [BFMGHC: a boosted fuzzy manifold granule hypersurface classifier with local topology preservation](https://doi.org/10.3389/fnbot.2026.1899676) | Utilizam a base em classificação com agrupamento e similaridades fuzzy. |

**Preprint** · Baesens et al. (2026), [Foundation Models for Credit Risk Prediction: A Game Changer?](https://arxiv.org/html/2605.18147v1). Inclui a base de Taiwan na comparação de modelos tabulares (PD2).

## Auditoria da UCI

A [divisão estratificada](data/metadata/stage02_splits.json), com semente 20261212, destinou **24.000 observações ao desenvolvimento**, com 5.309 eventos (22,12%) e 18.691 negativos. **A reserva final de 6.000 observações permanece fechada.** Todas as estatísticas a seguir se referem ao desenvolvimento.

| Campos | Interpretação e decisão |
|---|---|
| `ID`, `LIMIT_BAL`, sexo, escolaridade, estado civil e idade | Identificador apenas para integridade. Limite em dólares taiwaneses (NT$) sem data de atualização conhecida. Há códigos adicionais de escolaridade. Limite e perfil demográfico ficaram fora dos modelos. |
| `PAY_0`, `PAY_2` a `PAY_6` | Estados mensais de setembro a abril. A ficha não define −2 e 0. Em setembro, 1.474 de 2.185 casos com −2 tinham fatura positiva. Os modelos com histórico completo preservam categorias distintas. |
| `BILL_AMT1` a `BILL_AMT6` | Valores mensais de fatura em NT$. Em 1.564 registros houve ao menos uma fatura negativa. O sinal foi preservado. Estorno ou saldo credor são explicações possíveis, sem confirmação. |
| `PAY_AMT1` a `PAY_AMT6` | Pagamentos mensais em NT$. Sem chave de liquidação, a razão entre pagamento e fatura não identifica quitação. Os zeros foram mantidos. |

[Auditoria e calendário mensal](docs/stage04/03_ANALISE_DAS_VARIAVEIS.md) · [Dicionário dos 25 campos](results/stage04/dicionario.csv) · [Variáveis derivadas](docs/stage04/07_MODELO_FUZZY_INICIAL.md) · [01 — Análise exploratória](notebooks/stage04/01_analise_exploratoria.ipynb)

## Quando representar uma variável por conjuntos fuzzy?

Uma contagem exata admite diferentes graus de compatibilidade com o termo “recorrente”. A função característica assume 0 ou 1. Uma função de pertinência admite valores em [0, 1]. No exemplo didático, três meses com código positivo recebem pertinência 0,75 em “muita recorrência”. Esse grau expressa compatibilidade com a definição escolhida. A probabilidade de inadimplência responde a outra pergunta.

O [roteiro preliminar](docs/stage04/05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md) orienta a verificar unidade, disponibilidade, domínio e ordem, explicitar o predicado financeiro, justificar âncoras e transições e examinar cobertura e perda de informação. A falta de documentação de um código não caracteriza vaguidade linguística. A adequação semântica e o desempenho preditivo exigem avaliações distintas. Os critérios constituem uma proposta metodológica preliminar, ainda não validada. A avaliação individual das variáveis, a definição das funções de pertinência e a construção das regras permanecem em aberto.

[Fundamentos](docs/stage04/04_FUNDAMENTOS_FUZZY.md) · **[Matriz em branco](docs/stage04/MATRIZ_VARIAVEIS_EM_BRANCO.md)** ([CSV](results/stage04/matriz_em_branco.csv)). A [triagem exploratória preliminar](results/stage04/matriz.csv) é mantida separadamente e não constitui uma classificação definitiva.

## Modelos convencionais e resultados

As configurações com **duas entradas** usam **R**, número de meses com código positivo de abril a agosto (0 a 5), e **S**, máximo entre zero e `PAY_0` de setembro (0 a 9). O zero construído reúne −2, −1 e 0. O código 9 indica nove meses ou mais. As configurações com **18 entradas** usam seis estados codificados por indicadores e os doze montantes originais. Apenas a regressão logística aplica logaritmo com sinal aos montantes e padronização.

A validação cruzada aninhada utilizou cinco dobras externas estratificadas comuns (19.200 para treino e 4.800 para validação). Três dobras internas selecionaram uma de duas opções pelo menor Brier médio. O pré-processamento foi ajustado no treino local, sem sobreamostragem ou calibração posterior.

- **RF2 e RF18** · Random Forest com 80 árvores e mínimo de 10 ou 50 casos por folha.
- **Log18** · Regressão logística regularizada com C igual a 0,1 ou 1.
- **XGB2 e XGB18** · XGBoost com 80 árvores, taxa de aprendizagem 0,1 e profundidade 2 ou 4.

### Médias das cinco validações externas

| Configuração | ROC-AUC | Precisão média (AP) | Brier | Acurácia | Sensibilidade |
|---|---:|---:|---:|---:|---:|
| RF2 | 0,7367 | 0,4997 | 0,13773 | 0,8195 | 0,3752 |
| XGB2 | 0,7367 | 0,4996 | 0,13772 | 0,8201 | 0,3605 |
| Log18 | 0,7673 | 0,5462 | 0,13627 | 0,8196 | 0,3496 |
| RF18 | 0,7737 | 0,5526 | 0,13539 | 0,8194 | 0,3477 |
| XGB18 | 0,7742 | 0,5501 | 0,13537 | 0,8198 | 0,3494 |

ROC-AUC e AP avaliam ordenação. Menor Brier indica menor erro quadrático das probabilidades. Acurácia e sensibilidade usam o corte ilustrativo de 0,5. A RF18 apresentou AP maior que a RF2 e sensibilidade menor nesse corte. A ampliação das entradas muda a informação disponível. As diferenças entre RF18 e XGB18 não permitem declarar superioridade ou equivalência.

**[02 — Versão atual com XGBoost](notebooks/stage04/02_machine_learning_convencional_xgb.ipynb)** · [02 — Versão histórica](notebooks/stage04/02_machine_learning_convencional.ipynb) · [Método e matrizes de confusão](docs/stage04/06_RESULTADOS_CONVENCIONAIS.md) · [Resumo](results/stage04/resumo_ml_com_xgb.csv) · [Por dobra](results/stage04/dobras_ml_com_xgb.csv) · [Planos e registros](experiments/stage04/)

## Sistemas de inferência fuzzy

A [introdução aos sistemas de inferência](docs/stage04/11_INTRODUCAO_SISTEMAS_FUZZY.md) apresenta os quatro exemplos. Os desenvolvimentos matemáticos adicionais estão reunidos na [referência complementar](docs/stage04/11_SISTEMAS_DE_INFERENCIA_FUZZY.md). Os antecedentes definem quanto cada regra é ativada por R e S. Os consequentes determinam a contribuição da regra para a saída.

| Caderno | Inferência e alcance |
|---|---|
| [03 — Mamdani](notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb) | Quatro regras fixas, mínimo para conjunção e corte, máximo para agregação e centroide dos conjuntos de saída. O alerta também foi avaliado no desenvolvimento da UCI. |
| [04 — Sugeno de ordem zero](notebooks/stage04/04_sugeno_ordem_zero.ipynb) | Média ponderada de constantes pelas ativações das regras. |
| [05 — Sugeno de primeira ordem](notebooks/stage04/05_sugeno_primeira_ordem.ipynb) | Cada consequente é uma função afim de R e S. Com antecedentes fixos, os coeficientes podem ser estimados por mínimos quadrados. |
| [06 — ANFIS introdutório](notebooks/stage04/06_anfis_introdutorio.ipynb) | Sugeno de primeira ordem com ativações por produto. Alterna ajuste dos antecedentes sigmoidais por gradiente e dos consequentes por mínimos quadrados. |

**Evidência experimental na UCI.** Nas mesmas dobras e entradas da RF2, o Mamdani obteve AP de 0,4714 e ROC-AUC de 0,7338. A AP ficou abaixo da RF2 nas [cinco dobras](results/stage04/pares.csv). O alerta teve apenas oito valores distintos na grade e não representa uma probabilidade. Comparar regras manuais com uma floresta aprendida não isola o efeito da representação fuzzy.

**Experimentos sintéticos.** Os cadernos 04 a 06 usam exemplos construídos e a grade de 60 pares teóricos, sem respostas de clientes. O [erro de aproximação](results/stage04_complemento/) mede o ajuste ao alvo sintético nos pontos estudados. Funções, regras e arquiteturas ilustram os mecanismos e permanecem provisórias.

Oficinas para uso local · [Mamdani](docs/stage04/OFICINA.html) · [Comparação dos sistemas](docs/stage04/OFICINA_SISTEMAS_FUZZY.html)

## Limites da evidência

- A população é específica de Taiwan em 2005. Perfis repetidos podem atravessar dobras e não há validação temporal externa. A documentação incompleta restringe a interpretação financeira.
- A identificação dos coeficientes depende da variação das entradas. Com S fixo em zero, o posto do exemplo afim caiu de 12 para 4. Consequentes afins podem extrapolar a faixa dos exemplos. O ajuste adaptativo pode afastar os termos de seu significado inicial.
- A interpretabilidade humana não foi medida. Os resultados exploratórios não estabelecem superioridade ou inferioridade geral da lógica fuzzy. Permanecem abertas a escolha das representações, a preservação do significado e a contribuição preditiva de cada variável.

A [auditoria](docs/stage04/AUDITORIA_MATEMATICA_COMPUTACIONAL.md) distingue verificações de agregados e reprodução parcial. Os [pilotos anteriores](docs/stage03/RELATORIO.md) têm outro desenho. O piloto C3 foi interrompido por divergência numérica e o diagnóstico está registrado em C3b.

## Reprodução local

Os [sete cadernos](notebooks/stage04/) já contêm saídas. Para leitura, basta abrir os arquivos. Após clonar, abra os dois HTML de `docs/stage04/` diretamente no navegador. As [tabelas e figuras](results/stage04/) estão armazenadas no repositório.

Para reprodução, use PowerShell em D:, Git autenticado com acesso ao repositório e CPython 3.12.4 de 64 bits. Trabalhe em um clone separado para preservar os artefatos originais. Interrompa em caso de erro ou divergência de versão ou hash.

```powershell
git clone https://github.com/gustavobernardo1/fuzzy-credit-risk.git
Set-Location fuzzy-credit-risk
. .\scripts\local.ps1
py -3.12 -m venv .venv
& $python -m pip install --only-binary=:all: -r requirements-stage04-xgb.txt
& $python -m pip check
```

Obtenha o [CSV oficial](https://archive.ics.uci.edu/static/public/350/data.csv) sem reconversão. O comando abaixo verifica o SHA-256 antes de usar o arquivo e preserva uma cópia já existente.

```powershell
$csv = 'data/raw/stage02_candidates/uci_default_credit_card/default_of_credit_card_clients.csv'
$sha = '45bcf4df62ff2e237a74eb155cabfb4bbbc171219a0637daef44fdad07503dd0'
if (-not (Test-Path -LiteralPath $csv)) {
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $csv) | Out-Null
    Invoke-WebRequest -UseBasicParsing -Uri 'https://archive.ics.uci.edu/static/public/350/data.csv' -OutFile $csv
}
if ((Get-FileHash -LiteralPath $csv -Algorithm SHA256).Hash -ne $sha) { throw 'CSV divergente' }
& $python -c "from scripts.auditoria_stage04 import verificar; verificar()"
& $python -m unittest discover -s tests -p 'test_stage04*.py'
& $python -m unittest discover -s tests -p 'test_fuzzy.py' -k Cadernos
```

Essas verificações dispensam novo treinamento. O [leitor de desenvolvimento](src/stage04/base.py) filtra as posições autorizadas antes da análise. Não recrie a partição, não consulte a reserva e não execute o notebook legado.

**Reprodução opcional das execuções registradas.** Os dois primeiros comandos refazem os ajustes convencionais. O terceiro executa apenas o complemento sintético. Os executores usam Python puro, em ordem de células, sem exigir Jupyter. Consulte as [instruções detalhadas](docs/stage04/LEIA_ME.md) e as [notas dos cadernos 04 a 06](docs/CONTINUIDADE_FUZZY.md).

```powershell
& $python -m src.stage04.executar
& $python -m src.stage04.xgb.executar
& $python -m src.fuzzy.executar
```

## Referências e proveniência

Além dos estudos com a UCI, as referências centrais são Zadeh ([1965](https://doi.org/10.1016/S0019-9958(65)90241-X) e [1975](https://doi.org/10.1016/0020-0255(75)90036-5)) para conjuntos e variáveis linguísticas, [Mamdani (1974)](https://doi.org/10.1049/piee.1974.0328), [Takagi e Sugeno (1985)](https://doi.org/10.1109/TSMC.1985.6313399) e [Jang (1993)](https://doi.org/10.1109/21.256541) para inferência e aprendizagem, e [Lessmann et al. (2015)](https://doi.org/10.1016/j.ejor.2015.05.030) para avaliação de classificadores de crédito. A definição de [AP](https://scikit-learn.org/1.7/modules/generated/sklearn.metrics.average_precision_score.html) segue o scikit-learn.

[Registros BibTeX](results/stage04/referencias.bib) · [Evidências por fonte](results/stage04/evidencias.csv) · [Decisões](DECISIONS.md) · [Diário de pesquisa](RESEARCH_LOG.md)

Ferramentas de inteligência artificial foram utilizadas como apoio à auditoria, à programação, à revisão e à organização dos materiais. Os identificadores Git anteriores à publicação referem-se ao histórico local de desenvolvimento. O [protocolo inicial](METHODOLOGY.md) refere-se à base de concessão; para a UCI, aplicam-se os protocolos experimentais específicos registrados no repositório.
