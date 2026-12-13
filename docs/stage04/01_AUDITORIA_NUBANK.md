# 01 · O que podemos concluir sobre o desafio atribuído ao Nubank?

**Parecer para 15/12/2026.** Recomendamos conservar este material para ensinar auditoria e usar outra base para estudar conceitos graduais de risco. Há duas razões independentes. A documentação não dá significado financeiro suficientemente preciso a várias medições. O procedimento do notebook permite que cópias da mesma observação participem do treino e da avaliação. Corrigir o segundo problema deixaria o primeiro em aberto.

## 1. De onde veio o arquivo

**Fato documentado.** O [enunciado preservado em espelho pessoal](https://github.com/luanprates/nubank-challenge/blob/677e743a85f11e95c3748cd2613fd4ef847cfcca/questions.md) se apresenta como Data Challenge 2018. Distingue aquisição, gastos e fraude e diz que os registros seguem características de dados reais sem corresponder a pessoas reais. A [rubrica](https://github.com/luanprates/nubank-challenge/blob/677e743a85f11e95c3748cd2613fd4ef847cfcca/rubric.md) pede previsão por identificador. Atribuímos o nome ao enunciado. Não autenticamos uma publicação institucional, uma carteira real ou um processo específico de anonimização.

**Resultado da auditoria de integridade.** O CSV de treino apontado nas células 2 e 5 e a cópia da revisão 677e743… do espelho tiveram o mesmo SHA-256 na verificação anterior. Isso identifica a cópia estudada. Falta um hash contemporâneo à execução histórica. O [manifesto](../../data/metadata/sources.json) permite conferir os arquivos. Sem licença de redistribuição comprovada, omitimos brutos, enunciado e anexo dos pacotes.

| Objeto | Dimensões | O que é verificável |
|---|---:|---|
| acquisition_train.csv | 45.000 × 43 | 35.080 False, 6.661 True, 3.259 sem resposta de default |
| acquisition_test.csv | 19.592 × 41 | Sem os dois alvos. Não permite medir acerto local |
| Anexo de ML | 60 células, 31 saídas e 8 figuras | Código e saídas salvas. Ordem efetiva não recuperável |

**Definição da resposta.** target_default identifica inadimplência observada segundo o desafio. Faltam atraso mínimo, janela de desempenho, marco inicial, tratamento de contratos censurados e regra para recusados. Desconhecemos o mecanismo que torna 7,24% dos rótulos ausentes. Transformá-los em False alteraria o problema. Também faltam exposições, perdas e custos verificáveis para passar de previsão a decisão. Não interpretar o rótulo como atraso de 90 dias em um ano.

## 2. O que pertence à base

Os 43 campos estão descritos no [catálogo semântico](../../data/metadata/semantics.psv). Esta leitura agrupa os problemas por função.

| Família | Exemplos | Objeção ao uso linguístico |
|---|---|---|
| Chaves e desfechos | ids, telefone, target_default, target_fraud | Chave individual, resposta e outra marcação são inadequadas como entradas |
| Avaliações de terceiros | score_1 a score_6, risk_rate, consultas, indicador de e-mail | Falta fórmula, direção ou instante. Um escore entre 0 e 1 não certifica probabilidade |
| Condições financeiras | income, reported_income, credit_limit, montante e prazo anteriores | Unidades e periodicidade da renda incertas. O enunciado situa o limite inicial após aprovação, mas sua correspondência exata com a coluna não foi comprovada |
| Histórico | contas, reclamações, falências, empréstimos em atraso | Possível redundância e caudas com pouco suporte |
| Perfil e aquisição | endereço, canal, profissão, habitação, hora, tempo no fluxo, tags | Categorias, proxies de grupos e relógio ambíguo. Não codificar vulnerabilidade por suposição |

**Resultado computacional reutilizado.** As contagens seguintes usam somente os 33.392 casos de desenvolvimento da etapa 1, entre eles 5.329 eventos. O restante rotulado foi reservado. Consulte [perfil](../../results/tables/profile.csv), [correlações](../../results/tables/correlations.csv) e [dobras](../../results/tables/folds.csv).

- Em 33.341 pares finitos, a correlação de postos entre renda declarada e estimada foi 0,00176. Houve 51 infinitos na declarada. Entre os finitos acima de 200 mil, 249 ocorrências ocupam só cinco valores. A estimada tem mediana 60.935,09 na escala do arquivo. Sem unidade, período e referência verdadeira, chamar 60 mil de renda mensal alta ou inferir fraude da diferença seria especulativo.
- n_issues coincide com n_accounts em 24.048 de 24.560 observações conjuntas. A correlação de postos chega a 0,99904. Somar as duas poderia duplicar uma informação. A razão da coincidência permanece desconhecida.
- Consultas mensais superam anuais em 13.890 de 22.182 pares. Seria uma contradição se fossem contagens aninhadas do mesmo evento com a mesma data de corte. Essa condição não está assegurada.
- Cada um dos 35 códigos de score_2 corresponde a só um dos sete de score_1. Essa relação empírica não determina uma ordem financeira. credit_limit falta em 10.558 registros.

**Evidência exploratória anterior.** Em cinco dobras com agrupamento e taxas suavizadas ajustados no treino, as AUCs médias isoladas foram 0,662 para score_2, 0,546 para renda estimada e 0,498 para declarada. O melhor ordenamento entre esses três vem justamente de códigos opacos. Uma boa associação não fornece âncoras para dizer “alto”. Uma associação fraca também não exclui interações. Trata-se de triagem univariada.

## 3. O que pertence ao notebook

**Inspeção estática, sem reexecução.** Numeração de células a partir de 1. O anexo preservado tem SHA-256 `567351a9e58cb004227f9cdf9b26ba88e9f00516d3fd3c8981e3810587caf647`. Os problemas abaixo poderiam ocorrer até com uma base perfeitamente documentada.

| Células | Operação observada | Efeito metodológico |
|---|---|---|
| 16–23 | Retira alvos ausentes e renda infinita. Mantém limite. Imputa por medianas e frequências globais | Exclusão adicional de 66 rotulados, inclusive 11 eventos. O treino aprende a distribuição da futura validação |
| 19–21 | Série sorteada com índice novo, fillna alinhado pelo índice antigo, complemento pela moda | Índices 1 e 9 faltantes e sorteios indexados 0 e 1 preencheriam só 1. len(col.isnull()) conta linhas. Zero NA ao fim não comprova o sorteio pretendido |
| 24–47 | Observa taxas na coorte inteira antes de escolher hora ≤ 6. Aprende vocabulário de tags e categorias globalmente | Seleção informada pelos rótulos e suporte observado fora do treino. Hora 24 e Facebook ausente recebem interpretações sem validação |
| 48–52 | Faz outra divisão após sobreamostrar. Escala antes das dobras internas. Ramos natural e balanceado usam tratamentos distintos | A primeira divisão não protege a segunda. Cópias podem atravessar treino, validação e teste |
| 53–59 | Buscas sucessivas sem sementes recuperáveis, profundidade 9 escolhida e omitida no final | Seleção sem avaliação aninhada, configuração final diferente. A floresta com 400 árvores não reproduz toda a escolha |
| 59–60 | Acurácia 0,98 arredondada e AUC 0,9803027 com predict | Composição artificial do teste e perda da ordenação dentro de cada classe prevista |

### Por que os 98% não respondem à pergunta de generalização

Após limpeza sobraram 35.025 negativos e 6.650 positivos. O ramo balanceado sorteou **35.025 ocorrências positivas com reposição antes de dividir**. Imagine a mesma solicitação aparecer quatro vezes. Uma cópia na avaliação pode ser reconhecida a partir das outras três. O teste salvo tem 8.841 positivos e 8.672 negativos. Pelo princípio das gavetas, há ao menos 8.841 − 6.650 = **2.191 repetições excedentes de origem positiva dentro do teste**. Isso sozinho não revela a interseção realizada com o treino.

**Cálculo condicional.** Sob sorteios uniformes independentes e partição independente, os 26.184 sorteios positivos de treino deixam de fora uma origem fixada com probabilidade $(1-1/6650)^{26184}$. Logo a chance de uma ocorrência positiva de teste ter origem também no treino é aproximadamente **98,05%**. A proximidade com a acurácia é coincidência numérica. Sem índices históricos não sabemos a sobreposição realizada nem o tamanho do viés. Subtrair percentuais não recupera o desempenho válido.

O teste é quase meio a meio. A acurácia depende da prevalência π por $π\,TPR+(1-π)\,TNR$. Mesmo sem cópias, trocar π já alteraria a pergunta. Com apenas previsões binárias, a curva ROC linear entre os extremos e (FPR,TPR) tem área $(1+TPR-FPR)/2$, igual à acurácia balanceada. A célula 51 registra AUC interna de 0,699608 na floresta natural e 0,987680 na balanceada. Mudaram amostras, prevalência e processamento. Esse contraste não estima o benefício isolado da sobreamostragem.

**Decisão.** Preservar a base como estudo de auditoria, seleção e reprodutibilidade. Uma reanálise exigiria dividir origens antes de ajustar transformações, reamostrar só o treino local e avaliar escores na prevalência natural. Para estudar a fronteira entre “ocasional” e “recorrente”, preferimos o calendário documentado da [UCI](02_JUSTIFICATIVA_BASE_UCI.md). Essa troca muda a população e a pergunta de pesquisa.
