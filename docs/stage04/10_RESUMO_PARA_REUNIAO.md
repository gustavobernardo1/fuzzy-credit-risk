# 10 · Reunião de orientação · 15 de dezembro de 2026

## O que descobrimos ao analisar as variáveis?

**A candidata mais fácil de defender é a recorrência de registros positivos de atraso.** Podemos contar os meses com precisão. Continua aberta a questão de quantos meses justificam chamar o comportamento de recorrente. Esse é um exemplo concreto de vaguidade de um conceito aplicado a uma observação exata.

### 1 · Por que mudar de base

No desafio atribuído ao Nubank, a renda carece de unidade e periodicidade verificáveis e o default carece de horizonte suficiente. Separadamente, o notebook replicou positivos antes da divisão. Havia 8.841 ocorrências positivas no teste histórico para só 6.650 origens possíveis. A acurácia arredondada de 98% não mede generalização confiável. A base permanece útil para [auditoria metodológica](01_AUDITORIA_NUBANK.md).

A [UCI 350](02_JUSTIFICATIVA_BASE_UCI.md) tem 30 mil registros de Taiwan, calendário de abril a setembro de 2005 e evento do mês seguinte. Mudamos de aquisição de crédito para comportamento de contas existentes. Usamos 24 mil registros com 5.309 eventos. Os 6 mil reservados ficaram fora da análise.

### 2 · Quais variáveis merecem discussão

| Candidata | Parecer preliminar |
|---|---|
| R, meses com código positivo de abril a agosto | Discutir “ocasional” e “recorrente”. Um atraso prolongado pode afetar vários meses |
| S, nível positivo em setembro | Explorar “sinal forte”. A sentinela para ausência de positivo perde distinções entre −2, −1 e 0 |
| Faturas e pagamentos | Montantes bem datados. Falta identificar a dívida efetivamente quitada |
| Utilização do limite | Suspender. A ficha não data o limite |
| ID, perfil e alvo | Fora das entradas. Número de categoria não fornece grau financeiro |

Em 1.474 dos 2.185 casos com código −2 em setembro a fatura foi positiva. Não há como resolver a lacuna dando um nome conveniente ao código. Veja o [calendário e as tabelas](03_ANALISE_DAS_VARIAVEIS.md).

### 3 · O que o exemplo demonstrou

Com R=3, a pertinência proposta para “muita recorrência” é 0,75. A frequência de default observada nesse grupo é 466/851, ou 54,76%. O primeiro valor expressa uma escolha semântica. O segundo descreve uma amostra.

| Modelo | Entradas | AP | ROC-AUC |
|---|---|---:|---:|
| Mamdani de quatro regras | R e S | 0,4714 | 0,7338 |
| Floresta comparável | R e S | 0,4997 | 0,7367 |
| Floresta com mais informação | 18 campos | 0,5526 | 0,7737 |

Médias nas mesmas cinco validações de desenvolvimento. O [Mamdani](07_MODELO_FUZZY_INICIAL.md) cobriu 60 pares com só oito alertas distintos e perdeu em AP nas cinco dobras. Ele facilita a inspeção das contas. Ainda não medimos se as pessoas compreendem melhor suas explicações. A [floresta ampla](06_RESULTADOS_CONVENCIONAIS.md) ordenou melhor, mas encontrou apenas cerca de 35% dos eventos no corte ilustrativo. Nenhum sistema está pronto para decisão real.

### 4 · Três decisões para pedir à orientadora

1. A pergunta sobre comportamento de clientes existentes atende ao objetivo inicial?
2. Faz sentido contar meses com sinal positivo ou deveríamos distinguir episódios e sequência? Como tratar os códigos sem definição?
3. O próximo passo deve validar os termos com avaliadores independentes ou desenhar um controle clássico com a mesma informação e complexidade?

**Para abrir na reunião.** [Matriz de decisão](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md) · [Exemplos calculados](07_MODELO_FUZZY_INICIAL.md) · [Leituras](08_REVISAO_BIBLIOGRAFICA.md).
