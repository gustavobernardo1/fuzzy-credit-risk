# Potencial Semântico para Lógica Fuzzy e Engenharia de Atributos Derivados — Etapa 2

**Data:** 12 de dezembro de 2026  
**Catálogo completo em CSV:** [variable_candidates.csv](../results/dataset_selection/variable_candidates.csv)

---

## 1. Fundamentos Matemáticos e Disciplina Conceitual

**Fato documentado e princípio metodológico.** Em continuidade direta com a fundamentação teórica da Etapa 1 ([FUZZY_CANDIDATES.md](FUZZY_CANDIDATES.md), citando Zadeh 1965, DOI `10.1016/S0019-9958(65)90241-X`, e Zadeh 1975, DOI `10.1016/0020-0255(75)90036-5`), a avaliação semântica das bases nesta etapa obedece a cinco distinções rigorosas:

1. **Conjunto fuzzy linguístico $\neq$ probabilidade:** Uma função de pertinência $\mu_A: X \to [0,1]$ mede o grau de compatibilidade de um valor observado $x$ com um conceito financeiro de fronteira vaga (ex.: *"utilização elevada do limite"*). Ela **não** mede a probabilidade condicional $P(Y=1 \mid X=x)$.
2. **Conjunto fuzzy linguístico $\neq$ número fuzzy:** Um número fuzzy modela valores plausíveis aninhados de uma medição imprecisa individual; em bases tabulares de crédito onde o valor registrado é pontual e sem margem de erro individual documentada, o uso defensável é de **conjuntos linguísticos sobre variáveis observadas** (e nunca atribuição artificial de desvios-padrão populacionais como incerteza individual).
3. **Vagueza conceitual $\neq$ ausência de dados ou código sentinela:** Valores ausentes (`NA`) e códigos especiais (como `-7`, `-8`, `-9` em FICO HELOC, `365243` em Home Credit ou `-2`/`0` em UCI 350) devem ser isolados explicitamente como regimes ou indicadores separados, **jamais** absorvidos na curva de pertinência como se fossem magnitudes contínuas menores que zero.
4. **Sem fuzzificação indiscriminada:** Atributos binários, nominais puros (finalidade do empréstimo, estado civil, ocupação) ou já pré-discretizados em poucas faixas rígidas (como 17/20 colunas de South German Credit) **não justificam fuzzificação**. A representação fuzzy só faz sentido científico quando existem ordenação natural, suporte numérico suficiente e fronteiras conceituais vagas cuja suavização possa ser contrastada contra discretização rígida (G3) e bases suaves clássicas como splines (G2).
5. **Parcimônia e controle ético:** Atributos protegidos ou proxies discriminatórios diretos (`SEX`, `AGE`, `MARRIAGE`, `personal_status_sex`, `foreign_worker`, CEP/geografia) devem permanecer **fora do núcleo de regras fuzzy**, mesmo quando possuam ordenação numérica (como `AGE`).

---

## 2. Comparação do Potencial Conceitual Fuzzy por Base

