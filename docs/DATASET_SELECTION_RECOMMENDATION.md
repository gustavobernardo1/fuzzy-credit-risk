# Recomendação Científica Preliminar para Seleção da Base de Dados — Etapa 2

**Data:** 12 de dezembro de 2026  
**Natureza deste documento:** Recomendação técnica preliminar fundamentada nas evidências documentais, empíricas e bibliográficas da Etapa 2. **Nenhuma decisão definitiva substitui a deliberação conjunta com o pesquisador** (conforme Seções 10 e 13 do protocolo). Os dados, divisões e decisões vigentes da Etapa 1 ([DECISIONS.md](../DECISIONS.md)) permanecem inalterados.

---

## 1. Recomendação de Portfólio de Bases

### 1.1. Candidata a Base Principal: **Default of Credit Card Clients — UCI (ID 350)**

**Justificativa fundamentada:**
1. **Única base do bloco líder aprovada em todos os cinco portões eliminatórios (E1–E5):** Real (banco emissor em Taiwan, 2005), 30.000 observações com prevalência natural (22,12%), horizonte de previsão claro e livre de vazamento pós-evento (histórico abr–set/2005 → inadimplência em out/2005), licença aberta **CC BY 4.0**, DOI permanente (`10.24432/C55S3H`), armazenamento leve (~8,5 MB) e **auditoria empírica já concluída** com reserva de teste congelada (n = 6.000, semente `20261212`).
2. **Riqueza genuína para lógica fuzzy e atributos derivados:** Embora não possua renda nem idade de bureau, fornece séries temporais mensais homogêneas em NT$ (`LIMIT_BAL`, `BILL_AMT1..6`, `PAY_AMT1..6`, `PAY_0..PAY_6`) que permitem derivar **7 conceitos financeiros interpretáveis com unidades compatíveis** (utilização recente e média, cobertura de pagamento, recorrência, severidade máxima/média, recência de atraso, tendência e variabilidade do endividamento), perfeitos para testar **G2 (splines/clássicos) vs. G3 (cortes rígidos) vs. G4 (pertinências seletivas) vs. G5 (inferência por regras)** sob alto poder estatístico (n = 24.000 em desenvolvimento).
3. **Mitigação conhecida e auditada das limitações:** A auditoria empírica já identificou e quantificou suas falhas (códigos `-2` e `0` não documentados em 58%–72%, 2,71% de contas totalmente inativas com 37,33% de default, 3,26% com denominador nulo em pagamento/fatura, 6,52% com fatura negativa e 1,11%/0,18% de códigos não documentados em `EDUCATION`/`MARRIAGE`). Essas fragilidades podem ser tratadas explicitamente no desenho experimental (separação de regimes e sensibilidade) em vez de permanecerem ocultas.

### 1.2. Candidatas a Bases Complementares (por ordem de prioridade científica)

1. **Complementar 1 (Prioritária, condicionada a obtenção legítima pelo pesquisador): FICO HELOC (Explainable Machine Learning Challenge, 2018)**
   - **Por que é o par científico ideal para UCI 350:** Lidera os perfis de sensibilidade **P2 (Prioridade Fuzzy & Semântica: 4,475)** e **P5 (Mérito Científico puro: 4,530)**. Complementa exatamente o que falta na UCI 350: representa **risco de novos solicitantes** em **horizonte de 24 meses (90+ dias)**, com atributos de **bureau de crédito** (maturidade do histórico, consultas recentes, percentual de adimplência, utilização rotativa e parcelada), sem variáveis demográficas protegidas e com forte literatura XAI (Chen et al., 2018; Rudin & Shaposhnik, 2023).
   - **Condição obrigatória:** Só incorporar caso o pesquisador obtenha cópia por canal institucional/acadêmico legítimo ou verifique explicitamente os termos de uso vigentes junto à FICO/repositório autorizado (sem contornar o DUA) e registre ressalva sobre a prevalência quase balanceada (~52% Bad).
2. **Complementar 2 (Alternativa aberta ou para teste de renda/comprometimento):**
   - **Se prioridade for acesso 100% aberto imediato (sem cadastro):** **South German Credit (UCI ID 573)** pode atuar *exclusivamente* como **referência histórica corrigida** (para diálogo com a literatura clássica de credit scoring fuzzy pós-Grömping 2019), reconhecendo explicitamente que não serve para validar fuzzificação contínua ampla devido à pré-discretização de 85% das variáveis, $N=1.000$ e sobreamostragem caso-controle (700/300).
   - **Se o pesquisador dispuser de conta Kaggle e espaço em D: (~3 GB) numa fase posterior:** **Home Credit Default Risk** (ou um recorte maduro de **Lending Club** com validação *out-of-time* por `issue_d`) oferece o componente ausente em UCI 350 e FICO HELOC: **renda e razão prestação/renda**, mediante mitigação rigorosa de vazamento/censura e isolamento dos scores opacos (`EXT_SOURCE_1..3` / `grade`).

### 1.3. Papel Recomendado para a Base Nubank Data Challenge 2018 (Etapa 1)

