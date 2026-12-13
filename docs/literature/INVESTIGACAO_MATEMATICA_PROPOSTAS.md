# Investigação Matemática Independente e Propostas Conceituais — Lógica Fuzzy em Risco de Crédito

**Origem das propostas:** Formulação independente produzida nesta investigação (Etapa 3 — Revisão Científica e Investigação Matemática Independente).  
**Data de registro:** 12 de dezembro de 2026 (`2026-12-12`).  
**Status metodológico:** **Propostas candidatas e hipóteses matemáticas para deliberação acadêmica.** Em estrito cumprimento a AGENTS.md (arquivo local) e [DECISIONS.md](../../DECISIONS.md), **nenhuma escolha matemática reservada ao pesquisador foi fixada** (não se congelam rótulos linguísticos finais, famílias ou parâmetros de pertinência, regras, limiares de decisão, nem se iniciam experimentos G0–G6).

---

## 1. Fundamentação Matemática e Equivalências com Métodos Convencionais

Antes de propor qualquer arquitetura fuzzy para classificação de risco de crédito, é cientificamente obrigatório estabelecer **o que um sistema fuzzy realmente calcula como função de $\mathbb{R}^d \to \mathbb{R}$**, onde ele é **matematicamente equivalente** a modelos estatísticos ou de *machine learning* clássicos, e onde reside (se existir) alguma propriedade estrutural genuinamente distinta.

### 1.1. Pertinência Fuzzy $\mu_A(x)$ vs. Probabilidade Condicional $P(Y=1 \mid X=x)$

**Fato documentado (Dubois & Prade, 1993/2002; Zadeh, 1965, 1975).** Uma função de pertinência $\mu_A : \mathcal{X}_j \to [0,1]$ mede o grau de compatibilidade gradual de um atributo observado $x_j$ com um predicado linguístico de fronteira vaga $A$ (por exemplo, *"utilização rotativa elevada"*). Trata-se de uma medida de **similaridade/compatibilidade semântica** (vagueza gradual), e **não** de uma frequência relativa ou probabilidade condicional de inadimplência $p(x) = P(Y=1 \mid X=x)$:

- **Soma não restrita a 1 por eventos mutuamente exclusivos arbitrários** (salvo quando imposta uma partição de Ruspini $\sum_{m=1}^{L_j} \mu_{j,m}(x_j) = 1$, que ainda assim representa decomposição de compatibilidade, não distribuição de probabilidade sobre a variável resposta $Y$).
- **Regras de atualização e decisão distintas:** Decisões de crédito reguladas (Acordo de Basileia II/III IRB, IFRS 9) e otimização de lucro sob custo assimétrico (Hand, 2009; Verbraken et al., 2014) exigem **estimativas calibradas de probabilidade de inadimplência (PD)** tais que $E[Y \mid \hat{p}(X) = q] = q$.
- **Consequência arquitetural central (decisão metodológica recomendada):** Um sistema Mamdani clássico cuja saída defuzzificada $z(x) \in [0,1]$ (por centroide) é tratada diretamente como "probabilidade de default" comete erro categorial e gera calibração deficiente. Em risco de crédito, a representação fuzzy deve operar **no espaço de características/regras (ou no preditor linear/aditivo em *log-odds*)**, acoplada a uma **função de ligação probabilística** (como a função logística $\sigma(\eta) = (1 + e^{-\eta})^{-1}$) treinada por **regra de pontuação estritamente própria** (*strictly proper scoring rule*, como *log-loss*/verossimilhança binomial ou *Brier score*), seguida de auditoria e eventual recalibração fora da amostra.

### 1.2. Teorema de Aproximação Universal vs. Maldição da Dimensionalidade

**Fato documentado (Castro, 1995).** Controladores e sistemas de inferência fuzzy (Mamdani e Takagi-Sugeno) são **aproximadores universais** de funções contínuas em compactos $K \subset \mathbb{R}^d$ (no sentido da norma uniforme $\|\cdot\|_\infty$).

**Limitação matemática fundamental:** A aproximação universal **não diferencia** sistemas fuzzy de redes neurais *feedforward*, árvores com boosting, SVMs com kernel RBF ou *splines* multivariadas. Pior: na formulação completa em grade (*grid partition*) com $d$ variáveis e $L$ termos linguísticos por variável, o número de regras cresce exponencialmente como $R = L^d$. Para $d = 10$ variáveis e $L = 3$ termos, já são $3^{10} = 59.049$ regras — destruindo simultaneamente a estimabilidade estatística (variância explosiva) e a interpretabilidade humana (Gacto et al., 2011). Portanto, qualquer arquitetura fuzzy viável em risco de crédito precisa impor **estrutura de baixa ordem** (aditiva, aditiva com interações pareadas esparsas, ou hierárquica em subescalas).

### 1.3. Equivalências Funcionais Rigorosas com Métodos Convencionais

Para evitar alegar "novidade fuzzy" onde existe apenas reparametrização de métodos clássicos, registramos três equivalências formais estabelecidas na literatura primária:

1. **Takagi-Sugeno (T-S) de ordem 0 com pertinências gaussianas e produto $\equiv$ Rede RBF Normalizada (Jang & Sun, 1993):**
   Seja um sistema T-S com $R$ regras cujos antecedentes usam pertinências gaussianas $\mu_{r,j}(x_j) = \exp\bigl(-\frac{(x_j - c_{r,j})^2}{2\sigma_{r,j}^2}\bigr)$ com mesma variância $\sigma_r^2$ e t-norma produto, e consequentes constantes $w_r$:
   $$f_{\text{TS-0}}(x) = \frac{\sum_{r=1}^{R} \left(\prod_{j=1}^d \mu_{r,j}(x_j)\right) w_r}{\sum_{r=1}^{R} \left(\prod_{j=1}^d \mu_{r,j}(x_j)\right)} = \frac{\sum_{r=1}^{R} \exp\bigl(-\|x - c_r\|^2 / (2\sigma_r^2)\bigr) w_r}{\sum_{r=1}^{R} \exp\bigl(-\|x - c_r\|^2 / (2\sigma_r^2)\bigr)}.$$
   Essa expressão é **algebricamente idêntica** a uma rede de funções de base radial (RBF) normalizada (e a um estimador de regressão núcleo de Nadaraya-Watson com pesos aprendidos).

