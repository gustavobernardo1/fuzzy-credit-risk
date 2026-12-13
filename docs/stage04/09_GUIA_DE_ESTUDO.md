# 09 · Guia de estudo em dupla

**Meta até 15/12.** Cada estudante deve conseguir defender a escolha da base, explicar um caso de vazamento, ler uma tabela e reproduzir um centroide sem depender do código. Comecem pelo [resumo de reunião](10_RESUMO_PARA_REUNIAO.md). Depois sigam a ordem abaixo. Os tempos são sugestões para organizar o estudo.

## Primeira sessão · problema e dados, 45 minutos

1. **Risco de crédito.** Distingam ordenar clientes, estimar a chance de um evento e tomar uma decisão com custos. Para a UCI estamos ordenando registros existentes pelo risco do rótulo do próximo mês. Não estimamos perda financeira. Digam em voz alta qual população ficou de fora.
2. **Nubank.** Leiam o [relatório 01](01_AUDITORIA_NUBANK.md). Desenhem seis cartões, um positivo. Copiem o positivo cinco vezes e distribuam as cópias entre treino e validação. Expliquem por que um modelo que memoriza pode parecer bom. Agora separem as origens primeiro e copiem só no treino. Por que o horizonte desconhecido continua sendo problema?
3. **UCI.** No [relatório 02](02_JUSTIFICATIVA_BASE_UCI.md), identifiquem país, meses, moeda, licença, alvo, 23 entradas publicadas e os 18 históricos elegíveis. Expliquem a diferença entre o artigo de 25 mil e o repositório de 30 mil.
4. **Variáveis.** No [caderno 01](../../notebooks/stage04/01_analise_exploratoria.ipynb), encontrem a taxa do grupo R=1. Reconstruam 808/2.665. No [dicionário](03_ANALISE_DAS_VARIAVEIS.md), localizem fatura de agosto e pagamento de setembro. É possível garantir que o segundo liquidou a primeira? Falta o vínculo contábil.

## Segunda sessão · caminho convencional, 45 minutos

5. **Metodologia.** Façam três caixas desenhadas uma dentro da outra. A reserva fica intocada fora do desenvolvimento. Na primeira dobra separam-se 4.800 casos externos. Os outros 19.200 dão três divisões internas, cada uma com 12.800 para treino e 6.400 para escolha. Só depois de escolher refaz-se o ajuste em 19.200. Localizem fit e predict_proba no [caderno 02](../../notebooks/stage04/02_machine_learning_convencional.ipynb).
6. **Modelos.** O estudante de ML explica por que sortear colunas pode reduzir correlação entre árvores e por que elevar o mínimo da folha reduz adaptação local. O colega explica o que a logística aditiva deixa de representar. Troquem os papéis. Mostrem onde são aprendidas as médias de padronização e por que PAY_0 não entra como uma régua numérica na versão ampla.
7. **Métricas.** Cubram a tabela do [relatório 06](06_RESULTADOS_CONVENCIONAIS.md) e calculem precisão e recall da RF18 pela matriz. O denominador da primeira é 2.717, o da segunda é 5.309. Descrevam um cenário em que perder um evento é grave. Que informação de custo falta para escolher um corte? Expliquem por que a AP não depende de um único corte.

## Terceira sessão · caminho fuzzy, 50 minutos

8. **Conjuntos.** Leiam [04](04_FUNDAMENTOS_FUZZY.md). Dado R=3, calculem o indicador de “ao menos três”, o grau de “muita recorrência” e a frequência de Y=1 do grupo. As respostas são 1, 0,75 e aproximadamente 0,548. Digam a pergunta respondida por cada uma.
9. **Critérios.** Cada um preenche isoladamente uma cópia da [matriz](../../results/stage04/matriz.csv) para R, S, limite, valor pago e escolaridade. Justifiquem uma inclusão, uma suspensão e uma exclusão. Registrem desacordos. O [roteiro 05](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md) separa a discussão de significado da predição.
10. **Funções.** Desenhem as duas rampas e os três triângulos do [caderno 03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb). Localizem saturação em R=4 e S=2. Quantas entradas brutas produzem um único alerta 5 na grade? São 6 × 8 = 48 pares teóricos, sem afirmar que ocorram com a mesma frequência.
11. **Mamdani.** Antes de abrir o resultado, cada estudante resolve um caso do [relatório 07](07_MODELO_FUZZY_INICIAL.md). Troquem contas e confiram o maior dos dois cortes de alerta alto. No caso A, somar ativações em vez de tomar máximo altera a área. No B, a saída é 26/11. Verifiquem os dois na malha numérica.

## Ensaio de reunião · 15 minutos

12. **Comparação.** Expliquem primeiro Mamdani contra RF2. Mostrem que ambos recebem as mesmas duas medidas. A regra é fixa e a floresta aprende. Depois expliquem RF2 contra RF18. O segundo contraste amplia o histórico e preserva códigos que a compressão apagou.
13. **Limitações.** Cada pessoa enuncia a objeção mais forte ao próprio método. A floresta tem recall baixo no corte de aula e pode explorar dependência entre perfis. O sistema de regras empata muitos casos. Nenhum foi validado em outro período. O teste continua fechado.
14. **Discussão.** Levem as respostas divergentes da matriz. Escolham uma hipótese que possa ser contrariada por dados ou por julgamento de especialistas. Perguntem se a orientadora prefere priorizar uma boa definição de recorrência, compreensão humana das regras ou previsão.

**Pode esperar.** Leitura aprofundada das [onze referências](08_REVISAO_BIBLIOGRAFICA.md), demonstração de equivalências com splines, calibração com previsões internas, validação por grupos ou por tempo, custos, testes de estabilidade e estudos com pessoas. Não escolher nova arquitetura durante o ensaio. O produto desta etapa é uma pergunta melhor delimitada.
