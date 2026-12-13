# Auditoria Crítica de Reprodutibilidade — Literatura de *Credit Scoring* e Lógica Fuzzy

**Data:** 12 de dezembro de 2026  
**Matriz estruturada em CSV:** [reproducibility_audit.csv](../../results/literature/reproducibility_audit.csv)  
**Registro completo de fontes (87 referências verificadas):** [sources_registry.csv](../../results/literature/sources_registry.csv)

---

## 1. Protocolo de Auditoria e Separação por Nível de Acesso

A avaliação de confiabilidade e reprodutibilidade foi conduzida em **13 dimensões obrigatórias**: (1) disponibilidade e versão dos dados; (2) disponibilidade de código; (3) pré-processamento; (4) divisões experimentais; (5) hiperparâmetros e orçamento de sintonia; (6) funções de pertinência; (7) parâmetros fuzzy; (8) regras e tamanho da base; (9) operadores de inferência; (10) métricas avaliadas (discriminação, calibração e custo/lucro); (11) riscos de vazamento (*data leakage*); (12) justiça comparativa (*comparability*); e (13) limitações estruturais.

**Regra epistemológica estrita:** Distinguimos explicitamente **Acesso integral** (13 trabalhos lidos integralmente em PDF ou HTML oficial de acesso aberto, permitindo auditar equações, algoritmos, notas de rodapé e tabelas numéricas em primeira mão) de **Somente resumo e metadados verificados / Somente metadados verificados** (5 trabalhos clássicos/relevantes sob *paywall*, cujos detalhes internos não foram inferidos além do que consta no resumo oficial ou em revisões auditadas de referência como Lessmann et al., 2015).

---

## 2. Achados Críticos de Primeira Mão (Textos Integrais Auditados)

A leitura integral de 13 artigos revelou **sete padrões recorrentes de falha metodológica** que raramente aparecem nos resumos (*abstracts*):

1. **Métrica matematicamente incorreta rotulada como "AUC" (`Cho, Chang & Song, 2019`, *IEEE Access* — IEFSVM no Lending Club):**
   - **Fato documentado (p. 16935, Eq. 8):** Os autores definem $\text{AUC} = \frac{1 + \text{TP\_rate} - \text{FP\_rate}}{2}$. Essa expressão corresponde à **Acurácia Balanceada (*Balanced Accuracy*) em um único limiar rígido**, e **não** à área sob a curva ROC sobre escores contínuos! Isso explica os valores anormalmente baixos reportados ("AUC" de `59,38%` para IEFSVM e `56,62%` para cs-XGBoost).
   - **Subamostragem extrema (Fig. 1 e p. 16932):** De `331.878` empréstimos do Lending Club (2007–2014, 12,6% default), os autores sorteiam aleatoriamente apenas **`1.000` observações (`600` treino / `400` teste)** — descartando **99,7% da base** porque o cálculo de entropia $k$-NN acoplado à SVM RBF não escala. Além disso, a normalização para `[-1, 1]` é descrita na p. 16935 antes de mencionar a partição treino/teste, e não há repositório de código, lista final de atributos selecionados, sementes nem número de repetições.

2. **Falsa alegação de interpretabilidade + risco de vazamento + baselines sem sintonia (`Li, Si, Liu & Song, 2026`, *Frontiers in Neurorobotics* — BFMGHC na UCI 350):**
   - **Fato documentado (HTML integral, Algoritmo 1 e Tabs. 1–7):** Embora o artigo proclame "interpretabilidade" baseada em lógica fuzzy, o método é um *ensemble* opaco de hiperesferas em variedades otimizado por PSO que **não produz uma única regra linguística, rótulo semântico ou métrica de interpretabilidade**.
   - **Falhas graves de auditoria:** (i) ausência total de código público; (ii) uso em **2026** da versão defeituosa *Statlog German Credit* (`dataset/144`, corrigida por Grömping em 2019); (iii) omissão completa dos hiperparâmetros e orçamento de sintonia dos baselines (XGBoost, LightGBM, HistGB, RF, SVM); (iv) relato de ganho marginal na UCI 350 (ROC-AUC `0,7850` vs. LightGBM/HistGB `0,782`) **sem desvio-padrão, intervalo de confiança, teste estatístico ou métricas de calibração**; (v) Algoritmo 1 Passo 2 descreve normalização e agrupamento sobre todas as amostras sem confirmar ajuste isolado por *fold*; e (vi) anomalias editoriais visíveis (texto mistura diagnóstico clínico na introdução e robótica na discussão; revisão registrada no mesmo dia do recebimento).

