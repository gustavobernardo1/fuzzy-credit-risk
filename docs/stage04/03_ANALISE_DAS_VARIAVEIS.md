# 03 · Ler uma conta de cartão ao longo de seis meses

**Como estudar.** Escolha um campo no calendário, leia sua definição no dicionário abaixo e procure sua linha na tabela de quantidades ou de códigos. O [caderno exploratório](../../notebooks/stage04/01_analise_exploratoria.ipynb) reconstrói os agregados. A [ficha UCI, Additional Variable Information](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) é a fonte das definições de X1–X23 e Y. ID é a chave indicada na tabela da ficha. Os nomes X são do CSV. Os nomes descritivos seguem o mapeamento da etapa 2. As derivações propostas são nossas.

## Calendário e construção

| 2005 | Estado registrado | Demonstrativo em NT$ | Pagamento no mês em NT$ |
|---|---|---|---|
| Abril | X11 · PAY_6 | X17 · BILL_AMT6 | X23 · PAY_AMT6 |
| Maio | X10 · PAY_5 | X16 · BILL_AMT5 | X22 · PAY_AMT5 |
| Junho | X9 · PAY_4 | X15 · BILL_AMT4 | X21 · PAY_AMT4 |
| Julho | X8 · PAY_3 | X14 · BILL_AMT3 | X20 · PAY_AMT3 |
| Agosto | X7 · PAY_2 | X13 · BILL_AMT2 | X19 · PAY_AMT2 |
| Setembro | X6 · PAY_0 | X12 · BILL_AMT1 | X18 · PAY_AMT1 |
| Outubro | Y, evento no mês seguinte | — | — |

**Fato documentado.** PAY_1 não é coluna da série. O salto de nome entre PAY_0 e PAY_2 não pula agosto. Nos seis estados, −1 indica pagamento em dia, 1 a 8 codificam meses de atraso e 9 reúne nove ou mais. −2 e 0 aparecem no arquivo e carecem de definição nessa ficha. No ramo positivo a distância até 9 é censurada. Não calcular média dos códigos brutos como média de meses. A UCI descreve montantes por mês, sem especificar conciliação entre pagamentos e faturas, dia de corte, estornos, mínimos contratuais ou agregação de transações. Para os dados de perfil não há processo de aferição detalhado. Essas lacunas se aplicam a cada linha correspondente.

**Resultado computacional.** Nas 24.000 posições autorizadas, ID é único e removido antes da análise. Não há células ausentes em nenhum dos 25 campos. Códigos extras são valores presentes com significado incerto. ID tem 24.000 níveis com uma ocorrência cada. Quantis, outliers e taxas individuais por chave não teriam interpretação útil. Y tem 18.691 zeros e 5.309 uns. Para ele e para as demais categorias, raridade substitui a ideia de outlier por distância. Não se interpreta a associação de Y consigo próprio.

## Quatro investigações que mudam a interpretação

### 1 · Que evidência há de atraso?

Em setembro, 11.741 registros têm código 0 e 2.185 têm −2. Dos últimos, 1.474 têm fatura positiva e 546, fatura zero. A hipótese “−2 implica fatura zero” é incompatível com os dados. Isso tampouco prova que houve novas compras. Entre 5.515 com código positivo, 1.355 têm fatura não positiva. A data do registro e a dívida de origem podem diferir. Os [contadores da etapa 2](../../results/dataset_selection/uci350_consistency_checks.csv) dão entre 681 e 1.324 saltos superiores a uma unidade entre meses adjacentes na codificação analisada. Não atribuímos a eles uma causa bancária. Para interpretações, a coluna de comentários desse arquivo histórico contém hipóteses que a ficha não confirma.

R soma indicadores de código positivo de abril a agosto. Os 17.789 casos com R=0 têm 14,29% de eventos. Para R=1 são 808/2.665 (30,32%). R=3 dá 54,76% e R=4 dá 51,14%. Há tendência geral e uma inversão local. R=5 alcança 69,98%. Na janela de **seis** meses, a taxa vai de 11,69% com zero positivo a 70,35% com seis. São variáveis distintas. Separar setembro permite contrastar persistência e situação recente.