| Conceito financeiro gradual | UCI 350 (Cartão Taiwan) | FICO HELOC (Bureau EUA) | Home Credit (Consumo) | Lending Club (P2P EUA) | South German (UCI 573) | Nubank 2018 (Etapa 1) |
|---|---|---|---|---|---|---|
| Renda baixa / moderada / elevada | Ausente | Ausente | Sim (`AMT_INCOME_TOTAL`) | Sim (`annual_inc`) | Ausente | Fraco (unidade oculta) |
| Comprometimento financeiro / prestação-renda | Indireto (via fatura/limite) | Indireto (burdens) | **Forte** (`AMT_ANNUITY / INCOME`) | **Forte** (`dti`, `installment / inc`) | Pré-discretizado (4 níveis) | Inviável |
| Capacidade / cobertura de pagamento | **Forte** (`pay_to_bill_6m`) | Ausente | Parcial (tabelas aux.) | Parcial (via DTI) | Ausente | Inviável |
| Utilização do crédito | **Forte** (`BILL_AMT / LIMIT_BAL`) | **Forte** (`NetFractionRevolvingBurden`) | Parcial (`credit_card_balance`) | **Forte** (`revol_util`) | Ausente | Inviável |
| Histórico financeiro regular vs. irregular | **Forte** (`PAY_0..PAY_6`) | **Forte** (`PercentTradesNeverDelq`) | Parcial (`bureau_balance`) | Sim (`delinq_2yrs`, `pub_rec`) | Categórico (5 níveis) | Muito raro/inconsistente |
| Atraso recente vs. antigo | **Forte** (`months_since_last_delay`, 6m) | **Forte** (`MSinceMostRecentDelq`) | Parcial (`installments`) | Sim (`mths_since_last_delinq`) | Ausente | `ok_since` indefinido |
| Recorrência e severidade de atrasos | **Forte** (`delay_freq_6m`, `delay_max`) | **Forte** (`NumTrades60/90`, `MaxDelq`) | Parcial (`installments`) | Parcial (`delinq_2yrs`) | Ausente | Raro/sem janela |
| Frequência de consultas de crédito | Ausente | **Forte** (`NumInqLast6M`) | Parcial (`AMT_REQ_CREDIT_BUREAU`) | Sim (`inq_last_6mths`) | Ausente | Inconsistente (mês > ano) |
| Evolução temporal e estabilidade | **Forte** (série 6m de faturas/pagtos) | Ausente (corte estático) | Parcial (agregação pesada) | Ausente (corte estático) | Ausente | Ausente |
| Histórico de crédito curto vs. longo | Ausente | **Forte** (`MSinceOldestTradeOpen`) | Parcial (`DAYS_EMPLOYED`) | Sim (`earliest_cr_line`) | Apenas prazo (`duration`) | Ausente |

**Interpretação.** Observa-se uma complementaridade estrutural notável:
- **UCI 350** é superior em **dinâmica comportamental mensal recente** (evolução da utilização, cobertura de pagamentos, recorrência, recência e severidade de atrasos em 6 meses na mesma moeda NT$), embora não possua renda nem idade do histórico de bureau.
- **FICO HELOC** é superior em **retrato transversal de bureau de crédito** (maturidade do histórico, consultas, utilização rotativa e parcelada, percentual de adimplência e recência de atrasos em janelas longas), embora não possua série temporal mensal nem renda.
- **Home Credit** e **Lending Club** adicionam **renda e razão prestação/dívida sobre renda**, ao custo de maior complexidade, barreiras de acesso/escala e riscos de vazamento ou alvo opaco ($X, Y$).
- **South German Credit** e **Nubank 2018** oferecem espaço muito reduzido para conceitos fuzzy contínuos bem fundamentados.

---

## 3. Avaliação nos 10 Critérios das Variáveis Mais Promissoras

A tabela abaixo sintetiza as variáveis de classe **A** (forte justificativa linguística, fronteiras vagas, ordenação natural, relação financeira interpretável, disponibilidade no momento da previsão e baixo risco ético direto) selecionadas no catálogo completo [variable_candidates.csv](../results/dataset_selection/variable_candidates.csv). **Nenhuma função de pertinência, parâmetro ou regra é congelado nesta etapa** (limites da Seção 13).

### 3.1. Candidatas Prioritárias em UCI Default of Credit Card Clients (ID 350 — Base Auditada)

