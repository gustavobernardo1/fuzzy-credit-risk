# 06 · Referência convencional em desenvolvimento

## Complemento de 12/12/2026 · XGBoost 3.4.1

**Evidência experimental.** Com duas entradas, XGB2 e RF2 tiveram médias quase idênticas de ROC-AUC, AP e Brier. Em 0,5, XGB2 sinalizou 94 falsos positivos a menos e deixou passar mais 78 eventos. Com 18 entradas, XGB18 teve AP 0,00244 abaixo da RF18 e 0,00398 acima da Log18. Seu Brier ficou 0,000012 abaixo da RF18 e 0,000900 abaixo da Log18. As diferenças variaram entre dobras e não demonstram superioridade ou equivalência.

[Caderno 02 atualizado](../../notebooks/stage04/02_machine_learning_convencional_xgb.ipynb) · [25 avaliações por dobra](../../results/stage04/dobras_ml_com_xgb.csv) · [Médias e matrizes](../../results/stage04/resumo_ml_com_xgb.csv) · [Seleção interna](../../results/stage04/ajustes_com_xgb.csv)

| Modelo | ROC-AUC | AP | Brier | Acurácia | Ac. balanceada | Precisão | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RF2 | 0,736681 | 0,499689 | 0,137726 | 0,81946 | 0,66043 | 0,66318 | 0,37521 | 0,47869 |
| XGB2 | 0,736684 | 0,499632 | 0,137724 | 0,82013 | 0,65560 | 0,67523 | 0,36052 | 0,46996 |
| RF18 | 0,773663 | 0,552574 | 0,135386 | 0,81942 | 0,65056 | 0,67971 | 0,34771 | 0,45996 |
| Log18 | 0,767307 | 0,546158 | 0,136274 | 0,81963 | 0,65136 | 0,67947 | 0,34959 | 0,46157 |
| XGB18 | 0,774194 | 0,550136 | 0,135374 | 0,81983 | 0,65143 | 0,68105 | 0,34940 | 0,46171 |

Médias simples das cinco validações. As matrizes abaixo somam as contagens em p ≥ 0,5. A acurácia de cada dobra é (VN + VP)/4.800, inclusive para os modelos reaproveitados.

| Modelo | VN | FP | FN | VP |
|---|---:|---:|---:|---:|
| RF2 | 17.675 | 1.016 | 3.317 | 1.992 |
| XGB2 | 17.769 | 922 | 3.395 | 1.914 |
| RF18 | 17.820 | 871 | 3.463 | 1.846 |
| Log18 | 17.815 | 876 | 3.453 | 1.856 |
| XGB18 | 17.821 | 870 | 3.454 | 1.855 |

**Decisão metodológica D18-XGB.** O [plano adicional](../../experiments/stage04/xgb_plano.json) mantém o desenho descrito abaixo. XGB2 recebe R e S de RF2. XGB18 recebe X6–X23 de RF18 e Log18, com o mesmo preparo da RF18. Indicadores densos aprendidos dentro do treino preservam a distinção entre códigos e os doze montantes entram sem transformação. Só a logística usa log com sinal e padronização. Passar de duas para dezoito entradas muda a informação disponível e a representação.

O boosting soma árvores sucessivas na escala das log-chances. Fixamos objetivo logístico, 80 árvores, taxa 0,1 e método de histogramas em CPU. Variar apenas a profundidade limita o orçamento a 70 novos ajustes e permite interações mais detalhadas na opção 4. Pelo Brier interno, XGB2 escolheu 2 nas cinco dobras. XGB18 escolheu 4 nas dobras 1, 2 e 4 e 2 nas demais. Sem parada antecipada, reamostragem, calibração ou retuning após avaliação. ROC-AUC, AP e Brier usam probabilidades contínuas.

**Limitação de auditoria.** As posições externas conferem com C1. O registro original não guardava hashes internos. Reconstruímos as divisões com a mesma ordem, rotina, versão e sementes e fixamos seus hashes no [registro prévio adicional](../../experiments/stage04/xgb_registro.json). Os agregados históricos conferem com o pacote local e com as contagens das validações. Não há previsões individuais arquivadas para recalcular as curvas originais. A reserva de 6.000 permaneceu fechada.