2. **Takagi-Sugeno de ordem 1 (afim) $\equiv$ *Mixture of Experts* (MoE) (Jacobs et al., 1991; Takagi & Sugeno, 1985):**
   Se cada regra $r$ possui consequente afim $g_r(x) = \beta_{r,0} + \beta_r^\top x$ e grau de disparo normalizado $\bar{\phi}_r(x) = \frac{\phi_r(x)}{\sum_{s=1}^R \phi_s(x)} \in [0,1]$ com $\sum_r \bar{\phi}_r(x) = 1$, então:
   $$f_{\text{TS-1}}(x) = \sum_{r=1}^{R} \bar{\phi}_r(x)\,\bigl(\beta_{r,0} + \beta_r^\top x\bigr).$$
   Trata-se exatamente de uma **Mistura de Especialistas Locais** em que os antecedentes fuzzy desempenham o papel de **rede de comportas (*gating network*)** interpretável (localizada no espaço de atributos) e os consequentes afins são os especialistas lineares locais. Quando o *gating* é softmax linear, recupera-se o MoE padrão; a diferença estrutural de um T-S linguístico é que o *gating* é definido por conjunções de conjuntos univariados ordenados e sobrepostos (regras retangulares suaves), e não por hiperplanos oblíquos globais.

3. **Sistema Fuzzy Aditivo com Partição de Ruspini Triangular $\equiv$ *B-Spline* de Grau 1 / GAM Linear por Partes (Hunt, Haas & Murray-Smith, 1995):**
   Considere uma variável contínua $x_j$ particionada por nós estritamente crescentes $a_1 < a_2 < \dots < a_K$ com funções de pertinência triangulares adjacentes satisfazendo a **partição de Ruspini**:
   $$\sum_{k=1}^{K} \mu_{j,k}(x_j) = 1, \quad \mu_{j,k}(a_\ell) = \delta_{k\ell}, \quad \mu_{j,k}(x_j) \ge 0,$$
   com ombros saturantes para $x_j \le a_1$ ($\mu_{j,1}(x_j) = 1$) e $x_j \ge a_K$ ($\mu_{j,K}(x_j) = 1$). Então, para qualquer vetor de pesos $w_{j,1}, \dots, w_{j,K} \in \mathbb{R}$, a contribuição:
   $$h_j(x_j) = \sum_{k=1}^{K} w_{j,k}\,\mu_{j,k}(x_j)$$
   é **exatamente a interpolante linear por partes** pelos pontos $(a_k, w_{j,k})$, ou seja, uma combinação linear na base de **B-splines de ordem 2 (grau 1)** com extrapolação constante fora de $[a_1, a_K]$!

**Implicação científica fundamental (controle experimental obrigatório):** Essa equivalência prova que **comparar um modelo fuzzy aditivo apenas contra regressão logística linear (G1) ou discretização rígida (G3) é insuficiente** — ele **precisa** ser confrontado contra **GAMs com splines clássicos (G2) e EBM/GAMI-Net**, sob exatamente os mesmos nós/graus de liberdade, para isolar o que vem da suavidade funcional versus o que vem de restrições semânticas (monotonicidade, âncoras de domínio, saturação e legibilidade).

### 1.4. Taxonomia Formal de Interpretabilidade (Gacto et al., 2011)

**Fato documentado (Gacto, Alcalá & Herrera, 2011; Alonso et al., 2021).** A alegação de que um modelo é "interpretável porque é fuzzy" é cientificamente vazia sem verificação quantitativa em quatro quadrantes:
- **Q1 (Complexidade na base de regras):** número de regras $R$, comprimento médio de antecedentes, total de condições.
- **Q2 (Complexidade na base de dados):** número de variáveis ativas, número de termos linguísticos $L_j$ por variável (tipicamente $3$–$7$, limite cognitivo humano).
- **Q3 (Semântica na base de dados):** cobertura ($\forall x, \max_k \mu_{j,k}(x) \ge \epsilon > 0$), normalidade ($\exists x, \mu_{j,k}(x) = 1$), convexidade, distinguibilidade entre conjuntos adjacentes e preservação da ordem semântica (garantidas automaticamente por partições de Ruspini!).
- **Q4 (Semântica na base de regras):** consistência (ausência de regras contraditórias com antecedentes semelhantes), completude e transparência da inferência.

---

## 2. Propostas Matemáticas Independentes (Candidatas M1–M4)

Abaixo formulamos **quatro propostas matemáticas independentes** nascidas diretamente das limitações auditadas na literatura de *credit scoring* (Seções 2–4 do relatório principal). Para cada proposta, explicitamos motivação, formulação matemática, equivalências, vantagens potenciais, limitações/cenários de fracasso, hipóteses necessárias, experimento de avaliação e relação com a literatura.

---

### Proposta M1 — *Fuzzy Weight of Evidence* Monotônico Suave (Fuzzy-WoE / Scorecard Ruspini-Logístico)

#### 1. Motivação
Nos bancos e na literatura de *scorecards* regulatórios, o padrão-ouro moderno é a discretização ótima com restrição de monotonicidade via programação matemática (`OptBinning`, Navas-Palencia, 2020/2022) ou discretização de splines GAM (`WoE 2.0`, Raymaekers et al., 2022). Contudo, ambos os trabalhos reconhecem explicitamente uma limitação estrutural:
- `OptBinning` (Sec. 5) e `WoE 2.0` (p. 29, linhas 433–437) produzem **funções em degrau descontínuas** (*piecewise-constant*), gerando **efeitos de penhasco (*cliff effects*)** nas fronteiras entre faixas (dois solicitantes com utilização de $69{,}9\%$ e $70{,}1\%$ recebem pontuações abruptamente distintas) e desperdiçando variação local informativa dentro de cada faixa.
- Curiosamente, Raymaekers et al. (2022, p. 29) sugerem como trabalho futuro substituir a função degrau por uma **aproximação linear por partes**, sem notar que a base de funções de pertinência triangulares sob **partição de Ruspini** fornece exatamente essa suavização com **dupla leitura**: matematicamente é uma B-spline linear monotônica com saturação nas caudas; semanticamente é uma tabela de pontos linguísticos (*baixo / moderado / elevado / excedido*) auditável por analistas de crédito e reguladores.

#### 2. Formulação Matemática
Seja $x = (x_1, \dots, x_d)$ o vetor de atributos de um solicitante, onde $\mathcal{C} \subseteq \{1,\dots,d\}$ indexa o subconjunto **seletivo** de variáveis contínuas/ordinais com semântica gradual bem definida (por exemplo, utilização de limite, cobertura de pagamento, recência de atraso), e $\mathcal{R}$ indexa indicadores explícitos de regime especial/ausência/inatividade (como códigos `-2`, `0`, faturas negativas ou denominador nulo na UCI 350, ou `-7/-8/-9` no FICO HELOC — **nunca** misturados na curva de pertinência).