**Recomendação:** **Não utilizá-la como base principal** de desenvolvimento ou validação de modelos fuzzy. Em todos os cinco perfis da análise de sensibilidade, ocupou a **13ª ou 14ª posição entre 14 bases** (1,510–1,786), sendo reprovada nos portões eliminatórios E3 (dados artificiais de gerador desconhecido) e E4 (alvo sem horizonte e instante incerto de `credit_limit`/scores).

**Papel científico preservado e valioso:** Manter a investigação completa da Etapa 1 como **estudo de caso metodológico e capítulo/apêndice de auditoria científica**, demonstrando empiricamente:
- Como vazamentos de pré-processamento e sobreamostragem pré-split produzem métricas ilusórias (98% vs. ~0,70 AUC natural);
- Por que a auditabilidade semântica e de procedência deve preceder qualquer modelagem fuzzy;
- Eventualmente, executar apenas a verificação isolada da hipótese **H6** (quantificação do viés de sobreposição por reamostragem em simulação controlada), caso seja de interesse para a seção metodológica do trabalho.

### 1.4. Alternativas Descartadas e Respectivas Justificativas

| Base descartada | Motivo científico ou operacional do descarte |
|---|---|
| **Statlog Australian Credit (UCI 143)** | Eliminada em E1: 100% anonimizada (`A1..A14`), zero interpretabilidade linguística; alvo é aprovação, não inadimplência. |
| **Credit Risk Dataset (Kaggle — Lao Tse)** | Eliminada em E3: explicitamente simulada sem processo gerador, instituição ou horizonte temporal documentados. |
| **BCB SCR.data (Brasil)** | Eliminada em E2: séries estatísticas macro-agregadas (sigilo bancário LC 105/2001), inviável para classificação individual. |
| **PAKDD 2010 (Brasil)** | Eliminada em E1/E5: portal oficial extinto, sem licença ativa e atributos parcialmente anonimizados/opacos. |
| **Give Me Some Credit (Kaggle 2011)** | Apenas 10 variáveis, instituição não identificada, anomalias graves não documentadas (`96`/`98` em atrasos, distorção de `DebtRatio`) e acesso autenticado. |
| **SBA National Loan (Li et al., 2018)** | Domínio de crédito garantido para pequenas empresas (PJ), sem dados de renda/fluxo ou histórico comportamental de pagamento, além de risco de vazamento em `Term`. |
| **Bondora P2P Lending** | Endpoint oficial `LoanData.zip` retorna HTTP 403 Forbidden (dump descontinuado); heterogeneidade multi-país e censura. |
| **Freddie Mac SFLLD** | Altíssima qualidade institucional, mas cadastro/termos obrigatórios, volume massivo (dezenas de GB) e escopo estritamente hipotecário menos alinhado à variedade comportamental de crédito de varejo. |

---

## 2. Análise das Estratégias de Desenho da Pesquisa: A vs. B vs. C

A Seção 10 pede avaliar qual arquitetura de estudo é cientificamente mais adequada:

- **Estratégia A — Pesquisa inteira em uma única base bem documentada (UCI 350):**
  - *Prós:* Máxima profundidade matemática, controle total de ablações (G1–G6), reprodutibilidade 100% aberta sob CC BY 4.0, zero risco de dispersão de recursos computacionais.
  - *Contras:* Generalização metodológica restrita a um único produto (cartão de crédito rotativo comportamental), um país (Taiwan), um horizonte curto (1 mês) e ausência de variáveis de renda/bureau. Um resultado positivo ou negativo pode refletir particularidades daquela carteira.
- **Estratégia B — Desenvolver a metodologia em uma base principal (UCI 350) e avaliar sua aplicação em uma base complementar distinta (preferencialmente FICO HELOC se obtida legalmente, ou Home Credit/Lending Club maduro em recorte controlado):**
  - *Prós:* Combina **profundidade** na base principal (onde se executa o protocolo completo G1–G6, sensibilidade de pertinências, calibração, robustez e interpretabilidade) com **teste de transferibilidade metodológica** em um problema estruturalmente diferente (ex.: de *comportamento mensal de cartão em 1 mês* para *bureau de novos solicitantes HELOC em 24 meses*). Permite responder com muito mais força à pergunta científica *"Em quais condições a abordagem fuzzy oferece vantagens?"*.
  - *Contras:* Exige resolver o acesso legítimo à base complementar e duplicar o cuidado para evitar vazamento e comparações espúrias.
- **Estratégia C — Metodologia geral avaliada simultaneamente em múltiplas bases (3+ bases):**
  - *Prós:* Maior amplitude empírica em estilo *benchmark* (como Lessmann et al., 2015).
  - *Contras:* Forte risco de superficialidade semântica — tentar "padronizar" a fuzzificação em 4–5 bases heterogêneas induz exatamente o vício da **fuzzificação automática/indiscriminada por quantis**, enfraquecendo a construção conceitual rigorosa de atributos derivados e regras interpretáveis que é o diferencial desta pesquisa.

