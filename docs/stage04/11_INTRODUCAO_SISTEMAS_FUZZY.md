# 11 · Introdução aos Sistemas de Inferência Fuzzy e às Implementações do Projeto

Este documento apresenta os conceitos, as equações essenciais e a estrutura computacional dos modelos introdutórios de inferência fuzzy implementados no projeto (`Mamdani`, `Takagi–Sugeno` de ordem zero e de primeira ordem, e `ANFIS`), bem como os critérios para avaliar a representação de variáveis na base [UCI Default of Credit Card Clients (ID 350)](02_JUSTIFICATIVA_BASE_UCI.md). Assume-se familiaridade prévia com os fundamentos de conjuntos fuzzy.

As entradas agregadas, funções de pertinência e regras examinadas a seguir são construções didáticas reversíveis (decisões D15–D21; planos em [`plano.json`](../../experiments/stage04/plano.json) e [`complemento_plano.json`](../../experiments/stage04/complemento_plano.json)), elaboradas para o estudo dos mecanismos básicos sem antecipar as escolhas científicas dos pesquisadores. Desenvolvimentos formais estendidos — incluindo equivalências funcionais, decomposições algébricas e derivações integrais de gradientes — estão preservados para consulta opcional na referência complementar [11_SISTEMAS_DE_INFERENCIA_FUZZY.md](11_SISTEMAS_DE_INFERENCIA_FUZZY.md).

---

## 1. Recordação dos Conceitos Necessários

Dado um universo de discurso $U_j \subset \mathbb{R}$ associado a um atributo $X_j$, um conjunto fuzzy $A$ em $U_j$ é caracterizado por uma função de pertinência $\mu_A \colon U_j \to [0,1]$, que associa a cada valor $x \in U_j$ seu grau de compatibilidade com o conceito $A$ (Zadeh, 1965), generalizando o indicador clássico $\mathbf{1}_C \colon U_j \to \{0,1\}$. Na formulação de variável linguística (Zadeh, 1975), uma grandeza admite termos qualitativos — como recorrência `pouca` ou `muita` — descritos por funções de pertinência sobre o mesmo universo. Três elementos operacionais bastam para acompanhar os modelos do projeto:

1. **Suporte, núcleo e partição complementar:** o suporte de $A$ é $\{x \in U_j \colon \mu_A(x) > 0\}$ e o núcleo é $\{x \in U_j \colon \mu_A(x) = 1\}$. Quando os termos de uma variável somam $1$ em todo ponto ($\sum_k \mu_{j,k}(x) = 1$), o domínio permanece integralmente coberto sem lacunas.
2. **Operadores lógicos:** a conjunção de condições no antecedente de uma regra (`SE ... E ...`) utiliza uma t-norma, adotando-se no projeto o mínimo, $T_{\min}(a,b) = \min(a,b)$, ou o produto algébrico, $T_{\text{prod}}(a,b) = ab$. A união de saídas no sistema Mamdani utiliza a t-conorma máximo, $S_{\max}(a,b) = \max(a,b)$, associada ao complemento padrão $1 - a$.
3. **Pertinência versus probabilidade:** $\mu_A(x)$ quantifica a compatibilidade determinística de um valor já observado $x$ com um predicado de fronteira gradual, e não a probabilidade condicional de um evento futuro $Y \in \{0,1\}$ (Dubois & Prade, 1993). Graus de pertinência não somam $1$ ao longo de $U_j$ nem obedecem à aditividade de eventos disjuntos. No desenvolvimento da UCI 350 ($24.000$ registros), um cliente com $R = 3$ meses de atraso possui contagem exata; atribuir-lhe $\mu_{\text{muita}}(3) = 0{,}75$ define uma escala semântica de recorrência, distinta da taxa amostral de inadimplência observada nesse estrato ($466/851 \approx 0{,}5476$; ver [04_FUNDAMENTOS_FUZZY.md](04_FUNDAMENTOS_FUZZY.md)).

---

## 2. Critérios para Avaliar a Representação de Variáveis

Decidir se um atributo deve receber representação fuzzy, permanecer crisp (contínuo, inteiro, binário ou nominal), ficar suspenso ou ser excluído requer análise documental e matemática anterior à modelagem ([05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md)):