Para cada variável $j \in \mathcal{C}$, definimos $K_j$ nós ordenados $a_{j,1} < a_{j,2} < \dots < a_{j,K_j}$ (âncoras financeiras ou quantis internos ao treino, **a deliberar pelo pesquisador**) e uma **partição fuzzy de Ruspini** $\{\mu_{j,k}\}_{k=1}^{K_j}$ satisfazendo:
$$\mu_{j,1}(x_j) = \begin{cases} 1, & x_j \le a_{j,1} \\ \frac{a_{j,2} - x_j}{a_{j,2} - a_{j,1}}, & a_{j,1} < x_j < a_{j,2} \\ 0, & x_j \ge a_{j,2} \end{cases}, \quad
\mu_{j,k}(x_j) = \begin{cases} \frac{x_j - a_{j,k-1}}{a_{j,k} - a_{j,k-1}}, & a_{j,k-1} < x_j \le a_{j,k} \\ \frac{a_{j,k+1} - x_j}{a_{j,k+1} - a_{j,k}}, & a_{j,k} < x_j < a_{j,k+1} \\ 0, & \text{caso contrário} \end{cases}$$
para $2 \le k \le K_j - 1$, e simetricamente para o ombro superior $\mu_{j,K_j}(x_j)$ ($=1$ para $x_j \ge a_{j,K_j}$). Para todo $x_j \in \mathbb{R}$, vale $\sum_{k=1}^{K_j} \mu_{j,k}(x_j) = 1$.

**Parametrização monotônica em *log-odds* (sem perda de convexidade):**
Como $\sum_{k=1}^{K_j} \mu_{j,k}(x_j) = 1$, eliminamos a colinearidade fixando $w_{j,1} = 0$ (absorvido no intercepto $\beta_0$) e definindo os níveis cumulativos por incrementos não negativos $\delta_{j,m} \ge 0$ (para efeito crescente no risco; ou $\le 0$ para decrescente):
$$w_{j,k} = \sum_{m=2}^{k} \delta_{j,m}, \qquad \delta_{j,m} \ge 0 \;\; (m = 2, \dots, K_j).$$
Define-se o preditor em *log-odds* e a probabilidade condicional calibrada:
$$\eta(x) = \beta_0 + \sum_{j \in \mathcal{C}} \sum_{k=1}^{K_j} w_{j,k}\,\mu_{j,k}(x_j) + \sum_{r \in \mathcal{R}} \gamma_r\, z_r(x), \qquad \hat{p}(x) = \sigma(\eta(x)) = \frac{1}{1 + e^{-\eta(x)}}.$$

Alternativamente, em formato **Fuzzy-WoE empírico regularizado (*shrinkage*)**, pode-se definir o peso fuzzy de evidência de cada conceito $k$ no treino como o *log-odds* suave com encolhimento bayesiano empírico (generalizando Longford 1999 / Raymaekers et al. 2022):
$$N_{j,k}^{(1)} = \sum_{i \in \mathcal{D}_{\text{tr}}} y_i\,\mu_{j,k}(x_{i,j}), \quad N_{j,k}^{(0)} = \sum_{i \in \mathcal{D}_{\text{tr}}} (1-y_i)\,\mu_{j,k}(x_{i,j}), \quad \widetilde{\text{FWoE}}_{j,k} = \log\left(\frac{N_{j,k}^{(1)} + \alpha \pi_1}{N_{j,k}^{(0)} + \alpha (1-\pi_1)}\right) - \log\left(\frac{\pi_1}{1-\pi_1}\right),$$
onde $\alpha > 0$ é o hiperparâmetro de suavização (*Laplace/Dirichlet shrinkage*) ajustado exclusivamente no treino interno. Na versão end-to-end convexa, os incrementos $\delta_{j,m}$ são estimados conjuntamente minimizando a verossimilhança binomial penalizada com restrições lineares simples:
$$\min_{\beta_0, \delta, \gamma} \;\; -\frac{1}{n}\sum_{i=1}^{n} \Bigl[y_i \log \sigma(\eta(x_i)) + (1-y_i)\log(1-\sigma(\eta(x_i)))\Bigr] + \lambda_1 \sum_{j,m} |\delta_{j,m}| + \lambda_2 \sum_{j,m} (\delta_{j,m} - \delta_{j,m-1})^2$$
sujeito a $s_j\,\delta_{j,m} \ge 0$ para as variáveis com sinal monotônico $s_j \in \{+1,-1\}$ definido pelo domínio (e sem restrição de sinal quando o efeito puder ser não monotônico, ex.: em U).

#### 3. Propriedades Matemáticas e Equivalências
- **Convexidade global:** A perda logística + penalização $L_1/L_2$ sobre restrições de caixa $s_j \delta_{j,m} \ge 0$ é um **problema estritamente convexo** (para $\lambda_2 > 0$), admitindo mínimo global único sem dependência de inicialização aleatória!
- **Monotonicidade exata:** Como $\sum_{k=1}^{K_j} w_{j,k}\,\mu_{j,k}(x_j)$ é linear entre nós adjacentes $[a_{j,k-1}, a_{j,k}]$ com inclinação $\frac{\delta_{j,k}}{a_{j,k} - a_{j,k-1}}$, se $s_j \delta_{j,k} \ge 0$ para todo $k$, então $h_j(x_j)$ é **globalmente monotônica** e **$C^0$-contínua**.
- **Estabilidade Lipschitz:** Para qualquer perturbação $\Delta x_j$ na entrada, a variação no *log-odds* é estritamente limitada por $|h_j(x_j + \Delta x_j) - h_j(x_j)| \le L_j |\Delta x_j|$, com $L_j = \max_k \frac{|\delta_{j,k}|}{a_{j,k} - a_{j,k-1}}$ — eliminando descontinuidades de *cliff effect* de *scorecards* rígidos (onde $L_j = \infty$ nos pontos de corte).
- **Saturação robusta a outliers:** Os ombros planos ($\mu_{j,1}=1$ para $x_j \le a_{j,1}$ e $\mu_{j,K_j}=1$ para $x_j \ge a_{j,K_j}$) impedem extrapolação linear explosiva em valores extremos (como `util_recent = 6,45` na UCI 350).
- **Equivalência explícita:** É **algebricamente isomorfo** a um GAM logístico em base de **B-splines de grau 1** com restrição de monotonicidade e extrapolação constante, generalizando diretamente a regressão logística com *bins* rígidos (que corresponde ao limite quando as zonas de transição colapsam para largura zero).

#### 4. Vantagens Potenciais
- Preserva **100% da calibrabilidade probabilística nativa** e da compatibilidade com governança bancária (Basileia/SR 11-7) de um *scorecard* logístico, oferecendo explicação aditiva exata em pontos e linguagem natural (ex.: *"utilização 70% Moderada + 30% Elevada contribuiu com +0,42 log-odds"*).
- Elimina *cliff effects* nas fronteiras de decisão (estabilidade local sob ruído de medição ou pequenas alterações de comportamento do cliente).
- Evita explosão de regras ($O(\sum K_j)$ parâmetros em vez de $O(\prod K_j)$) e resolve-se exatamente por otimização convexa em milissegundos.