![Diferenças por dobra e médias dentro de cada conjunto de entradas](../../results/stage04/diferencas_xgb.png)

Cada bloco mostra as dobras 1 a 5 de cima para baixo. O losango indica a média. À esquerda de zero o valor é menor, o que favorece XGBoost no Brier. As escalas diferem entre painéis.

![Curvas agrupadas dos dois novos modelos](../../results/stage04/curvas_xgb.png)

## Rodada original preservada

**Resultado principal desta aula.** Ao passar de duas medidas de atraso para o histórico mensal completo, a floresta aumentou a AP média de 0,4997 para 0,5526. Ao mesmo tempo, com o corte ilustrativo de 0,5, detectou menos eventos. A qualidade da ordenação e a utilidade de um corte são perguntas diferentes.

## Como a experiência foi organizada

O [plano](../../experiments/stage04/plano.json) e o [registro de revisão](../../experiments/stage04/registro.json) antecedem o ajuste. A [implementação completa](../../notebooks/stage04/02_machine_learning_convencional.ipynb) mostra o preparo, a busca e a avaliação. Os resultados são exploratórios e usam o mesmo desenvolvimento das etapas anteriores.

1. A divisão fixa já separava 24.000 casos para desenvolvimento. Em cada uma das cinco dobras estratificadas da primeira repetição de C1, 19.200 treinam e 4.800 validam. A semente é 20181213. Os hashes das posições devem coincidir com os [registros de C1](../../results/stage03/c1/divisoes.csv).
2. **RF2** recebe exatamente R, número de meses com código positivo de abril a agosto, e S, código positivo de setembro ou zero construído. **RF18** e **Log18** recebem os seis estados originais como categorias e os doze montantes. ID, limite, demografia e Y ficam fora das entradas. Sem oversampling, imputação, balanceamento artificial ou calibração posterior.
3. Dentro de cada treino externo, três dobras estratificadas escolhem pelo menor Brier médio. A semente interna e a da floresta são 20261212 mais o número da dobra externa. Cada Pipeline aprende indicadores e, quando aplicável, média e escala só no treino correspondente. Um código novo produz um bloco sem indicadores ativos. Reajusta-se a opção escolhida no treino externo inteiro. A validação externa entra uma vez para avaliação.
4. Foram 105 ajustes, contando 3 modelos × 5 dobras × (2 opções × 3 treinos internos + 1 reajuste). Não se usaram dezenas de combinações. XGBoost estava ausente. Mantivemos o ambiente original. [Escolhas por dobra](../../results/stage04/ajustes.csv).

## Por que esses modelos?

A **Random Forest** combina árvores treinadas sobre amostras com reposição do treino. Em cada nó, entre variáveis sorteadas, procura-se uma redução da impureza de Gini $1-\sum_j p_j^2$ ponderada pelo tamanho dos filhos. A previsão é a média das frações de eventos nas folhas atingidas. A diversidade entre árvores pode reduzir variância. Folhas pequenas admitem interações locais e também mais ruído. Usamos 80 árvores, número de candidatas por divisão proporcional à raiz quadrada da dimensão transformada e mínimo de 10 ou 50 casos por folha. RF2 escolheu 10 em três dobras e 50 em duas. RF18 escolheu 10 nas cinco.

A **regressão logística** modela $\log(p/(1-p))=b+x^\top\beta$. O ajuste minimiza perda logarítmica penalizada por norma quadrática. C controla a força inversa da penalização. Entre 0,1 e 1, venceu 0,1 nas cinco dobras. Os montantes entram após $\operatorname{sgn}(x)\log(1+|x|)$ e padronização local. Isto comprime extremos sem perder o sinal. Estados têm indicadores nominais. Um coeficiente é efeito condicional na escala transformada, sem interpretação causal. O modelo aditivo não representa todas as interações possíveis entre meses.

## Resultados medidos

Médias aritméticas das cinco validações. [Valores por dobra](../../results/stage04/dobras_ml.csv) e [resumo](../../results/stage04/resumo_ml.csv). Quanto menor o Brier, melhor. Nas demais colunas valores maiores são preferíveis para a respectiva pergunta.