![Taxas e intervalos de Wilson para o estado de setembro e a recorrência anterior](../../results/stage04/taxas.png)

Laranja identifica os dois códigos sem definição, cinza tracejado a taxa de desenvolvimento. Barras de incerteza são intervalos pontuais de Wilson de 95% sob independência, sem ajuste para múltiplas inspeções. As [taxas completas](../../results/stage04/taxas.csv) incluem denominadores, eventos e intervalos.

### 2 · O limite mede a pressão financeira?

LIMIT_BAL varia de 10.000 a 1.000.000 NT$, com mediana de 140.000. A taxa de evento cai de 31,50% no grupo até 50 mil a 13,83% acima de 240 mil. Limite pode refletir seleção do emissor. Conceder mais crédito não tem efeito causal estimado aqui.

A razão descritiva U = BILL_AMT1 / LIMIT_BAL é definida em todos os casos. Há 474 U negativos (16,03% de eventos), 1.594 zeros (27,35%), 20.224 em (0,1] (21,19%) e 1.708 acima de 1 (29,98%). O máximo chega a aproximadamente 6,455. Isso não prova estouro contratual. A ficha não data o denominador. Truncar em [0,1] apagaria os extremos e não resolveria o problema temporal. D10 e D15 vedam U e X1 no modelo.

### 3 · Fatura e pagamento são a mesma coisa?

Há 1.564 casos com alguma fatura negativa. O mínimo é −339.603 NT$ em abril. Estorno, saldo credor ou convenção contábil são conjecturas. Preservamos sinal. Nenhum pagamento é negativo. Em setembro, o pagamento mediano é 2.100 NT$ e 4.230 pagamentos são zero. Pagar mais pode refletir mais dívida inicial. Somar pagamentos mede fluxo bruto. Somar faturas pode contar um saldo carregado mais de uma vez.

Em 783 casos, a soma das partes positivas das faturas é zero. Uma razão com esse denominador seria indefinida. Nos 651 com as seis faturas e os seis pagamentos iguais a zero, houve 243 eventos (37,33%). Chamar o grupo de “inativo e seguro” seria injustificado. Nem a razão com pagamento do mês seguinte prova qual fatura foi quitada.

### 4 · O histórico repete informação?

A correlação de postos entre faturas de setembro e agosto é 0,910. Entre pagamentos desses meses é 0,505. Pagamento de setembro e fatura de agosto têm ρ = 0,631. A associação é compatível com defasagem, insuficiente para provar pareamento. R e S têm ρ = 0,546. Entre os 18 campos mensais há 854 registros excedentes em perfis idênticos. Isso cria dependência potencial nas dobras aleatórias. Não são 854 duplicatas pessoais comprovadas. O controle agrupado de C2 estudou outro contraste e não valida automaticamente os atuais.

![Mapas de Spearman por mês](../../results/stage04/postos.png)

**Leitura das tabelas.** Nos campos quantitativos, extremos ficam abaixo de Q1 − 1,5 IQR ou acima de Q3 + 1,5 IQR, com IQR = Q3 − Q1. São alertas descritivos, sem remoção. Quartis referem-se à amostra, não a limites financeiros. A idade ilustra o risco de usar só correlação, pois tem ρ próximo de zero com Y e taxas maiores nos grupos extremos. Consulte [perfil numérico](../../results/stage04/perfil.csv), [relações de postos](../../results/stage04/postos.csv) e [composição demográfica](../../results/stage04/composicao.csv). Nem diferenças por grupo nem retirar a demografia resolvem a questão de equidade.

<!-- tabelas -->

## Dicionário dos 25 campos