| Variável (Original ou Derivada) | Conceito linguístico defensável | Fronteiras vagas & ordenação | Alternativa clássica de controle (G2/G3) | Fundamento preliminar para pertinências (a deliberar) | Combinação em regras de inferência | Risco ético |
|---|---|---|---|---|---|---|
| `util_recent` (derivada) | Utilização baixa / moderada / elevada / excedida | Sim; transição gradual ~30%, ~70%, ~100% | Spline cúbica; cortes rígidos nos mesmos pontos | Referências de risco rotativo (30%/70%/100%) + quantis de treino; ombro saturante >100%; separar `<0` | `Utilização elevada` ∧ `Atraso recente` | Baixo |
| `util_mean_6m` (derivada) | Endividamento rotativo baixo / moderado / crônico | Sim; suaviza picos sazonais de 1 mês | Média contínua + spline; decis rígidos | Mesma escala adimensional de utilização em [0, 1+] | `Endividamento crônico` ∧ `Cobertura baixa` | Baixo |
| `pay_to_bill_6m` (derivada) | Cobertura de pagamento baixa (mínimo) / parcial / plena | Sim; fronteiras entre rolagem (~10%) e quitação (100%) | Razão truncada + indicador de fatura zero | Âncoras financeiras de amortização (ex.: ~10%, ~50%, ~100%); isolar denom = 0 (3,26% no dev) | `Cobertura baixa` ∧ `Utilização crescente` | Baixo |
| `delay_freq_6m` (derivada) | Sem atraso / atraso ocasional / recorrente | Sim; suporte discreto $\{0, \frac{1}{6}, \dots, 1\}$ | Contagem inteira / dummies | Âncoras naturais na frequência em 6 meses | `Atraso recorrente` ∧ `Severidade alta` | Baixo |
| `delay_max_severity` (derivada) | Atraso ausente / leve (1m) / grave (≥2–3m) | Parcial (discreta ordenada, salto forte em 2m: 69,3% default) | Ordinal truncada / dummies | Marcos prudenciais de 30, 60 e 90+ dias (Basileia/varejo) | Núcleo de severidade de inadimplência | Baixo |
| `months_since_last_delay` (derivada) | Atraso muito recente / intermediário / antigo | Sim (0 a 5 meses; com estado separado "nunca atrasou") | Indicador + tempo linear | Decaimento de risco com recência; isolar "sem atraso na janela" | `Atraso muito recente` ∧ `Utilização alta` | Baixo |
| `util_trend_6m` (derivada) | Endividamento em queda / estável / crescente | Sim; transição suave em torno de 0 | Inclinação OLS / diferença linear | Partição simétrica em torno de 0 (estabilidade) calibrada no treino | `Utilização alta` ∧ `Tendência crescente` | Baixo |
| `LIMIT_BAL` (original — classe B) | Limite baixo / moderado / elevado (NT$) | Sim (assimetria positiva; 10k–1M NT$) | `log(LIMIT_BAL)` + spline | Quantis no treino; cuidado pois limite reflete decisão bancária prévia | Moduladora de exposição | Baixo/Mod. (proxy renda) |

*Nota sobre `PAY_0..PAY_6` brutos e variáveis demográficas:* Em `PAY_0..PAY_6`, os códigos `-2` e `0` (não documentados oficialmente e somando 58%–72% dos casos) **não podem** entrar como parte linear de uma função de pertinência contínua de atraso sem separação explícita de regime. Já `SEX`, `AGE`, `MARRIAGE` e `EDUCATION` ficam classificadas como **E/D** (fora do núcleo fuzzy por risco discriminatório ou ausência de vagueza financeira relevante).

### 3.2. Candidatas Prioritárias em FICO HELOC (Base Condicional — DUA)