| Modelo | ROC-AUC | AP | Brier | Acurácia balanceada | Precisão | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| RF2 | 0,7367 | 0,4997 | 0,13773 | 0,6604 | 0,6632 | 0,3752 | 0,4787 |
| RF18 | 0,7737 | 0,5526 | 0,13539 | 0,6506 | 0,6797 | 0,3477 | 0,4600 |
| Log18 | 0,7673 | 0,5462 | 0,13627 | 0,6514 | 0,6795 | 0,3496 | 0,4616 |

### Matrizes de confusão em 0,5

Linhas representam o observado, colunas a previsão. Somam-se contagens externas, uma previsão por caso. Nenhuma decisão operacional foi adotada.

| Modelo | Y real | Previsto 0 | Previsto 1 |
|---|---:|---:|---:|
| RF2 | 0 | 17.675 | 1.016 |
| RF2 | 1 | 3.317 | 1.992 |
| RF18 | 0 | 17.820 | 871 |
| RF18 | 1 | 3.463 | 1.846 |
| Log18 | 0 | 17.815 | 876 |
| Log18 | 1 | 3.453 | 1.856 |

**Faça a verificação.** Na RF18 há 1.846 verdadeiros positivos (VP), 3.463 falsos negativos (FN), 871 falsos positivos (FP) e 17.820 verdadeiros negativos (VN). O recall agrupado é 1.846/5.309, cerca de 34,77%. A precisão agrupada é 1.846/2.717, cerca de 67,94%. Razão dos totais e média das razões podem diferir. A RF18 deixa passar 146 eventos a mais que a RF2 e sinaliza 145 controles a menos. Falta um custo acordado para dizer qual troca é aceitável.

![Curvas das previsões de validação externa reunidas](../../results/stage04/curvas.png)

O gráfico reúne previsões de ajustes diferentes. Por isso suas áreas podem diferir das médias por dobra. A diagonal na ROC indica ordenação ao acaso e a horizontal na curva precisão–recall marca a prevalência de desenvolvimento. Só a tabela por dobra entra no contraste principal.

## O que cada medida responde

| Medida | Cálculo e pergunta | O que deixa em aberto |
|---|---|---|
| ROC-AUC | Chance de um positivo superar um negativo, com meio ponto por empate | Não garante precisão alta entre os primeiros nem calibração |
| Average Precision (AP) | $\sum_k (R_k-R_{k-1})P_k$, incluindo um bloco de empates por vez em ordem decrescente. P é precisão, R aqui é recall | Sensível à prevalência e aos empates. Diferente da área trapezoidal PR. [Definição usada](https://scikit-learn.org/1.7/modules/generated/sklearn.metrics.average_precision_score.html) |
| Brier | Média de $(p_i-y_i)^2$. Penaliza erros probabilísticos, sobretudo os confiantes | Combina calibração e resolução. Não equivale ao custo financeiro nem mede só calibração |
| Precisão | VP/(VP+FP). Dos sinalizados, quantos são eventos? | Depende do corte e da prevalência. Indefinida sem sinalizados |
| Recall | VP/(VP+FN). Quantos eventos foram encontrados? | Sinalizar todos alcança 1 sem discriminar |
| Acurácia balanceada | Média de recall e VN/(VN+FP) | Iguala o peso das classes sem conhecer os custos reais |
| F1 | 2VP/(2VP+FP+FN) | Ignora VN. Varia com o corte |

Se o risco verdadeiro for q, o erro quadrático esperado ao prever p vale $q(1-q)+(p-q)^2$. Isso explica por que o Brier recompensa uma probabilidade correta. O alerta Mamdani não oferece diretamente p.

**Limitações.** Cinco treinos externos compartilham casos. As diferenças não são cinco ensaios independentes. Históricos repetidos podem cruzar dobras. O desenho não é prospectivo. RF18 amplia a informação e troca a codificação. O [contraste com Mamdani](07_MODELO_FUZZY_INICIAL.md) mantém a informação de entrada igual, mas varia a família e a forma de ajuste. Não há alegação de superioridade estatística.