- **Significado operacional, unidade e instante de medição:** a variável deve ter definição verificável e estar disponível antes do período do alvo $Y$ (outubro de 2005 na UCI 350, após histórico de abril a setembro; ver [03_ANALISE_DAS_VARIAVEIS.md](03_ANALISE_DAS_VARIAVEIS.md)). O limite `LIMIT_BAL` ($X_1$, em NT\$) é ordenado, mas a ficha oficial não data sua última atualização; por precaução contra informação posterior, $X_1$ e a razão fatura/limite permanecem suspensos dos modelos (D10, D15). De forma semelhante, `PAY_AMT1..6` medem valores pagos em NT\$, sem chave contábil que identifique qual fatura foi quitada.
- **Ordenação do universo e códigos especiais:** funções de pertinência graduais pressupõem relação de ordem com sentido monotônico de intensidade. Variáveis nominais (`SEX`, `MARRIAGE`) ou com códigos extras sem ordem definida (`EDUCATION`, níveis `0, 5, 6`) não admitem interpolação. Nos estados mensais `PAY_0, PAY_2..PAY_6` ($X_6$ a $X_{11}$), somente o ramo positivo $\{1, \dots, 8, 9\}$ mede meses de atraso (com $9$ agregando nove ou mais): $-1$ indica pagamento em dia, enquanto $-2$ e $0$ não são definidos na ficha da UCI (em setembro, $1.474$ de $2.185$ casos com `PAY_0 = -2` têm fatura positiva, refutando equivalência com conta zerada). Predicados graduais devem restringir-se ao ramo ordenado, tratando regimes distintos separadamente.
- **Fronteira linguística gradual versus fato exato:** conjuntos fuzzy adequam-se a conceitos cuja transição sobre uma medida precisa é gradual (como atraso "ocasional" versus "recorrente"). Em contrapartida, igualdades contratuais exatas — como pagamento nulo (`PAY_AMT1 = 0`, $4.230$ casos em setembro) ou saldo credor (`BILL_AMT < 0`) — representam mudanças discretas de regime mais bem preservadas por indicadores crisp. Tampouco se deve usar o desvio-padrão da carteira para transformar medições pontuais individuais em números fuzzy.
- **Âncoras, preservação de informação e interpretabilidade:** quantis empíricos medem apenas posição relativa na amostra (devendo ser estimados exclusivamente no treino de cada dobra) e não equivalem por si sós a marcos financeiros. Transformações determinísticas não criam informação nova sobre $Y$, e ombros saturados ($\mu(x)=1$ acima de um corte) colapsam valores extremos distintos. Além disso, interpretabilidade semântica — que depende de cobertura, distinção entre termos vizinhos e parcimônia de regras (Gacto, Alcalá & Herrera, 2011) — não implica ganho preditivo.

Para apoiar a triagem independente pelos pesquisadores, disponibiliza-se a [matriz de avaliação em branco](MATRIZ_VARIAVEIS_EM_BRANCO.md) ([`matriz_em_branco.csv`](../../results/stage04/matriz_em_branco.csv)), separada da leitura preliminar anterior de [05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md).

---

## 3. Definição e Construção das Entradas $R$ e $S$

Os cadernos [03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb) a [06](../../notebooks/stage04/06_anfis_introdutorio.ipynb) compartilham duas entradas discretas $(R, S)$, definidas em `entradas(d)` de [`src/stage04/base.py`](../../src/stage04/base.py) (linhas 43–45):

$$R = \sum_{j=7}^{11} \mathbf{1}\{X_j > 0\} \in \{0,1,2,3,4,5\}, \qquad S = \max(0, X_6) \in \{0,1,\dots,9\}.$$

```python
return pd.DataFrame({"R": (d[PAY[1:]] > 0).sum(axis=1), "S": d.PAY_0.clip(lower=0)})
```