| Variável | Conceito linguístico defensável | Por que é forte candidata fuzzy | Tratamento obrigatório de sentinelas | Risco ético |
|---|---|---|---|---|
| `NetFractionRevolvingBurden` | Utilização rotativa baixa / moderada / elevada | Fronteiras clássicas de bureau (30%/70%/100%) e alta interpretabilidade | Isolar `-7`, `-8`, `-9` | Baixo |
| `NetFractionInstallBurden` | Saldo parcelado remanescente baixo / médio / elevado | Mede fração ainda não amortizada de empréstimos parcelados | Isolar `-7`, `-8`, `-9` | Baixo |
| `PercentTradesNeverDelq` | Histórico irregular / misto / impecável | Assimetria forte perto de 100%; transições entre 80%–100% carregam forte significado | Isolar `-7`, `-8`, `-9` | Baixo |
| `MSinceMostRecentDelq` | Atraso recente / intermediário / antigo | Recência gradual de evento adverso (6m, 12m, 24m+) | Isolar `-7` (sem atrasos!) | Baixo |
| `MSinceOldestTradeOpen` | Histórico de crédito curto / intermediário / longo | Maturidade de crédito com saturação natural em horizontes longos | Isolar `-7`, `-8`, `-9` | Moderado (proxy indireto de idade) |
| `NumInqLast6Mexcl7days` | Busca de crédito baixa / moderada / intensa | Sinais graduais de pressão por liquidez excluindo *rate shopping* recente | Isolar `-7`, `-8`, `-9` | Baixo |

*Nota:* `ExternalRiskEstimate` é classificada como **D/B** (controle separado em análise de sensibilidade, pois é um score proprietário opaco cuja inclusão direta obscurece a explicabilidade intrínseca).

---

## 4. Catálogo Formal de Atributos Financeiros Derivados

Todos os atributos abaixo respeitam estritamente a regra de **compatibilidade de unidades e referências temporais** (nenhuma razão é proposta entre variáveis de moedas ou períodos incompatíveis).

### 4.1. Atributos Derivados para UCI Default of Credit Card Clients (Moeda uniforme: NT$; janela uniforme: abr–set/2005)

Sejam $L = \text{LIMIT\_BAL} > 0$, $B_t = \text{BILL\_AMT}_t$ e $P_t = \text{PAY\_AMT}_t$ para $t \in \{1,\dots,6\}$ ($t=1$ = set/2005; $t=6$ = abr/2005), e $S_t \in \{\text{PAY\_0}, \text{PAY\_2}, \dots, \text{PAY\_6}\}$ o status de atraso correspondente.

1. **Taxa de utilização recente ($U_1$)**
   - **Fórmula:** $U_1 = \frac{B_1}{L}$ (com indicador auxiliar $I_{B_1 < 0} = \mathbb{1}(B_1 < 0)$ para créditos/estornos).
   - **Domínio observado no desenvolvimento (n=24.000):** $[-0{,}620;\; 6{,}455]$; P25 = $0{,}022$; mediana = $0{,}313$; P75 = $0{,}830$; P95 = $1{,}013$.
   - **Denominadores nulos:** $0/24.000$ ($L \ge 10.000\text{ NT\$}$).
   - **Compatibilidade temporal:** Mesma competência (set/2005) e mesma moeda (NT$).
   - **Limitações e interpretação fuzzy:** $B_1$ inclui parcelas/encargos da fatura e pode exceder $L$ (7,12% > 100%); exige ombro saturante para *"utilização elevada/excedida"* e tratamento separado de faturas negativas (1,98%).

2. **Taxa média de utilização em 6 meses ($\bar{U}_6$)**
   - **Fórmula:** $\bar{U}_6 = \frac{1}{6L}\sum_{t=1}^{6} B_t$.
   - **Domínio no desenvolvimento:** P05 = $0{,}001$; mediana = $0{,}285$; P75 = $0{,}688$; P95 = $0{,}960$; P99 = $1{,}048$.
   - **Denominadores nulos:** $0/24.000$.
   - **Limitações e interpretação fuzzy:** Mede comprometimento rotativo persistente (*"endividamento rotativo baixo / moderado / crônico"*), reduzindo ruído de compras pontuais, mas pode mascarar tendência crescente (por isso deve ser acompanhado de $\Delta U_6$).