| Campo | Tradução | Definição UCI | Domínio, tipo e unidade | Significado e limite | Derivação possível |
|---|---|---|---|---|---|
| ID | Identificador | Chave de registro | inteiro nominal, sem unidade | Sem interpretação financeira. Geração desconhecida | Só unicidade |
| X1 · LIMIT_BAL | Limite concedido | Crédito individual e familiar suplementar | NT$, inteiro positivo observado | Disponibilidade contratada, data de atualização desconhecida | Fatura/limite só para auditoria |
| X2 · SEX | Sexo registrado | 1 masculino, 2 feminino | nominal {1,2}, código | Perfil sensível, sem mecanismo de risco demonstrado | Apenas estratos de auditoria |
| X3 · EDUCATION | Escolaridade | 1 pós-graduação, 2 universidade, 3 ensino médio, 4 outros | categorias 1–4 e extras 0,5,6 | Ordem incompleta. Não mede renda ou anos de estudo | Separar extras em auditoria |
| X4 · MARRIAGE | Estado civil | 1 casado, 2 solteiro, 3 outros | nominal 1–3 e extra 0 | Sem medida de dependência econômica | Estratos descritivos |
| X5 · AGE | Idade | Idade registrada em anos | inteiro não negativo, anos | Perfil sensível. Data de referência desconhecida | Faixas de auditoria |
| X6 · PAY_0 | Estado de pagamento de setembro | Situação mensal, setembro, estado mais recente | código misto, meses só em 1–9 | Atraso positivo documentado. −2 e 0 sem definição | S recente |
| X7 · PAY_2 | Estado de pagamento de agosto | Situação mensal, 1 mês(es) antes de setembro | código misto, meses só em 1–9 | Atraso positivo documentado. −2 e 0 sem definição | Indicador positivo para R |
| X8 · PAY_3 | Estado de pagamento de julho | Situação mensal, 2 mês(es) antes de setembro | código misto, meses só em 1–9 | Atraso positivo documentado. −2 e 0 sem definição | Indicador positivo para R |
| X9 · PAY_4 | Estado de pagamento de junho | Situação mensal, 3 mês(es) antes de setembro | código misto, meses só em 1–9 | Atraso positivo documentado. −2 e 0 sem definição | Indicador positivo para R |
| X10 · PAY_5 | Estado de pagamento de maio | Situação mensal, 4 mês(es) antes de setembro | código misto, meses só em 1–9 | Atraso positivo documentado. −2 e 0 sem definição | Indicador positivo para R |
| X11 · PAY_6 | Estado de pagamento de abril | Situação mensal, 5 mês(es) antes de setembro | código misto, meses só em 1–9 | Atraso positivo documentado. −2 e 0 sem definição | Indicador positivo para R |
| X12 · BILL_AMT1 | Fatura de setembro | Valor do demonstrativo | NT$, inteiro com sinal | Montante faturado, sem composição ou causa dos negativos | Sinal e variação mensal |
| X13 · BILL_AMT2 | Fatura de agosto | Valor do demonstrativo | NT$, inteiro com sinal | Montante faturado, sem composição ou causa dos negativos | Sinal e variação mensal |
| X14 · BILL_AMT3 | Fatura de julho | Valor do demonstrativo | NT$, inteiro com sinal | Montante faturado, sem composição ou causa dos negativos | Sinal e variação mensal |
| X15 · BILL_AMT4 | Fatura de junho | Valor do demonstrativo | NT$, inteiro com sinal | Montante faturado, sem composição ou causa dos negativos | Sinal e variação mensal |
| X16 · BILL_AMT5 | Fatura de maio | Valor do demonstrativo | NT$, inteiro com sinal | Montante faturado, sem composição ou causa dos negativos | Sinal e variação mensal |
| X17 · BILL_AMT6 | Fatura de abril | Valor do demonstrativo | NT$, inteiro com sinal | Montante faturado, sem composição ou causa dos negativos | Sinal e base da variação até maio |
| X18 · PAY_AMT1 | Pagamento de setembro | Valor pago no mês | NT$, inteiro ≥ 0 observado | Fluxo financeiro. Não identifica a dívida liquidada | Soma e indicador de zero |
| X19 · PAY_AMT2 | Pagamento de agosto | Valor pago no mês | NT$, inteiro ≥ 0 observado | Fluxo financeiro. Não identifica a dívida liquidada | Soma e indicador de zero |
| X20 · PAY_AMT3 | Pagamento de julho | Valor pago no mês | NT$, inteiro ≥ 0 observado | Fluxo financeiro. Não identifica a dívida liquidada | Soma e indicador de zero |
| X21 · PAY_AMT4 | Pagamento de junho | Valor pago no mês | NT$, inteiro ≥ 0 observado | Fluxo financeiro. Não identifica a dívida liquidada | Soma e indicador de zero |
| X22 · PAY_AMT5 | Pagamento de maio | Valor pago no mês | NT$, inteiro ≥ 0 observado | Fluxo financeiro. Não identifica a dívida liquidada | Soma e indicador de zero |
| X23 · PAY_AMT6 | Pagamento de abril | Valor pago no mês | NT$, inteiro ≥ 0 observado | Fluxo financeiro. Não identifica a dívida liquidada | Soma e indicador de zero |
| Y | Default no mês seguinte | 1 sim, 0 não | binária {0,1}, indicador | Evento publicado. Critério operacional incompleto | Somente taxas agregadas |

