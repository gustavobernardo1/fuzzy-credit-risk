# Quando a representação fuzzy ajuda a prever inadimplência?

Etapa 3 • Reunião de 15 de dezembro de 2026 • Experimentos de 12 de dezembro • Taiwan, cartão de crédito, UCI 350

## Resposta para a reunião

**A interpolação recuperou diferenças que os intervalos rígidos apagavam.** Em 24.000 registros de desenvolvimento, a representação fuzzy aditiva reduziu o Brier de 0,137250 para 0,136206 em comparação com a discretização de mesma dimensão. Em todas as 15 dobras o sinal foi favorável. Uma spline linear com os mesmos nós reproduziu as previsões. Uma base quadrática obteve 0,136160. A evidência sustenta a utilidade da flexibilidade local e deixa em aberto qualquer vantagem própria da interpretação linguística.

**O contraste mais informativo ocorreu no primeiro mês com código positivo.** Há 2.665 clientes com exatamente um mês nessa condição entre abril e agosto. Para eles, a frequência observada foi 30,32%. A previsão média foi 22,34% ao agrupar um mês com zero, 33,87% ao agrupá-lo com dois e três, e 28,51% ao interpolar. Esse subconjunto representa 11,10% do desenvolvimento e concentra 67,63% da diferença líquida de Brier entre as duas representações iniciais.

**A escolha das interações também importa.** O sistema Takagi–Sugeno com 12 regras sobre recorrência e volume pago quase não alterou o erro do aditivo. Permitir que o efeito da recorrência dependesse do estado de setembro reduziu erros locais e levou o Brier a 0,135819, sem ganho claro em precisão média. O boosting com os históricos mensais completos obteve o menor Brier observado, 0,134966, com mais informação de entrada.

**Alcance.** Evidência exploratória em uma população e um mês. Os 6.000 registros da reserva permaneceram fora da análise. Nenhum ponto de corte, modelo final, política de crédito ou ganho econômico foi estabelecido.

![Contrastes pareados de Brier por mil](../../results/stage03/figuras/contrastes.png)

## 1. Por que esta base