3. **Proporção acumulada de pagamento sobre faturas positivas ($R_{\text{pay}}$)**
   - **Fórmula:** $R_{\text{pay}} = \frac{\sum_{t=1}^{6} P_t}{\sum_{t=1}^{6} \max(B_t, 0)}$ quando $\sum_{t=1}^{6} \max(B_t, 0) > 0$; indefinida (com indicador $I_{\text{inativo}} = 1$) caso contrário.
   - **Denominadores nulos (resultado computacional):** **$783/24.000$ (3,26%)** possuem denominador nulo — exigem obrigatoriamente indicador explícito de inatividade e **nunca** imputação cega por zero ou divisão por $\varepsilon$ sem flag!
   - **Compatibilidade temporal:** Nota importante: o pagamento $P_1$ (set/2005) tipicamente liquida parte de $B_2$ (ago/2005); a agregação em 6 meses atenua o descasamento de 1 mês, mas não o elimina totalmente nas bordas ($B_1$ vence em out/2005, enquanto $P_6$ paga mar/2005). Uma variante alinhada par-a-par é $R_{\text{pay,alinh}} = \frac{\sum_{t=1}^{5} P_t}{\sum_{t=2}^{6} \max(B_t, 0)}$, a ser comparada na etapa experimental.
   - **Interpretação fuzzy:** *"Cobertura de pagamento baixa (próxima ao mínimo) / parcial / plena"*, com saturação acima de $1{,}0$.

4. **Frequência relativa de atrasos em 6 meses ($F_{\text{del}}$)**
   - **Fórmula:** $F_{\text{del}} = \frac{1}{6}\sum_{t=1}^{6} \mathbb{1}(S_t \ge 1)$.
   - **Domínio:** $\{0, \frac{1}{6}, \frac{2}{6}, \frac{3}{6}, \frac{4}{6}, \frac{5}{6}, 1\}$; média no desenvolvimento = $0{,}140$; $33{,}79\%$ têm $F_{\text{del}} > 0$.
   - **Limitações:** Trata igualmente atraso de 1 mês e de 4 meses; deve ser combinada com severidade máxima/média.
   - **Interpretação fuzzy:** *"Sem atrasos / atraso esporádico / atraso recorrente"*.

5. **Severidade máxima e severidade média de atrasos ($M_{\text{del}}, \bar{S}_{\text{del}}$)**
   - **Fórmulas:** $M_{\text{del}} = \max_{t \in \{1..6\}} \max(S_t, 0)$ e $\bar{S}_{\text{del}} = \frac{1}{6}\sum_{t=1}^{6} \max(S_t, 0)$.
   - **Domínio:** $M_{\text{del}} \in \{0, 1, \dots, 8\}$; no desenvolvimento, $28{,}13\%$ atingem $M_{\text{del}} \ge 2$.
   - **Limitações:** Equipara os códigos não documentados `-2`, `-1` e `0` a `0` (sem atraso); por isso, a distinção comportamental entre rotativo (`0`), quitação integral (`-1`) e inatividade (`-2`) deve ser preservada em variáveis/indicadores complementares de regime.
   - **Interpretação fuzzy:** *"Atraso ausente / leve / grave"*.

6. **Recência do último atraso ($T_{\text{rec}}$)**
   - **Fórmula:** $T_{\text{rec}} = \min\{t - 1 \mid S_t \ge 1,\; t \in \{1..6\}\} \in \{0,1,2,3,4,5\}$ meses antes de set/2005, acompanhada de indicador $I_{\text{sem\_atraso}} = \mathbb{1}(\forall t,\, S_t < 1)$.
   - **Limitações:** Censurada à esquerda em 6 meses (não distingue quem atrasou há 7 meses de quem nunca atrasou).
   - **Interpretação fuzzy:** *"Atraso muito recente / intermediário / relativamente antigo"* (condicional a $I_{\text{sem\_atraso}} = 0$).