3. **Avaliação 100% *in-sample* sem divisão treino/teste e omissão de parâmetros fuzzy (`Latinovic, Dragovic, Bogojevic Arsic & Petrovic, 2018`, *IJCIS* — FIS com Álgebra Booleana Consistente / IBA):**
   - **Fato documentado (PDF integral, pp. 414–427):** Base privada sérvia (`CUBE`, 2011) com apenas `100` PMEs $\to$ `81` completas $\to$ `80` avaliadas na matriz de confusão (1 empresa omitida). Não há **nenhuma divisão treino/teste ou validação cruzada**; os parâmetros numéricos das funções de pertinência **não são informados** (apenas miniaturas ilegíveis na Fig. 1); existem apenas 2 regras manuais; não há código, ROC-AUC, Brier Score, teste estatístico nem baselines de *machine learning* ou regressão logística. O interesse do trabalho restringe-se à propriedade algébrica teórica da IBA (preservação do terceiro excluído e da não-contradição antes da substituição numérica).

4. **Comparação injusta por baselines com hiperparâmetros padrão (`Nori et al., 2019`, `arXiv:1909.09223v1` — InterpretML / EBM):**
   - **Fato documentado (Nota de Rodapé 1 e Tab. 1):** Os autores reconhecem explicitamente que todos os modelos foram comparados com **hiperparâmetros *default*** — o que causou o colapso anômalo do LightGBM em *credit-fraud* para AUROC `0,685` (contra `0,979` da regressão logística!). Embora o código aberto (`github.com/microsoft/interpret`) seja excelente e amplamente reproduzível, a tabela empírica do artigo original não serve como evidência válida de superioridade do EBM sobre GBDT sintonizado.

5. **Ambiguidade de pré-processamento/codificação WoE antes do particionamento CV (mesmo em *benchmarks* de referência):**
   - **Fato documentado (`Lessmann et al., 2015`, Sec. 4.3, pp. 14–15; `Gunnarsson et al., 2021`, Sec. 4.1–4.2, pp. 12–13):** Ambos os marcos do *EJOR* descrevem imputação por média/moda, filtragem por VIF (`Gunnarsson 2021`) e codificação *Weight of Evidence* (WoE) de variáveis nominais **antes** de introduzir o ciclo externo de validação cruzada $N \times 2$, sem explicitar que o cálculo de WoE (que utiliza o rótulo $Y$!) foi refeito estritamente dentro de cada *fold* de treino. Além disso, ambos utilizam 3–4 bases proprietárias (`Bene-1..3`, `UK`) e não disponibilizam link direto de código nos manuscritos.
   - Em contraste positivo, **`Baesens et al. (2026)`** (`arXiv:2605.18147v1`) explicita claramente que todo pré-processamento do *pipeline* TALENT é ajustado **estritamente dentro de cada *fold*** de treino.

6. **Descalibração probabilística severa oculta sob liderança em ROC-AUC (`Baesens et al., 2026`, `arXiv:2605.18147v1` — TFMs em 14 bases PD):**
   - **Fato documentado (Tabs. de resultados PD):** Em 14 bases de PD (5-fold CV, Optuna 20 *trials*), o modelo fundacional tabular **TabICL** em *zero-shot* alcança o maior ROC-AUC médio (`0,7517` vs. CatBoost `0,7494`, LightGBM `0,7468`, LR `0,7148`), **mas apresenta calibração probabilística muito inferior**: Brier Score `0,1619` e LogLoss `0,5081`, contra **FT-Transformer (`0,1314` / `0,4129`)**, **LightGBM (`0,1318` / `0,4187`)**, **TabPFNv2 (`0,1320` / `0,4119`)** e **CatBoost (`0,1331` / `0,4146`)**. Esse achado confirma o alerta de `Lessmann et al. (2015, Tab. 6)` de que AUC e Brier Score têm correlação de Kendall de apenas `0,54`.

7. **Discrepâncias silenciosas no tamanho da base e na escolha de métricas em estudos conceituados:**
   - **`Kozodoi, Jacob & Lessmann (2022)`** (`arXiv:2103.01907v4`, Tab. 2, p. 12): Apesar de excelente rigor metodológico e código público (`github.com/kozodoi/Fair_Credit_Scoring`), a base `taiwan` (UCI 350) aparece com **`N = 23.531`** observações (em vez de `30.000`) sem explicação no corpo principal do artigo — provável descarte de linhas com códigos anômalos ou filtragem documentada apenas em código.
   - **`Chen et al. (2018)`** (`arXiv:1811.12615v1`, FICO HELOC): Reporta exclusivamente **Acurácia** (`74,04%`) sobre 5 *splits* 80/20, omitindo ROC-AUC, Brier, LogLoss, desvios-padrão, testes estatísticos e baselines GBDT.
   - **`Raymaekers, Verbeke & Verdonck (2022)`** (*WoE 2.0*, preprint Lirias): Apesar da elegância matemática e código aberto, os experimentos avaliam apenas uma base de **fraude** ($N=6.669$, **73 positivos** = 1,09%), com *split* único 50/50 nos Experimentos 1 e 3 (36 positivos no teste!), sem intervalos de confiança, testes estatísticos ou grade de hiperparâmetros do XGBoost.

