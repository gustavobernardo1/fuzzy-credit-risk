# 11 · Representação de Variáveis e Sistemas de Inferência Fuzzy: Formulação Matemática e Implementações do Projeto

Este documento apresenta os fundamentos analíticos e computacionais necessários para avaliar representações graduais de variáveis e operar os sistemas de inferência fuzzy implementados no projeto (`Mamdani`, `Takagi–Sugeno` de ordem zero e de primeira ordem, e `ANFIS`). O texto assume familiaridade prévia com a teoria elementar de conjuntos fuzzy e concentra-se na formulação matemática dos mecanismos de inferência, na estimação paramétrica, na correspondência direta com o código auditado e nas condições de validade científica para aplicações em risco de crédito.

Em conformidade com as decisões metodológicas vigentes (D08–D20; ver registros em [`plano.json`](../../experiments/stage04/plano.json) e [`complemento_plano.json`](../../experiments/stage04/complemento_plano.json)), as parametrizações, funções de pertinência e regras discutidas a seguir constituem construções ilustrativas sobre a base [UCI Default of Credit Card Clients (ID 350)](02_JUSTIFICATIVA_BASE_UCI.md), sem fixar a seleção definitiva de variáveis ou a arquitetura final da investigação.

---

## 1. Recordação Conceitual e Notação

Seja $X = (X_1, \dots, X_d) \in U_1 \times \dots \times U_d \subset \mathbb{R}^d$ o vetor de atributos observados de uma unidade amostral. Um conjunto fuzzy $A$ sobre o universo de discurso $U_j$ é caracterizado por uma função de pertinência $\mu_A \colon U_j \to [0,1]$, generalizando a função característica $\mathbf{1}_C \colon U_j \to \{0,1\}$ de um subconjunto clássico $C \subseteq U_j$ (Zadeh, 1965).

Na formalização de variável linguística $(V_j, \mathcal{T}(V_j), U_j, G, M)$ proposta por Zadeh (1975), $\mathcal{T}(V_j) = \{A_{j,1}, \dots, A_{j,L_j}\}$ designa uma família finita de termos linguísticos associados a funções de pertinência $\{\mu_{j,1}, \dots, \mu_{j,L_j}\}$ sobre $U_j$. Para a construção e auditoria de sistemas de inferência, quatro conceitos operacionais são essenciais:

1. **Suporte e núcleo:** o suporte aberto de $A$ é $\operatorname{supp}(A) = \{x \in U_j \colon \mu_A(x) > 0\}$ (sendo o suporte fechado o seu fecho em $\mathbb{R}$) e o núcleo é $\operatorname{core}(A) = \{x \in U_j \colon \mu_A(x) = 1\}$. O conjunto é normal se $\operatorname{core}(A) \ne \varnothing$.
2. **Partição de Ruspini (partição da unidade):** a família $\{\mu_{j,k}\}_{k=1}^{L_j}$ forma uma partição fuzzy de Ruspini em $U_j$ quando $\mu_{j,k}(x) \ge 0$ e $\sum_{k=1}^{L_j} \mu_{j,k}(x) = 1$ para todo $x \in U_j$.
3. **Operadores de agregação lógica:** a conjunção de antecedentes utiliza uma norma triangular (t-norma) $T \colon [0,1]^2 \to [0,1]$ — função comutativa, associativa, monótona não decrescente em cada coordenada e com elemento neutro $1$ ($T(a,1)=a$, o que implica $T(a,0)=0$). As duas escolhas empregadas nas implementações do projeto são a t-norma mínimo e o produto algébrico:
   $$T_{\min}(a,b) = \min(a,b), \qquad T_{\text{prod}}(a,b) = ab.$$
   A disjunção ou união utiliza uma conorma triangular (t-conorma) $S \colon [0,1]^2 \to [0,1]$, associativa, comutativa, monótona e com neutro $0$, adotando-se no sistema Mamdani o operador máximo $S_{\max}(a,b) = \max(a,b)$, dual de $T_{\min}$ sob o complemento padrão $N(a) = 1 - a$.
4. **Distinção entre pertinência e probabilidade condicional:** dado um valor observado exato $x_j \in U_j$, $\mu_A(x_j)$ quantifica o grau determinístico de compatibilidade de $x_j$ com um predicado de fronteira gradual $A$, e não a probabilidade de ocorrência de um evento aleatório futuro $Y \in \{0,1\}$ (Dubois & Prade, 1993). Em particular, os axiomas de medida de probabilidade não se aplicam a pertinências ($\sum_{x \in U_j} \mu_A(x)$ não é restrita a $1$, e a pertinência à união sob $S_{\max}$ não é aditiva para suportes disjuntos). Na coorte de desenvolvimento da UCI 350 ($N = 24.000$), um cliente com exatamente $R = 3$ meses de atraso registrado entre abril e agosto possui medição pontual sem incerteza observacional; atribuir-lhe $\mu_{\text{muita}}(3) = 0{,}75$ define uma escala semântica de recorrência, distinta da frequência empírica de inadimplência observada nesse estrato ($466/851 \approx 0{,}5476$; ver [04_FUNDAMENTOS_FUZZY.md](04_FUNDAMENTOS_FUZZY.md)).

---

## 2. Critérios para Avaliar a Adequação de uma Representação Fuzzy

A substituição ou enriquecimento de uma variável original $X_j$ por graus de pertinência $(\mu_{j,1}(X_j), \dots, \mu_{j,L_j}(X_j))$ exige justificativa matemática e documental prévia ao ajuste supervisionado. Não existe na literatura consultada uma regra universal automatizada que determine quais variáveis financeiras devem ser fuzzificadas ([05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md)). Cinco critérios estruturais orientam essa avaliação:

### 2.1. Definição operacional, unidade e sincronismo temporal
A variável deve representar uma grandeza com significado econômico verificável na fonte primária e mensurada em instante estritamente anterior ao período do alvo $Y$. Quando o instante de medição é incerto, a construção de conceitos linguísticos derivados fica comprometida independentemente da forma da curva de pertinência. Na UCI 350 ([03_ANALISE_DAS_VARIAVEIS.md](03_ANALISE_DAS_VARIAVEIS.md)), o limite `LIMIT_BAL` ($X_1$, em NT\$) é quantitativo e ordenado, mas a documentação oficial não especifica se o valor reflete a concessão vigente em abril de 2005 ou revisões cadastrais posteriores; consequentemente, tanto $X_1$ quanto a razão `BILL_AMT1 / LIMIT_BAL` permanecem suspensos da modelagem (D10, D15). De modo análogo, `PAY_AMT1` ($X_{18}$) registra o fluxo pago em setembro em NT\$, mas a ausência de vínculo contábil com a fatura liquidada impede interpretar `PAY_AMT1 / BILL_AMT2` diretamente como fração de quitação contratual.

### 2.2. Estrutura de ordem do universo de discurso e códigos de regime
Funções de pertinência contínuas ou seccionalmente contínuas sobre um intervalo $[a,b] \subset \mathbb{R}$ pressupõem que a relação de ordem natural $\le$ em $U_j$ expresse variação monotônica de intensidade de um mesmo atributo. Variáveis nominais (`SEX`, `MARRIAGE`), ordinais incompletas com códigos residuais não documentados (`EDUCATION`, que contém os códigos extras `0`, `5` e `6`) ou escalas híbridas violam essa condição se tratadas como réguas reais únicas.

O caso paradigmático na UCI 350 ocorre na série `PAY_0, PAY_2, ..., PAY_6` ($X_6$ a $X_{11}$): apenas o subdomínio positivo $\{1, 2, \dots, 8, 9\}$ possui interpretação métrica de meses de atraso (com censura à direita em $9$, que agrega nove meses ou mais). O código $-1$ indica pagamento em dia, enquanto $-2$ e $0$ não possuem definição na ficha oficial da UCI — e, em setembro, $1.474$ dos $2.185$ registros com `PAY_0 = -2` apresentam fatura `BILL_AMT1 > 0`, refutando a hipótese de equivalência com conta sem saldo faturado. Qualquer representação fuzzy legítima sobre variáveis desse tipo deve restringir o predicado gradual ao subdomínio ordenado (tratando regimes discretos ou indefinidos separadamente), jamais interpolando numericamente entre $-2$ e $+2$ como se constituíssem uma escala homogênea.

### 2.3. Vaguidade de predicado versus igualdade exata e incerteza epistêmica
Uma representação por conjuntos fuzzy é semanticamente pertinente quando a observação $x_j$ é precisa, mas o conceito financeiro relevante para uma regra de decisão apresenta fronteira gradual — por exemplo, a transição entre atraso "ocasional" e "recorrente" ao longo de uma janela finita de meses. Em contrapartida:
- **Fatos contratuais ou contábeis exatos** (como `PAY_AMT1 = 0` ou saldo negativo de fatura `BILL_AMT1 < 0`) constituem singularidades pontuais; absorvê-los na cauda suave de uma rampa apaga a descontinuidade estrutural entre pagar zero e pagar uma quantia positiva pequena, sendo preferível preservá-los por indicadores binários crisp.
- **Lacunas documentais** (desconhecimento do significado de um código) e **variabilidade interindividual** (desvio-padrão populacional de montantes na carteira) não configuram vaguidade linguística nem autorizam modelar observações pontuais como números fuzzy centrados no valor observado (D07).

### 2.4. Preservação de informação, escolha de âncoras e equivalência funcional
Seja $Z = T(X)$ uma transformação determinística do vetor de preditores (como um vetor de pertinências com parâmetros fixos) e seja $\eta(X) = \mathbb{E}[Y \mid X]$ a probabilidade condicional verdadeira sob perda quadrática (escore de Brier). Para qualquer preditor $q(Z)$ mensurável em $\sigma(Z)$, a decomposição ortogonal em $L^2$ fornece:

$$\mathbb{E}\bigl[(Y - q(Z))^2\bigr] = \mathbb{E}\bigl[\operatorname{Var}(Y \mid X)\bigr] + \mathbb{E}\bigl[\operatorname{Var}(\eta(X) \mid Z)\bigr] + \mathbb{E}\bigl[(\mathbb{E}[\eta(X) \mid Z] - q(Z))^2\bigr].$$

