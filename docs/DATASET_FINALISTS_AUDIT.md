# Auditoria Empírica Preliminar das Bases Finalistas — Etapa 2

**Data:** 12 de dezembro de 2026  
**Scripts reprodutíveis:** [acquire_finalists.py](../src/dataset_selection/acquire_finalists.py) e [audit_finalists.py](../src/dataset_selection/audit_finalists.py)  
**Manifestos de integridade e splits:** [stage02_sources.json](../data/metadata/stage02_sources.json) e [stage02_splits.json](../data/metadata/stage02_splits.json)  
**Tabelas agregadas:** [audit_summary.json](../results/dataset_selection/audit_summary.json), [uci350_profile.csv](../results/dataset_selection/uci350_profile.csv), [uci350_consistency_checks.csv](../results/dataset_selection/uci350_consistency_checks.csv), [uci573_profile.csv](../results/dataset_selection/uci573_profile.csv), [uci573_consistency_checks.csv](../results/dataset_selection/uci573_consistency_checks.csv).

---

## 1. Seleção das Três Finalistas e Governança de Acesso

Após a triagem documental das 14 bases investigadas ([DATASET_SELECTION_STUDY.md](DATASET_SELECTION_STUDY.md)), foram selecionadas **três finalistas** para a etapa de auditoria empírica preliminar:

1. **Default of Credit Card Clients — UCI (ID 350):** Finalista acessível abertamente em fonte primária oficial (CC BY 4.0) — **auditoria empírica completa executada**.
2. **South German Credit — UCI (ID 573):** Finalista histórica corrigida, acessível abertamente em fonte primária oficial (CC BY 4.0) — **auditoria empírica completa executada**.
3. **FICO HELOC — Explainable Machine Learning Challenge (2018):** Finalista documental de altíssimo potencial semântico fuzzy — **impedimento oficial de acesso formalmente registrado** (sem contornar restrições).

### 1.1. Registro Formal de Impedimentos de Acesso (Fato Computacional Verificado em 12/12/2026)

| Base | Endpoint oficial testado | Resultado HTTP / Impedimento | Postura adotada |
|---|---|---|---|
| **FICO HELOC** | `https://community.fico.com/s/explainable-machine-learning-challenge` | **HTTP 301** para comunicado de imprensa genérico da FICO; a distribuição original exigia cadastro e aceite de *Data Usage Agreement (DUA)* sem licença de redistribuição aberta confirmada. | **Não baixada.** Evitados espelhos de terceiros (GitHub/OpenML) para não contornar o DUA nem reproduzir o problema de procedência/licença criticado na Etapa 1. |
| **Home Credit Default Risk** | `https://www.kaggle.com/competitions/home-credit-default-risk/data` | Requer conta Kaggle e aceite explícito das regras da competição; pacote soma ~2,6 GB descomprimidos em 7 tabelas. | **Não baixada** nesta triagem por restrição de autenticação e parcimônia de armazenamento. |
| **Give Me Some Credit** | `https://www.kaggle.com/competitions/GiveMeSomeCredit/data` | Requer conta Kaggle e aceite explícito das regras da competição. | **Não baixada.** |
| **Bondora P2P Lending** | `https://www.bondora.com/marketing/media/LoanData.zip` | Redireciona (302) para `files.bondora.com` e retorna **HTTP 403 Forbidden**. | **Não baixada.** |

---

## 2. Integridade Criptográfica (SHA-256) e Congelamento das Reservas de Teste

**Resultado computacional.** Todos os arquivos oficiais das duas finalistas acessíveis foram obtidos via HTTPS diretamente de `archive.ics.uci.edu`, gravados sob `data/raw/stage02_candidates/` em modo somente leitura (`0444`), fora do controle do Git (conforme `.gitignore`), ocupando **~8,5 MB** no total em disco D:.