#### 5. Limitações e Cenários de Fracasso Antecipados
- **Ausência de interações:** Por ser puramente aditivo, perderá para GBDTs (ou para M2) caso existam interações fortes (por exemplo, *atraso recente $\times$ utilização elevada* agindo de modo superaditivo).
- **Competição direta com splines cúbicas / EBM (G2):** Se o ganho vier apenas da suavidade contínua, **splines cúbicas naturais ou P-splines monotônicas** podem igualar ou superar M1 em Brier/AUC! Nesse caso, qualquer vantagem de M1 precisaria ser justificada por **estabilidade de cauda, parcimônia paramétrica ou legibilidade linguística**, e não por superioridade preditiva pura.
- **Sensibilidade à posição dos nós $a_{j,k}$:** Nós mal posicionados (especialmente fixos sem validar o suporte empírico) podem criar viés de subajuste em regiões densas.

#### 6. Hipóteses Necessárias
- **H-M1a:** Na região de transição entre faixas financeiras (ex.: utilização 30%–100%), o risco em *log-odds* varia de forma aproximadamente contínua, de modo que a suavização Ruspini melhora **calibração (Brier/LogLoss)** e **estabilidade sob perturbação local** em relação à discretização rígida (G3: OptBinning) com o mesmo número de nós $K_j$.
- **H-M1b:** Com controle justo de graus de liberdade, M1 atinge desempenho estatisticamente equivalente (dentro da ROPE Bayesiana, ex.: $\pm 0{,}005$ em AUC e $\pm 0{,}002$ em Brier) a splines cúbicas/EBM (G2), porém com menor sensibilidade a outliers extremos e maior auditabilidade semântica.

#### 7. Experimento Capaz de Avaliá-la
- **Controles obrigatórios (dentro de `development()` com CV estratificado aninhado):**
  1. `G1`: Regressão logística linear padronizada (com flags de regime $\mathcal{R}$).
  2. `G2`: GAM com splines cúbicas/P-splines monotônicas + EBM (sem interações, depois com interações).
  3. `G3`: `OptBinning` (discretização rígida monotônica com mesmo $K_j$) + cortes rígidos nos **mesmos nós $a_{j,k}$** de M1 (ablação pura: contínuo suave vs. degrau rígido nos mesmos pontos!).
  4. `G4-M1`: Fuzzy-WoE Ruspini (variando nós orientados por domínio vs. quantis internos ao treino, ambos ajustados estritamente dentro de cada fold).
- **Métricas:** ROC-AUC, Average Precision (PR-AUC), Brier Score, LogLoss, ECE, H-measure/EMPC, estabilidade Lipschitz empírica sob perturbação $\pm \epsilon$ nas entradas, e teste Bayesiano com ROPE (Benavoli et al., 2017; Gunnarsson et al., 2021).

#### 8. Relação com a Literatura Existente
Conecta diretamente: Hunt et al. (1995) [equivalência fuzzy-spline], Navas-Palencia (2020/2022) [OptBinning monotônico, que sugere extensão linear por partes na Sec. 5], Raymaekers et al. (2022) [WoE 2.0 com shrinkage e sugestão explícita na p. 29 de aproximação linear por partes] e Sohn et al. (2016) [regressão logística fuzzy, corrigindo aqui a separação entre pertinência e probabilidade].

---

### Proposta M2 — Modelo Aditivo Fuzzy em Duas Camadas com Subescalas Monotônicas e Clareza Marginal ($\text{FA}^2\text{M}$ / Orthogonal Fuzzy-GA²M)

#### 1. Motivação
Dois dos melhores modelos intrinsecamente interpretáveis da literatura moderna de crédito possuem virtudes complementares e falhas simétricas:
- **Two-Layer ARM (Chen et al., 2018, FICO HELOC)** organiza atributos em **subescalas financeiras de domínio** monotônicas (ex.: *severidade/recorrência de atraso*, *pressão de utilização*, *capacidade de pagamento*), tornando a explicação natural para humanos, mas usa **degraus rígidos** e não captura interações entre conceitos.
- **GAMI-Net (Yang et al., 2021)** e **EBM (Lou et al., 2013; Nori et al., 2019)** capturam efeitos principais + interações pareadas com alto desempenho preditivo, mas suas curvas (MLPs ou árvores em degraus) não se traduzem diretamente em **regras linguísticas conjuntivas** e sofrem problemas de **não-identificabilidade** entre efeitos principais e interações se não houver restrição de ortogonalidade (*Clareza Marginal*).
- Por outro lado, sistemas de regras fuzzy clássicos (ANFIS, FARC-HD, MOEAs) sofrem explosão combinatória ($L^d$) ou mistura opaca entre contribuições individuais e conjuntivas quando têm $d > 6$ atributos.

#### 2. Formulação Matemática
Propomos uma decomposição funcional **ANOVA fuzzy de segunda ordem** (ou hierárquica em $S$ subescalas financeiras) diretamente em *log-odds*:

**Camada 1 (Efeitos Principais Fuzzy Monotônicos / Subescalas):**
Para cada variável (ou índice composto de subescala) $j \in \mathcal{C}$, definimos a função univariada sobre partição de Ruspini $\{\mu_{j,k}\}_{k=1}^{K_j}$ como em M1:
$$h_j(x_j) = \sum_{k=1}^{K_j} w_{j,k}\,\mu_{j,k}(x_j), \qquad \text{com } \mathbb{E}_{\text{tr}}[h_j(X_j)] = 0.$$

**Camada 2 (Base Esparsa de Regras Fuzzy Conjuntivas Pareadas — Hereditariedade Fraca):**
Selecionamos um conjunto pequeno e explícito $\mathcal{I} \subset \{(j, \ell) : 1 \le j < \ell \le |\mathcal{C}|\}$ com $|\mathcal{I}| \le M_{\max}$ (tipicamente $M_{\max} \in \{3, \dots, 8\}$ pares, escolhidos por teste FAST/interação no treino interno ou restritos a pares que satisfaçam **hereditariedade fraca**, isto é, ao menos um dos termos $j$ ou $\ell$ é efeito principal relevante). Para cada par $(j, \ell) \in \mathcal{I}$, cada regra linguística conjuntiva
$$\text{SE } (X_j \text{ é } A_{j,k}) \;\land\; (X_\ell \text{ é } A_{\ell,m}) \;\text{ ENTÃO } \Delta\eta_{j\ell,km}$$
com t-norma produto (que preserva diferenciabilidade e soma unitária $\sum_{k,m} \mu_{j,k}(x_j)\mu_{\ell,m}(x_\ell) = 1$) define a superfície de interação:
$$f_{j\ell}(x_j, x_\ell) = \sum_{k=1}^{K_j} \sum_{m=1}^{K_\ell} \theta_{j\ell,km}\,\mu_{j,k}(x_j)\,\mu_{\ell,m}(x_\ell).$$