7. **Evolução temporal da utilização ($\Delta U_6$) e inclinação linear ($\beta_U$)**
   - **Fórmulas:** $\Delta U_6 = \frac{B_1 - B_6}{L}$ ou inclinação de regressão linear de $U_t = B_t / L$ em função do índice cronológico $k = 7 - t \in \{1,\dots,6\}$.
   - **Domínio:** Real, centrado próximo de $0$; denominador $L > 0$ nunca nulo.
   - **Limitações:** Sensível a picos sazonais ou pagamento excepcional em abril/setembro (por isso $\beta_U$ é mais robusto que a diferença simples de extremos).
   - **Interpretação fuzzy:** *"Endividamento em redução / estável / em aceleração"*.

8. **Variabilidade do comportamento de faturamento ($V_U$)**
   - **Fórmula:** $V_U = \frac{\text{sd}(B_1,\dots,B_6)}{L}$ (desvio-padrão amostral normalizado pelo limite).
   - **Domínio:** $[0, \infty)$; denominador $L > 0$ nunca nulo.
   - **Interpretação fuzzy:** *"Utilização estável / moderadamente variável / volátil"*.

### 4.2. Atributos Derivados Potenciais em Bases Complementares (Condicionais a Acesso)

- **FICO HELOC:**
  - *Proporção de linhas satisfatórias:* $R_{\text{sat}} = \frac{\text{NumSatisfactoryTrades}}{\text{NumTotalTrades}}$ (requer $\text{NumTotalTrades} > 0$ e isolamento de sentinelas `-7/-8/-9`; conceito *"histórico majoritariamente satisfatório"*).
  - *Proporção de linhas com alta utilização:* $R_{\text{hiutil}} = \frac{\text{NumBank2NatlTradesWHighUtilization}}{\text{NumRevolvingTradesWBalance}}$ (atenção a denominador nulo quando não há linhas rotativas com saldo; conceito *"concentração de alavancagem"*).
  - *Intensidade recente de abertura de linhas:* $R_{\text{open12}} = \frac{\text{NumTradesOpeninLast12M}}{\text{NumTotalTrades}}$ (conceito *"expansão recente de crédito"*).
  - *Proporção de linhas graves (90+d):* $R_{\text{derog90}} = \frac{\text{NumTrades90Ever2DerogPubRec}}{\text{NumTotalTrades}}$.
- **Home Credit / Lending Club (caso adotadas futuramente):**
  - *Razão prestação/renda:* $\text{PTI} = \frac{\text{AMT\_ANNUITY}}{\text{AMT\_INCOME\_TOTAL}}$ (Home Credit — requer confirmar se `AMT_ANNUITY` é anual ou mensal antes de interpretar escala absoluta!) ou $\frac{\text{installment}}{\text{annual\_inc}/12}$ (Lending Club — unidades explicitamente mensais; checar `annual_inc > 0`). Conceito: *"comprometimento de renda baixo / moderado / excessivo"*.
  - *Razão crédito/renda:* $\text{CTI} = \frac{\text{AMT\_CREDIT}}{\text{AMT\_INCOME\_TOTAL}}$ (alavancagem relativa à renda).

---

## 5. Síntese de Adequação à Lógica Fuzzy

**Achado metodológico central.** Enquanto a base Nubank 2018 oferecia apenas duas variáveis fracamente interpretáveis (`income` sem unidade e `n_accounts` quase duplicada por `n_issues`), **UCI Default of Credit Card Clients (ID 350)** permite construir imediatamente **7 atributos financeiros contínuos/ordinais altamente interpretáveis** em moeda homogênea e janela temporal coerente — capazes de sustentar tanto a **representação seletiva (G4 vs. G3 e G2)** quanto **sistemas de inferência baseados em regras legíveis (G5)** sobre conceitos como utilização, cobertura de pagamento, recorrência, severidade, recência e tendência de endividamento. Caso **FICO HELOC** venha a ser obtida legalmente pelo pesquisador, adicionará uma segunda família ortogonal de conceitos fuzzy (maturidade de histórico, consultas e utilização em bureau) sem atributos demográficos protegidos.
