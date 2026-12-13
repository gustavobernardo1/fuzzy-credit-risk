# Matriz em Branco para Avaliação Independente de Variáveis (UCI 350)

Este instrumento destina-se à avaliação autônoma das variáveis originais e de eventuais atributos derivados da base [UCI Default of Credit Card Clients (ID 350)](02_JUSTIFICATIVA_BASE_UCI.md), aplicando os critérios apresentados na Seção 2 de [11 · Introdução aos Sistemas Fuzzy](11_INTRODUCAO_SISTEMAS_FUZZY.md) (com aprofundamento opcional na [referência técnica complementar](11_SISTEMAS_DE_INFERENCIA_FUZZY.md)).

- **Separação metodológica:** preencha uma cópia desta tabela ou do arquivo [`results/stage04/matriz_em_branco.csv`](../../results/stage04/matriz_em_branco.csv) apoiando-se exclusivamente nas definições factuais e estatísticas descritivas de desenvolvimento em [03 · Análise das Variáveis](03_ANALISE_DAS_VARIAVEIS.md) e [`results/stage04/dicionario.csv`](../../results/stage04/dicionario.csv). A triagem preliminar elaborada anteriormente pelos agentes em [05 · Critérios de Representação Fuzzy](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md) ([`results/stage04/matriz.csv`](../../results/stage04/matriz.csv)) foi preservada apenas como registro histórico para confronto crítico posterior, não devendo ser tratada como gabarito.
- **Categorias sugeridas para `Decisão proposta`:** `Excluir` (identificador, alvo ou atributo sensível sem hipótese justificável), `Suspender` (sincronismo temporal ou definição documental insuficiente), `Crisp` (manter contínua, inteira, indicador exato ou codificação nominal), `Fuzzy` (subdomínio ordenado com predicado gradual defensável) ou `Híbrida` (indicador crisp para regime discreto/zero combinado com pertinência no ramo ordenado).

| Campo | Unidade e domínio | Ordenação e regimes especiais | Conceito linguístico candidato | Âncoras / suporte preliminar | Decisão proposta | Controle crisp comparável | Perda de informação e ressalvas | Justificativa síntese |
|---|---|---|---|---|---|---|---|---|
| `ID` | | | | | | | | |
| `X1 · LIMIT_BAL` | | | | | | | | |
| `X2 · SEX` | | | | | | | | |
| `X3 · EDUCATION` | | | | | | | | |
| `X4 · MARRIAGE` | | | | | | | | |
| `X5 · AGE` | | | | | | | | |
| `X6 · PAY_0` | | | | | | | | |
| `X7 · PAY_2` | | | | | | | | |
| `X8 · PAY_3` | | | | | | | | |
| `X9 · PAY_4` | | | | | | | | |
| `X10 · PAY_5` | | | | | | | | |
| `X11 · PAY_6` | | | | | | | | |
| `X12 · BILL_AMT1` | | | | | | | | |
| `X13 · BILL_AMT2` | | | | | | | | |
| `X14 · BILL_AMT3` | | | | | | | | |
| `X15 · BILL_AMT4` | | | | | | | | |
| `X16 · BILL_AMT5` | | | | | | | | |
| `X17 · BILL_AMT6` | | | | | | | | |
| `X18 · PAY_AMT1` | | | | | | | | |
| `X19 · PAY_AMT2` | | | | | | | | |
| `X20 · PAY_AMT3` | | | | | | | | |
| `X21 · PAY_AMT4` | | | | | | | | |
| `X22 · PAY_AMT5` | | | | | | | | |
| `X23 · PAY_AMT6` | | | | | | | | |
| `Y` | | | | | | | | |
| `[Derivada candidata 1]` | | | | | | | | |
| `[Derivada candidata 2]` | | | | | | | | |
| `[Derivada candidata 3]` | | | | | | | | |