## Quantidades no desenvolvimento

Quartis com interpolação linear. As quatro taxas são percentuais de Y = 1 nos grupos do menor para o maior, com empates preservados. As cercas estão explicadas acima. A última coluna dá a correlação de postos com o campo indicado.

| Campo | Mín. a máx. | Q1 / mediana / Q3 | Zeros / negativos | Extremos inf. / sup. | Taxas Q1 a Q4 (%) | Par e ρ |
|---|---|---|---|---|---|---|
| LIMIT_BAL | 10.000 a 1.000.000 | 50.000,00 / 140.000,00 / 240.000,00 | 0 / 0 | 0 / 143 | 31,50 / 24,64 / 17,83 / 13,83 | AGE · 0,190 |
| AGE | 21 a 79 | 28,00 / 34,00 / 41,00 | 0 / 0 | 0 / 220 | 23,88 / 18,87 / 21,78 / 23,88 | LIMIT_BAL · 0,190 |
| BILL_AMT1 | -165.580 a 964.511 | 3.608,00 / 22.281,00 / 67.124,75 | 1594 / 474 | 2 / 1925 | 23,26 / 22,92 / 22,08 / 20,22 | BILL_AMT2 · 0,910 |
| BILL_AMT2 | -67.526 a 983.931 | 2.985,75 / 21.061,50 / 63.557,50 | 1984 / 542 | 0 / 1934 | 22,70 / 22,77 / 22,52 / 20,50 | BILL_AMT3 · 0,906 |
| BILL_AMT3 | -61.506 a 1.664.089 | 2.743,75 / 20.035,00 / 59.873,50 | 2290 / 515 | 0 / 1975 | 23,05 / 21,79 / 23,06 / 20,58 | BILL_AMT4 · 0,903 |
| BILL_AMT4 | -170.000 a 891.586 | 2.331,25 / 19.021,50 / 54.197,50 | 2556 / 545 | 2 / 2117 | 22,52 / 21,67 / 23,62 / 20,68 | BILL_AMT5 · 0,902 |
| BILL_AMT5 | -81.334 a 927.171 | 1.782,00 / 18.068,50 / 49.945,50 | 2788 / 518 | 1 / 2191 | 23,01 / 20,50 / 24,57 / 20,40 | BILL_AMT6 · 0,901 |
| BILL_AMT6 | -339.603 a 961.664 | 1.268,50 / 17.036,00 / 48.942,00 | 3226 / 540 | 5 / 2177 | 22,68 / 20,17 / 24,88 / 20,75 | BILL_AMT5 · 0,901 |
| PAY_AMT1 | 0 a 873.552 | 979,75 / 2.100,00 / 5.003,00 | 4230 / 0 | 0 / 2184 | 32,07 / 22,19 / 20,10 / 14,09 | PAY_AMT2 · 0,505 |
| PAY_AMT2 | 0 a 1.684.259 | 839,75 / 2.010,00 / 5.000,00 | 4302 / 0 | 0 / 2224 | 30,83 / 23,13 / 20,86 / 13,47 | PAY_AMT3 · 0,512 |
| PAY_AMT3 | 0 a 896.040 | 390,00 / 1.800,00 / 4.500,00 | 4761 / 0 | 0 / 2091 | 30,20 / 22,73 / 21,14 / 14,37 | PAY_AMT4 · 0,516 |
| PAY_AMT4 | 0 a 621.000 | 300,00 / 1.500,00 / 4.003,00 | 5094 / 0 | 0 / 2390 | 29,53 / 23,66 / 20,05 / 15,09 | PAY_AMT5 · 0,533 |
| PAY_AMT5 | 0 a 426.529 | 243,00 / 1.500,00 / 4.021,25 | 5399 / 0 | 0 / 2370 | 28,65 / 23,43 / 20,85 / 15,55 | PAY_AMT6 · 0,549 |
| PAY_AMT6 | 0 a 528.666 | 105,00 / 1.500,00 / 4.000,00 | 5743 / 0 | 0 / 2351 | 29,16 / 23,71 / 20,60 / 14,84 | PAY_AMT5 · 0,549 |