**Restrição de Clareza Marginal (Ortogonalidade ANOVA Fuzzy — adaptando Yang et al., 2021):**
Sem ortogonalidade, qualquer efeito principal $h_j(x_j)$ pode ser absorvido dentro de $f_{j\ell}(x_j, x_\ell)$ (pois $\sum_m \mu_{\ell,m}(x_\ell) = 1 \implies \sum_{k,m} w_{j,k}\mu_{j,k}(x_j)\mu_{\ell,m}(x_\ell) = h_j(x_j)$!), destruindo a interpretabilidade das regras! Impomos portanto a **projeção ortogonal exata** (ou penalização de Clareza Marginal) no treino:
$$\sum_{i \in \mathcal{D}_{\text{tr}}} \mu_{j,k}(x_{i,j})\, f_{j\ell}(x_{i,j}, x_{i,\ell}) = 0 \;\;\forall k, \qquad \sum_{i \in \mathcal{D}_{\text{tr}}} \mu_{\ell,m}(x_{i,\ell})\, f_{j\ell}(x_{i,j}, x_{i,\ell}) = 0 \;\;\forall m.$$
Note que, na base discreta de pertinências, essa condição de ortogonalidade reduz-se a **restrições lineares exatas** sobre a matriz $\Theta_{j\ell} \in \mathbb{R}^{K_j \times K_\ell}$ (via matrizes de Gram empíricas $G_j, G_\ell$ das pertinências no treino)!

**Esparsidade de Regras ($L_1$ / Group-Lasso) e Ligação Probabilística:**
$$\eta_{\text{FA}^2\text{M}}(x) = \beta_0 + \sum_{j \in \mathcal{C}} h_j(x_j) + \sum_{(j,\ell) \in \mathcal{I}} f_{j\ell}(x_j, x_\ell) + \sum_{r \in \mathcal{R}} \gamma_r z_r(x), \qquad \hat{p}(x) = \sigma(\eta_{\text{FA}^2\text{M}}(x)),$$
otimizando *log-loss* penalizada com $\lambda_{\text{int}} \|\Theta_{j\ell}\|_1$ para zerar células neutras da matriz de regras $(k,m)$, preservando **apenas regras de interação genuinamente não aditivas** (por exemplo: *"SE utilização é Elevada E atraso é Recente ENTÃO acréscimo de risco +$\theta$"*).

#### 3. Propriedades Matemáticas e Equivalências
- **Eliminação da explosão combinatória:** O número máximo de parâmetros passa de $O(L^d)$ para $O(d L + M_{\max} L^2)$ — linear em $d$ para efeitos principais e estritamente controlado em interações!
- **Identificabilidade exata (Teorema de Decomposição Única):** Sob matrizes de Gram de posto completo no treino, as restrições lineares de Clareza Marginal garantem que $f_{j\ell}$ capture **exclusivamente** a sinergia/antagonismo entre $X_j$ e $X_\ell$ (interação pura), sem "roubar" sinal de $h_j$ ou $h_\ell$.
- **Dupla interpretação:** Cada termo $f_{j\ell}$ é simultaneamente (i) uma **superfície bilinear por partes (B-spline tensorial de grau 1)** e (ii) uma **tabela pequena ($3\times 3$ ou $4\times 4$) de regras linguísticas SE–ENTÃO** com pesos aditivos exatos em *log-odds*, auditável nos 4 quadrantes de Gacto et al. (2011).
- **Extensão hierárquica opcional (Two-Layer Fuzzy ARM):** Em bases com $d > 15$ (como FICO HELOC ou Home Credit), pode-se primeiro agregar variáveis em $S$ subescalas financeiras interpretáveis $u_s(x) \in [0,1]$ (como Chen et al., 2018) e aplicar $\text{FA}^2\text{M}$ sobre as $S$ subescalas.

#### 4. Vantagens Potenciais
- Fecha a lacuna entre **FRBCS interpretáveis** (FARC-HD/MOEA, que historicamente sofrem em escala e calibração) e **GA²Ms modernos** (EBM/GAMI-Net, que geram curvas numéricas sem regras linguísticas nem saturação controlada).
- Permite **auditoria quantitativa de interpretabilidade** (número exato de regras ativas $\|\Theta\|_0$, estabilidade de Ruspini, explicação local exata aditiva sem aproximações pós-hoc como SHAP/LIME).
- Mantém **otimização convexa** (uma vez fixados nós e conjunto $\mathcal{I}$ no treino interno), evitando a instabilidade de algoritmos genéticos ou *backpropagation* de ANFIS.

#### 5. Limitações e Cenários de Fracasso Antecipados
- **Não captura interações de ordem $\ge 3$:** Se o processo gerador de inadimplência depender de interações de 3ª ou 4ª ordem complexas, GBDTs (LightGBM/CatBoost/XGBoost) manterão margem superior em ROC-AUC.
- **Risco de superparametrização em amostras pequenas:** Com $N \le 1.000$ (ex.: South German Credit), mesmo poucas matrizes $K_j \times K_\ell$ podem sobreajustar; a proposta é desenhada para carteiras de porte médio/grande ($N \ge 10.000$, como UCI 350 com $N_{\text{dev}}=24.000$).
- **Comparação dura contra EBM e GAMI-Net:** Se as interações reais forem muito abruptas (ex.: saltos discretos em `PAY_0 = 2`), árvores rasas de EBM podem capturar melhor a descontinuidade do que uma superfície bilinear suave — hipótese explicitamente testável!

#### 6. Hipóteses Necessárias
- **H-M2a:** Em carteiras comportamentais (ex.: UCI 350), existem interações pareadas financeiramente interpretáveis (como *severidade/recência de atraso $\times$ utilização* ou *cobertura de pagamento $\times$ tendência de utilização*) cuja inclusão esparsa em $\text{FA}^2\text{M}$ supera M1 (puramente aditivo) em LogLoss/Brier e ROC-AUC.
- **H-M2b:** A restrição de Clareza Marginal aumenta a **estabilidade das regras entre folds** (menor variância dos pesos $\theta_{j\ell,km}$ e manutenção de sinal financeiro coerente) sem degradar o desempenho preditivo fora da amostra.
- **H-M2c:** Com orçamento limitado de regras ($R \le R_{\max}$ a deliberar), $\text{FA}^2\text{M}$ atinge desempenho competitivo com EBM/GAMI-Net e aproxima-se do teto de GBDT, mantendo transparência simbólica integral.