O termo $\mathbb{E}[\operatorname{Var}(\eta(X) \mid Z)] \ge 0$ quantifica a perda irreversível de informação preditiva introduzida pela transformação $T$:
- Quando funções de pertinência saturam em platôs constantes (ombros com $\mu(x) = 1$ para todo $x \ge c$, sem outro termo ativo que distinga valores em $[c, \infty)$), observações distintas com riscos condicionais diferentes colapsam no mesmo vetor $Z$, gerando $\operatorname{Var}(\eta(X) \mid Z) > 0$.
- Inversamente, no interior de um intervalo $[a,b]$ coberto por duas rampas complementares $u(x) = (x-a)/(b-a)$ e $1-u(x) = (b-x)/(b-a)$, a aplicação $x \mapsto (1-u(x), u(x))$ é injetora, pois $a(1-u(x)) + b\,u(x) = x$. Mais geralmente, uma partição triangular de Ruspini com nós $a_1 < a_2 < \dots < a_K$ gera exatamente o mesmo espaço vetorial de funções seccionalmente afins contínuas que a base de **B-splines de grau 1** sobre os mesmos nós (Hunt, Haas & Brown, 1995; demonstrado analítica e numericamente nos pilotos da Etapa 3 com discrepância máxima de $4{,}22 \times 10^{-15}$).

Quanto à localização dos nós ou âncoras $(a_k)$, quantis amostrais fornecem apenas posição relativa na distribuição empírica e, se utilizados como controle estatístico, devem ser estimados exclusivamente dentro do subconjunto de treino de cada dobra de validação (D06), sem serem confundidos com limiares financeiros substantivos.

### 2.5. Interpretabilidade estrutural versus desempenho preditivo
Segundo a taxonomia de Gacto, Alcalá e Herrera (2011), a interpretabilidade de sistemas fuzzy divide-se em restrições de **complexidade** (número reduzido de regras, antecedentes por regra e termos por variável) e restrições de **semântica** na base de dados e na base de regras (cobertura completa do domínio, normalidade, convexidade, distinguibilidade entre termos adjacentes e consistência lógica entre regras). Um conjunto reduzido de regras com funções fortemente sobrepostas ou deformadas pelo treinamento não é automaticamente compreensível por especialistas humanos; reciprocamente, uma partição semanticamente bem posta pode apresentar desempenho preditivo inferior ao de modelos não paramétricos irrestritos. As duas propriedades devem ser formuladas e testadas separadamente.

Para apoiar a análise autônoma dos atributos da UCI 350 sem antecipar decisões de pesquisa, disponibiliza-se a [matriz de avaliação em branco](MATRIZ_VARIAVEIS_EM_BRANCO.md) (também em [CSV editável](../../results/stage04/matriz_em_branco.csv)), mantida separada da triagem exploratória preliminar registrada em [05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md).

---

## 3. Entradas, Pertinências e Cobertura da Base Ilustrativa do Projeto

Todos os cadernos introdutórios de inferência fuzzy do projeto ([03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb) a [06](../../notebooks/stage04/06_anfis_introdutorio.ipynb)) operam sobre o mesmo par de variáveis discretas $(R, S)$, construído em [`src/stage04/base.py`](../../src/stage04/base.py) (`entradas`, linhas 43–45) a partir do histórico mensal da UCI 350:

$$R = \sum_{j=7}^{11} \mathbf{1}\{X_j > 0\} \in U_R = \{0,1,2,3,4,5\}, \qquad S = \max(0, X_6) \in U_S = \{0,1,\dots,9\},$$

em que $X_7,\dots,X_{11}$ correspondem a `PAY_2` (agosto) até `PAY_6` (abril) e $X_6$ corresponde a `PAY_0` (setembro). Em Python (`base.py:45`):

```python
return pd.DataFrame({"R": (d[PAY[1:]] > 0).sum(axis=1), "S": d.PAY_0.clip(lower=0)})
```

Duas compressões deliberadas decorrem dessa definição (D16): $R$ contabiliza a frequência de meses com atraso positivo anterior sem distinguir persistência contínua de ocorrências espaçadas, e $S = 0$ atua como sentinela que reúne `PAY_0` $\in \{-2, -1, 0\}$, indicando apenas ausência de atraso positivo registrado em setembro. O domínio conjunto discreto é a grade finita $\mathcal{G} = U_R \times U_S$, com $|\mathcal{G}| = 6 \times 10 = 60$ pares ordenados (`sg.grade()` em [`src/fuzzy/sugeno.py`](../../src/fuzzy/sugeno.py), linhas 164–167).

### 3.1. Parametrização trapezoidal com ombros verticais
Nos sistemas Mamdani e Sugeno (cadernos 03, 04 e 05), cada termo linguístico é representado por uma quádrupla ordenada $(a,b,c,d)$ com $a \le b \le c \le d$. Para admitir rampas saturantes (ombros esquerdos com $a=b$ ou direitos com $c=d$) e triângulos ($b=c$) sem divisão por zero, a função `trap(x, a, b, c, d)` ([`src/fuzzy/sugeno.py`](../../src/fuzzy/sugeno.py), linhas 28–35, equivalente vetorial de [`03_inferencia_fuzzy_introdutoria.txt`](../../src/stage04/03_inferencia_fuzzy_introdutoria.txt), linhas 17–22) implementa:

$$\mu_{\text{trap}}(x; a,b,c,d) = \operatorname{clip}_{[0,1]}\!\Bigl(\min\bigl(\phi_{\text{sub}}(x;a,b),\; \phi_{\text{desc}}(x;c,d)\bigr)\Bigr),$$

com ramos laterais definidos por casos:

$$\phi_{\text{sub}}(x;a,b) = \begin{cases} \mathbf{1}\{x \ge a\}, & \text{se } a = b, \\ \dfrac{x - a}{b - a}, & \text{se } a < b, \end{cases} \qquad \phi_{\text{desc}}(x;c,d) = \begin{cases} \mathbf{1}\{x \le d\}, & \text{se } c = d, \\ \dfrac{d - x}{d - c}, & \text{se } c < d. \end{cases}$$

Os antecedentes ilustrativos adotam dois termos complementares por variável (`TERMOS` em `sugeno.py:19-20`):
- Para $R \in [0,5]$, definindo $u(R) = \min(R/4, 1)$: $\mu_{\text{muita}}(R) = \mu_{\text{trap}}(R; 0,4,5,5) = u(R)$ e $\mu_{\text{pouca}}(R) = \mu_{\text{trap}}(R; 0,0,0,4) = 1 - u(R)$.
- Para $S \in [0,9]$, definindo $v(S) = \min(S/2, 1)$: $\mu_{\text{forte}}(S) = \mu_{\text{trap}}(S; 0,2,9,9) = v(S)$ e $\mu_{\text{fraco}}(S) = \mu_{\text{trap}}(S; 0,0,0,2) = 1 - v(S)$.

![Funções de pertinência dos antecedentes R e S e consequentes triangulares do exemplo Mamdani](../../results/stage04/pertinencias.png)

A base de regras (`REGRAS` em `sugeno.py:21-22`) percorre o produto cartesiano dos termos antecedentes ($m = 2 \times 2 = 4$ regras):

| Regra $i$ | Antecedente em $R$ | Antecedente em $S$ | Grau de disparo $w_i^{\min}$ | Grau de disparo $w_i^{\text{prod}}$ | Rótulo consequente |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $1$ | `pouca` ($1-u$) | `fraco` ($1-v$) | $\min(1-u, 1-v)$ | $(1-u)(1-v)$ | `baixo` |
| $2$ | `pouca` ($1-u$) | `forte` ($v$) | $\min(1-u, v)$ | $(1-u)v$ | `alto` |
| $3$ | `muita` ($u$) | `fraco` ($1-v$) | $\min(u, 1-v)$ | $u(1-v)$ | `médio` |
| $4$ | `muita` ($u$) | `forte` ($v$) | $\min(u, v)$ | $uv$ | `alto` |

A atribuição do consequente `alto` à regra 2 expressa uma hipótese puramente pedagógica — a dominância de um atraso recente severo ($S \ge 2$) sobre a baixa recorrência passada — escolhida para evidenciar assimetria entre entradas e permitir verificação analítica fechada.

### 3.2. Garantias algébricas de cobertura
Como $(1-u) + u = 1$ e $(1-v) + v = 1$ em todo o domínio $[0,5]\times[0,9]$, ambas as variáveis satisfazem a condição de partição de Ruspini. Sob a conjunção pelo produto algébrico, a soma das ativações das quatro regras fatora-se identicamente:

$$\sum_{i=1}^{4} w_i^{\text{prod}}(R,S) = (1-u)(1-v) + (1-u)v + u(1-v) + uv = (1-u+u)(1-v+v) = 1.$$

Sob a conjunção pelo mínimo, como $\min(a,b) \ge ab$ para quaisquer $a,b \in [0,1]$ e $\max(1-u, u) \ge 1/2$, $\max(1-v, v) \ge 1/2$, tem-se para todo $(R,S) \in [0,5]\times[0,9]$:

$$\max_{1 \le i \le 4} w_i^{\min}(R,S) \ge \frac{1}{2} \qquad \text{e} \qquad 1 \le \sum_{i=1}^{4} w_i^{\min}(R,S) \le 2.$$

Essa cota garante matematicamente ausência de ativação nula em toda a grade $\mathcal{G}$. Se o pesquisador modificar os suportes em cópias de estudo de modo que surja uma lacuna sem regras ativas ($\sum_i w_i = 0$), todas as implementações do projeto lançam `ValueError` explicitamente, recusando imputar saída zero silenciosa a observações fora de cobertura.

---

## 4. Sistema de Inferência Mamdani

### 4.1. Formulação matemática e redução geométrica exata
No sistema do tipo Mamdani (Mamdani, 1974; implementado no [caderno 03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb) a partir de [`src/stage04/03_inferencia_fuzzy_introdutoria.txt`](../../src/stage04/03_inferencia_fuzzy_introdutoria.txt)), o consequente de cada regra $i$ é um conjunto fuzzy $B_i$ definido sobre o universo contínuo de saída $z \in U_Z = [0,6]$. Na configuração de referência, os três termos de saída são triângulos isósceles de semibase unitária:

$$\mu_{B_k}(z) = \max\bigl(0, 1 - |z - c_k|\bigr), \qquad (c_{\text{baixo}}, c_{\text{médio}}, c_{\text{alto}}) = (1, 3, 5),$$

correspondentes às tuplas `(0,1,1,2)`, `(2,3,3,4)` e `(4,5,5,6)`. Dada uma entrada $x = (R,S)$, o mapeamento $x \mapsto y_{\text{M}}(x)$ compõe quatro operações:

1. **Ativação das regras:** $w_i = \min\bigl(\mu_{A_i}(R), \mu_{B_i}(S)\bigr)$, para $i \in \{1,2,3,4\}$.
2. **Implicação operacional de Mamdani (truncamento pelo mínimo):** cada consequente é ceifado na altura $w_i$, gerando o subconjunto normal ou subnormal $\mu_{B'_i}(z) = \min\bigl(w_i, \mu_{B_{C_i}}(z)\bigr)$, onde $C_i \in \{\text{baixo}, \text{médio}, \text{alto}\}$.
3. **Agregação das regras pelo máximo:** o conjunto fuzzy de saída agregado é o envelope superior
   $$g(z) = \max_{1 \le i \le 4} \mu_{B'_i}(z) = \max_{k \in \{\text{baixo},\text{médio},\text{alto}\}} \min\bigl(h_k, \mu_{B_k}(z)\bigr), \qquad h_k = \max_{i \colon C_i = k} w_i.$$
   Pela associatividade e distributividade de $\max$ e $\min$, regras que compartilham o mesmo consequente fundem-se tomando apenas a maior ativação: $h_{\text{baixo}} = w_1$, $h_{\text{médio}} = w_3$ e $h_{\text{alto}} = \max(w_2, w_4)$.
4. **Defuzzificação pelo centroide (centro de gravidade):** desde que a massa $\int_0^6 g(z)\,dz > 0$,
   $$y_{\text{M}}(x) = \frac{\int_{0}^{6} z\,g(z)\,dz}{\int_{0}^{6} g(z)\,dz}.$$

Para os parâmetros do caderno 03, as integrais admitem expressão analítica fechada elementar. Os suportes abertos dos três triângulos são $(0,2)$, $(2,4)$ e $(4,6)$, dois a dois disjuntos (tocando-se apenas em $z=2$ e $z=4$, onde $\mu = 0$, conjunto de medida de Lebesgue nula). Cada triângulo completo tem base $2$, altura $1$ e área $1$; o corte horizontal na altura $h_k \in [0,1]$ remove um triângulo superior semelhante de razão linear $(1 - h_k)$ e área $(1 - h_k)^2$, restando um trapézio simétrico em torno de $c_k$ com área:

$$A(h_k) = \int_{c_k - 1}^{c_k + 1} \min\bigl(h_k, 1 - |z - c_k|\bigr)\,dz = 1 - (1 - h_k)^2 = 2h_k - h_k^2.$$

Pela simetria axial de $\min(h_k, 1 - |z - c_k|)$ em relação a $z = c_k$, a integral ímpar $\int_{c_k-1}^{c_k+1} (z - c_k)\min(h_k, 1 - |z - c_k|)\,dz = 0$, de modo que o primeiro momento da peça $k$ vale exatamente $c_k A(h_k)$. Pela disjunção dos suportes, a integral de $g(z)$ decompõe-se aditivamente:

$$y_{\text{M}}(R,S) = \frac{1 \cdot A(h_{\text{baixo}}) + 3 \cdot A(h_{\text{médio}}) + 5 \cdot A(h_{\text{alto}})}{A(h_{\text{baixo}}) + A(h_{\text{médio}}) + A(h_{\text{alto}})}.$$

> **Nota sobre sobreposição de consequentes.** Se os suportes dos triângulos de saída fossem alterados de modo a apresentarem interseção de medida positiva, o envelope $g(z) = \max_k g_k(z)$ satisfaria $\int g(z)\,dz < \sum_k \int g_k(z)\,dz$ sempre que dois termos adjacentes fossem simultaneamente ativados, pois a região comum seria contada uma única vez na integral de $g(z)$ e duas vezes na soma separada das áreas. A fórmula fechada acima é exata especificamente por causa da disjunção dos interiores $(0,2)$, $(2,4)$ e $(4,6)$.

### 4.2. Correspondência entre equações e código
Na função `inferir(valores)` de [`src/stage04/03_inferencia_fuzzy_introdutoria.txt`](../../src/stage04/03_inferencia_fuzzy_introdutoria.txt) (linhas 51–66), a inferência Mamdani é computada diretamente sobre a malha discreta $z_0, \dots, z_{600}$ com passo $\Delta z = 0{,}01$ (`z = np.linspace(0, 6, 601)`), sem recorrer à fórmula fechada (que é utilizada como contraprova independente em `tests/test_stage04.py:57-60`):

| Etapa matemática | Expressão formal | Linha equivalente em `03_inferencia_fuzzy_introdutoria.txt` |
|---|---|---|
| Fuzzificação | $\mu_{c,t} = \mu_{t}(x_c)$ | `mu = {c:{t:grau(valores[c],f) for t,f in ts.items()} ...}` |
| Ativação da regra $i$ | $w_i = \min(\mu_{R,a_1}, \mu_{S,a_2})$ | `h = reduce(conjuncao, graus)` (`conjuncao = min`) |
| Implicação (corte) | $\mu_{B'_i}(z_q) = \min(w_i, \mu_{B_{C_i}}(z_q))$ | `cortes.append(implicacao(h, curva(z, saida[consequente])))` |
| Agregação | $g(z_q) = \max_i \mu_{B'_i}(z_q)$ | `agregado = reduce(uniao, cortes)` (`uniao = np.maximum`) |
| Massa e 1º momento | $\int g(z)\,dz$, $\int z\,g(z)\,dz$ | `area = np.trapezoid(agregado, z)` / `momento = np.trapezoid(z*agregado, z)` |
| Defuzzificação | $y_{\text{M}} = (\int z g)/(\int g)$, se área $> 0$ | `if ... or area <= 0 ...: raise ValueError(...)` $\to$ `momento/area` |

Como para $(R,S) \in \mathcal{G}$ todos os graus $u(R) \in \{0, 0{,}25, 0{,}5, 0{,}75, 1\}$ e $v(S) \in \{0, 0{,}5, 1\}$ são múltiplos de $1/4$, todas as abscissas de truncamento $c_k \pm (1 - h_k)$ são múltiplos de $0{,}25$ e coincidem exatamente com nós da malha de passo $0{,}01$. Como $g(z)$ e $z\,g(z)$ são lineares e quadráticos por partes entre os nós, a regra dos trapézios coincide com o centroide analítico até nove casas decimais em todos os 60 pares ([`tests/test_stage04.py`](../../tests/test_stage04.py), `test_grade_independente`).

### 4.3. Exemplos numéricos e comportamento estrutural na grade
Considerem-se três configurações de entrada sobre $\mathcal{G}$:

- **Caso A ($R = 1, S = 1$):** $u = 0{,}25 \implies (\mu_{\text{pouca}}, \mu_{\text{muita}}) = (0{,}75,\, 0{,}25)$; $v = 0{,}5 \implies (\mu_{\text{fraco}}, \mu_{\text{forte}}) = (0{,}5,\, 0{,}5)$. As ativações são $w = (0{,}5,\, 0{,}5,\, 0{,}25,\, 0{,}25)$. Após agregação pelo máximo nas regras 2 e 4, as alturas dos consequentes são $(h_{\text{baixo}}, h_{\text{médio}}, h_{\text{alto}}) = (0{,}5,\, 0{,}25,\, 0{,}5)$, produzindo áreas $A(0{,}5) = 0{,}75$ e $A(0{,}25) = 0{,}4375$. Assim:
  $$y_{\text{M}}(1,1) = \frac{1(0{,}75) + 3(0{,}4375) + 5(0{,}75)}{0{,}75 + 0{,}4375 + 0{,}75} = \frac{5{,}8125}{1{,}9375} = 3.$$
- **Caso B ($R = 3, S = 0$):** $u = 0{,}75 \implies (0{,}25,\, 0{,}75)$; $v = 0 \implies (1,\, 0)$. Ativações $w = (0{,}25,\, 0,\, 0{,}75,\, 0)$, alturas $(0{,}25,\, 0{,}75,\, 0)$ e áreas $(0{,}4375,\, 0{,}9375,\, 0)$:
  $$y_{\text{M}}(3,0) = \frac{1(0{,}4375) + 3(0{,}9375)}{0{,}4375 + 0{,}9375} = \frac{3{,}25}{1{,}375} = \frac{26}{11} \approx 2{,}363636.$$
- **Caso C ($R = 4, S = 1$):** $u = 1 \implies (0,\, 1)$; $v = 0{,}5 \implies (0{,}5,\, 0{,}5)$. Ativações $w = (0,\, 0,\, 0{,}5,\, 0{,}5)$, alturas $(0,\, 0{,}5,\, 0{,}5)$, áreas iguais $(0,\, 0{,}75,\, 0{,}75)$ e centroide $y_{\text{M}}(4,1) = (3 \cdot 0{,}75 + 5 \cdot 0{,}75)/(1{,}5) = 4$.

![Regiões agregadas g(z) e centroides calculados nos Casos A (R=1, S=1) e B (R=3, S=0)](../../results/stage04/exemplos.png)

A inspeção conjunta da figura e da tabela completa ([`results/stage04/grade.csv`](../../results/stage04/grade.csv)) evidencia duas limitações estruturais relevantes: (i) no Caso A, a distribuição agregada $g(z)$ é bimodal nos extremos `baixo` e `alto` (ambos com altura $0{,}5$), mas o centroide devolve $z = 3$, ponto central onde o grau de pertinência é apenas $0{,}25$, ocultando o conflito entre evidência passada baixa e sinal recente intermediário; (ii) devido à saturação de $v(S) = 1$ para todo $S \ge 2$, tem-se $w_1 = w_3 = 0$ e $\max(w_2, w_4) = \max(1-u, u) \ge 0{,}5 > 0$, ativando exclusivamente o triângulo simétrico centrado em $5$. Como o centroide de qualquer trapézio simétrico isolado independe de sua altura de corte, todos os $6 \times 8 = 48$ pares com $S \ge 2$ colapsam exatamente em $y_{\text{M}}(R,S) = 5$, resultando em apenas **8 valores distintos** em toda a grade de 60 pares.

---

## 5. Sistemas Takagi–Sugeno e Estimação de Consequentes

Na arquitetura de Takagi e Sugeno (1985), implementada em [`src/fuzzy/sugeno.py`](../../src/fuzzy/sugeno.py), os antecedentes permanecem conjuntos fuzzy, mas o consequente de cada regra $i \in \{1,\dots,m\}$ é uma função determinística local $f_i \colon \mathbb{R}^d \to \mathbb{R}$, eliminando a construção de uma superfície fuzzy bidimensional $(x,z)$ e a integração numérica de defuzzificação. Definindo a ativação normalizada $\bar{w}_i(x)$ para $\sum_{r=1}^m w_r(x) > 0$, a saída global é a média ponderada:

$$\bar{w}_i(x) = \frac{w_i(x)}{\sum_{r=1}^{m} w_r(x)}, \qquad y_{\text{TS}}(x) = \sum_{i=1}^{m} \bar{w}_i(x)\,f_i(x).$$

Em `sugeno.py` (`ativacoes` e `normalizar`, linhas 67–84), para uma matriz de entradas $X \in \mathbb{R}^{N \times d}$, computam-se $W \in [0,1]^{N \times m}$ e $\bar{W} \in [0,1]^{N \times m}$ via `W / soma[:, None]`, lançando `ValueError("Caso sem regra ativa")` caso algum denominador seja não positivo ou não finito.

### 5.1. Sugeno de ordem zero e contraste analítico com Mamdani
No **Sugeno de ordem zero** ([caderno 04](../../notebooks/stage04/04_sugeno_ordem_zero.ipynb)), cada regra possui um consequente escalar constante $f_i(x) = z_i \in \mathbb{R}$. Na configuração de referência (`CONSEQUENTES` em `sugeno.py:24`), adotam-se os centros dos triângulos do Mamdani, gerando o vetor $z = (z_1, z_2, z_3, z_4)^\top = (1, 5, 3, 5)^\top$ e a inferência matricial `y = Wn @ z` (`sugeno0`, linhas 87–96). Como $\bar{w}_i(x) \ge 0$ e $\sum_{i=1}^m \bar{w}_i(x) = 1$, $y_{\text{TS0}}(x)$ é sempre uma combinação convexa dos consequentes das regras ativas, permanecendo estritamente contida no intervalo $[\min_i z_i, \max_i z_i] = [1, 5]$.

Agrupando as regras pelo valor do centro $c_k \in \{1, 3, 5\}$, a comparação direta entre o centroide Mamdani do caderno 03 e o Sugeno de ordem zero do caderno 04 sob exatamente os mesmos antecedentes e operador $T_{\min}$ revela:

$$y_{\text{M}}(x) = \frac{\sum_{k=1}^{3} A\!\left(\max_{i \colon z_i = c_k} w_i(x)\right) c_k}{\sum_{k=1}^{3} A\!\left(\max_{i \colon z_i = c_k} w_i(x)\right)}, \qquad y_{\text{TS0}}(x) = \frac{\sum_{k=1}^{3} \left(\sum_{i \colon z_i = c_k} w_i(x)\right) c_k}{\sum_{k=1}^{3} \left(\sum_{i \colon z_i = c_k} w_i(x)\right)}.$$

Duas diferenças algébricas exatas explicam as discrepâncias numéricas observadas:
1. **Acumulação aditiva versus envelope máximo em consequentes repetidos:** para o nível `alto` ($c_3 = 5$), compartilhado pelas regras 2 e 4, o Sugeno soma os pesos ($H_{\text{alto}} = w_2 + w_4$), enquanto o Mamdani toma $h_{\text{alto}} = \max(w_2, w_4)$. No **Caso A** ($R=1, S=1$), $w = (0{,}5,\, 0{,}5,\, 0{,}25,\, 0{,}25)$; logo $H_{\text{alto}} = 0{,}5 + 0{,}25 = 0{,}75 > 0{,}5 = h_{\text{alto}}$, deslocando a saída de $y_{\text{M}}(1,1) = 3$ para:
   $$y_{\text{TS0}}(1,1) = \frac{0{,}5(1) + 0{,}5(5) + 0{,}25(3) + 0{,}25(5)}{0{,}5 + 0{,}5 + 0{,}25 + 0{,}25} = \frac{5}{1{,}5} = \frac{10}{3} \approx 3{,}333333.$$
   (Se $T_{\min}$ for substituído por $T_{\text{prod}}$, tem-se $w = (0{,}375,\, 0{,}375,\, 0{,}125,\, 0{,}125)$, soma unitária exata e $y_{\text{TS0}}^{\text{prod}}(1,1) = 3{,}25$.)
2. **Ponderação linear versus área trapezoidal côncava:** mesmo quando apenas regras de consequentes distintos estão ativas, o Sugeno pondera $c_k$ linearmente por $h_k$, ao passo que o Mamdani pondera por $A(h_k) = h_k(2 - h_k)$. Como o fator $(2 - h_k)$ é estritamente decrescente em $h_k \in (0,1]$, o centroide de área confere peso relativo maior ao termo menos ativado. No **Caso B** ($R=3, S=0$), $w = (0{,}25,\, 0,\, 0{,}75,\, 0)$: o Sugeno resulta em $y_{\text{TS0}}(3,0) = 0{,}25(1) + 0{,}75(3) = 2{,}5$ (razão de pesos $1:3 = 5:15$), enquanto no Mamdani a razão de áreas é $0{,}4375 : 0{,}9375 = 7:15$, puxando a saída em direção a $1$ ($y_{\text{M}}(3,0) = 26/11 \approx 2{,}363636$). As duas expressões coincidem quando apenas um nível está ativo (como em todo $S \ge 2$, onde $y_{\text{TS0}} = y_{\text{M}} = 5$) ou quando os termos ativos possuem exatamente o mesmo grau de disparo em consequentes distintos, como no **Caso C** ($R=4, S=1$), onde $w = (0,\, 0,\, 0{,}5,\, 0{,}5)$ e $y_{\text{TS0}}(4,1) = y_{\text{M}}(4,1) = 4$.

![Comparação na grade 6x10 entre Mamdani, Sugeno de ordem zero e a diferença Sugeno0 - Mamdani](../../results/stage04_complemento/sugeno0_grade.png)

Na grade completa de 60 pares ([`grade_sugeno0.csv`](../../results/stage04_complemento/grade_sugeno0.csv)), o Sugeno de ordem zero permanece monótono não decrescente em $R$ e em $S$, gera **10 valores distintos** (contra 8 do Mamdani) e difere do Mamdani em 5 pares, com discrepância máxima de $1/3$ em $(1,1)$.

### 5.2. Sugeno de primeira ordem e formulação matricial
No **Sugeno de primeira ordem** ([caderno 05](../../notebooks/stage04/05_sugeno_primeira_ordem.ipynb)), cada regra define um funcional afim sobre as coordenadas de entrada:

$$f_i(R,S) = p_i R + q_i S + r_i = (x^{\text{aug}})^\top \theta_i, \qquad x^{\text{aug}} = \begin{bmatrix} R \\ S \\ 1 \end{bmatrix} \in \mathbb{R}^{d+1}, \quad \theta_i = \begin{bmatrix} p_i \\ q_i \\ r_i \end{bmatrix} \in \mathbb{R}^{d+1}.$$

A saída $y_{\text{TS1}}(x) = \sum_{i=1}^m \bar{w}_i(x)\,(p_i R + q_i S + r_i)$ equivale estruturalmente a uma mistura suave de modelos lineares locais (*mixture of local experts*) em que as funções de pertinência definem pesos de transição (*gating*) sobre regiões retangulares sobrepostas do domínio. O Sugeno de ordem zero constitui o caso particular em que $p_i = q_i = 0$ e $r_i = z_i$ para todo $i$. Diferentemente da ordem zero, embora $y_{\text{TS1}}(x)$ pertença ao fecho convexo dos escalares $\{f_1(x), \dots, f_m(x)\}$ avaliados no ponto $x$, os planos locais $f_i(x)$ não são limitados a um intervalo pré-fixado $[1,5]$ e podem extrapolar; além disso, os coeficientes $(p_i, q_i)$ descrevem inclinações apenas na sub-região onde $\bar{w}_i(x) > 0$, perdendo a interpretação imediata de rótulo linguístico constante e não admitindo leitura como efeito marginal global.

### 5.3. Estimação por mínimos quadrados, posto e identificabilidade
Quando os parâmetros dos antecedentes estão fixados, os pesos normalizados $\bar{w}_{ni} = \bar{w}_i(R_n, S_n)$ são constantes conhecidas para cada amostra $n \in \{1,\dots,N\}$. Empilhando os parâmetros consequentes das $m$ regras no vetor coluna $\theta = [\theta_1^\top, \dots, \theta_m^\top]^\top \in \mathbb{R}^{P}$, com $P = m(d+1)$ ($P = 4 \times 3 = 12$ no exemplo), a predição para a amostra $n$ escreve-se como o produto interno $\Phi_{n,:}\,\theta$, em que a linha $n$ da matriz de desenho $\Phi \in \mathbb{R}^{N \times P}$ é o produto tensorial (de Kronecker) entre o vetor de pesos normalizados e a entrada aumentada:

$$\Phi_{n,:} = \bar{w}_{n,:} \otimes (x_n^{\text{aug}})^\top = \bigl[\,\bar{w}_{n1} R_n,\; \bar{w}_{n1} S_n,\; \bar{w}_{n1},\; \dots,\; \bar{w}_{nm} R_n,\; \bar{w}_{nm} S_n,\; \bar{w}_{nm}\,\bigr].$$

Em `sugeno.py` (`regressores`, linhas 99–102), essa matriz é construída de forma vetorizada sem laços explícitos:

```python
Xa = np.column_stack([X, np.ones(len(X))])
return (Wn[:, :, None] * Xa[:, None, :]).reshape(len(X), -1)
```

Dado um vetor de alvos $t \in \mathbb{R}^N$, o estimador de mínimos quadrados ordinários (MQO) resolve:

$$\hat{\theta} \in \arg\min_{\theta \in \mathbb{R}^P} \|\Phi \theta - t\|_2^2 \iff \Phi^\top (\Phi \hat{\theta} - t) = 0.$$

A análise algébrica e numérica desse problema linear governa a função `mqo(Phi, t, ridge=0.0)` (`sugeno.py:112-131`):

1. **Condição de identificabilidade:** a solução $\hat{\theta}$ de MQO é única se, e somente se, $\operatorname{posto}(\Phi) = P$ ($\ker(\Phi) = \{0\}$). Se $\operatorname{posto}(\Phi) = r < P$, o conjunto solução é a variedade afim $\hat{\theta}_{\text{min}} + \ker(\Phi)$ de dimensão $P - r > 0$: infinitos vetores de parâmetros produzem exatamente as mesmas predições $\Phi\theta$ nos pontos de treino, mas divergem fora do subespaço amostrado.
2. **Estabilidade numérica via SVD (sem formar $\Phi^\top\Phi$):** formar e inverter diretamente a matriz das equações normais $\Phi^\top\Phi$ eleva ao quadrado o número de condição espectral $\kappa_2(\Phi) = \sigma_{\max}(\Phi)/\sigma_{\min}(\Phi)$. Na grade completa $60 \times 12$, $\kappa_2(\Phi) \approx 201{,}59$, o que elevaria $\kappa_2(\Phi^\top\Phi)$ para $\approx 4{,}06 \times 10^4$. Por essa razão, `mqo` utiliza `np.linalg.lstsq(Phi, t, rcond=None)`, que calcula a solução via decomposição em valores singulares $\Phi = U \Sigma V^\top$. Quando $\operatorname{posto}(\Phi) < P$, `lstsq` devolve a solução única de norma euclidiana mínima $\hat{\theta}_{\text{min}} = \Phi^+ t$ e o código emite um `RuntimeWarning` explícito alertando que os coeficientes não são identificáveis.
3. **Regularização de Tikhonov (Ridge) por sistema aumentado:** quando `ridge` $= \lambda > 0$, minimiza-se $\|\Phi \theta - t\|_2^2 + \lambda \|\theta\|_2^2$. Em vez de resolver $(\Phi^\top\Phi + \lambda I_P)\theta = \Phi^\top t$, o código resolve por `lstsq` o sistema aumentado equivalente (`sugeno.py:118-122`):
   $$\min_{\theta \in \mathbb{R}^P} \left\| \begin{bmatrix} \Phi \\ \sqrt{\lambda}\, I_P \end{bmatrix} \theta - \begin{bmatrix} t \\ 0_P \end{bmatrix} \right\|_2^2,$$
   mantendo o cálculo em precisão de valores singulares $\sqrt{\sigma_j^2 + \lambda}$ e registrando o posto da matriz $\Phi$ original antes do aumento.

Os três ensaios sintéticos do [caderno 05](../../notebooks/stage04/05_sugeno_primeira_ordem.ipynb) ilustram essas propriedades:
- *Recuperação exata sob posto completo:* na grade $60 \times 12$, $\operatorname{posto}(\Phi) = 12$ (confirmado analiticamente em aritmética racional exata na auditoria por menor $12 \times 12$ não nulo de módulo $1/12288$). Sorteando $\theta_{\text{verdadeiro}}$ conhecido e definindo $t = \Phi \theta_{\text{verdadeiro}}$, `estimar_afim` recupera os 12 coeficientes com erro uniforme máximo $\|\hat{\theta} - \theta_{\text{verdadeiro}}\|_\infty = 6{,}99 \times 10^{-15}$.
- *Aproximação da superfície Mamdani:* tomando $t = y_{\text{M}} \in \mathbb{R}^{60}$, como o vetor de ordem zero $\theta^{(0)}$ pertence a $\mathbb{R}^{12}$, vale necessariamente $\|\Phi \hat{\theta} - y_{\text{M}}\|_2 \le \|\Phi \theta^{(0)} - y_{\text{M}}\|_2$. Efetivamente, o RMSE na grade reduz-se de $0{,}092799$ (Sugeno de ordem zero) para $0{,}058424$ (Sugeno de 1ª ordem; coeficientes em [`sugeno1_coeficientes_mamdani.csv`](../../results/stage04_complemento/sugeno1_coeficientes_mamdani.csv)), produzindo $y_{\text{TS1}}(1,1) = 3{,}082597$ e $y_{\text{TS1}}(3,0) = 2{,}405775$, mas extrapolando acima de $5$ em $24$ dos $60$ pares (máximo $5{,}013273$).
- *Colapso de posto em subdomínio restrito:* restringindo a amostra aos $N = 6$ pares com $S = 0$, tem-se $v(0) = 0 \implies \bar{w}_{n2} = \bar{w}_{n4} = 0$ (zerando integralmente os dois blocos de 3 colunas das regras `forte`) e $S_n = 0 \implies \bar{w}_{n1} S_n = \bar{w}_{n3} S_n = 0$ (zerando mais 2 colunas). Restam apenas 4 colunas ativas ($\operatorname{posto}(\Phi) = 4$, nulidade $8$), disparando o aviso `Posto 4/12. Coeficientes não identificáveis`. Nota-se a distinção conceitual: inatividade total de regras ou colinearidade exata reduz o posto algébrico, ao passo que ativação positiva porém muito rara em um conjunto de dados mantém $\operatorname{posto}(\Phi) = 12$, mas reduz $\sigma_{\min}(\Phi)$ e degrada a estabilidade numérica e estatística dos planos correspondentes.

![Superfície alvo do Mamdani, aproximação por Sugeno de primeira ordem e mapa de resíduos na grade](../../results/stage04_complemento/sugeno1_mamdani.png)

---

## 6. Arquitetura ANFIS e Aprendizagem Híbrida

O sistema *Adaptive-Network-Based Fuzzy Inference System* (ANFIS), introduzido por Jang (1993) e implementado em versão mínima de referência em [`src/fuzzy/anfis.py`](../../src/fuzzy/anfis.py) ([caderno 06](../../notebooks/stage04/06_anfis_introdutorio.ipynb)), representa um sistema Takagi–Sugeno de primeira ordem como uma rede *feedforward* diferenciável de cinco camadas, permitindo ajustar conjuntamente os parâmetros não lineares dos antecedentes (premissas, vetor $\alpha$) e os parâmetros lineares dos consequentes (planos afins, vetor $\theta$).

### 6.1. As cinco camadas e diferenciabilidade dos antecedentes
Para viabilizar a propagação de gradientes até a entrada, funções seccionalmente lineares com quinas e platôs de derivada nula (como `trap`) e a conjunção não suave $T_{\min}$ são substituídas por funções de classe $C^\infty$:

```mermaid
flowchart LR
    X["Entradas<br/>x = (R, S)"] --> C1["Camada 1 (Adaptativa: α)<br/>μ_{v,t}(x_v)"]
    C1 --> C2["Camada 2 (Fixa: Π)<br/>w_i = μ_{R,i}(R) · μ_{S,i}(S)"]
    C2 --> C3["Camada 3 (Fixa: N)<br/>w̄_i = w_i / Σ_k w_k"]
    C3 --> C4["Camada 4 (Adaptativa: θ)<br/>w̄_i f_i(x) = w̄_i(p_i R + q_i S + r_i)"]
    X --> C4
    C4 --> C5["Camada 5 (Fixa: Σ)<br/>y = Σ_i w̄_i f_i(x)"]
```

Na função `camadas` (`anfis.py:60-73`), para $N$ observações e $m = 4$ regras:

1. **Camada 1 (`c1`, adaptativa — 8 parâmetros de premissa $\alpha$):** avalia funções de pertinência suaves para cada par $(v,t)$. A família padrão utiliza a função logística/sigmoide parametrizada por inclinação $a \in \mathbb{R}\setminus\{0\}$ e centro $c \in \mathbb{R}$ (`sigmoide`, linhas 24–28):
   $$\mu_{\text{sig}}(x; a, c) = \frac{1}{1 + e^{-a(x - c)}} = \exp\bigl(-\operatorname{logaddexp}(0, -a(x - c))\bigr),$$
   em que a identidade com `np.logaddexp` evita *overflow* em ponto flutuante para $|a(x-c)| \gg 1$. O sinal de $a$ fixa a orientação monotônica ($a > 0$ crescente, $a < 0$ decrescente) e $1/|a|$ define a escala característica de transição em torno de $x = c$ (onde $\mu_{\text{sig}}(c) = 1/2$ e $\mu'_{\text{sig}}(c) = a/4$). As premissas iniciais (`PREMISSAS`, linhas 55–56) igualam o ponto médio e a derivada central das rampas do caderno 03: $(a,c) = (\mp 1, 2)$ para `pouca`/`muita` em $R$, e $(a,c) = (\mp 2, 1)$ para `fraco`/`forte` em $S$. O módulo disponibiliza também a família gaussiana opcional $\mu_{\text{G}}(x; c, \sigma) = \exp\bigl(-\frac{(x-c)^2}{2\sigma^2}\bigr)$ (`gaussiana`, linhas 37–41), não monotônica nas caudas. As derivadas parciais locais (`d_sigmoide` e `d_gaussiana`) são:
   $$\frac{\partial \mu_{\text{sig}}}{\partial a} = \mu_{\text{sig}}(1 - \mu_{\text{sig}})(x - c), \quad \frac{\partial \mu_{\text{sig}}}{\partial c} = -a\,\mu_{\text{sig}}(1 - \mu_{\text{sig}}); \qquad \frac{\partial \mu_{\text{G}}}{\partial c} = \mu_{\text{G}}\frac{x - c}{\sigma^2}, \quad \frac{\partial \mu_{\text{G}}}{\partial \sigma} = \mu_{\text{G}}\frac{(x - c)^2}{\sigma^3}.$$
2. **Camada 2 (`c2`, fixa):** conjunção pelo produto algébrico $w_{ni} = \prod_{v \in \{R,S\}} \mu_{v, r_i(v)}(x_{nv})$, onde $r_i(v)$ indica o termo utilizado pela regra $i$ na entrada $v$.
3. **Camada 3 (`c3`, fixa):** normalização $\bar{w}_{ni} = w_{ni} / D_n$, com $D_n = \sum_{k=1}^4 w_{nk}$. Na configuração sigmoide inicial, como $\mu_{\text{sig}}(x; -a, c) = 1 - \mu_{\text{sig}}(x; a, c)$, os pares iniciais são complementares e $D_n = 1$ em toda a grade.
4. **Camada 4 (`c4`, adaptativa — 12 parâmetros consequentes $\theta$):** ponderação dos planos afins $c_{4,ni} = \bar{w}_{ni} f_{ni}$, com $f_{ni} = p_i R_n + q_i S_n + r_i$ (`planos`, `sugeno.py:144-150`).
5. **Camada 5 (`c5`, fixa):** agregação aditiva final $y_n = \sum_{i=1}^4 c_{4,ni}$.

![Comparação entre as rampas trapezoidais dos cadernos 03-05 e as sigmoides iniciais do ANFIS](../../results/stage04_complemento/anfis_pertinencias_iniciais.png)

### 6.2. Derivação da propagação reversa do erro e correspondência com `anfis.py`
Seja o funcional de erro quadrático em lote $E(\alpha, \theta) = \frac{1}{2} \sum_{n=1}^{N} e_n^2$, com $e_n = y_n - t_n$. Mantendo $\theta$ fixo, a função `gradiente` (`anfis.py:82-106`) calcula $\nabla_\alpha E$ aplicando a regra da cadeia da Camada 5 até a Camada 1:

1. **Da saída para as ativações da Camada 2:** como $\frac{\partial E}{\partial y_n} = e_n$ e $y_n = \frac{\sum_{k=1}^m w_{nk} f_{nk}}{D_n}$ com $\frac{\partial D_n}{\partial w_{ni}} = 1$, a derivada do quociente em relação a $w_{ni}$ simplifica-se para:
   $$\frac{\partial y_n}{\partial w_{ni}} = \frac{f_{ni} D_n - \left(\sum_{k=1}^m w_{nk} f_{nk}\right)}{D_n^2} = \frac{f_{ni} - y_n}{D_n} \implies \frac{\partial E}{\partial w_{ni}} = e_n\,\frac{f_{ni} - y_n}{D_n}.$$
   Em `anfis.py:90-94`, essa expressão corresponde exatamente a:
   ```python
   e = L["c5"] - alvos(t, len(L["X"]))
   soma = L["c2"].sum(axis=1)
   if (soma < np.finfo(float).tiny).any():
       raise ValueError("Ativação insuficiente para derivar com precisão")
   dE_dw = e[:, None] * (L["f"] - L["c5"][:, None]) / soma[:, None]
   ```
2. **Da Camada 2 para os nós de pertinência compartilhados na Camada 1:** cada termo linguístico $(v,t)$ participa de todas as regras $i$ tais que $r_i(v) = t$ (duas regras por termo na grade $2 \times 2$). Para cada uma dessas regras, $\frac{\partial w_{ni}}{\partial \mu_{v,t}(x_{nv})} = \prod_{u \ne v} \mu_{u, r_i(u)}(x_{nu})$. Calculando o produto explícito dos demais antecedentes em vez de escrever $w_{ni} / \mu_{v,t}(x_{nv})$, evita-se cancelamento catastrófico ou divisão por zero quando $\mu_{v,t}(x_{nv})$ é numericamente nulo (`anfis.py:100-104`):
   $$\frac{\partial E}{\partial \mu_{v,t}(x_{nv})} = \sum_{i \colon r_i(v) = t} \frac{\partial E}{\partial w_{ni}} \prod_{u \ne v} \mu_{u, r_i(u)}(x_{nu}).$$
3. **Dos graus de pertinência para os parâmetros $p_{v,t}$:** somando sobre as $N$ observações, o vetor gradiente de dimensão $2$ para o termo $(v,t)$ é o produto matriz-vetor `df(L["X"][:, j], p) @ dE_dmu` (`anfis.py:105`):
   $$\nabla_{p_{v,t}} E = \sum_{n=1}^{N} \left(\nabla_{p_{v,t}} \mu_{v,t}(x_{nv})\right) \frac{\partial E}{\partial \mu_{v,t}(x_{nv})}.$$

A exatidão dessa implementação analítica é verificada no caderno 06 e na auditoria independente ([`tests/test_auditoria_stage04.py`](../../tests/test_auditoria_stage04.py)) contra diferenças finitas centrais de passo $h = 10^{-6}$, obtendo discrepância absoluta máxima de $1{,}32 \times 10^{-8}$ para a sigmoide e $7{,}23 \times 10^{-9}$ para a gaussiana.

### 6.3. Algoritmo de treinamento híbrido e propriedade do funcional reduzido
O método `treinar` (`anfis.py:109-143`) alterna estimação linear exata e passo de gradiente normalizado projetado ao longo de $K$ épocas ($K = 5$, $\kappa = 0{,}1$ na configuração D18):

1. **Passo direto (MQO sobre $\theta$):** para as premissas atuais $\alpha^{(k)}$, avaliam-se as Camadas 1–3, monta-se $\Phi(\alpha^{(k)})$ e resolve-se $\theta^{(k)} = \arg\min_\theta \|\Phi(\alpha^{(k)})\theta - t\|_2^2$ via `consequentes` (`lstsq`). Na época $k = 0$, antes de qualquer atualização de $\alpha$, o modelo coincide exatamente com um Sugeno de primeira ordem dotado de pertinências sigmoides iniciais e conjunção produto.
2. **Passo reverso (gradiente normalizado e projetado sobre $\alpha$):** fixado $\theta^{(k)}$, calcula-se $g^{(k)} = \nabla_\alpha E(\alpha^{(k)}, \theta^{(k)})$ e sua norma euclidiana global $\|g^{(k)}\|_2$ (`hypot`). Se $k < K$ e $\|g^{(k)}\|_2 > \varepsilon_{\text{mach}}$, atualiza-se:
   $$\alpha^{(k+1)} = \Pi_{\mathcal{F}}\!\left(\alpha^{(k)} - \kappa\,\frac{g^{(k)}}{\|g^{(k)}\|_2}\right),$$
   em que o operador de projeção $\Pi_{\mathcal{F}}$ (`anfis.py:137-142`) impõe o piso numérico `PISO` $= 10^{-6}$: preserva o sinal inicial de $a_{v,t}$ exigindo $|a_{v,t}| \ge 10^{-6}$ na sigmoide (ou $\sigma_{v,t} \ge 10^{-6}$ na gaussiana). Ao atingir $k = K$, o laço executa uma última resolução de MQO para alinhar $\theta^{(K)}$ às premissas finais $\alpha^{(K)}$.

**Conexão com otimização de projeção variável:** seja $\tilde{E}(\alpha) = \min_\theta E(\alpha, \theta) = E(\alpha, \theta^*(\alpha))$ o funcional de erro reduzido apenas às premissas. Em toda região aberta onde $\Phi(\alpha)$ mantém posto coluna completo constante ($12$), $\theta^*(\alpha) = \Phi(\alpha)^+ t$ é diferenciável e satisfaz $\nabla_\theta E(\alpha, \theta^*(\alpha)) = \Phi(\alpha)^\top (\Phi(\alpha)\theta^*(\alpha) - t) = 0$. Pela regra da cadeia (Golub & Pereyra, 1973),

$$\nabla_\alpha \tilde{E}(\alpha) = \nabla_\alpha E\bigl(\alpha, \theta^*(\alpha)\bigr) + \bigl(D_\alpha \theta^*(\alpha)\bigr)^\top \nabla_\theta E\bigl(\alpha, \theta^*(\alpha)\bigr) = \nabla_\alpha E\bigl(\alpha, \theta^*(\alpha)\bigr).$$

Portanto, porque $\theta^{(k)}$ acaba de ser obtido por mínimos quadrados exatos no passo direto, o gradiente parcial calculado com $\theta^{(k)}$ congelado coincide exatamente com o gradiente total do funcional reduzido $\tilde{E}(\alpha)$ (verificado por diferenças centrais com reestimação de $\theta$ a cada perturbação em `tests/test_fuzzy.py:158-163`, com erro $< 7{,}3 \times 10^{-9}$).

### 6.4. Diferenças entre a implementação local e o ANFIS clássico de Jang (1993)
Para leitura rigorosa do código frente à literatura original (Jang, 1993, Fig. 4 e Tabela I), registram-se quatro adaptações deliberadas:

| Elemento | Formulação clássica em Jang (1993) | Implementação local (`src/fuzzy/anfis.py`) | Consequência matemática e numérica |
|---|---|---|---|
| Pertinência na Camada 1 | Sino generalizado $\bigl(1 + |(x-c)/a|^{2b}\bigr)^{-1}$ (3 parâmetros por termo) | Sigmoide $(1 + e^{-a(x-c)})^{-1}$ ou gaussiana opcional (2 parâmetros por termo) | Sigmoides representam ombros monotônicos naturalmente com menor dimensão paramétrica (8 em vez de 12 premissas). |
| Estimação na Camada 4 | Mínimos quadrados recursivos (RLS / filtro tipo Kalman sequencial) | Decomposição SVD em lote via `numpy.linalg.lstsq` | Solução exata do lote sem dependência de matriz de covariância inicial grande $\gamma I$ nem da ordem das linhas. |
| Comprimento de passo $\kappa$ | Adaptação heurística (aumenta $10\%$ após 4 quedas seguidas; reduz $10\%$ após 2 oscilações) | Constante $\kappa = 0{,}1$ em $K = 5$ épocas fixas | Como $\|\Delta\alpha\|_2 = \kappa$ não tende a zero perto de mínimos locais, passos grandes ou muitas épocas podem gerar oscilação do erro. |
| Domínio paramétrico | Irrestrito no passo de gradiente | Projeção em caixa preservando $\operatorname{sgn}(a)$ e $\|a\| \ge 10^{-6}$ (ou $\sigma \ge 10^{-6}$) | Impede inversão de orientação semântica (`pouca` vs. `muita`), colapso para função constante ($a=0$) e divisão por zero ($\sigma=0$). |

### 6.5. Exemplo numérico das cinco camadas e riscos de perda semântica
No ajuste sintético à superfície Mamdani sobre a grade $\mathcal{G}$ ([caderno 06](../../notebooks/stage04/06_anfis_introdutorio.ipynb), [`anfis_historico_mamdani.csv`](../../results/stage04_complemento/anfis_historico_mamdani.csv)), o RMSE de aproximação reduz-se de $0{,}120318$ na época 0 para $0{,}088047$ na época 5, mantendo $\operatorname{posto}(\Phi) = 12$ nas seis resoluções lineares (com deslocamento paramétrico $\|\alpha^{(5)} - \alpha^{(0)}\|_2 = 0{,}499337$ e $\|\theta^{(5)} - \theta^{(0)}\|_F = 0{,}609451$). Avaliando o **Caso A ($R = 1, S = 1$)** com os parâmetros finais ([`anfis_premissas_mamdani.json`](../../results/stage04_complemento/anfis_premissas_mamdani.json) e [`anfis_coeficientes_mamdani.csv`](../../results/stage04_complemento/anfis_coeficientes_mamdani.csv)):

- **Camada 1:** $\mu_{R,\text{pouca}}(1) = 0{,}735280$, $\mu_{R,\text{muita}}(1) = 0{,}273827$; $\mu_{S,\text{fraco}}(1) = 0{,}357831$, $\mu_{S,\text{forte}}(1) = 0{,}363765$. Observa-se que $\mu_{S,\text{fraco}}(1) + \mu_{S,\text{forte}}(1) = 0{,}721596 \ne 1$: o treinamento desfez a complementaridade de Ruspini inicial.
- **Camada 2 e Camada 3:** produtos $w = (0{,}263106,\, 0{,}267469,\, 0{,}097984,\, 0{,}099609)$, cuja soma é $D = 0{,}728168$ (tornando a normalização da Camada 3 efetiva: $\bar{w} = (0{,}361326,\, 0{,}367318,\, 0{,}134562,\, 0{,}136794)$).
- **Camada 4 e Camada 5:** planos avaliados $f(1,1) = (0{,}471586,\, 5{,}131444,\, 2{,}082232,\, 5{,}098897)$ e contribuições ponderadas $\bar{w}_i f_i = (0{,}170396,\, 1{,}884869,\, 0{,}280191,\, 0{,}697498)$, totalizando $y_{\text{ANFIS}}(1,1) = 3{,}032954$.

![Evolução do RMSE, deformação das pertinências iniciais para finais e resíduos do ANFIS frente ao Mamdani](../../results/stage04_complemento/anfis_mamdani.png)

Três limitações fundamentais acompanham a aprendizagem neuro-fuzzy quando transposta a dados reais ruidosos: (i) **deriva semântica**, pois a otimização irrestrita dos centros $c_{v,t}$ e inclinações $a_{v,t}$ pode deslocar curvas para fora da região descrita pelo rótulo linguístico original ou inverter a ordenação entre centros adjacentes; (ii) **não convexidade e sobreajuste (*overfitting*)**, pois $E(\alpha, \theta)$ é não convexo em $\alpha$, não possui garantia de unicidade global dos 20 parâmetros e pode ajustar ruído idiossincrático da amostra de treino; e (iii) **crescimento combinatório**, visto que uma partição completa em grade com $d$ variáveis e $L$ termos gera $m = L^d$ regras e $L^d(d+1)$ parâmetros consequentes (por exemplo, para $d = 10$ e $L = 3$, são $59.049$ regras e $649.539$ coeficientes lineares), inviabilizando simultaneamente a identificabilidade de $\Phi$ e a leitura humana das regras.

---

## 7. Comparação Objetiva das Arquiteturas e Condições de Avaliação Científica

### 7.1. Síntese comparativa das propriedades matemáticas e computacionais

| Dimensão | Mamdani (caderno 03) | Sugeno de ordem 0 (caderno 04) | Sugeno de 1ª ordem (caderno 05) | ANFIS híbrido (caderno 06) |
|---|---|---|---|---|
| **Consequente da regra $i$** | Conjunto fuzzy $\mu_{B_i}(z)$ em $U_Z$ | Constante escalar $z_i \in \mathbb{R}$ | Plano afim $p_i^\top x + r_i$ | Plano afim $p_i^\top x + r_i$ |
| **Agregação e saída** | Truncamento $\min$, união $\max$ e centroide $\int z g / \int g$ | Média ponderada $\sum_i \bar{w}_i z_i$ | Média ponderada $\sum_i \bar{w}_i f_i(x)$ | Média ponderada $\sum_i \bar{w}_i f_i(x)$ |
| **Regras de mesmo rótulo** | Envelope $\max_{i \to k} w_i$, peso $A(h)$ côncavo | Soma aditiva $\sum_{i \to k} w_i$, peso linear | Planos distintos por regra ($m$ vetores $\theta_i$) | Planos distintos por regra ($m$ vetores $\theta_i$) |
| **Limitação da saída** | Contida no suporte convexo de $U_Z$ ($[1,5]$ no exemplo) | Combinação convexa estrita em $[\min z_i, \max z_i]$ | Pode extrapolar $[\min z_i, \max z_i]$ ($>5$ em 24/60 pares) | Pode extrapolar ($>5$ em 27/60 pares no exemplo) |
| **Parâmetros ajustáveis** | Nenhum no exemplo fixo (especificação manual) | Constantes $z_i$ (fixas no exemplo; lineares se estimadas) | $m(d+1)$ lineares ($\theta$, antecedentes fixos) | $2\sum L_j$ não lineares ($\alpha$) $+$ $m(d+1)$ lineares ($\theta$) |
| **Problema de estimação** | Não aplicável sem ajuste supervisionado | Convexo quadrático (caso particular $p_i=q_i=0$) | MQO linear único se $\operatorname{posto}(\Phi)=m(d+1)$ | Não convexo em $\alpha$; híbrido (MQO + gradiente) |
| **Equivalência funcional** | Aproximador não linear por áreas truncadas | RBF normalizada (sob gaussianas e produto; Jang & Sun, 1993); B-spline grau 1 (sob Ruspini + produto) | Mistura de especialistas lineares locais com *gating* fixo | Mistura de especialistas lineares locais com *gating* adaptativo fatorado |
| **Transparência semântica** | Alta por regra; centroide pode ocultar bimodalidade | Alta (âncoras pontuais constantes e limitadas) | Moderada nos antecedentes; baixa nos planos locais | Vulnerável à perda de partição e deriva dos rótulos |

Para inspeção numérica imediata das quatro formulações sobre qualquer ponto $(R,S) \in [0,5]\times[0,9]$, consulte também a [oficina HTML interativa local dos sistemas fuzzy](OFICINA_SISTEMAS_FUZZY.html) (além da [oficina original do Mamdani](OFICINA.html)).

### 7.2. Requisitos metodológicos para comparação em risco de crédito
A utilização científica dessas arquiteturas na investigação subsequente requer observar três distinções verificadas nos experimentos exploratórios e na auditoria da Etapa 4 ([07_MODELO_FUZZY_INICIAL.md](07_MODELO_FUZZY_INICIAL.md), [`results/stage04/pares.csv`](../../results/stage04/pares.csv) e [`results/stage04/resumo_ml.csv`](../../results/stage04/resumo_ml.csv)):

1. **Índice de alerta versus probabilidade calibrada de inadimplência:** tanto o centroide Mamdani ($y_{\text{M}} \in [1,5] \subset [0,6]$) quanto a saída afim de sistemas Sugeno/ANFIS treinados por erro quadrático constituem escores contínuos ou índices ordinais, e não estimativas calibradas de $P(Y=1 \mid X=x)$ (podendo, no caso afim, assumir valores fora de $[0,1]$ quando ajustados diretamente a rótulos binários $Y \in \{0,1\}$). Enquanto métricas de ordenação como ROC-AUC e *Average Precision* (AP por blocos empatados) dependem apenas da pré-ordem induzida pelo escore, regras de pontuação estritamente próprias — como o escore de Brier $\frac{1}{n}\sum_i (p_i - y_i)^2$, cuja perda esperada $\pi(1-\pi) + (p-\pi)^2$ é minimizada unicamente em $p = \pi = P(Y=1 \mid X)$ — exigem modelos formulados em escala probabilística (por exemplo, acoplando a base fuzzy a uma ligação logística $\sigma(\eta) = (1+e^{-\eta})^{-1}$, como nos pilotos C1–C3b da Etapa 3) ou calibração fora da amostra estritamente interna ao treino.
2. **Isolamento entre conjunto de informação, representação e algoritmo de ajuste:** nas cinco dobras externas estratificadas de desenvolvimento da UCI 350 ($19.200$ treino / $4.800$ validação por dobra, semente `20181213`), os resultados exploratórios registrados ilustram três contrastes distintos:

   | Modelo | Entradas | Ajuste com $Y$ | ROC-AUC | AP | Brier | Recall ($p \ge 0{,}5$) |
   |---|---|:---:|---:|---:|---:|---:|
   | Mamdani (4 regras) | $R, S$ (2 variáveis) | Não (fixo, D16) | 0,7338 | 0,4714 | — | — |
   | `RF2` (Random Forest) | $R, S$ (2 variáveis) | Sim (CV interna) | 0,7367 | 0,4997 | 0,13773 | 0,3752 |
   | `XGB2` (XGBoost) | $R, S$ (2 variáveis) | Sim (CV interna) | 0,7367 | 0,4996 | 0,13772 | 0,3605 |
   | `Log18` (Logística L2) | 18 campos mensais | Sim (CV interna) | 0,7673 | 0,5462 | 0,13627 | 0,3496 |
   | `RF18` (Random Forest) | 18 campos mensais | Sim (CV interna) | 0,7737 | 0,5526 | 0,13539 | 0,3477 |
   | `XGB18` (XGBoost) | 18 campos mensais | Sim (CV interna) | 0,7742 | 0,5501 | 0,13537 | 0,3494 |

   A diferença $\Delta\text{AP} = -0{,}02831$ entre o Mamdani introdutório e `RF2` (ambos sobre $(R,S)$) compara uma especificação manual fixa que colapsa o domínio em 8 níveis empatados contra árvores ajustadas supervisionadamente aos rótulos; esse contraste não mede a capacidade de sistemas fuzzy ajustados em condições equivalentes. Por sua vez, o salto de `RF2`/`XGB2` para `Log18`/`RF18`/`XGB18` decorre da incorporação dos 18 campos históricos mensais (preservando montantes e códigos categóricos distintos apagados pela sentinela $S$). Adicionalmente, a comparação entre `RF2` e `RF18` demonstra que superioridade em ordenação global (AP e ROC-AUC maiores) e em Brier não implica maior detecção em um ponto de corte fixo arbitrário ($0{,}5$). Finalmente, os exercícios dos cadernos 04–06 avaliam apenas erro de aproximação sintética sobre os 60 pontos da grade do Mamdani, sem constituir evidência preditiva em clientes.
3. **Controles equivalentes e prevenção de vazamento:** qualquer hipótese futura sobre ganho de representação fuzzy deve ser confrontada, sob as mesmas entradas, dobras e orçamento de hiperparâmetros (conforme o protocolo experimental do projeto, grupos G2–G5), tanto contra discretizações rígidas nos mesmos pontos de corte quanto contra bases suaves clássicas (splines/modelos aditivos). Todas as operações dependentes de dados (quantis, escalas, codificação de categorias, estimação de $\theta$ e $\alpha$, eventual reamostragem) devem permanecer encapsuladas no treino local de cada dobra, mantendo fechada a reserva final de $6.000$ observações até que uma única especificação finalista seja formalmente congelada.

---

## 8. Referências Científicas para Aprofundamento

As referências abaixo priorizam os trabalhos fundamentais dos sistemas estudados e os registros auditados do acervo local ([`results/stage04/fontes.csv`](../../results/stage04/fontes.csv) e [`results/stage04/referencias.bib`](../../results/stage04/referencias.bib)). O campo entre colchetes explicita o nível documental efetivamente verificado no projeto até 12/12/2026.

### Fundamentos matemáticos, sistemas de inferência e aprendizagem neuro-fuzzy
- **Zadeh, L. A. (1965).** *Fuzzy sets*. Information and Control, 8(3), 338–353. DOI: [`10.1016/S0019-9958(65)90241-X`](https://doi.org/10.1016/S0019-9958(65)90241-X). *[Consulta parcial: resumo editorial e p. 338 verificados — definição formal de função de pertinência em $[0,1]$ e operações básicas.]*
- **Mamdani, E. H. (1974).** *Application of fuzzy algorithms for control of simple dynamic plant*. Proceedings of the Institution of Electrical Engineers, 121(12), 1585–1588. DOI: [`10.1049/piee.1974.0328`](https://doi.org/10.1049/piee.1974.0328). *[Resumo e metadados verificados via OpenAlex; formulação operacional mínimo–máximo e centroide conferida complementarmente na documentação técnica MathWorks, Fuzzy Inference Process.]*
- **Zadeh, L. A. (1975).** *The concept of a linguistic variable and its application to approximate reasoning—I*. Information Sciences, 8(3), 199–249. DOI: [`10.1016/0020-0255(75)90036-5`](https://doi.org/10.1016/0020-0255(75)90036-5). *[Resumo e excerto editorial verificados — quíntupla definidora de variável linguística e distinção entre variável base e termos fuzzy.]*
- **Takagi, T., & Sugeno, M. (1985).** *Fuzzy identification of systems and its applications to modeling and control*. IEEE Transactions on Systems, Man, and Cybernetics, SMC-15(1), 116–132. DOI: [`10.1109/TSMC.1985.6313399`](https://doi.org/10.1109/TSMC.1985.6313399). *[Consulta parcial do PDF publicado: resumo e pp. 116–120, equações 10–19 — consequentes lineares locais, média ponderada pelas premissas e identificação de parâmetros por mínimos quadrados.]*
- **Jang, J.-S. R. (1993).** *ANFIS: Adaptive-network-based fuzzy inference system*. IEEE Transactions on Systems, Man, and Cybernetics, 23(3), 665–685. DOI: [`10.1109/21.256541`](https://doi.org/10.1109/21.256541). *[Consulta parcial do PDF publicado: resumo e pp. 668–671, Fig. 4 e Tabela I — arquitetura em cinco camadas e algoritmo de aprendizagem híbrida combinando mínimos quadrados no passo direto e gradiente descendente no passo reverso.]*
- **Golub, G. H., & Pereyra, V. (1973).** *The differentiation of pseudo-inverses and nonlinear least squares problems whose variables separate*. SIAM Journal on Numerical Analysis, 10(2), 413–432. DOI: [`10.1137/0710036`](https://doi.org/10.1137/0710036). *[Referência matemática clássica identificada — fundamenta a diferenciação do funcional de mínimos quadrados separáveis / projeção variável utilizada na etapa reversa do treino híbrido.]*
- **Qiu, D., Zhang, W., & Li, C. (2013).** *On decomposable measures constructed by using stationary fuzzy pseudo-ultrametrics*. International Journal of General Systems, 42(4), 395–404. DOI: [`10.1080/03081079.2012.758879`](https://doi.org/10.1080/03081079.2012.758879). *[Consulta parcial do PDF publicado: Definições 2.1–2.2 — axiomatização de t-normas e t-conormas.]*
- **Roldán López de Hierro, A. F., Bustince, H., Rueda, M. M., Roldán, C., De Miguel, L., & Guerra, C. (2023).** *On the notion of fuzzy dispersion measure and its application to triangular fuzzy numbers*. Information Fusion, 100, 101905. DOI: [`10.1016/j.inffus.2023.101905`](https://doi.org/10.1016/j.inffus.2023.101905). *[Consulta parcial do PDF publicado: Definição 2.1 — condições formais de número fuzzy em $\mathbb{R}$.]*

### Equivalências funcionais, distinção probabilidade–pertinência e interpretabilidade
- **Jang, J.-S. R., & Sun, C.-T. (1993).** *Functional equivalence between radial basis function networks and fuzzy inference systems*. IEEE Transactions on Neural Networks, 4(1), 156–159. DOI: [`10.1109/72.182710`](https://doi.org/10.1109/72.182710). *[Resumo e metadados verificados — condições de equivalência algébrica entre sistemas fuzzy com consequentes constantes e redes RBF normalizadas.]*
- **Dubois, D., & Prade, H. (1993).** *Fuzzy sets and probability: misunderstandings, bridges and gaps*. Second IEEE International Conference on Fuzzy Systems, Vol. II, 1059–1068. DOI: [`10.1109/FUZZY.1993.327367`](https://doi.org/10.1109/FUZZY.1993.327367). *[Resumo e metadados verificados — distinção conceitual e axiomática entre graus de pertinência, teoria de possibilidade e medida de probabilidade.]*
- **Hunt, K. J., Haas, R., & Brown, M. (1995).** *On the functional equivalence of fuzzy inference systems and spline-based networks*. International Journal of Neural Systems, 6(2), 171–184. DOI: [`10.1142/S0129065795000135`](https://doi.org/10.1142/S0129065795000135). *[Resumo indexado verificado — equivalência funcional entre partições fuzzy e bases de B-splines.]*
- **Gacto, M. J., Alcalá, R., & Herrera, F. (2011).** *Interpretability of linguistic fuzzy rule-based systems: An overview of interpretability measures*. Information Sciences, 181(20), 4340–4360. DOI: [`10.1016/j.ins.2011.02.021`](https://doi.org/10.1016/j.ins.2011.02.021). *[Resumo e excertos editoriais verificados — taxonomia em quatro quadrantes cruzando complexidade e integridade semântica em partições e bases de regras.]*
- **Alonso Moral, J. M., Castiello, C., Magdalena, L., & Mencar, C. (2021).** *Explainable Fuzzy Systems: Paving the Way from Interpretable Fuzzy Systems to Explainable AI Systems*. Springer, Studies in Computational Intelligence, Vol. 970. DOI: [`10.1007/978-3-030-71098-9`](https://doi.org/10.1007/978-3-030-71098-9). *[Metadados e sumário editorial verificados — requisitos semânticos e avaliação centrada no usuário para sistemas fuzzy explicáveis.]*

### Risco de crédito, calibração e base UCI 350
- **Yeh, I.-C. (2009 / doação UCI 2016).** *Default of Credit Card Clients* (UCI Machine Learning Repository, ID 350). DOI: [`10.24432/C55S3H`](https://doi.org/10.24432/C55S3H). *[Ficha oficial e arquivo CSV público verificados integralmente — fonte primária das definições de $X_1$–$X_{23}$ e $Y$.]*
- **Yeh, I.-C., & Lien, C.-H. (2009).** *The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients*. Expert Systems with Applications, 36(2), 2473–2480. DOI: [`10.1016/j.eswa.2007.12.020`](https://doi.org/10.1016/j.eswa.2007.12.020). *[Texto publicado consultado, §3.1 — artigo de origem associado à base, descrevendo 25.000 observações e avaliação de calibração por suavização de ordenação.]*
- **Lessmann, S., Baesens, B., Seow, H.-V., & Thomas, L. C. (2015).** *Benchmarking state-of-the-art classification algorithms for credit scoring: An update of research*. European Journal of Operational Research, 247(1), 124–136. DOI: [`10.1016/j.ejor.2015.05.030`](https://doi.org/10.1016/j.ejor.2015.05.030). *[Manuscrito aceito integral consultado — protocolo comparativo multimétrica de classificadores em escoragem de crédito.]*
- **Van Calster, B., McLernon, D. J., van Smeden, M., Wynants, L., & Steyerberg, E. W. (2019).** *Calibration: the Achilles heel of predictive analytics*. BMC Medicine, 17, 230. DOI: [`10.1186/s12916-019-1466-7`](https://doi.org/10.1186/s12916-019-1466-7). *[Texto integral aberto consultado — hierarquia de calibração probabilística e insuficiência de diagnósticos puramente globais.]*
