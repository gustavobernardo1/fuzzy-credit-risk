# Etapa 4 · Material para 15/12/2026

## Complemento convencional de 12/12 · D18-XGB

Use o [caderno 02 atualizado](../../notebooks/stage04/02_machine_learning_convencional_xgb.ipynb) e o [relatório 06](06_RESULTADOS_CONVENCIONAIS.md). Para reproduzir somente o complemento na raiz em D:, com a base e os agregados originais presentes, execute em PowerShell

~~~powershell
. .\scripts\local.ps1
& $python -m pip install --only-binary=:all: -r requirements-stage04-xgb.txt
& $python -m pip check
& $python -m src.stage04.xgb.executar
& $python -m unittest discover -s tests -p 'test_stage04*.py' -v
~~~

O [arquivo adicional](../../requirements-stage04-xgb.txt) inclui as dependências originais e fixa XGBoost 3.4.1. O [executor](../../src/stage04/xgb/executar.py) usa a [fonte ampliada](../../src/stage04/xgb/02_machine_learning_convencional_xgb.txt) e o [protocolo](../../src/stage04/xgb/protocolo.py). Verifica os dois registros e executa apenas XGB2 e XGB18. A opção `--somente-figura` ajusta o espaçamento das marcas do gráfico de diferenças usando a tabela já calculada. Os CSVs com sufixo `_com_xgb` consolidam os cinco modelos. Não recrie os registros em caso de divergência. O roteiro abaixo e os ZIPs anteriores correspondem à rodada original.

A [introdução aos sistemas de inferência fuzzy](11_INTRODUCAO_SISTEMAS_FUZZY.md) reúne os conceitos e as implementações principais. O [resumo da etapa inicial](10_RESUMO_PARA_REUNIAO.md) e o [roteiro de estudo](09_GUIA_DE_ESTUDO.md) permanecem disponíveis como registros complementares. Abra a [oficina interativa](OFICINA.html) em um navegador local para mover as entradas e ver as áreas do Mamdani. Ela funciona sem rede. Os textos usam Markdown com matemática TeX. Os cadernos já contêm tabelas e figuras. Para apenas ler, não é preciso baixar dados nem instalar dependências.

| Material | Onde começar |
|---|---|
| Síntese matemática dos sistemas fuzzy | **Leitura principal:** [11 · Introdução aos Sistemas Fuzzy](11_INTRODUCAO_SISTEMAS_FUZZY.md) · [oficina comparativa local](OFICINA_SISTEMAS_FUZZY.html) · [matriz em branco](MATRIZ_VARIAVEIS_EM_BRANCO.md) ([CSV](../../results/stage04/matriz_em_branco.csv)) · *Opcional:* [referência técnica complementar](11_SISTEMAS_DE_INFERENCIA_FUZZY.md) |
| Escolha da base | [01 · Auditoria](01_AUDITORIA_NUBANK.md) e [02 · Justificativa](02_JUSTIFICATIVA_BASE_UCI.md) |
| Variáveis | [03 · Análise](03_ANALISE_DAS_VARIAVEIS.md), [dicionário CSV](../../results/stage04/dicionario.csv) e [caderno 01](../../notebooks/stage04/01_analise_exploratoria.ipynb) |
| Semântica e matemática | [04 · Fundamentos](04_FUNDAMENTOS_FUZZY.md), [05 · Critérios](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md) e [matriz preliminar CSV](../../results/stage04/matriz.csv) |
| Aprendizado convencional | [06 · Referências](06_RESULTADOS_CONVENCIONAIS.md), [caderno 02](../../notebooks/stage04/02_machine_learning_convencional.ipynb) e [caderno 02 com XGBoost](../../notebooks/stage04/02_machine_learning_convencional_xgb.ipynb) |
| Sistemas fuzzy e auditoria | [07 · Mamdani](07_MODELO_FUZZY_INICIAL.md), cadernos [03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb), [04 · Sugeno 0](../../notebooks/stage04/04_sugeno_ordem_zero.ipynb), [05 · Sugeno 1](../../notebooks/stage04/05_sugeno_primeira_ordem.ipynb), [06 · ANFIS](../../notebooks/stage04/06_anfis_introdutorio.ipynb) e [auditoria matemática](AUDITORIA_MATEMATICA_COMPUTACIONAL.md) |
| Literatura | [08 · Leituras](08_REVISAO_BIBLIOGRAFICA.md), [fontes](../../results/stage04/fontes.csv), [evidências](../../results/stage04/evidencias.csv) e [BibTeX](../../results/stage04/referencias.bib) |