#### 7. Experimento Capaz de Avaliá-la
- Comparar em CV estratificado aninhado sobre `development()`: `G1` (LR), `G2` (EBM com e sem interações; GAMI-Net), `G3` (OptBinning + pares rígidos), `M1` (Fuzzy-WoE aditivo), `M2-sem-ortog` vs. `M2-ortogonal` (ablação direta da Clareza Marginal!), `G5-clássico` (regras Mamdani/T-S sem link logístico calibrado) e teto `GBDT` (LightGBM/CatBoost/XGBoost).
- Medir fronteira de Pareto **desempenho (Brier, LogLoss, AUC, PR-AUC, EMPC) $\times$ complexidade interpretável (número de regras ativas, variância entre folds, índices de Gacto et al., 2011)**.

#### 8. Relação com a Literatura Existente
Integra de forma original quatro tradições até hoje separadas na literatura: (1) GA²M / EBM (Lou et al., 2013; Nori et al., 2019), (2) Clareza Marginal e Hereditariedade Fraca de GAMI-Net (Yang et al., 2021), (3) subescalas monotônicas de Chen et al. (2018) e (4) bases de regras linguísticas compactas sob partição de Ruspini (Gacto et al., 2011; Alcalá-Fdez et al., 2011; Hunt et al., 1995).

---

### Proposta M3 — Calibração Probabilística Coerente e Decisão em Três Vias (*Three-Way / Gray-Zone Fuzzy Decision*) sob Custo Assimétrico

#### 1. Motivação
Nossa auditoria integral de 13 artigos expôs duas falhas crônicas tanto na literatura de ML quanto na literatura fuzzy de crédito:
1. **Desconexão entre discriminação e calibração:** Lessmann et al. (2015, Tab. 6) mostraram que a correlação de Kendall entre ROC-AUC e Brier Score é de apenas **$0{,}54$**; Baesens et al. (2026) mostraram que o líder de AUC zero-shot (**TabICL**) sofre **calibração gravemente degradada** (Brier $0{,}1619$ / LogLoss $0{,}5081$ vs. LightGBM $0{,}1318$ / $0{,}4187$); e quase nenhum artigo fuzzy reporta Brier, LogLoss ou ECE.
2. **Binarização artificial em zona de alta incerteza:** Na prática bancária real, a decisão de crédito não é apenas *aprovar* ou *rejeitar* imediatamente: existe uma **zona cinzenta (*gray area* / revisão manual / pedido de documentação adicional / limite reduzido)** onde a incerteza sobre o solicitante é elevada ou o custo esperado de errar é próximo de zero. Os artigos fuzzy raramente formalizam essa zona cinzenta via teoria da decisão sob custos assimétricos (Hand, 2009; Verbraken et al., 2014).

#### 2. Formulação Matemática
Separamos rigorosamente a arquitetura em **três camadas matematicamente distintas**:

1. **Camada A (Representação e Preditor Probabilístico Calibrado):**
   Um modelo interpretável (como M1 ou M2) produz uma estimativa de probabilidade condicional $\hat{p}(x) \in (0,1)$, verificada quanto à calibração fora da amostra (via *Brier score*, *LogLoss*, ECE e curva de confiabilidade) e, quando necessário (ex.: em variantes T-S não logísticas ou pós-seleção), recalibrada **estritamente em folds internos** via escalonamento de Platt, calibração beta ou regressão isotônica (Bequé et al., 2017).

2. **Camada B (Quantificação de Ambiguidade Fuzzy / Incerteza Epistêmica):**
   Em vez de confundir $\mu$ com $p$, definimos um índice explícito de **ambiguidade conceitual/decisória** $u(x) \in [0,1]$ combinando:
   - **Entropia de fronteira das pertinências (vagueza conceitual do perfil):**
     $$H_{\text{fuzzy}}(x) = -\frac{1}{|\mathcal{C}|}\sum_{j \in \mathcal{C}} \frac{1}{\log K_j}\sum_{k=1}^{K_j} \mu_{j,k}(x_j)\log\bigl(\mu_{j,k}(x_j) + \varepsilon\bigr) \in [0,1],$$
     que é zero quando o cliente cai no núcleo inequívoco de cada conceito linguístico e máximo quando está exatamente nas fronteiras vagas entre termos; e/ou
   - **Dispersão epistêmica (*bootstrap/ensemble disagreement* ou conflito entre regras):** variância $\hat{\sigma}_p^2(x)$ das probabilidades preditas entre reamostragens do modelo (ou conflito entre subescalas com sinais opostos: ex., *utilização excelente* mas *atraso grave recente*).

3. **Camada C (Decisão Bayesiana em Três Vias sob Matriz de Custo Assimétrico):**
   Considere as três ações $a \in \{\text{Aprovar}, \text{Revisar (Zona Cinzenta)}, \text{Rejeitar}\}$ com custos esperados para um cliente de probabilidade calibrada $p = \hat{p}(x)$:
   - Custo de aprovar: $R_{\text{aprov}}(p) = p \cdot c_{\text{FN}}$ (perda por inadimplência, ex.: $\text{LGD}\cdot\text{EAD}$);
   - Custo de rejeitar: $R_{\text{rej}}(p) = (1 - p) \cdot c_{\text{FP}}$ (custo de oportunidade de margem perdida, ex.: ROI);
   - Custo de encaminhar à revisão manual / coleta de informação adicional: $R_{\text{rev}}(p) = c_{\text{rev}} + \rho \cdot \min\{p\,c_{\text{FN}}, (1-p)\,c_{\text{FP}}\}$, onde $c_{\text{rev}} > 0$ é o custo operacional da análise humana e $\rho \in (0,1)$ representa a redução residual de erro obtida após a revisão.

   A regra ótima de Bayes define naturalmente dois limiares $0 < \tau_L < \tau_U < 1$ (zona cinzenta $\hat{p}(x) \in [\tau_L, \tau_U]$), e permite testar **hipótese científica limpa**: incorporar o sinal de ambiguidade fuzzy/conflito de regras $u(x)$ (como largura adaptativa $\tau_L(u), \tau_U(u)$ ou triagem para revisão quando há alto conflito entre subescalas) reduz o custo esperado total ou melhora a separação na zona de risco intermediário em comparação com limiares baseados exclusivamente em $\hat{p}(x)$?