---

## 3. Quadro-Síntese da Auditoria de Reprodutibilidade (18 Trabalhos)

A matriz completa com todas as 13 dimensões textuais está disponível em [reproducibility_audit.csv](../../results/literature/reproducibility_audit.csv). Abaixo apresentamos o resumo executivo por nível de acesso e confiabilidade:

| Trabalho | Família | Acesso | Código Público | Dados Públicos / Versão | Calibração / Custo | Risco de Vazamento / Falha Crítica | Prioridade Reprodução |
|---|---|---|---|---|---|---|---|
| **Navas-Palencia (2020/2022)** | OptBinning (ILP/MIQP) | **Integral** | Sim (`optbinning`) | HELOC, Home Credit | IV (não PD end-to-end) | Baixo (se ajustado no treino) | **Tier 1 (controle G3)** |
| **Yang et al. (2021)** | GAMI-Net (GAM Neural) | **Integral** | Sim (`gaminet`) | Bank Marketing, 20 UCI | AUC, MSE (sem Brier) | Baixo (validação interna clara) | **Tier 1 (controle GAM)** |
| **Nori et al. (2019)** | InterpretML / EBM | **Integral** | Sim (`interpret`) | 5 bases (incl. Fraud) | Apenas AUROC | Baixo no código; **paper sem tuning!** | **Tier 1 (controle G2)** |
| **Baesens et al. (2026)** | TFMs vs. GBDT/DL (29 modelos) | **Integral** | Via TALENT (sem link próprio v1) | 14 PD (12 públicas, 2 priv.) | **Brier, LogLoss**, AUC, KS | Muito baixo (fold-interno explícito) | **Tier 1 (protocolo/calibração)** |
| **Raymaekers et al. (2022)** | WoE 2.0 (SWOE + Splines) | **Integral** | Sim (anexo digital) | 1 base fraude (73 pos.) | AUC, **wBrier, H**, AUCPR | Moderado (split único, var. visual Fig. 2) | **Tier 2 (base p/ M1)** |
| **Chen et al. (2018)** | Two-Layer ARM | **Integral** | Parcial (demo web) | FICO HELOC (DUA) | Apenas Acurácia | Baixo/Moderado (sem GBDT/AUC) | **Tier 2 (base p/ M2)** |
| **Lessmann et al. (2015)** | Benchmark 41 classif. | **Integral** | Não no manuscrito | 5 públicas + 3 priv. | **Brier, H**, PG, AUC, Custo | Moderado (ordem WoE vs. Nx2 ambígua) | **Tier 2 (protocolo/métricas)** |
| **Gunnarsson et al. (2021)** | DL vs. XGBoost + ROPE | **Integral** | Não no manuscrito | 6 públicas + 4 priv. | **Brier, EMP**, PG, AUC | Moderado (ordem VIF/WoE vs. Nx2) | **Tier 2 (ROPE Bayesiano)** |
| **Kozodoi et al. (2022)** | Fairness × Lucro (8 proc.) | **Integral** | Sim (`Fair_Credit_Scoring`) | 5 públicas + 2 priv. | **Lucro/EUR**, AUC, SP | Baixo (porém `taiwan` com N=23.531!) | **Tier 2 (auditoria ética)** |
| **Qu et al. (2025)** | TabICL | **Integral** | Sim (`soda-inria/tabicl`) | 200 bases TALENT | AUC, Acc (sem Brier) | Muito baixo (MAB1 restrito ao treino) | **Tier 2 (teto caixa-preta)** |
| **Cho et al. (2019)** | IEFSVM (Entropia kNN) | **Integral** | **Não** | Lending Club (**0,3% usado!**) | **Eq. 8 AUC errada!** | **Alto** (norm. pré-split, N=1.000) | **Tier 3 (estudo negativo)** |
| **Latinovic et al. (2018)** | FIS Booleano (IBA) | **Integral** | **Não** | Privada Sérvia (N=80) | Apenas Acc *in-sample* | **Máximo** (zero treino/teste; MFs ocultas) | **Não reproduzir** |
| **Li et al. (2026)** | BFMGHC (Manifold Fuzzy) | **Integral** | **Não** | UCI 350, Bank, **Statlog GC** | AUC/F1 (sem std/teste/Brier) | **Alto** (Alg. 1 global; 0 regras; sem HPs) | **Não reproduzir** |
| **Alcalá-Fdez et al. (2011)** | FARC-HD (FRBCS) | Resumo/Meta | KEEL (Java clássico) | 25+ bases UCI | Acc, nº regras | Baixo no KEEL (sem calibração PD) | **Tier 1/2 (ref. FRBCS G5)** |
| **Batuwita & Palade (2010)** | FSVM-CIL | Resumo/Meta | Não mantida | Bases desbalanceadas | G-mean, AUC | Não auditável em 1ª mão (paywall) | **Tier 2 (ref. teórica M4)** |
| **Sanz et al. (2013)** | IVTURS (Interval FRBCS) | Resumo/Meta | KEEL (UPNA timeout) | Bases UCI | Acc, testes não-param. | Não auditável em 1ª mão (paywall) | **Tier 2/3** |
| **Gorzałczany & Rudziński (2016)** | MOEA FRBCS Pareto | Metadados | Não verificável | German/Australian (lit.) | Trade-off Acc × Interp. | Não auditável em 1ª mão (paywall) | **Tier 2 (princípio Pareto)** |
| **Akkoç (2012)** | ANFIS 3 estágios | Metadados | **Não** | Cartão Turquia privada (2k) | TM, AUC, custo (sem ST) | Irreprodutível (dados priv.; DOI Etapa 2 errado) | **Não reproduzir** |

