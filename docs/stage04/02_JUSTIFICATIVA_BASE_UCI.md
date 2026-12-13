# 02 · Por que estudar a UCI 350?

**Decisão metodológica.** Investigar o comportamento de clientes que já têm cartão. A pergunta passa a ser se os registros de abril a setembro de 2005 ajudam a ordenar o risco do evento publicado para o mês seguinte. A investigação deixa de tratar da entrada de novos solicitantes. Essa mudança permite definir recorrência sobre uma janela explícita.

## Identidade e alcance

| Pergunta | Resposta documentada e limite |
|---|---|
| Quem e onde? | I-Cheng Yeh, [Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), UCI Machine Learning Repository, [DOI do conjunto](https://doi.org/10.24432/C55S3H). Clientes de cartão em Taiwan. Não há desenho amostral que sustente extrapolação ao Brasil, a outro banco ou a recusados |
| Quando? | Registros mensais de abril a setembro de 2005. O mês seguinte é outubro de 2005, também indicado no §3.1 do artigo de origem. A ficha recomenda citação de 2009 e informa doação em 25/01/2016 |
| Qual a unidade? | Um registro com seis meses em colunas. 30.000 registros × 25 campos no CSV. ID, 23 explicativas e Y. Não são 180 mil casos independentes |
| Qual o alvo? | Y vale 1 para default segundo o fornecedor, 0 em caso contrário. O campo de resposta da planilha indica o mês seguinte. A ficha não estabelece para nosso uso uma regra detalhada de dias de mora, saldo mínimo ou cura |
| O que está disponível? | Limite de crédito individual e suplementar em NT$, perfil demográfico, seis estados, seis faturas e seis pagamentos. Não há renda, custo, perda realizada nem carimbo de atualização de limite |
| Quais os direitos indicados? | A ficha distribui sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Crédito a Yeh e à UCI. Aqui usamos seleção de registros, renomeação, agregações e gráficos próprios. Os pacotes trazem o caminho oficial de aquisição, sem microdados |

**Integridade e isolamento.** [Origem e hashes](../../data/metadata/stage02_sources.json) e [manifesto de divisão](../../data/metadata/stage02_splits.json) congelados na etapa 2. A partição estratificada com semente 20261212 tem 24.000 casos de desenvolvimento e 6.000 reservados. Os diagnósticos a seguir usam apenas os primeiros, com 5.309 eventos (22,12%). Acesso por development(), validação da impressão digital do arquivo, das posições autorizadas e do complemento.

## Por que a troca se justifica

A seleção anterior examinou 14 bases. A [matriz histórica](../../results/dataset_selection/comparison.csv) registra uma triagem local com pesos opinativos. Ela organiza objeções, sem certificar qualidade. A South German Credit oferece documentação corrigida, mas 17 dos 20 campos já eram categóricos ou discretizados na auditoria e a transformação do montante era desconhecida. Não obtivemos o pacote original do HELOC pelas vias consultadas. As condições de acesso impediram a auditoria equivalente das competições citadas na etapa 2. Nada disso demonstra inferioridade intrínseca das alternativas.

No desafio de aquisição não sabemos sequer se as consultas mensais e anuais se referem a janelas encaixadas. Aqui é possível definir “em quantos dos cinco meses anteriores houve código positivo?” sem adivinhar a unidade. Podemos então perguntar quando essa contagem merece a expressão “recorrente”. A resposta exige distinguir **uma quantidade definida**, **uma interpretação linguística** e **uma associação observada**. Essa separação é a principal vantagem didática.

Há objeções importantes. Os códigos −2 e 0 não são definidos no texto da ficha. Existem montantes negativos e perfis repetidos. O limite pode refletir decisões anteriores do emissor. O último pagamento não está ligado a uma fatura por chave de liquidação. A divisão aleatória dentro de um único período não testa mudança temporal. A [análise por atributo](03_ANALISE_DAS_VARIAVEIS.md) descreve o tamanho de cada problema.

## Que trabalhos usaram a base?

O vínculo foi verificado no texto ou na declaração de dados. Identificação nominal e dimensional não prova identidade byte a byte, limpeza igual ou mesma divisão. Os quatro usos posteriores estão separados da publicação de origem.

| Fonte e local de verificação | Pergunta e método | Vínculo e cautela |
|---|---|---|
| [Yeh e Lien, 2009](https://doi.org/10.1016/j.eswa.2007.12.020), §3.1, p. 2475 | Comparam seis métodos e confrontam probabilidades previstas com frequências suavizadas após ordenação | Artigo associado pela UCI. Descreve **25.000** observações. Não afirmar que reproduz os 30.000 do depósito |
| [Bhandary e Ghosh, 2025](https://www.mdpi.com/1911-8074/18/1/23), método e disponibilidade | Comparam análise discriminante, logística, SVM, floresta, XGBoost e rede profunda com divisão 80/20 e validação cruzada relatada | Indicam expressamente o DOI C55S3H e 30.000 usuários. Motivam os controles convencionais |
| [Ellis, 2026](https://www.mdpi.com/1911-8074/19/9/674), `3.1 e 5 | Audita disparidades com logística, floresta, XGBoost e perceptron multicamadas em validação repetida | Identifica a UCI de Taiwan e 30.000 observações. A contagem de 24 atributos após retirar ID no texto não substitui os 23 preditores da ficha. A outra base mede decisão hipotecária |
| [Li et al., 2026](https://doi.org/10.3389/fnbot.2026.1899676), tabela 1 e `6.1–6.2 | Usam agrupamento, similaridades fuzzy e combinação de classificadores de hipersuperfície em dez dobras | Default of Credit Card Clients, UCI, 30.000 × 23. É uso fuzzy confirmado, com mecanismo diferente de regras linguísticas Mamdani |
| [Baesens et al., 2026](https://arxiv.org/html/2605.18147v1), linha PD2 | Comparam modelos tabulares pré-treinados e classificadores convencionais em várias bases | Taiwan Credit Card, UCI, 30.000 × 23. Preprint v1. Desempenho médio entre bases não é resultado específico de Taiwan |

A bibliografia demonstra uso científico e fornece contrapontos. Não valida os códigos ausentes ou a superioridade de uma arquitetura. Para conferir o nível de acesso, veja a [revisão](08_REVISAO_BIBLIOGRAFICA.md) e o [registro](../../results/stage04/fontes.csv).