#### 3. Propriedades Matemáticas e Equivalências
- **Coerência probabilística garantida:** A fronteira entre representação fuzzy ($\mu_k$), probabilidade calibrada ($\hat{p}$) e decisão econômica ($\tau_L, \tau_U$) é estanque — eliminando o erro conceitual recorrente da literatura fuzzy.
- **Conexão com *Three-Way Decisions* (Yao) e *Reject Option*:** Quando $u(x)$ não adiciona informação além de $\hat{p}(x)$ (isto é, se $\hat{p}(x)$ já for perfeitamente calibrado e suficiente para o custo esperado), o Teorema de Bayes garante que **limiares fixos $(\tau_L, \tau_U)$ sobre $\hat{p}(x)$ são ótimos**. Portanto, a proposta fornece um **teste de falseamento rigoroso**: a ambiguidade fuzzy $u(x)$ só traz valor econômico real quando existe **incerteza epistêmica ou má calibração local** (por exemplo, perfis conflitantes, regiões esparsas ou deriva de distribuição)!

#### 4. Vantagens Potenciais
- Alinha a avaliação diretamente às métricas financeiras modernas (**EMPC** de Verbraken et al., 2014; **H-measure** de Hand, 2009) e ao alerta de Lessmann et al. (2015) de que o modelo mais acurado em AUC não é necessariamente o mais lucrativo.
- Oferece justificativa operacional concreta para o analista humano: casos enviados à zona cinzenta chegam acompanhados das **regras conflitantes ou fronteiriças** que motivaram a revisão.

#### 5. Limitações e Cenários de Fracasso Antecipados
- **Custo de revisão $c_{\text{rev}}$ e taxa de redução $\rho$ não observados em bases públicas:** Como bases como UCI 350 não trazem LGD, EAD, ROI nem custo de revisão humana, a avaliação exige **análise de sensibilidade paramétrica** sobre uma grade de razões de custo (como $1:2 \dots 1:50$ em Lessmann et al., 2015, e parâmetros de Verbraken et al., 2014).
- **Possível resultado negativo informativo:** Se $\hat{p}(x)$ já for bem calibrado e homogêneo na base, $H_{\text{fuzzy}}(x)$ pode ser redundante após condicionar em $\hat{p}(x)$. Registrar esse achado negativo (caso ocorra) seria cientificamente valioso!

#### 6. Hipóteses Necessárias
- **H-M3a:** Modelos fuzzy calibrados em *log-odds* (M1/M2) superam drasticamente sistemas fuzzy clássicos defuzzificados (Mamdani/T-S sem link logístico) em Brier Score, LogLoss e ECE, mesmo quando possuem AUC similar.
- **H-M3b:** Perfis com alto conflito entre subescalas fuzzy (ou alta entropia $H_{\text{fuzzy}}$) exibem maior erro de calibração local ou maior variância preditiva entre folds do que perfis no núcleo dos conceitos linguísticos, justificando encaminhamento prioritário à zona cinzenta.

#### 7. Experimento Capaz de Avaliá-la
- Comparar: (i) Mamdani/T-S defuzzificado bruto vs. (ii) Mamdani/T-S com calibração Platt/isotônica interna vs. (iii) M1/M2 nativamente logísticos vs. (iv) LightGBM/XGBoost (bruto e calibrado).
- Avaliar calibração global (Brier, LogLoss, ECE), **calibração estratificada por quartis de $H_{\text{fuzzy}}(x)$ e de conflito entre subescalas**, e custo esperado em 3 vias sob grade de razões de custo (custo de default : oportunidade : revisão) mantendo **limiares finais em aberto** até deliberação do pesquisador.

#### 8. Relação com a Literatura Existente
Dialoga diretamente com Dubois & Prade (1993/2002), Hand (2009), Verbraken et al. (2014), Lessmann et al. (2015), Bequé et al. (2017), Kozodoi et al. (2022) [onde *Reject Option Classification* também usa uma zona crítica de incerteza perto do limiar] e Baesens et al. (2026) [evidência de descalibração severa de TabICL].

---

### Proposta M4 — Reponderação Fuzzy *Out-of-Fold* de Incerteza Amostral para Modelos Escaláveis e Calibrados (Alternativa Crítica ao FSVM)

#### 1. Motivação
Uma parcela expressiva da literatura de lógica fuzzy em crédito (Lin & Wang, 2002; Wang et al., 2005; Batuwita & Palade, 2010; Tian et al., 2018; Cho et al., 2019; Time-FSVM 2021) não usa regras linguísticas, mas sim **pertinências amostrais $s_i \in (0,1]$** para atenuar a influência de ruído, outliers ou observações redundantes da classe majoritária em SVMs (FSVM).
Nossa auditoria integral de Cho et al. (2019 — IEFSVM no Lending Club) expôs **três problemas fatais** dessa literatura:
1. **Colapso de escalabilidade:** Calcular entropia $k$-NN + kernel RBF SVM levou os autores a descartar **99,7% da base** (usando apenas 1.000 de 331.878 empréstimos!).
2. **Perda de calibração probabilística:** Ponderar as variáveis de folga apenas na classe majoritária altera a razão efetiva de priors $\tilde{\pi}_1 / \tilde{\pi}_0$, **distorcendo sistematicamente as probabilidades estimadas** (e SVM já não gera probabilidades calibradas).
3. **Nenhuma interpretabilidade:** O resultado é uma SVM caixa-preta.

#### 2. Formulação Matemática
Em vez de acoplar pertinência amostral a uma SVM com kernel quadrático, formulamos uma hipótese crítica e escalável: **reponderação fuzzy suave *out-of-fold* com correção exata de calibração de prior**, aplicável a modelos lineares/GAM (M1/M2) e GBDT em complexidade quase linear $O(N \log N)$.

Estritamente dentro do conjunto de treino $\mathcal{D}_{\text{tr}}$ (usando CV interno de $V$ dobras para evitar sobreajuste ao próprio rótulo):
1. Estima-se a probabilidade preliminar *out-of-fold* $\hat{p}_{\text{oof}}(x_i)$ e/ou uma pontuação de atipicidade/ruído local $d_i \in [0,1]$ (ex.: distância robusta em espaço padronizado ou incompatibilidade rótulo–vizinhança sem usar dados de validação/teste).
2. Define-se uma função de pertinência amostral de confiabilidade $s_i \in [s_{\min}, 1]$ (com $s_{\min} > 0$ para impedir colapso de suporte), decrescente com o grau de ruído/outlier suspeito na fronteira ou com o envelhecimento temporal $t_i$ (em bases com múltiplas safras, como Lending Club — generalizando *Time-FSVM*):
   $$s_i = s_{\min} + (1 - s_{\min})\,\exp\bigl(-\beta\, d_i\bigr) \quad \text{ou} \quad s_i = \exp\bigl(-\gamma (t_{\max} - t_i)\bigr).$$