---

## 4. Trabalhos Selecionados para Possível Reprodução Futura (Após Deliberação)

Com base na disponibilidade de código/especificação matemática, relevância para a pergunta científica do projeto (*quando a lógica fuzzy agrega valor real sobre controles fortes?*) e compatibilidade com a base principal auditada (`UCI 350`, $N_{\text{dev}}=24.000$), selecionamos **cinco referências prioritárias**:

1. **`OptBinning` (Navas-Palencia, 2020/2022) — Controle G3 de Discretização Rígida Ótima:** Código aberto mantido, trata nativamente regimes especiais/ausentes e garante monotonicidade por programação matemática. É o contraste mais honesto e rigoroso contra **M1 (Fuzzy-WoE Ruspini)**.
2. **`EBM / InterpretML` (Nori et al., 2019; Lou et al., 2013) + `GAMI-Net` (Yang et al., 2021) — Controles G2 de Modelos Aditivos + Interações:** Ambos possuem código aberto de alta qualidade. Confrontar **M1** e **M2 ($\text{FA}^2\text{M}$)** contra EBM e GAMI-Net (todos sintonizados com orçamento comparável em CV aninhado) elimina qualquer viés de comparação contra baselines fracos.
3. **Protocolo de Calibração e Validação de `Baesens et al. (2026)` + Teste Bayesiano com ROPE de `Gunnarsson et al. (2021)`:** Fornecem o padrão metodológico de 2025–2026 (pré-processamento estritamente *fold*-interno, LightGBM/CatBoost/XGBoost como teto caixa-preta, avaliação conjunta de **ROC-AUC, PR-AUC/AP, Brier Score, LogLoss, ECE, Partial Gini e EMPC/H-measure**, com teste Bayesiano com ROPE para distinguir significância estatística de relevância prática).
4. **Regras Linguísticas Compactas inspiradas em `FARC-HD` (Alcalá-Fdez et al., 2011) e `Two-Layer ARM` (Chen et al., 2018):** Como a literatura fuzzy de crédito sofre de ausência crônica de implementações Python limpas e calibradas, a via mais científica não é portar códigos obsoletos em Java/MATLAB com bases privadas, mas **implementar um sistema de regras fuzzy transparente com controle explícito de complexidade (Gacto et al., 2011) e saída calibrada (Proposta M2)**, contrastado contra um baseline Mamdani/T-S clássico não calibrado (para quantificar o ganho real da ligação logística).
5. **Reprodução Crítica Controlada de `FSVM-CIL` / `IEFSVM` (Batuwita & Palade, 2010; Cho et al., 2019) — Opcional / Diagnóstica:** Apenas em ablação secundária (ou via Proposta M4 escalável), para documentar empiricamente o custo computacional, o colapso de calibração da ponderação assimétrica de folgas e a diferença entre ROC-AUC real e a fórmula equivocada da Eq. (8) de Cho et al. (2019).