## Reprodução local

No projeto original, o ambiente e o arquivo já existem. Na raiz em D:, abra PowerShell e rode o comando abaixo. Ele usa o interpretador de .venv e concentra os caches da sessão em .cache.

~~~powershell
. .\scripts\local.ps1
.\scripts\stage04.ps1
~~~

**Em outra pasta extraída**, preserve a árvore e os finais de linha originais. Use CPython 3.12.4 de 64 bits e pip no ambiente virtual local. Se não houver .venv, a sequência para uma máquina com o Python correspondente e o launcher py é a seguinte. A instalação fica restrita à nova .venv. A reprodução registrada confere as versões de Python e das bibliotecas principais. Para estudo manual com um kernel Jupyter já existente, selecione o ambiente compatível e execute do início ao fim. Jupyter não é dependência do executor.

~~~powershell
. .\scripts\local.ps1
py -3.12 -m venv .venv
& $python -m pip install -r requirements.txt
.\scripts\stage04.ps1 -ObterBase
~~~

**Aquisição.** O parâmetro -ObterBase busca o [CSV oficial UCI 350](https://archive.ics.uci.edu/static/public/350/data.csv) somente se ausente. Também é possível salvá-lo, sem abrir ou reconverter em planilha, em `data/raw/stage02_candidates/uci_default_credit_card/default_of_credit_card_clients.csv`. O arquivo é de I-Cheng Yeh, [UCI, DOI 10.24432/C55S3H](https://doi.org/10.24432/C55S3H), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). A etapa produz subconjuntos, renomeações, atributos derivados e resultados agregados. Não há microdados nos ZIPs.

SHA-256 obrigatório do CSV, `45bcf4df62ff2e237a74eb155cabfb4bbbc171219a0637daef44fdad07503dd0`. Não substituir o hash por um recém-calculado para contornar falha. A lista de posições autorizadas incluída no pacote começa em zero e segue a ordem original. O [leitor](../../src/stage04/base.py) verifica o complemento e filtra as linhas físicas antes do parser. Não gere novo split ou use a planilha XLS no lugar do CSV. Não execute o notebook legado.

## Como funciona a reprodução

- [D15 a D17](../../DECISIONS.md) documentam a origem das escolhas. O [plano](../../experiments/stage04/plano.json) define critérios, orçamento e sementes. O [registro](../../experiments/stage04/registro.json) fixa o código efetivo, inclusive arquivos fora do Git, as versões e o horário anterior ao ajuste.
- O [executor](../../src/stage04/executar.py) materializa três notebooks a partir dos textos em src/stage04 e executa suas células Python em ordem com um espaço de nomes por caderno. Guarda stdout e PNGs. A execução registrada é Python puro, sem kernel Jupyter. Cada caderno carrega os dados isoladamente. O terceiro lê as métricas de RF2 do segundo, incluídas nos pacotes.
- O [script de tabelas](../../scripts/stage04_tabelas.py) atualiza os anexos de 03 e 05. O [script de fontes](../../scripts/stage04_fontes.py) combina registros prévios e verificações desta etapa sem baixar artigos. O [teste portátil](../../tests/test_stage04.py) confere coorte, divisões, regras, métricas, saídas, fontes e links. O roteiro não repete os pilotos anteriores.
- As tabelas CSV usam UTF-8, vírgula como separador e ponto decimal. O separador do catálogo legado é a barra vertical. Compare as métricas sem arredondamento em resumo_ml.csv e pares.csv. Mudanças de plataforma podem afetar as últimas casas ou a renderização. O manifesto SHA256SUMS.txt na raiz de cada ZIP identifica a entrega antes de qualquer edição.
- **Para alterar hipóteses**, faça uma cópia do caderno 03 com outro nome. Mude termos, domínios, regras e operadores e execute só até os exemplos sintéticos. O executor de referência recusa substituir cadernos editados. Antes de nova comparação real, documente outra revisão, atualize também o comparador se mudar entradas e mantenha a reserva fechada. Não sobrescreva o registro original.

**Escopo de reprodução.** As auditorias e estudos anteriores são evidência histórica, com extratos incluídos para consulta. Reproduzir esta aula não requer anexo Nubank, ambiente de terceiros, conta de serviço ou publicação. A reprodução independente dos estudos antigos exigiria seus ambientes e insumos originais.