3. Treina-se o modelo alvo (M1, M2 ou LightGBM) minimizando a *log-loss* ponderada $\sum_{i \in \mathcal{D}_{\text{tr}}} s_i \ell(y_i, \hat{p}(x_i))$, **seguido obrigatoriamente de deslocamento de intercepto (ou recalibração no treino interno sem pesos)** para restaurar a calibração de prior:
   $$\hat{\eta}_{\text{cal}}(x) = \hat{\eta}_w(x) + \Delta_0, \qquad \text{tal que } \frac{1}{|\mathcal{D}_{\text{tr}}|}\sum_{i \in \mathcal{D}_{\text{tr}}} \sigma\bigl(\hat{\eta}_w(x_i) + \Delta_0\bigr) = \bar{y}_{\text{tr}}.$$

#### 3. Propriedades Matemáticas e Equivalências
- **Equivalência com M-estimação robusta / *Importance Weighting*:** Sob perda logística, ponderar cada observação por $s_i \in (0,1]$ equivale a uma **verossimilhança ponderada robusta** (análogo a estimadores de Huber/Tukey para outliers em $X$ ou *label noise*).
- **Escalabilidade:** $O(N)$ no ajuste do modelo (sem matriz de Gram $N \times N$ de SVMs), viabilizando execução integral em UCI 350 ($N=30.000$), GMSC ($150.000$) ou Home Credit ($307.511$).
- **Preservação de transparência:** Quando aplicada ao ajuste de M1 ou M2, o modelo final **permanece 100% interpretável** (regras linguísticas + log-odds), ao contrário do FSVM!

#### 4. Vantagens Potenciais
- Permite testar de forma **justa, escalável e calibrada** se a ideia central da família FSVM (atenuar amostras ruidosas/ambíguas no treino) traz ganho real em crédito moderno, sem o gargalo computacional nem a descalibração do FSVM clássico.
- Em bases com dimensão temporal real (*out-of-time*, como Lending Club), o decaimento fuzzy temporal $s_i(t_i)$ trata deriva de população de modo natural.

#### 5. Limitações e Cenários de Fracasso Antecipados (Ceticismo Científico Forte!)
- **Hipótese nula plausível (resultado negativo esperado em bases limpas):** Em teoria estatística, se o modelo já é bem especificado e a perda é estritamente própria (*log-loss*), **reponderar observações do treino em função da própria distância à fronteira ou de $y_i$ geralmente aumenta a variância e pode degradar a calibração** (efeito análogo ao fracasso frequente de SMOTE/undersampling em modelos probabilísticos bem calibrados, documentado por Lessmann et al., 2015, e Gunnarsson et al., 2021).
- **Risco de remover casos raros legítimos:** Em crédito, inadimplentes com perfil aparentemente bom (*outliers* de risco) podem ser justamente os eventos raros mais caros; reduzir seu peso $s_i$ pode prejudicar a detecção na cauda de risco!

#### 6. Hipóteses Necessárias
- **H-M4 (falseável):** A reponderação fuzzy *out-of-fold* $s_i$ só supera o treinamento não ponderado (em Brier/LogLoss/AUC) **sob presença controlada de ruído de atributos/outliers severos ou deriva temporal**, sendo equivalente ou inferior ao treino não ponderado em dados limpos e estacionários.

#### 7. Experimento Capaz de Avaliá-la
- Testar em dois cenários controlados dentro de `development()`:
  1. **Dados naturais (UCI 350):** M1/M2/GBDT sem pesos vs. com $s_i$ (verificando se há ganho real ou se prevalece a hipótese nula);
  2. **Teste de estresse controlado (sensibilidade a anomalias):** injeção controlada de ruído de medição / outliers apenas no treino interno (ou inclusão vs. exclusão do bloco anômalo de 2,71% de contas inativas da UCI 350), avaliando robustez fora da amostra em dados limpos.
- Incluir obrigatoriamente a correção de calibração $\Delta_0$ e comparar contra FSVM-CIL em subamostra pareada apenas como auditoria de escalabilidade.

#### 8. Relação com a Literatura Existente
Reavalia criticamente toda a linhagem FSVM em crédito — Lin & Wang (2002), Wang et al. (2005), Batuwita & Palade (2010), Tian et al. (2018), Cho et al. (2019) e Time-FSVM (2021) — traduzindo seu mecanismo central para um contexto escalável, estatisticamente calibrado e passível de falseamento rigoroso.

---

## 3. Síntese Comparativa das Propostas e Decisões Reservadas ao Pesquisador

| Proposta | Componente Fuzzy | Equivalência Convencional | Risco Principal / Achado Negativo Possível | Prioridade Científica |
|---|---|---|---|---|
| **M1 — Fuzzy-WoE Monotônico** | Partição de Ruspini nas entradas contínuas + link logístico | B-spline de grau 1 monotônica com saturação nas caudas | Empatar com splines cúbicas/EBM em AUC/Brier; ganho restrito a estabilidade local e legibilidade | **Alta (núcleo G4 vs. G2/G3)** |
| **M2 — $\text{FA}^2\text{M}$ Ortogonal** | Regras linguísticas aditivas + pareadas esparsas sob Clareza Marginal | GA²M em B-splines lineares/bilineares com ANOVA ortogonal | Não capturar interações de ordem $\ge 3$; perder para EBM em saltos discretos abruptos | **Muito Alta (núcleo G5 interpretável)** |
| **M3 — Calibração & 3 Vias** | Entropia de fronteira $H_{\text{fuzzy}}$ + conflito de regras na zona cinzenta | Regra de decisão de Bayes com opção de revisão (*reject option*) | $H_{\text{fuzzy}}$ ser redundante após condicionar em $\hat{p}(x)$ bem calibrado | **Alta (diferencial prático/regulatório)** |
| **M4 — Reponderação Fuzzy OOF** | Pertinência amostral $s_i \in [s_{\min}, 1]$ + correção de prior | M-estimação / verossimilhança ponderada robusta | Piorar variância/calibração em dados limpos (hipótese nula forte) | **Média / Exploratória (teste de estresse)** |

### Escolhas Matemáticas Explicitamente Mantidas em Aberto (Reservadas ao Pesquisador)
Nenhuma das propostas acima pré-determina:
1. O conjunto exato de variáveis em $\mathcal{C}$ e o número de rótulos linguísticos $K_j$ por variável;
2. Se os nós $a_{j,k}$ virão de referências financeiras de domínio, quantis estimados no treino interno, ou análise de sensibilidade comparando ambas;
3. A família exata de pertinência (triangular Ruspini, trapezoidal com platô, ou comparação controlada com gaussianas/sigmoides);
4. O orçamento máximo de regras pareadas $M_{\max}$ e a métrica operacional primária para seleção;
5. Os parâmetros da matriz de custo ($c_{\text{FN}}, c_{\text{FP}}, c_{\text{rev}}, \rho$) e os limiares finais de decisão $(\tau_L, \tau_U)$.

Todas essas definições permanecem reservadas à deliberação acadêmica de 15/12/2026 e ao registro formal posterior em [DECISIONS.md](../../DECISIONS.md).