| Base | Arquivo oficial | Tamanho (bytes) | SHA-256 |
|---|---|---:|---|
| UCI 350 | `default_of_credit_card_clients.csv` (`data.csv`) | 2.897.080 | `45bcf4df62ff2e237a74eb155cabfb4bbbc171219a0637daef44fdad07503dd0` |
| UCI 350 | `default_of_credit_card_clients.zip` | 5.539.494 | `56c885f84457f6680f8438f02bfcdac9579323d8a94465ee5f26e32baa727602` |
| UCI 350 (extraído) | `default of credit card clients.xls` | 5.539.328 | `30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933` |
| UCI 573 | `south_german_credit_update.zip` | 13.130 | `0b40d40eb7321693d559e247a556f88a6cc8df8489c3cb2ae084db7592584551` |
| UCI 573 (extraído) | `SouthGermanCredit.asc` | 47.940 | `5f363343f356ca38a0236baab849e472846399b2176ccc5bd686483dd8a7562f` |
| UCI 573 (extraído) | `codetable.txt` | 3.154 | `0040e7a173a06d1167447b2bbc4315ee1380fa3c25db321b9fd7d97ada0721bf` |
| UCI 573 (extraído) | `read_SouthGermanCredit.R` | 7.550 | `92340012c6387dcc0fea9dcf47e2cc9659cda93c21bd688f3f694f0f0229ed68` |

**Protocolo de isolamento (decisão metodológica).** Antes de qualquer análise descritiva aprofundada, verificação de taxas por categoria ou inspeção de variáveis derivadas, ambas as bases receberam partição estratificada 80/20 congelada com **semente `20261212`** em [stage02_splits.json](../data/metadata/stage02_splits.json). **Nenhuma estatística descritiva, taxa condicional ou gráfico utiliza a reserva de teste.**

| Base | Total | Desenvolvimento (80%) | Reserva de Teste (20%) | SHA-256 índices de desenvolvimento | SHA-256 índices de teste |
|---|---:|---:|---:|---|---|
| **UCI 350** | 30.000 | **24.000** (5.309 default; 22,12%) | 6.000 (virgem) | `7d26baf21f40e763882fec50054ec6cb4889532d3f7c8dedbb797c1773e2a6f4` | `0d04b7549c312c372bfb4a2015066c0ec5ca7f81d91d414f560afd8df069acd0` |
| **UCI 573** | 1.000 | **800** (240 bad; 30,00%) | 200 (virgem) | `08cc95ea963b5654e7a78d61770d8b60c307b93045a2874c65c9310121926914` | `97ac8809e99c3177bfcec92fdf2551cdabb6d901b6b9c6a05369e72a3a835daa` |

---

## 3. Auditoria Empírica — Default of Credit Card Clients (UCI ID 350)

### 3.1. Integridade Estrutural (Arquivo Completo) e Perfil (Desenvolvimento, n = 24.000)

- **Correspondência arquivo vs. documentação:** 30.000 linhas × 25 colunas (`ID`, `X1`–`X23`, `Y`), correspondendo exatamente às 23 variáveis descritas na API oficial da UCI (DOI `10.24432/C55S3H`).
- **Ausências e duplicações:** `0` células ausentes; `ID` estritamente único; `0` linhas integralmente duplicadas. Entretanto, há **56 linhas com vetor de covariáveis idêntico** no arquivo completo (e 35 que também coincidem no alvo, indicando 21 colisões com desfechos opostos). No desenvolvimento (n = 24.000), 90 linhas formam 43 perfis repetidos, dos quais **81/90 (90,0%) são contas com todas as 6 faturas iguais a zero** (colisão natural de perfis discretos em contas inativas, exigindo ainda assim sensibilidade a agrupamento futuro).
- **Distribuição de classes:** 23.364 adimplentes (77,88%) e 6.636 inadimplentes (22,12%) no total; exatamente 18.691 / 5.309 (22,12%) no desenvolvimento.

### 3.2. Divergências Críticas, Anomalias e Achados Negativos (Desenvolvimento, n = 24.000)