## Códigos no desenvolvimento

Cada entrada mostra código → n (taxa de evento). 4+ reúne somente os atrasos positivos de 4 em diante para evitar taxas com poucos casos. Nos estados PAY_3 e PAY_4 o código 1 ocorre apenas três e duas vezes, respectivamente. Não interpretar essas proporções como estimativas estáveis. Todos os níveis e contagens permanecem em [frequências](../../results/stage04/frequencias.csv).

| Campo | Distribuição e associação com Y | Relação com outro campo |
|---|---|---|
| SEX | 1 → 9.499 (23,91%) · 2 → 14.501 (20,95%) | Idade mediana por código na mesma ordem, 35,0 / 33,0 |
| EDUCATION | 0 → 12 (0,00%) · 1 → 8.473 (19,38%) · 2 → 11.275 (23,71%) · 3 → 3.893 (24,87%) · 4 → 93 (5,38%) · 5 → 218 (6,42%) · 6 → 36 (19,44%) | Idade mediana por código na mesma ordem, 39,5 / 32,0 / 33,0 / 40,0 / 32,0 / 34,0 / 45,0 |
| MARRIAGE | 0 → 42 (11,90%) · 1 → 10.929 (23,55%) · 2 → 12.776 (20,84%) · 3 → 253 (26,88%) | Idade mediana por código na mesma ordem, 37,0 / 39,0 / 29,0 / 43,0 |
| PAY_0 | -2 → 2.185 (13,46%) · -1 → 4.559 (17,02%) · 0 → 11.741 (12,65%) · 1 → 3.025 (33,72%) · 2 → 2.130 (69,25%) · 3 → 253 (75,89%) · 4+ → 107 (62,62%) | Positivo × PAY_2 positivo, ρ 0,668 |
| PAY_2 | -2 → 3.010 (18,31%) · -1 → 4.847 (16,32%) · 0 → 12.535 (15,76%) · 1 → 25 (20,00%) · 2 → 3.179 (55,02%) · 3 → 277 (61,37%) · 4+ → 127 (52,76%) | Positivo × PAY_3 positivo, ρ 0,620 |
| PAY_3 | -2 → 3.238 (18,56%) · -1 → 4.811 (15,61%) · 0 → 12.567 (17,51%) · 1 → 3 (33,33%) · 2 → 3.066 (51,01%) · 3 → 196 (57,14%) · 4+ → 119 (66,39%) | Positivo × PAY_4 positivo, ρ 0,621 |
| PAY_4 | -2 → 3.469 (19,40%) · -1 → 4.577 (16,21%) · 0 → 13.155 (18,21%) · 1 → 2 (50,00%) · 2 → 2.522 (52,02%) · 3 → 137 (63,50%) · 4+ → 138 (71,01%) | Positivo × PAY_5 positivo, ρ 0,666 |
| PAY_5 | -2 → 3.641 (20,08%) · -1 → 4.439 (16,38%) · 0 → 13.550 (18,62%) · 2 → 2.097 (54,65%) · 3 → 139 (60,43%) · 4+ → 134 (73,13%) | Positivo × PAY_6 positivo, ρ 0,664 |
| PAY_6 | -2 → 3.888 (20,32%) · -1 → 4.593 (16,92%) · 0 → 13.050 (18,70%) · 2 → 2.221 (50,70%) · 3 → 141 (66,67%) · 4+ → 107 (75,70%) | Positivo × PAY_5 positivo, ρ 0,664 |