### Distinção Epistemológica Obrigatória
**Replicação metodológica $\neq$ Validação externa direta.** Aplicar o mesmo *protocolo científico* (construção seletiva de conjuntos fuzzy + controles G2/G3/G4/G5) à UCI 350 (cartão Taiwan, 1 mês, clientes existentes) e à FICO HELOC (HELOC EUA, 24 meses, novos solicitantes) **não constitui validação externa de um mesmo modelo treinado**, pois as populações, produtos, janelas, variáveis resposta e espaços de atributos são distintos. Trata-se de **avaliação da generalizabilidade da metodologia** sob regimes distintos de risco de crédito. Para validação temporal/externa de um *mesmo* modelo, seria necessário uma base com múltiplas safras cronológicas (como Lending Club ou Freddie Mac).

### Estratégia Recomendada: **Estratégia B (com fallback rigoroso para Estratégia A)**
1. **Fase imediata (após aprovação do pesquisador):** Executar todo o desenvolvimento metodológico rigoroso (G1–G6) na **UCI Default of Credit Card Clients (ID 350)** — já auditada, aberta (CC BY 4.0) e com reserva congelada.
2. **Segunda fase (replicação metodológica):** Aplicar o mesmo protocolo experimental a **uma única base complementar estruturalmente contrastante** — idealmente **FICO HELOC** (se obtida por canal oficial/autorizado) ou, alternativamente, um recorte temporal maduro de **Lending Club** (que adicionalmente permitiria testar **validação temporal out-of-time** e variáveis de renda/DTI) ou **Home Credit** (se o pesquisador optar por baixá-la via Kaggle).
3. Caso nenhuma base complementar com acesso/licença satisfatória seja incorporada, a **Estratégia A sobre UCI 350** (com South German Credit UCI 573 restrita a nota histórica comparativa) já constitui um estudo cientificamente sólido e integralmente reprodutível.

---

## 3. Questões que Exigem Deliberação do Pesquisador Antes da Etapa 3

Nenhuma das escolhas abaixo foi fixada nesta etapa; todas aguardam sua decisão:

1. **Aprovação da troca de base principal:** Concorda em adotar **UCI Default of Credit Card Clients (ID 350)** como base principal (rebaixando Nubank 2018 a estudo de caso metodológico de auditoria) e registrar formalmente essa mudança em [DECISIONS.md](../DECISIONS.md)?
2. **Escolha da estratégia (A vs. B) e da base complementar:**
   - Deseja seguir a **Estratégia B**? Em caso afirmativo, qual complementar prefere viabilizar: (i) obter **FICO HELOC** por canal acadêmico/institucional autorizado, (ii) baixar **Home Credit Default Risk** via sua conta Kaggle (considerando ~2,6 GB em D:), (iii) obter um snapshot verificado de **Lending Club** (para incluir renda/DTI e validação temporal *out-of-time*), ou (iv) restringir-se nesta fase à **Estratégia A** apenas com bases CC BY 4.0 abertas (UCI 350 principal + nota sobre UCI 573)?
3. **Tratamento dos achados da auditoria na UCI 350:**
   - Como deseja tratar os códigos não documentados `-2` e `0` em `PAY_0..PAY_6` (ex.: manter indicadores explícitos de regime separados dos atrasos `>= 1` vs. análise de sensibilidade)?
   - Deve-se manter os 2,71% de contas totalmente inativas nos 6 meses (com taxa de default anômala de 37,33%) na coorte principal com flag explícito, fazendo ablação de sensibilidade sem elas?
   - Confirma a exclusão das variáveis demográficas sensíveis (`SEX`, `AGE`, `MARRIAGE`, `EDUCATION`) do núcleo de regras fuzzy (mantendo-as apenas em eventual trilha de controle/auditoria)?
4. **Decisões matemáticas reservadas (herdadas de [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md)):**
   - Métrica primária (AP, Brier score, ou coprimárias com controle de multiplicidade) e margem mínima de relevância prática;
   - Origem das âncoras das funções de pertinência (referências financeiras de domínio como utilização 30%/70%/100% e atraso 1/2/3 meses vs. quantis aprendidos exclusivamente no treino interno);
   - Limite máximo de regras e critérios objetivos de interpretabilidade para G5 (Mamdani/Sugeno).

---

## 4. Próximos Passos Propostos (Após Deliberação)

1. Registrar em [DECISIONS.md](../DECISIONS.md) as novas decisões (D09+) sobre base principal, estratégia A/B, exclusão ética de demográficas e tratamento de códigos `-2`/`0` na UCI 350.
2. Construir o *pipeline* limpo de engenharia de atributos derivados da UCI 350 **estritamente no conjunto de desenvolvimento (n = 24.000)**, com validação cruzada estratificada aninhada e registro completo em `experiments/`.
3. Executar primeiro os baselines convencionais (**G1/G2**, incluindo regressão logística, *splines*, árvore, Random Forest e boosting) e o controle de discretização rígida (**G3**) antes de introduzir a representação fuzzy seletiva (**G4**) e a inferência por regras (**G5**).
4. Manter a reserva de teste de 6.000 observações da UCI 350 **completamente lacrada** até o congelamento definitivo de todos os modelos finalistas.