| Categoria | Verificação empírica | Ocorrências | % | Achado e implicação metodológica |
|---|---|---:|---:|---|
| Códigos não documentados | `PAY_0 = 0` (set/2005) | 11.741 / 24.000 | **48,92%** | **Divergência grave:** ausente da ficha oficial UCI (que só documenta `-1` e `1..9`). Nos 6 meses, `0` varia de 48,92% a 56,46%. |
| Códigos não documentados | `PAY_0 = -2` (set/2005) | 2.185 / 24.000 | **9,10%** | Ausente da ficha oficial UCI. Nos 6 meses, `-2` varia de 9,10% a 16,20%. Juntos, `-2` e `0` representam **58%–72%** da base! |
| Consistência interna | `PAY_0 = -2` com `BILL_AMT1 > 0` | 1.474 / 2.185 | **67,46%** | **Achado negativo importante:** refuta a crença informal de fóruns de que `-2` equivale sempre a "fatura zero". Apenas 24,99% (546/2.185) têm `BILL_AMT1 = 0`. |
| Consistência interna | `PAY_0 >= 1` com `BILL_AMT1 <= 0` | 1.355 / 5.515 | **24,57%** | Quase um quarto dos registros com atraso em set/2005 apresenta fatura não positiva (possível encerramento, juros/encargo defasado ou regra contábil). |
| Plausibilidade financeira | Inativos totais 6m (`BILL=0` e `PAY=0`) | 651 / 24.000 | **2,71%** | **Achado contraintuitivo:** apresentam taxa de inadimplência de **37,33%** em out/2005 (muito acima dos 22,12% globais), sugerindo anuidade, saldo bloqueado ou regra operacional não documentada. |
| Códigos não documentados | `EDUCATION` em `{0, 5, 6}` | 266 / 24.000 | 1,11% | Contagens: `0` (12), `5` (218), `6` (36); ficha UCI prevê apenas `1–4`. |
| Códigos não documentados | `MARRIAGE = 0` | 42 / 24.000 | 0,18% | Ficha UCI prevê apenas `1–3`. |
| Plausibilidade financeira | `LIMIT_BAL <= 0` ou `PAY_AMT < 0` | 0 / 24.000 | **0,00%** | Excelente limpeza: denominador de utilização nunca é nulo (`LIMIT_BAL` entre 10.000 e 1.000.000 NT$). |
| Plausibilidade financeira | Qualquer `BILL_AMT < 0` | 1.564 / 24.000 | 6,52% | Fatura negativa (crédito/estorno/pagamento a maior; mínimo `-339.603` NT$). Em set/2005: 474 casos (1,98%). |
| Plausibilidade financeira | Utilização `BILL_AMT1 / LIMIT_BAL > 1` | 1.708 / 24.000 | 7,12% | Overlimit / encargos acumulados (P99 = 1,242; máx. = 6,455). Exige saturação explícita em pertinências. |
| Denominador de derivada | `sum(max(BILL_AMT, 0)) == 0` | 783 / 24.000 | **3,26%** | Denominador nulo na razão pagamento/fatura; exige indicador separado de inatividade. |
| Coerência temporal | Salto positivo `> +1` mês entre meses consecutivos | 681 a 1.324 | 2,84%–5,52% | Saltos de atraso > 1 mês por ciclo mensal (ex.: `0 -> 2`), refletindo regra bancária de faturamento/reclassificação; impede tratar `PAY_k` como contagem linear perfeita. |

### 3.3. Sinal Financeiro Observado no Desenvolvimento (n = 24.000)

Apesar das ressalvas documentais em `-2` e `0`, o comportamento de inadimplência em outubro de 2005 exibe forte ordenação financeira:
- **Por `PAY_0` (IC Wilson 95%):** `0` → 12,65% [12,06–13,26%]; `-2` → 13,46% [12,09–14,95%]; `-1` → 17,02% [15,96–18,14%]; `1` → 33,72% [32,06–35,42%]; `2` → 69,25% [67,26–71,17%]; `3` → 75,89% [70,26–80,75%]. Note-se que **`-1` (17,02%) tem taxa significativamente maior que `0` (12,65%)**, reforçando que `-2`, `-1` e `0` representam **regimes comportamentais distintos** e não uma escala linear única.
- **Por recorrência e severidade nos 6 meses:** A taxa de inadimplência cresce de forma fortemente monotônica tanto com o número de meses em atraso (0 a 6 meses) quanto com a severidade máxima (0, 1, 2, 3, ≥4 meses), conforme ilustrado abaixo.