**Fato documentado.** A [UCI 350, I-Cheng Yeh](https://archive.ics.uci.edu/dataset/350/defa) disponibiliza 30.000 observações de clientes de cartão em Taiwan, 23 campos explicativos e um alvo binário, sob CC BY 4.0. Usamos um subconjunto de registros e colunas, transformações e agregados próprios. Os históricos mensais vão de abril a setembro de 2005. O desfecho é o indicador publicado de inadimplência no mês seguinte, compatível com outubro. A ficha não fixa aqui uma regra verificável de dias de atraso para o desfecho.

**Objeção à etapa anterior.** [Yeh e Lien, 2009, §3.1](https://bradzzz.gitbooks.io/ga-seattle-dsi/content/dsi/dsi_05_classification_databases/2.1-lesson/assets/datasets/DefaultCreditCardClients_yeh_2009.pdf#page=3) descrevem 25.000 observações. O depósito contém 30.000. A origem da diferença continua desconhecida. O artigo fornece contexto e evidência de utilização científica. Este trabalho não reproduz a amostra nem o desempenho dos autores. Tampouco é possível certificar o instante de cada lançamento por cliente. O estudo simula uma previsão após a observação de setembro.

**Give Me Some Credit.** [Martin, Khawaji e Sujatha, 2026, §3.1](https://doi.org/10.15240/tul/001/2026-5-005) descrevem 150 mil observações, dez preditores e atraso de pelo menos 90 dias em dois anos. Renda mensal, utilização e razão dívida/renda favoreceriam uma pergunta sobre capacidade de pagamento. [Chen, 2025, tabela 1](https://content.scirp.org/pdf/jcc_1733178.pdf#page=4) reporta máximos de 98 nas três contagens de atraso e valores extremos em razões. Isso pede auditoria de códigos e denominadores. Não há confirmação própria do significado de 96 ou 98. A [listagem oficial](https://www.kaggle.com/api/v1/competitions/data/list/GiveMeSomeCredit) respondeu HTTP 401 sem autenticação. Não obtivemos a base, não usamos espelhos e não comparamos métricas entre esses horizontes. Sua vantagem amostral não resolve a questão de acesso e semântica.

**Decisão metodológica.** Escolhemos a UCI pela origem verificável, reserva previamente fixada, calendário mensal e coexistência de variáveis discretas e monetárias. A base Nubank foi mantida como auditoria de vazamento. A reamostragem anterior à divisão, o uso do alvo na engenharia e a AUC de decisões binárias tornam os 98% históricos inadequados para comparação. A UCI 573 tem só 800 casos de desenvolvimento e forte pré-discretização. Não transportamos conclusões sobre aquisição de novos clientes para clientes com cartão em uso.

## 2. O que medimos

A ordem das seis posições mensais é setembro, agosto, julho, junho, maio e abril. A tabela vale para cada coluna do respectivo bloco. NT$ denota dólar taiwanês.

| Campo original | Significado e domínio | Tratamento e ressalva |
|---|---|---|
| ID | Identificador nominal | Excluído antes da modelagem. |
| X1, LIMIT_BAL | Crédito concedido, incluindo crédito suplementar familiar, em NT$ | Excluído. A data de atualização é incerta. Evitamos derivar utilização a partir dele. |
| X2 a X5 | Sexo, educação, estado civil e idade em anos | Excluídos. Os três primeiros são códigos, idade é quantitativa. A exclusão não garante equidade. |
| X6 a X11, PAY_0 e PAY_2 a PAY_6 | Estado mensal de pagamento. A ficha dá −1 para pagamento em dia e 1 a 9 para atraso mensal, com 9 no extremo aberto | −2 e 0 não têm interpretação oficial na ficha. No modelo amplo, cada mês usa categorias −2, −1, 0, 1, 2 e 3 ou mais. Sem distância artificial entre códigos. |
| X12 a X17, BILL_AMT1 a 6 | Faturas mensais com sinal em NT$ | Só na versão ampla, com sinal preservado em sinal(x) log(1+abs(x)). Fatura não equivale a gasto novo. Valores negativos têm causa desconhecida. |
| X18 a X23, PAY_AMT1 a 6 | Pagamentos mensais não negativos em NT$ | No amplo, log(1+x) por mês. No compacto, soma P. Não atribuímos um pagamento a uma fatura específica. |
| Y | Indicador binário publicado, 1 para o evento | Somente resposta. Não estimamos prejuízo ou recuperação. |

**Núcleo comum.** S é o estado de setembro em seis categorias. R é a soma dos cinco indicadores de código positivo de abril a agosto, de 0 a 5. Conta meses marcados, sem garantir que sejam episódios distintos. R=0 só atesta ausência de código positivo naqueles cinco registros. P é o total pago de abril a setembro. Pagamentos maiores podem acompanhar faturas maiores. P não identifica esforço financeiro, renda ou porcentagem quitada. Por isso os termos de P são relativos ao treino.

**Resultado computacional.** Foram observados 5.309 eventos em 24.000 registros, ou 22,12%. Há 17.789 casos com R=0, 1.150 com P=0 e 651 com os doze valores de fatura e pagamento zerados. Todos permanecem na coorte. Confirmamos 1.474 casos com X6 igual a −2 e fatura de setembro positiva. Dar a −2 o sentido de “fatura zero” produziria erros. Não inferimos o estado da conta a partir de fluxos zerados. [Auditoria local](../../results/stage03/c1/execucao.json).

## 3. Como comparar sem usar a reserva

**Desenho.** Mantivemos a partição estratificada de 80% e 20% da etapa 2, semente 20261212. O leitor verifica SHA-256 da fonte e dos índices, filtra as linhas antes da conversão tabular e só entrega X6 a X23 e Y do desenvolvimento. Não executamos o notebook. Todos os modelos usam as mesmas cinco dobras estratificadas em cada uma das sementes 20181213, 20181214 e 20181215. Cada ajuste vê 19.200 registros e é avaliado nos 4.800 restantes.

**Ajuste.** Um conjunto fixo de parâmetros por braço. Quantis, médias, escalas, coeficientes e consequentes são estimados no treino de cada dobra. A população elegível não tem ausências nesses campos. Não houve seleção de hiperparâmetros, imputação, balanceamento ou recalibração. Portanto não houve busca que exigisse dobras internas. Escolhas adaptativas entre ciclos reutilizam o desenvolvimento e tornam as comparações exploratórias. A reserva permanece necessária.

**Métricas.** O Brier, média de (p−Y)², é o critério primário. Para probabilidade verdadeira π, a perda esperada é π(1−π)+(p−π)². Ele mede qualidade probabilística, combinando calibração e resolução. Quanto menor, melhor. AP é a soma dos incrementos de sensibilidade ponderados pela precisão após cada bloco de escores, sem interpolação. ROC-AUC mede ordenação de pares, contando meio acerto por empate. Para ambas, maior é melhor. A perda logarítmica penaliza confiança indevida, com probabilidades limitadas a [10⁻¹², 1−10⁻¹²] no cálculo. Nenhuma métrica depende de uma decisão binária de crédito.

**Incerteza.** Reportamos médias das 15 avaliações, sem empilhar previsões de treinos distintos para calcular AP. Para diferenças pareadas, mil reamostragens de 24 mil posições com reposição, semente 20181216, pesos de cada posição compartilhados por braços e repetições. Recalculamos as métricas por dobra e a média das diferenças. As faixas são os percentis 2,5 e 97,5, sem réplicas degeneradas. Condicionam-se aos modelos ajustados, sem capturar toda a variação de treino, a dependência oculta ou a seleção entre ciclos. As dobras se sobrepõem. A repetição do sinal em 15 dobras não constitui 15 provas independentes. Sem ajuste de multiplicidade ou margem de relevância definida, não há teste confirmatório.

## 4. Representações e inferência

**Referências convencionais.** A logística minimiza a soma de perdas logarítmicas com penalidade L2 nos coeficientes, C=1 e intercepto livre. R e P lineares são padronizados no treino, P entre positivos com indicador próprio de zero. A transformação clássica troca P por log(1+P). O boosting por histogramas usa 150 iterações, taxa 0,06, até 15 folhas por árvore, 60 casos mínimos por folha, L2 de 2 e parada antecipada desativada. A versão compacta recebe S, R, log(1+P) e a marca de zero. A ampla recebe as 18 variáveis mensais tratadas. A versão ampliada com resumos acrescenta R, log(1+P) e a marca de zero. Nenhum desses parâmetros foi escolhido pelo desempenho.

**Pertinências.** No sentido de [Zadeh, 1965](https://www.sciencedirect.com/science/article/pii/S001999586590241X), cada grau expressa compatibilidade com um predicado. Usamos uma contagem exata e um total monetário observado. Não atribuímos erro individual por números fuzzy. O valor 0,5 de pertinência não significa 50% de chance de inadimplência.

Três nós em R, 0, 2 e 5, representam baixa, intermediária e alta recorrência como hipóteses operacionais. Usamos os extremos possíveis e um inteiro interno próximo do centro para permitir duas inclinações. P=0 tem termo próprio. Para P positivo os nós são os percentis 10, 50 e 90 de log(1+P) no treino, em média cerca de NT$ 3.950, 15.559 e 74.666 ao voltar à escala original. Essa escolha limita a influência das caudas sem atribuir significado financeiro universal aos cortes. Entre dois nós a e b, os graus vizinhos são (b−x)/(b−a) e (x−a)/(b−a). As pontas saturam. Quem apresenta R=1 recebe metade do peso em cada um dos dois primeiros termos. No controle rígido, apenas o nó mais próximo recebe 1, com empate inicial à esquerda.

**Equivalência matemática.** A média ponderada dos nós pelos graus recupera a coordenada dentro do intervalo. A soma ponderada dos coeficientes interpola uma reta em cada segmento. É exatamente a base B-spline linear com pontas repetidas e extensão constante. Usamos contrastes ortonormais de Helmert para remover a redundância com o intercepto e manter a penalização comparável. O erro máximo entre previsões das duas implementações foi 6,32 × 10⁻¹⁰ ou menor. O controle quadrático usa a base de Bernstein ((1−t)², 2t(1−t), t²) após normalizar os extremos, com o mesmo número de colunas. A equivalência fuzzy e spline tem [precedente em Hunt, Haas e Brown, 1995](https://pubmed.ncbi.nlm.nih.gov/7496588/).

**Sistema híbrido.** Inspirado em [Takagi e Sugeno, 1985](https://doi.org/10.1109/TSMC.1985.6313399), o módulo de ordem zero usa 3 × 4 regras. Cada regra combina um termo de R e um de P por produto wᵢⱼ = uᵢ(R)vⱼ(P). A saída é a média ponderada dos consequentes constantes cᵢⱼ. A soma de pesos é 1. Acrescentamos o deslocamento dₛ do estado e aplicamos σ(t)=1/(1+exp(−t)). O ajuste supervisionado usa o logito dₛ + Σwᵢⱼcᵢⱼ. Essa previsão deve ser avaliada quanto à calibração.

| Consequente médio em logito | P zero | P positivo baixo | P intermediário | P alto |
|---|---:|---:|---:|---:|
| R baixo | −0,332 | −0,817 | −1,369 | −1,745 |
| R intermediário | 0,183 | −0,069 | −0,148 | −0,484 |
| R alto | 0,457 | 0,278 | 0,232 | −0,638 |

As constantes são médias descritivas de 15 treinos. Exemplo sintético com R=1 e P no nó mediano positivo. Apenas dois consequentes contribuem com metade cada. A média é aproximadamente −0,758 antes do estado. Para S=0, o deslocamento médio é −0,764. A ligação resulta em cerca de 0,179. O exemplo explica a conta e não constitui previsão validada para um indivíduo.

**Interpretabilidade estrutural.** Nenhuma ativação nula. Média de 2,06 regras ativas, no máximo quatro. A dispersão ponderada média dos consequentes ativos foi 0,180 em logito. A regra R intermediário com P zero teve massa média de apenas 11,63 por validação de 4.800 e desvio entre ajustes de 0,193 no consequente. É uma região frágil. A média de consequentes não garante monotonicidade. Com P alto, a constante para R alto é inferior à intermediária. Não houve teste humano de compreensão. A expansão tensorial clássica reproduziu o módulo até 5,22 × 10⁻⁹. [Provas, condições de validade e contraexemplos](matematica.md).

## 5. Resultados quantitativos

Cada linha resume previsões em casos que ficaram fora do ajuste. Brier e perda logarítmica menores são melhores. As seis casas permitem auditar diferenças pequenas e não expressam precisão populacional.

| Modelo | Brier | AP | ROC-AUC | Perda log |
|---|---:|---:|---:|---:|
| Prevalência de treino | 0,172275 | 0,221208 | 0,500000 | 0,528433 |
| Só estado S | 0,141655 | 0,454229 | 0,713070 | 0,452800 |
| Logística linear em R e P, com S | 0,136954 | 0,543229 | 0,764963 | 0,438701 |
| Logística com log de P | 0,136660 | 0,543416 | 0,767308 | 0,436925 |
| Só R fuzzy, P em log | 0,136261 | 0,543486 | 0,768574 | 0,435527 |
| Só P fuzzy, R linear | 0,136585 | 0,543165 | 0,766498 | 0,436732 |
| Rígido aditivo inicial | 0,137250 | 0,524433 | 0,757133 | 0,439182 |
| Fuzzy aditivo ou spline linear | 0,136206 | 0,543202 | 0,768228 | 0,435398 |
| Quadrático aditivo | 0,136160 | 0,542256 | 0,768317 | 0,435301 |
| Grade rígida R × P | 0,137236 | 0,523743 | 0,757614 | 0,439036 |
| Sugeno R × P ou spline tensorial | 0,136163 | 0,542871 | 0,768065 | 0,435186 |
| Boosting compacto | 0,136281 | 0,539444 | 0,765137 | 0,436004 |
| Logística mensal ampla | 0,136382 | 0,546273 | 0,767034 | 0,436176 |
| Boosting mensal amplo | 0,134966 | 0,553669 | 0,774431 | 0,431306 |
| Boosting mensal com resumos | 0,134985 | 0,553835 | 0,774246 | 0,431371 |

**Ciclo 1.** O Brier fuzzy menos rígido foi −0,001044 [−0,001330 a −0,000750]. Frente ao log, −0,000454 [−0,000744 a −0,000152]. Só transformar R já deu −0,000399 frente ao log. Só transformar P deu −0,000076 [−0,000213 a +0,000063]. A AP do fuzzy ficou praticamente igual à do log, diferença −0,000213 [−0,002587 a +0,002146]. A comparação com o quadrático foi +0,000046 em Brier [−0,000035 a +0,000120]. Essa faixa não prova equivalência estatística.

A interação R × P acrescentou seis coeficientes aos dez do aditivo, excluído o intercepto. A mudança de Brier foi −0,000043 [−0,000204 a +0,000108]. A diferença do Sugeno frente ao boosting compacto foi −0,000118 [−0,000601 a +0,000319]. O boosting mensal reduziu o Brier em 0,001315 frente ao compacto. Esse contraste muda a informação disponível, incluindo valores de fatura e a sequência dos meses. Juntar os resumos ao histórico alterou o Brier em +0,000019 [−0,000228 a +0,000275]. A soma não cria informação. [Resultados de C1](../../results/stage03/c1/resumo.csv) e [diferenças](../../results/stage03/c1/contrastes.csv).

## 6. Por que o rígido perdeu

![Efeito de R e previsões do grupo com R igual a um](../../results/stage03/figuras/recorrencia.png)

**Ciclo 2, adaptativo.** Mantendo as demais escolhas, deslocar o empate de R=1 para o grupo superior reduziu o Brier rígido em 0,000442 [−0,000925 a +0,000041 para a diferença com sinal]. A mudança corresponde a 42,35% do contraste inicial. A faixa inclui zero. O fuzzy ainda teve Brier 0,000602 menor [−0,000926 a −0,000254]. A decomposição por grupo soma as diferenças de erros quadráticos divididas pelos 24 mil casos. Ela mede onde a diferença aparece. Os 67,63% atribuídos ao grupo R=1 e os 42,35% do novo ajuste são perguntas distintas e não se somam.

| Tratamento de R | P rígido | P fuzzy |
|---|---:|---:|
| Rígido com empate inferior | 0,137250 | 0,136979 |
| Rígido com empate superior | 0,136808 | 0,136557 |
| Fuzzy | 0,136453 | 0,136206 |

**Empates na ordenação.** A AP usual passou de 0,524433 para 0,543202. Os modelos produziram em média 60 e 3.511 escores distintos por dobra. Calculamos também a esperança exata da AP quando a ordem interna de cada bloco empatado é uniforme. Ela passou de 0,536460 para 0,544570. O contraste encolhe de 0,018769 para 0,008110 sem acrescentar sinal. Essa análise descreve uma fila aleatória hipotética, sem substituir a métrica original.

**Sensibilidades.** Trocar o nó de R de 2 para 1 mudou o Brier em +0,000006. Seis níveis livres em R deram 0,136212. Saturar P nos percentis 20 e 80 elevou o Brier em 0,000095. Estender a 5 e 95 mudou em −0,000032, com faixa incluindo zero. Entre os 18 campos elegíveis há 854 repetições além da primeira ocorrência de cada perfil. Numa repetição adicional de cinco dobras mantendo perfis idênticos juntos, o Brier ficou em 0,137209 no rígido inicial, 0,136783 no alternativo e 0,136150 no fuzzy. Colisão de perfis não comprova cliente repetido. [Contrastes](../../results/stage03/c2/contrastes.csv), [empates](../../results/stage03/c2/empates.csv) e [perfis agrupados](../../results/stage03/c2/agrupado.csv).

## 7. Onde a calibração falhou

![Resíduos por faixa de previsão e por recorrência no estado dois](../../results/stage03/figuras/calibracao.png)

**Ciclo 3, adaptativo.** O diagnóstico logístico conjunto de Y contra o logito previsto deu intercepto médio 0,0021 e inclinação 1,0013 no aditivo. Mesmo assim, na primeira repetição, a faixa de 40% a 50% reuniu 932 casos com previsão média 45,09% e frequência observada 50,64%. Erros de sinais opostos podem se compensar. O diagnóstico foi estimado na validação somente para descrição, sem modificar previsões. [Referência de calibração](https://link.springer.com/article/10.1186/s12916-019-1466-7).

Testamos permitir que a relação entre R e o logito variasse por estado S. Na mesma população, com S=2 e R=0, o aditivo previu 51,22% contra 62,28% observados em 562 pessoas. A interação S × R previu 61,49%. Com S=2 e R≥2, as respectivas previsões foram 78,55% e 73,34%, ante 73,68% observados em 1.216 pessoas.

| Modelo compacto | Colunas | Brier | AP | ROC-AUC |
|---|---:|---:|---:|---:|
| Aditivo | 10 | 0,136206 | 0,543202 | 0,768228 |
| R × P | 16 | 0,136163 | 0,542871 | 0,768065 |
| S × P | 25 | 0,135903 | 0,542744 | 0,768494 |
| S × R com R rígido alternativo | 20 | 0,136263 | 0,538856 | 0,767215 |
| S × R com R fuzzy ou spline | 20 | 0,135819 | 0,542396 | 0,768192 |

A diferença S × R menos aditivo foi −0,000387 em Brier [−0,000670 a −0,000099], mas −0,000806 em AP [−0,003204 a +0,001686]. A diferença de Brier frente a S × P ficou incerta. Nos 14 grupos S por R em 0, 1 e 2 ou mais com pelo menos 50 casos, o erro absoluto das médias ponderado pelo tamanho caiu de 1,22 para 0,44 ponto percentual, cobrindo 23.901 pessoas. Esse recorte favorece a interação usada para defini-lo. Sobram desvios, inclusive previsão média de 84,53% contra 77,78% observados nos 216 casos da faixa superior de S × R. A avaliação local merece replicação independente.

**Achado negativo numérico.** A primeira execução de C3 parou ao exceder 10⁻⁶ de discrepância entre bases teoricamente idênticas. Em diagnóstico registrado, L-BFGS ultrapassou a tolerância em seis dobras, atingindo 9,98 × 10⁻⁶, apesar de matrizes coincidirem até 2,23 × 10⁻¹⁶. Em C3b preservamos a função objetivo, referências e tolerância de verificação. Com Newton–Cholesky nos novos braços, o maior gradiente absoluto da perda média penalizada ficou abaixo de 7 × 10⁻¹¹ e a discrepância máxima caiu para 4,22 × 10⁻¹⁵. Isso sustenta a explicação numérica. [Diagnóstico](../../results/stage03/c3b/equivalencia.csv), [células](../../results/stage03/c3b/celulas.csv) e [diferenças](../../results/stage03/c3b/contrastes.csv).

## 8. Robustez e limites

**Estresse sintético.** Multiplicamos simultaneamente os seis pagamentos da validação por 0,95 e 1,05, sem reajuste. Mantivemos os demais campos e Y, logo não simulamos um efeito causal de pagar mais. Os valores são médias de estatísticas por dobra. A mudança de probabilidade está em pontos percentuais.

| Modelo | Fator | Previsões alteradas | Mudança absoluta média | Percentil 99 absoluto |
|---|---:|---:|---:|---:|
| Rígido inicial | 0,95 | 3,20% | 0,143 | 4,449 |
| Fuzzy aditivo | 0,95 | 76,77% | 0,147 | 0,383 |
| Rígido inicial | 1,05 | 2,96% | 0,136 | 4,603 |
| Fuzzy aditivo | 1,05 | 76,70% | 0,140 | 0,364 |
| Logística com log | 1,05 | 95,21% | 0,135 | 0,266 |
| Sugeno R × P | 1,05 | 76,70% | 0,131 | 0,504 |

O rígido mantém a maioria das previsões e concentra saltos em poucos casos. A continuidade reduz a cauda frente ao rígido, enquanto a mudança média do fuzzy é ligeiramente maior. A logística com log teve cauda ainda menor. Para +5%, o Brier variou em +0,000096 no rígido e +0,000018 no fuzzy. Não há robustez universal. Os testes não cobrem erro de status, transição de zero a positivo, inflação real, seleção de carteira ou mudança temporal. [Tabela completa](../../results/stage03/c1/estresse.csv).

**Limitações.** Os quantis dão significado relativo à amostra. Não houve validação de especialistas, estudo com usuários, teste de justiça, coorte futura ou validação entre países. A amostra é antiga, os códigos são parcialmente documentados e há possível dependência entre perfis. As âncoras, o tratamento de zeros e a regularização limitam a extrapolação. O desempenho do boosting se refere a uma configuração fixa. Não investigamos Mamdani ou aprendizagem livre de funções porque os controles de representação e calibração ainda colocam questões mais específicas.

## 9. O que vale investigar agora

1. **Hipótese prioritária.** A associação entre histórico anterior e evento depende do estado recente. Replicar S × R frente ao aditivo e à spline idêntica em uma safra independente, com os estratos e margens definidos antes da observação. Um efeito restrito às células escolhidas enfraqueceria a hipótese.
2. **Conjectura sobre interpretação.** Uma descrição por regras pode facilitar a auditoria de previsões funcionalmente idênticas. Apresentar aleatoriamente a tabela de regras ou a representação por splines a avaliadores cegos. Medir tempo, acerto ao explicar variações e concordância. Essa comparação separa apresentação de desempenho.
3. **Hipótese sobre fronteiras.** O benefício de interpolar depende da massa perto dos cortes e da perda ao fundir níveis. Antes de testar um novo conjunto de dados, registrar separadamente estabilidade média e risco de saltos extremos. Comparar âncoras de especialistas e quantis no treino, mantendo o controle clássico equivalente.

**Para discutir com a professora.** Qual é a menor redução de Brier que justificaria mais parâmetros? É mais importante evitar grandes saltos individuais ou preservar a ordenação média? Devemos concentrar a contribuição na calibração condicional ou na compreensão das regras? Qual fonte permitiria replicar o problema mensal e esclarecer os códigos? Uma segunda população com evento em dois anos deve ser tratada como transferência de método, com métricas próprias.

## 10. Como verificar

O estudo foi executado em Python 3.12.4, scikit-learn 1.7.2, NumPy 2.2.6, pandas 2.3.3 e SciPy 1.15.3. A revisão de base é 05de93bffe2b35437368a7c45211a4a08d0052f5. Os arquivos de registro de cada ciclo contêm os hashes do código efetivo, inclusive mudanças fora do Git. A repetição local confirmou [33 artefatos determinísticos](../../results/stage03/reproducao.json). Tempos são observacionais. Foram aprovados os 31 testes do projeto, 15 novos.

Consulte [reprodução e inventário](REPRODUCAO.md), [diário](diario.md), [hipóteses](hipoteses.md), [decisões](../../DECISIONS.md), [notas matemáticas](matematica.md), [fontes](fontes.md), [BibTeX](referencias.bib) e [buscas e mapa de evidências](evidencias.md). As tabelas e figuras constituem resultados locais. Os artigos citados fornecem conceitos, contexto e objeções. Não atribuímos originalidade nem validação externa aos achados.