$R$ conta quantos meses entre abril (`PAY_6`) e agosto (`PAY_2`) tiveram atraso positivo, e $S$ guarda o atraso positivo de setembro (`PAY_0`), reunindo $-2, -1$ e $0$ na sentinela $S = 0$. Essa compressão didática (D16) não distingue atrasos consecutivos de espaçados em $R$, e $S = 0$ indica apenas ausência de código positivo em setembro, não pontualidade comprovada. O domínio conjunto possui $6 \times 10 = 60$ pares inteiros (`sg.grade()` em [`src/fuzzy/sugeno.py`](../../src/fuzzy/sugeno.py)).

Nos cadernos 03 a 05, cada termo linguístico é representado por um trapézio $(a, b, c, d)$ com $a \le b \le c \le d$. A rotina `trap(x, a, b, c, d)` ([`sugeno.py`](../../src/fuzzy/sugeno.py), linhas 28–35) interpola linearmente as rampas de subida e descida, tratando lados verticais ($a=b$ ou $c=d$) por comparação direta para evitar divisão por zero:

```python
subida = (x >= a).astype(float) if a == b else (x - a) / (b - a)
descida = (x <= d).astype(float) if c == d else (d - x) / (d - c)
return np.clip(np.minimum(subida, descida), 0.0, 1.0)
```

Os antecedentes ilustrativos (`TERMOS` em `sugeno.py:19-20`) definem pares complementares:
- Em $R$, com $u = \min(R/4, 1)$: `muita` $= (0, 4, 5, 5) = u$ e `pouca` $= (0, 0, 0, 4) = 1 - u$.
- Em $S$, com $v = \min(S/2, 1)$: `forte` $= (0, 2, 9, 9) = v$ e `fraco` $= (0, 0, 0, 2) = 1 - v$.

![Rampas complementares de R e S e triângulos consequentes do exemplo Mamdani](../../results/stage04/pertinencias.png)

Como cada par soma $1$, todo ponto $(R,S)$ da grade ativa pelo menos uma das quatro combinações de antecedentes com grau $\ge 0{,}5$ (a soma das quatro ativações vale $1$ sob o produto e varia de $1$ a $2$ sob o mínimo). Se edições futuras criarem pontos sem regra ativa ($\sum_i w_i = 0$), o código interrompe com `ValueError`.

---

## 4. Sistema Mamdani

No modelo de Mamdani (1974) do [caderno 03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb) ([`src/stage04/03_inferencia_fuzzy_introdutoria.txt`](../../src/stage04/03_inferencia_fuzzy_introdutoria.txt)), o consequente é um conjunto fuzzy sobre a escala ordinal de alerta $z \in [0, 6]$, coberta por três triângulos simétricos de base $2$ e altura $1$: `baixo` $(0,1,1,2)$, `médio` $(2,3,3,4)$ e `alto` $(4,5,5,6)$, centrados em $c_1 = 1$, $c_2 = 3$ e $c_3 = 5$. As quatro regras usam conjunção pelo mínimo:

1. `SE R é pouca E S é fraco ENTÃO alerta é baixo` $\;\to\; w_1 = \min(1-u, 1-v)$.
2. `SE R é pouca E S é forte ENTÃO alerta é alto` $\;\to\; w_2 = \min(1-u, v)$.
3. `SE R é muita E S é fraco ENTÃO alerta é médio` $\;\to\; w_3 = \min(u, 1-v)$.
4. `SE R é muita E S é forte ENTÃO alerta é alto` $\;\to\; w_4 = \min(u, v)$.

Atribuir `alto` à Regra 2 é escolha pedagógica para priorizar o atraso recente e expor assimetrias nas contas, não conhecimento financeiro validado. Obtidos os disparos $w_i$, a inferência executa:

1. **Implicação (corte pelo mínimo):** trunca cada triângulo consequente na altura $w_i$, gerando $\mu_{B'_i}(z) = \min(w_i, \mu_{B_i}(z))$.
2. **Agregação (união pelo máximo):** forma a envoltória $g(z) = \max_{1 \le i \le 4} \mu_{B'_i}(z)$. Nas duas regras de alerta `alto`, prevalece a maior altura: $h_{\text{baixo}} = w_1$, $h_{\text{médio}} = w_3$ e $h_{\text{alto}} = \max(w_2, w_4)$.
3. **Defuzzificação pelo centroide:** calcula o centro de massa $y_{\text{M}} = \left(\int_0^6 z\,g(z)\,dz\right) / \left(\int_0^6 g(z)\,dz\right)$.

Como os três triângulos têm interiores disjuntos $(0,2)$, $(2,4)$ e $(4,6)$, o corte de um triângulo unitário na altura $h$ remove um triângulo superior semelhante de área $(1-h)^2$, deixando área trapezoidal $A(h) = 2h - h^2$ centrada em $c_k$. Apenas sob essa ausência de sobreposição, o centroide simplifica-se para $(1 A(h_{\text{baixo}}) + 3 A(h_{\text{médio}}) + 5 A(h_{\text{alto}})) / (A(h_{\text{baixo}}) + A(h_{\text{médio}}) + A(h_{\text{alto}}))$.

Nos dois exemplos resolvidos no caderno 03 ([07_MODELO_FUZZY_INICIAL.md](07_MODELO_FUZZY_INICIAL.md)):
- **Caso A ($R = 1, S = 1$):** graus $(0{,}75, 0{,}25)$ e $(0{,}5, 0{,}5)$, disparos $w = (0{,}5, 0{,}5, 0{,}25, 0{,}25)$, alturas $(0{,}5, 0{,}25, 0{,}5)$ e áreas $(0{,}75, 0{,}4375, 0{,}75)$, fornecendo $y_{\text{M}}(1,1) = 5{,}8125 / 1{,}9375 = 3$.
- **Caso B ($R = 3, S = 0$):** graus $(0{,}25, 0{,}75)$ e $(1, 0)$, disparos $w = (0{,}25, 0, 0{,}75, 0)$, áreas $(0{,}4375, 0{,}9375, 0)$ e $y_{\text{M}}(3,0) = 3{,}25 / 1{,}375 = 26/11 \approx 2{,}3636$.

![Áreas agregadas e centroides nos Casos A (R=1, S=1) e B (R=3, S=0)](../../results/stage04/exemplos.png)

Em `inferir(valores)` (`03_inferencia_fuzzy_introdutoria.txt`, linhas 51–66), o programa aplica a definição integral sobre a malha `z = np.linspace(0, 6, 601)` via `np.trapezoid(z * agregado, z) / np.trapezoid(agregado, z)`. Nota-se que em A o centroide $3$ cai em um vale entre dois picos laterais de altura $0{,}5$, ocultando conflito entre regras; e na grade ([`grade.csv`](../../results/stage04/grade.csv)), a saturação $v=1$ para todo $S \ge 2$ produz $y_{\text{M}} = 5$ em $48$ dos $60$ pares, gerando apenas **8 valores distintos**.

---

## 5. Sistema Sugeno de Ordem Zero

No método de Takagi e Sugeno (1985), implementado em [`src/fuzzy/sugeno.py`](../../src/fuzzy/sugeno.py), o consequente de cada regra é uma expressão funcional direta, eliminando conjuntos fuzzy de saída e integração numérica. No **Sugeno de ordem zero** ([caderno 04](../../notebooks/stage04/04_sugeno_ordem_zero.ipynb)), cada regra possui consequente constante $z_i$: mantendo antecedentes e regras idênticos aos do caderno 03, fixam-se os centros $(z_1, z_2, z_3, z_4) = (1, 5, 3, 5)$ (`CONSEQUENTES`). Com pesos normalizados $\bar{w}_i = w_i / \sum_{k=1}^4 w_k$, a saída é a média ponderada:

$$y_{\text{TS0}}(R,S) = \sum_{i=1}^{4} \bar{w}_i z_i = \frac{\sum_{i=1}^{4} w_i z_i}{\sum_{k=1}^{4} w_k}.$$

Como $\bar{w}_i \ge 0$ e $\sum_i \bar{w}_i = 1$, $y_{\text{TS0}}$ permanece limitada a $[1, 5]$. No código, `ativacoes` calcula a matriz $W \in \mathbb{R}^{N \times 4}$, `normalizar` obtém `Wn = W / soma[:, None]` (exigindo soma positiva) e `sugeno0` retorna `Wn @ z`. Nos exemplos analíticos:
- **Caso A ($1, 1$):** $w = (0{,}5, 0{,}5, 0{,}25, 0{,}25) \implies y_{\text{TS0}} = 5 / 1{,}5 = 10/3 \approx 3{,}3333$ (com conjunção produto, os pesos somam $1$ e a saída vale $3{,}25$).
- **Caso B ($3, 0$):** $w = (0{,}25, 0, 0{,}75, 0) \implies y_{\text{TS0}} = 0{,}25(1) + 0{,}75(3) = 2{,}5$.
- **Caso C ($4, 1$):** $w = (0, 0, 0{,}5, 0{,}5) \implies y_{\text{TS0}} = 4$, coincidindo com o Mamdani.

![Comparação na grade 6x10 entre Mamdani, Sugeno de ordem zero e sua diferença](../../results/stage04_complemento/sugeno0_grade.png)

O Sugeno 0 gera **10 valores distintos** na grade e difere do Mamdani em 5 pares por duas razões algébricas: (i) para regras com o mesmo consequente (`alto` nas Regras 2 e 4), o Sugeno **soma** os disparos ($0{,}5 + 0{,}25 = 0{,}75$ em A) em vez de tomar o **máximo** ($0{,}5$); e (ii) pondera cada centro linearmente por $w_i$, em vez da área $2h - h^2$ (o que altera B de $26/11$ para $2{,}5$).

---

## 6. Sistema Sugeno de Primeira Ordem

No **Sugeno de primeira ordem** ([caderno 05](../../notebooks/stage04/05_sugeno_primeira_ordem.ipynb)), cada regra $i$ define um plano afim local $f_i(R,S) = p_i R + q_i S + r_i$, combinado pelos pesos normalizados:

$$y_{\text{TS1}}(R,S) = \sum_{i=1}^{4} \bar{w}_i(R,S)\,(p_i R + q_i S + r_i).$$

O Sugeno de ordem zero é o caso particular $p_i = q_i = 0, r_i = z_i$. Com antecedentes fixos, $\bar{w}_{ni}$ é conhecido para cada observação $n \in \{1,\dots,N\}$, tornando a saída linear no vetor de $12$ coeficientes $\theta = (p_1, q_1, r_1, \dots, p_4, q_4, r_4)^\top$. Montando a matriz $\Phi \in \mathbb{R}^{N \times 12}$ de linhas:

$$\Phi_n = \bigl[\,\bar{w}_{n1} R_n,\; \bar{w}_{n1} S_n,\; \bar{w}_{n1},\; \dots,\; \bar{w}_{n4} R_n,\; \bar{w}_{n4} S_n,\; \bar{w}_{n4}\,\bigr],$$

tem-se $y = \Phi \theta$, e os parâmetros são estimados por mínimos quadrados ordinários frente ao alvo $t \in \mathbb{R}^N$:

$$\hat{\theta} = \arg\min_{\theta \in \mathbb{R}^{12}} \|\Phi \theta - t\|_2^2.$$

Em [`src/fuzzy/sugeno.py`](../../src/fuzzy/sugeno.py), `regressores(X, Wn)` monta $\Phi$, `mqo(Phi, t, ridge=0.0)` resolve o ajuste via `np.linalg.lstsq(Phi, t, rcond=None)` (com opção de penalização quadrática `ridge > 0`), `estimar_afim` devolve $\hat{\theta}$ em formato $(4, 3)$ junto com o posto de $\Phi$, e `sugeno1` calcula `(Wn * f).sum(axis=1)`.

Os coeficientes só são unicamente determinados quando $\operatorname{posto}(\Phi) = 12$. Na grade completa ($60 \times 12$), o posto é $12$: coeficientes sintéticos conhecidos são recuperados com erro $< 7 \times 10^{-15}$, e o ajuste aos 60 alertas do Mamdani ([`sugeno1_coeficientes_mamdani.csv`](../../results/stage04_complemento/sugeno1_coeficientes_mamdani.csv)) reduz o RMSE na grade de $0{,}0928$ (ordem zero) para $0{,}0584$, resultando em $3{,}0826$ no Caso A e $2{,}4058$ no Caso B. Contudo, restringindo os dados a $S = 0$ ($N = 6$), as regras de sinal `forte` nunca disparam e as colunas multiplicadas por $S$ zeram, reduzindo o posto para $4 < 12$: `lstsq` retorna a solução de norma mínima e o código emite aviso de não identificabilidade, pois infinitos planos ajustam $S = 0$ e extrapolam arbitrariamente para $S > 0$.

![Alvo Mamdani, aproximação por Sugeno de primeira ordem e mapa de resíduos](../../results/stage04_complemento/sugeno1_mamdani.png)

Na interpretação de $y_{\text{TS1}}$, os coeficientes $(p_i, q_i)$ valem apenas localmente onde $\bar{w}_i > 0$ (perdendo o rótulo linguístico constante), regras pouco ativadas ficam mal estimadas e a saída pode extrapolar $[1, 5]$ (ultrapassando $5$ em 24 dos 60 pares da grade, até $5{,}0133$).

---

## 7. Arquitetura ANFIS e Treinamento Híbrido

O *Adaptive-Network-Based Fuzzy Inference System* (ANFIS; Jang, 1993), implementado em versão mínima em [`src/fuzzy/anfis.py`](../../src/fuzzy/anfis.py) ([caderno 06](../../notebooks/stage04/06_anfis_introdutorio.ipynb)), estrutura um Sugeno de primeira ordem em cinco camadas diferenciáveis para ajustar conjuntamente antecedentes e consequentes (`camadas`, linhas 60–73):

| Camada | Papel | Expressão para $x = (R, S)$ | Parâmetros ($m=4$ regras) |
|:---:|---|---|---|
| **1** | Fuzzificação | Sigmoide $\mu_{v,t}(x_v) = 1 / (1 + e^{-a(x_v - c)})$ | $8$ adaptativos: $(a, c)$ dos 4 termos |
| **2** | Conjunção | Produto $w_i = \mu_{R,i}(R)\,\mu_{S,i}(S)$ | Fixa |
| **3** | Normalização | Peso $\bar{w}_i = w_i / \sum_{k=1}^4 w_k$ | Fixa |
| **4** | Consequentes | Plano ponderado $\bar{w}_i f_i = \bar{w}_i(p_i R + q_i S + r_i)$ | $12$ adaptativos: $(p_i, q_i, r_i)$ |
| **5** | Saída | Soma $y = \sum_{i=1}^4 \bar{w}_i f_i(R,S)$ | Fixa |

Para garantir derivadas contínuas, os trapézios e o mínimo dão lugar a sigmoides suaves (`sigmoide`, avaliada com `logaddexp`; há opção `gaussiana`) e ao produto. O sinal de $a$ define se o termo é decrescente ($a < 0$) ou crescente ($a > 0$), $c$ é o ponto de pertinência $0{,}5$ e $1/|a|$ define a escala de transição; as premissas iniciais (`PREMISSAS`: $c=2, a=\mp 1$ em $R$; $c=1, a=\mp 2$ em $S$) reproduzem o centro e a inclinação central das rampas do caderno 03.

Para minimizar $E = \frac{1}{2}\sum_{n=1}^N (y_n - t_n)^2$, `treinar` (`anfis.py:109-143`) alterna em cada época:
1. **Passo direto:** fixadas as premissas $(a,c)$, estima os $12$ coeficientes $\theta$ por mínimos quadrados (`consequentes` via `lstsq`; a época 0 é um Sugeno de 1ª ordem com as sigmoides iniciais).
2. **Passo reverso:** fixado $\theta$, `gradiente` calcula o vetor $g$ das derivadas parciais de $E$ em relação aos 8 parâmetros de premissa (conferido por diferenças centrais a $10^{-6}$) e aplica o passo normalizado $\Delta = -\kappa\, g / \|g\|_2$ ($\kappa = 0{,}1$, 5 épocas), projetando $|a| \ge 10^{-6}$ sem inverter o sinal (ou $\sigma \ge 10^{-6}$ na gaussiana) e reestimando $\theta$ ao final.

Frente a Jang (1993), o código local simplifica quatro pontos: usa sigmoides de 2 parâmetros em vez de sinos de 3 parâmetros, `lstsq` em lote em vez de estimação recursiva, $\kappa$ constante sem heurísticas adaptativas e projeção de piso nas escalas.

![RMSE por época, deformação das pertinências e resíduos do ANFIS frente ao Mamdani](../../results/stage04_complemento/anfis_mamdani.png)

No caderno 06 ([`anfis_historico_mamdani.csv`](../../results/stage04_complemento/anfis_historico_mamdani.csv)), o RMSE frente aos 60 alertas do Mamdani cai de $0{,}1203$ (época 0) para $0{,}0880$ (época 5). No **Caso A ($1, 1$)** final ([`anfis_premissas_mamdani.json`](../../results/stage04_complemento/anfis_premissas_mamdani.json), [`anfis_coeficientes_mamdani.csv`](../../results/stage04_complemento/anfis_coeficientes_mamdani.csv)), as pertinências na Camada 1 valem $(0{,}7353, 0{,}2738)$ em $R$ e $(0{,}3578, 0{,}3638)$ em $S$, os produtos da Camada 2 somam $0{,}7282 \ne 1$ e a Camada 5 fornece $y = 3{,}0330$. Em dados reais, esse ajuste conjunto está sujeito à perda da complementaridade e do sentido semântico dos rótulos, a sobreajuste (*overfitting*) por não convexidade e ao crescimento exponencial de $L^d$ regras com o número de variáveis.

---

## 8. Comparação Objetiva entre os Sistemas

| Aspecto | Mamdani (caderno 03) | Sugeno ordem 0 (caderno 04) | Sugeno 1ª ordem (caderno 05) | ANFIS (caderno 06) |
|---|---|---|---|---|
| **Consequente** | Conjunto fuzzy $B_i(z)$ | Constante $z_i \in \mathbb{R}$ | Plano afim $p_i R + q_i S + r_i$ | Plano afim $p_i R + q_i S + r_i$ |
| **Saída escalar** | Corte $\min$, união $\max$ e centroide | Média ponderada $\sum \bar{w}_i z_i$ | Média ponderada $\sum \bar{w}_i f_i(R,S)$ | Média ponderada $\sum \bar{w}_i f_i(R,S)$ |
| **Ajuste no projeto** | Manual (sem estimação) | Manual (centros fixos) | $12$ parâmetros lineares (MQO) | $8$ premissas (gradiente) $+$ $12$ lineares (MQO) |
| **Limites da saída** | Contida em $[1, 5]$ (8 níveis) | Combinação convexa em $[1, 5]$ (10 níveis) | Extrapola $[1, 5]$ ($>5$ em 24/60 pares) | Extrapola $[1, 5]$ ($>5$ em 27/60 pares) |
| **Identificabilidade** | Determinístico dada a regra | Determinístico dadas as constantes | Única se $\operatorname{posto}(\Phi) = 12$ | Não convexo em conjunto |
| **Leitura semântica** | Direta por regra; centroide suaviza conflitos | Direta por âncoras constantes | Antecedentes fixos; planos apenas locais | Curvas sujeitas à deformação no treino |

As saídas, áreas cortadas, pesos normalizados e planos locais das quatro arquiteturas podem ser comparados interativamente na [oficina HTML local](OFICINA_SISTEMAS_FUZZY.html) (além da [oficina Mamdani original](OFICINA.html)).

---

## 9. Limitações e Referências Fundamentais

### 9.1. Cuidados metodológicos na investigação
Três ressalvas delimitam o uso científico dos exemplos implementados ([07_MODELO_FUZZY_INICIAL.md](07_MODELO_FUZZY_INICIAL.md), [`pares.csv`](../../results/stage04/pares.csv) e [`resumo_ml.csv`](../../results/stage04/resumo_ml.csv)):

1. **Índice de alerta versus probabilidade de inadimplência:** o centroide Mamdani em $[0,6]$ e as saídas Sugeno/ANFIS estimadas por erro quadrático não são probabilidades calibradas $P(Y=1 \mid X=x)$. Sem função de ligação probabilística ou calibração própria no treino, cabe avaliá-los apenas por métricas de ordenação (ROC-AUC e *Average Precision*), e não diretamente pelo escore de Brier.
2. **Aproximação sintética versus comparação preditiva justa:** os cadernos 04–06 ajustam modelos apenas aos 60 pontos sintéticos do Mamdani (sem usar $Y$), medindo aproximação funcional no treino e não generalização em clientes. Nas cinco dobras de desenvolvimento ($24.000$ casos), a diferença entre o Mamdani fixo ($\text{AP} = 0{,}4714$, $\text{ROC-AUC} = 0{,}7338$) e os modelos treinados nas mesmas entradas $(R,S)$ (`RF2` com $\text{AP} = 0{,}4997$; `XGB2` com $\text{AP} = 0{,}4996$) confronta uma regra manual de 8 níveis contra algoritmos supervisionados, enquanto `Log18`, `RF18` e `XGB18` ($\text{AP}$ de $0{,}5462$ a $0{,}5526$) incorporam 18 variáveis mensais.
3. **Isolamento experimental:** qualquer seleção futura de variáveis, âncoras, regras ou parâmetros com dados reais deve ser registrada previamente, ajustada estritamente no treino de cada dobra frente a controles clássicos com as mesmas entradas, mantendo fechada a reserva final de $6.000$ observações.

### 9.2. Referências fundamentais
Registros completos e níveis de verificação constam em [`fontes.csv`](../../results/stage04/fontes.csv) e [`referencias.bib`](../../results/stage04/referencias.bib):

- **Zadeh, L. A. (1965).** *Fuzzy sets*. Information and Control, 8(3), 338–353. DOI: [`10.1016/S0019-9958(65)90241-X`](https://doi.org/10.1016/S0019-9958(65)90241-X). *[Consulta parcial: resumo e p. 338.]*
- **Mamdani, E. H. (1974).** *Application of fuzzy algorithms for control of simple dynamic plant*. Proc. IEE, 121(12), 1585–1588. DOI: [`10.1049/piee.1974.0328`](https://doi.org/10.1049/piee.1974.0328). *[Resumo verificado; processo operacional mínimo–máximo e centroide conferido na documentação técnica MathWorks.]*
- **Zadeh, L. A. (1975).** *The concept of a linguistic variable and its application to approximate reasoning—I*. Information Sciences, 8(3), 199–249. DOI: [`10.1016/0020-0255(75)90036-5`](https://doi.org/10.1016/0020-0255(75)90036-5). *[Resumo e excerto editorial verificados.]*
- **Takagi, T., & Sugeno, M. (1985).** *Fuzzy identification of systems and its applications to modeling and control*. IEEE TSMC, SMC-15(1), 116–132. DOI: [`10.1109/TSMC.1985.6313399`](https://doi.org/10.1109/TSMC.1985.6313399). *[Consulta parcial do PDF publicado: pp. 116–120.]*
- **Jang, J.-S. R. (1993).** *ANFIS: Adaptive-network-based fuzzy inference system*. IEEE TSMC, 23(3), 665–685. DOI: [`10.1109/21.256541`](https://doi.org/10.1109/21.256541). *[Consulta parcial do PDF publicado: pp. 668–671, Fig. 4 e Tabela I.]*
- **Dubois, D., & Prade, H. (1993).** *Fuzzy sets and probability: misunderstandings, bridges and gaps*. Proc. 2nd FUZZ-IEEE, Vol. II, 1059–1068. DOI: [`10.1109/FUZZY.1993.327367`](https://doi.org/10.1109/FUZZY.1993.327367). *[Resumo e metadados verificados.]*
- **Gacto, M. J., Alcalá, R., & Herrera, F. (2011).** *Interpretability of linguistic fuzzy rule-based systems: An overview of interpretability measures*. Information Sciences, 181(20), 4340–4360. DOI: [`10.1016/j.ins.2011.02.021`](https://doi.org/10.1016/j.ins.2011.02.021). *[Resumo e excertos editoriais verificados.]*
- **Yeh, I.-C. (2009 / doação UCI 2016).** *Default of Credit Card Clients* (UCI ID 350), DOI: [`10.24432/C55S3H`](https://doi.org/10.24432/C55S3H); e **Yeh, I.-C., & Lien, C.-H. (2009)**, *Expert Systems with Applications*, 36(2), 2473–2480, DOI: [`10.1016/j.eswa.2007.12.020`](https://doi.org/10.1016/j.eswa.2007.12.020). *[Ficha e CSV verificados integralmente; artigo consultado no §3.1.]*
