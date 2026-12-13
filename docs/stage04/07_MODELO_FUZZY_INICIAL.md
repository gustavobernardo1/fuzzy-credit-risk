# 07 · Um Mamdani que cabe numa folha

**Hipótese didática, D16.** Quando há um código positivo recente de nível pelo menos dois, a evidência recente domina a recorrência antiga. Essa prioridade é nossa escolha para tornar as contas transparentes. Não foi validada por especialistas ou imposta pela UCI.

## Duas entradas precisas

- $R=\sum_{j=7}^{11}\mathbf{1}\{X_j>0\}$ conta meses com código positivo de abril a agosto. Universo de 0 a 5, inteiro. Um episódio pode ocupar vários meses.
- $S=\max(0,X_6)$ preserva o código positivo de setembro. Universo inteiro de 0 a 9. O código 9 da ficha significa nove ou mais. O zero construído reúne −2, −1 e 0. “Fraco” significa fraca evidência **por esse indicador**. Não afirma pontualidade ou baixo risco pessoal.

Escolhemos contagem e estado recente para separar histórico e intensidade. A data do limite impede usar utilização. Pagamentos não identificam a obrigação liquidada. O símbolo S da etapa 3 representava um estado nominal detalhado. Aqui é uma compressão distinta e deliberada.

## Vocabulário e quatro regras

Defina $u=\min(R/4,1)$ para muita recorrência e $v=\min(S/2,1)$ para sinal forte. Pouca e fraco recebem $1-u$ e $1-v$. Quatro significa a maior parte dos cinco meses. Dois permite um ponto intermediário no código 1. São âncoras pedagógicas, sem estimação. As linhas entre pontos inteiros apenas facilitam a leitura.

| Ordem | Recorrência | Sinal de setembro | Consequente | Ativação |
|---|---|---|---|---|
| 1 | pouca | fraco | baixo | min(1−u,1−v) |
| 2 | pouca | forte | alto | min(1−u,v) |
| 3 | muita | fraco | médio | min(u,1−v) |
| 4 | muita | forte | alto | min(u,v) |

![Ombros e triângulos usados na aula](../../results/stage04/pertinencias.png)

Em $z\in[0,6]$, use $B_c(z)=\max(0,1-|z-c|)$ com centros 1, 3 e 5. Corte cada triângulo na ativação da regra e tome o máximo dos quatro cortes. As duas regras de alerta alto ficam com a maior das respectivas alturas. A malha de passo 0,01 calcula o centroide pela regra dos trapézios. Com estes parâmetros os pontos de quebra caem na malha. A simetria conserva o centro de cada peça. Não há recalibração ou limiar binário.

## Duas contas independentes do código

Ao cortar um triângulo de área 1 na altura h, removemos um triângulo semelhante com área $(1-h)^2$. Resta $A(h)=2h-h^2$. As três regiões positivas são disjuntas. Para áreas a, b, c na ordem baixo, médio e alto, o centroide é $(a+3b+5c)/(a+b+c)$. Com sobreposição essa soma simples pode contar duas vezes uma região.

| Etapa | Cliente fictício A | Cliente fictício B |
|---|---|---|
| Medidas | R=1 e S=1 | R=3 e S=0 |
| Pouca e muita | 0,75 e 0,25 | 0,25 e 0,75 |
| Fraco e forte | 0,5 e 0,5 | 1 e 0 |
| Mínimos das regras 1 a 4 | 0,5 / 0,5 / 0,25 / 0,25 | 0,25 / 0 / 0,75 / 0 |
| Alturas agregadas | 0,5 / 0,25 / 0,5 | 0,25 / 0,75 / 0 |
| Áreas | 0,75 / 0,4375 / 0,75 | 0,4375 / 0,9375 / 0 |
| Momento | 0,75 + 1,3125 + 3,75 = 5,8125 | 0,4375 + 2,8125 = 3,25 |
| Alerta | 5,8125 / 1,9375 = **3** | 3,25 / 1,375 = **2,3636** |

![Regiões agregadas e centroides de dois exemplos sintéticos](../../results/stage04/exemplos.png)

A recebe maior alerta apesar da menor recorrência. Perguntem à orientadora se essa prioridade faz sentido. Em A, o centroide 3 cai numa região de grau inferior ao dos picos laterais. O centro de massa esconde o conflito. Dividir 3 por 6 não estima 50% de probabilidade.

## Resultado experimental e objeções

Os 60 pares teóricos da [grade](../../results/stage04/grade.csv) têm área positiva. Para qualquer entrada há ao menos um termo de cada família com grau ≥ 0,5 e a grade de regras é completa. A tabela tem apenas **oito alertas distintos**. Todos os S ≥ 2 resultam em 5, qualquer que seja R. Com S=1, R=0, 1 e 2 produzem 3. A grade é não decrescente em cada coordenada, com platôs extensos. Cobertura total não significa boa discriminação.

| Informação fornecida | Método | AP média | ROC-AUC média |
|---|---|---:|---:|
| R e S | Mamdani fixo | 0,4714 | 0,7338 |
| R e S | Random Forest ajustada | 0,4997 | 0,7367 |
| 18 campos mensais, contexto adicional | Random Forest ajustada | 0,5526 | 0,7737 |

**Comparação pareada.** Nas [cinco validações idênticas](../../results/stage04/pares.csv), Mamdani menos RF2 teve ΔAP médio −0,02831 e ΔAUC −0,00285. A AP foi menor nas cinco dobras, com diferenças de −0,03381 a −0,01976. Os empates oferecem uma hipótese para investigar. Não isolamos sua contribuição. A floresta aprendeu com Y no treino e a regra foi fixada à mão, após exploração anterior dessa população. O contraste avalia procedimentos completos. RF18 responde à pergunta adicional sobre o histórico disponível. Não se demonstrou que a lógica fuzzy em geral seja inferior.

**Ponte com a etapa 3.** C1 encontrou Brier 0,136206 na base de pertinências lineares e 0,137250 na discretização rígida. A spline de mesmos nós reproduziu a primeira, e a quadrática obteve 0,136160. C2 localizou concentração da diferença nos casos com R=1. C3 foi interrompido por divergência numérica. Só C3b sustenta a análise posterior de interação, com melhora local e sem ganho claro de AP. Consulte [C1](../../results/stage03/c1/resumo.csv), [C2](../../results/stage03/c2/por_R.csv) e [C3b](../../results/stage03/c3b/contrastes.csv). Esses estudos usaram outra representação e três repetições. Não os somamos à tabela atual.

**Oficina.** No [caderno 03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb), copie a seção de parâmetros e teste primeiro os casos fictícios. Altere um ombro, substitua mínimo por produto ou acrescente um termo e suas regras. Refaça o mapa e procure lacunas e inversões. Para comparar em dados reais, registre antes outra revisão e garanta entradas idênticas no controle. A pergunta científica continua aberta.