![Auditoria empírica preliminar da UCI Default of Credit Card Clients no desenvolvimento](../results/dataset_selection/figures/uci350_audit_overview.png)

---

## 4. Auditoria Empírica — South German Credit (UCI ID 573)

### 4.1. Integridade Estrutural e Conformidade (Desenvolvimento, n = 800; Total = 1.000)

- **Correspondência arquivo vs. documentação:** 1.000 linhas × 21 colunas (`laufkont`..`kredit`), `0` células ausentes, `0` duplicatas integrais ou de covariáveis.
- **Conformidade com `codetable.txt` de Grömping (2019):** **0 violações em 14.400 células verificadas (100% conforme)**. Verificou-se empiricamente que a categoria vazia em `purpose` no desenvolvimento é **`7` (`education`, n = 0)**, enquanto `8` (`vacation`) possui 8 ocorrências — corrigindo crenças herdadas da tabela defeituosa do antigo Statlog.
- **Plausibilidade dos campos numéricos:** `duration` em $[4, 72]$ meses, `amount` em $[250, 18.424]$ (DM sob transformação monotônica desconhecida), `age` em $[19, 75]$ anos; zero valores nulos ou negativos.

### 4.2. Achados Limitantes Decisivos para Lógica Fuzzy (Desenvolvimento, n = 800)

1. **Severa pré-discretização:** Apenas **3 de 20 preditores (15%)** são contínuos (`duration`, `amount` e `age`); os outros **17/20 (85%)** são categóricos nominais, binários ou ordinais já discretizados em 2 a 5 faixas fixas. Além disso, `amount` passou por transformação monotônica desconhecida (impedindo âncoras monetárias reais) e `age` é atributo sensível.
2. **Amostra caso-controle sobreamostrada:** Exatamente 30,0% de maus pagadores (`kredit = 0`, 240/800 no desenvolvimento) contra ~5% na população original de 1973–1975.
3. **Validação da correção de Grömping em `status` e achado não monotônico em `installment_rate`:**
   - Em `status` (conta corrente), a taxa de crédito ruim cai monotonicamente conforme esperado financeiramente: `1 (sem conta)` = 48,84% [42,2–55,5%] → `2 (<0 DM)` = 38,18% → `3 (0–200 DM)` = 21,57% → `4 (≥200 DM)` = 12,74% [9,5–16,9%].
   - Em `installment_rate`, porém, a categoria `4 (<20% da renda)` apresenta taxa de crédito ruim de **33,60%** [29,0–38,5%], superior à da categoria `1 (≥35% da renda)` com **25,45%** [18,2–34,3%] — evidência empírica de que a seleção de aprovação bancária na concessão pode inverter relações marginais esperadas!

![Auditoria empírica preliminar da South German Credit UCI 573 no desenvolvimento](../results/dataset_selection/figures/uci573_audit_overview.png)

---

## 5. Síntese Comparativa da Auditoria Empírica

| Dimensão auditada | UCI Default of Credit Card Clients (ID 350) | South German Credit (ID 573) | FICO HELOC (xML 2018) |
|---|---|---|---|
| Status da auditoria | **Executada (dev n = 24.000; teste n = 6.000)** | **Executada (dev n = 800; teste n = 200)** | **Impedida (portal 301 + DUA)** |
| Conformidade documental | Parcial (códigos `-2`/`0` não documentados em 58%–72%) | **100% conforme** (`codetable.txt`) | Documentada oficialmente (`-7/-8/-9`), pendente acesso |
| Prevalência do alvo | 22,12% (natural) | 30,00% (caso-controle sobre ~5% real) | ~52% segundo literatura (suspeita de balanceamento) |
| Variáveis contínuas / deriváveis fuzzy | **Alta** (7+ derivadas comportamentais homogêneas) | **Muito baixa** (apenas 2 contínuas puras + `amount` transf.) | **Muito alta** (bureau pré-construído, sem demografia) |
| Poder estatístico para H1–H3 | **Alto** (24.000 dev / 6.000 teste) | **Baixo** (800 dev / 200 teste) | Moderado-alto (~10.459 total) |
