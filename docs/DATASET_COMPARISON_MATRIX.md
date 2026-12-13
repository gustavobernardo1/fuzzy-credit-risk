# Matriz Comparativa de Bases de Dados e Análise de Sensibilidade — Etapa 2

**Data:** 12 de dezembro de 2026  
**Artefatos reproduzíveis associados:** [comparison.csv](../results/dataset_selection/comparison.csv), [sensitivity_analysis.csv](../results/dataset_selection/sensitivity_analysis.csv), [build_comparison.py](../src/dataset_selection/build_comparison.py) e figura abaixo.

---

## 1. Arquitetura Metodológica da Avaliação: Critérios Eliminatórios vs. Compensatórios

**Decisão metodológica.** Uma base com falhas estruturais graves (ausência de semântica, dados sintéticos sem documentação, agregação macro ou vazamento irremovível) **não pode ser compensada** por grande número de observações ou popularidade em competições. Por isso, a avaliação opera em dois níveis distintos:

### 1.1. Portões Eliminatórios (Não Compensatórios)

| Portão | Critério | O que reprova imediatamente |
|---|---|---|
| **E1 — Semântica mínima** | Dicionário minimamente decodificado de atributos financeiros | Bases totalmente anonimizadas (`Australian Credit A1..A14`, `PAKDD 2010` opaca) |
| **E2 — Microdado individual** | Unidade de observação em nível de tomador/contrato | Estatísticas macro-agregadas (`BCB SCR.data`) |
| **E3 — Autenticidade** | Dados reais ou gerador científico auditável e documentado | Bases simuladas/artificiais de gerador oculto (`Credit Risk Lao Tse`, `Nubank 2018`) |
| **E4 — Alvo e temporalidade** | Definição verificável de inadimplência e separação temporal pré-decisão | Alvo sem horizonte (`Nubank 2018`, `Australian` aprovação); ressalvas severas em `Home Credit` (X/Y ocultos) e `Lending Club` (vazamento/censura) |
| **E5 — Acesso legal e armazenamento** | Obtenção legítima sem contornar DUA/login e compatibilidade local | **Barreira operacional recuperável** (distinta de eliminação científica): `FICO HELOC` (DUA/portal 301), `Home Credit` (Kaggle/2,6 GB), `Freddie Mac` (cadastro/escala), `Give Me Some Credit` (Kaggle), `Bondora` (HTTP 403) |

### 1.2. Escala Explícita dos 14 Critérios Compensatórios (0 a 5)

**Transparência da escala.** As notas de `0` a `5` (com incrementos de `0,5`) representam julgamento estruturado explícito baseado nas evidências documentais e empíricas desta etapa — **não são medidas físicas objetivas** e estão sujeitas a revisão na deliberação com o pesquisador:

- **5,0:** Excelente / padrão de referência sem ressalvas relevantes.
- **4,0:** Forte / adequado com pequenas ressalvas documentadas e tratáveis.
- **3,0:** Moderado / limitações relevantes que exigem mitigação metodológica explícita.
- **2,0:** Fraco / restrições sérias que limitam o uso principal.
- **1,0:** Deficiente / quase inviável no critério.
- **0,0:** Ausente / inaplicável.

---

## 2. Matriz Comparativa Completa (14 Bases × 14 Critérios)

Legenda das colunas numéricas: **SEM** = Qualidade semântica; **AUT** = Autenticidade/procedência; **CON** = Consistência empírica; **ALV** = Clareza do alvo; **TMP** = Disponibilidade temporal; **FZY** = Candidatas fuzzy; **DER** = Potencial de derivadas; **EST** = Qualidade estatística; **BNK** = Benchmarks; **REP** = Reprodutibilidade; **ORI** = Contribuição original; **CMP** = Viabilidade computacional; **DIR** = Direitos/acesso; **VAL** = Validação externa/replicação.

| Base de dados | Status nos Portões (E1–E5) | SEM | AUT | CON | ALV | TMP | FZY | DER | EST | BNK | REP | ORI | CMP | DIR | VAL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Default of Credit Card Clients (UCI 350)** | **Aprovado (Finalista Auditada)** | 4,0 | 4,5 | 3,5 | 4,5 | 4,5 | 4,0 | 4,5 | 4,5 | 5,0 | 5,0 | 4,5 | 5,0 | 5,0 | 3,5 |
| **FICO HELOC (xML Challenge 2018)** | Finalista Condicional (Barreira DUA) | 5,0 | 4,5 | 4,0 | 5,0 | 4,5 | 5,0 | 4,0 | 4,0 | 5,0 | 3,0 | 5,0 | 5,0 | 1,5 | 3,5 |
| **Freddie Mac SFLLD** | Condicional (Cadastro/Escala) | 4,5 | 5,0 | 4,5 | 5,0 | 5,0 | 3,5 | 4,0 | 5,0 | 4,0 | 3,0 | 4,5 | 2,0 | 2,0 | 5,0 |
| **Home Credit Default Risk** | Condicional (Kaggle/Escala/X-Y) | 4,0 | 4,5 | 3,5 | 3,0 | 4,0 | 4,5 | 5,0 | 4,5 | 5,0 | 3,0 | 4,5 | 2,0 | 2,0 | 4,0 |
| **Lending Club Loan Data** | Condicional (Vazamento/Fonte/Escala) | 4,5 | 3,5 | 3,5 | 3,5 | 3,5 | 4,5 | 4,5 | 4,5 | 5,0 | 2,5 | 4,0 | 2,0 | 2,5 | 5,0 |
| **Bondora P2P Lending** | Condicional (HTTP 403/Censura) | 4,0 | 3,5 | 3,0 | 3,5 | 3,5 | 4,0 | 4,0 | 4,0 | 3,5 | 2,5 | 3,5 | 3,0 | 2,0 | 4,0 |
| **SBA National Loan (Li et al., 2018)** | Descartada p/ PF (Domínio PJ) | 3,5 | 5,0 | 3,5 | 4,0 | 3,0 | 2,0 | 2,5 | 4,5 | 3,5 | 4,5 | 3,0 | 3,5 | 4,5 | 4,5 |
| **South German Credit (UCI 573)** | **Aprovado c/ Restrições (Auditada)** | 3,5 | 5,0 | 4,5 | 3,0 | 3,5 | 1,5 | 1,5 | 2,0 | 5,0 | 5,0 | 2,5 | 5,0 | 5,0 | 2,0 |
| **Give Me Some Credit** | Secundária (Anomalias/Kaggle) | 3,5 | 2,5 | 2,0 | 4,5 | 4,0 | 3,5 | 2,5 | 3,5 | 4,5 | 3,0 | 3,0 | 4,5 | 2,0 | 2,5 |
| **BCB SCR.data (Brasil)** | **Eliminada (E2: Agregado)** | 4,0 | 5,0 | 4,5 | 1,0 | 4,0 | 0,0 | 0,5 | 1,0 | 1,0 | 5,0 | 1,0 | 4,5 | 5,0 | 0,5 |
| **PAKDD 2010 (Brasil)** | **Eliminada (E1/E5: Opaca/Extinta)** | 1,5 | 2,5 | 2,0 | 2,5 | 2,5 | 1,5 | 1,0 | 3,5 | 3,0 | 1,5 | 2,0 | 4,5 | 1,0 | 2,0 |
| **Credit Risk Dataset (Lao Tse)** | **Eliminada (E3: Simulada)** | 2,5 | 0,5 | 2,0 | 1,0 | 1,5 | 3,0 | 2,5 | 3,0 | 1,5 | 2,5 | 1,0 | 4,5 | 2,0 | 0,5 |
| **Australian Credit (UCI 143)** | **Eliminada (E1: A1..A14)** | 0,0 | 4,0 | 3,5 | 1,5 | 1,5 | 0,0 | 0,0 | 1,5 | 5,0 | 5,0 | 0,5 | 5,0 | 5,0 | 0,5 |
| **Nubank 2018 (Etapa 1)** | **Reprovada p/ Principal (E3/E4)** | 1,5 | 1,0 | 1,0 | 1,0 | 1,5 | 1,5 | 1,0 | 3,0 | 1,5 | 3,5 | 2,0 | 4,5 | 1,0 | 1,0 |

---

## 3. Análise de Sensibilidade Multicritério (5 Perfis de Pesos)

Para evitar apresentar um vetor de pesos arbitrário como verdade objetiva, foram calculados escores e rankings sob cinco perfis explicitamente distintos (cada vetor soma exatamente 1,00 em [build_comparison.py](../src/dataset_selection/build_comparison.py)):

- **P1 — Equilibrado:** pesos iguais (1/14 ≈ 7,14% por critério).
- **P2 — Prioridade Fuzzy & Semântica:** concentra 61% do peso em SEM (15%), FZY (15%), DER (12%), ALV (10%) e TMP (9%).
- **P3 — Rigor Aberto & Reprodutível:** concentra 57% em AUT (12%), CON (10%), ALV (10%), REP (10%), SEM (8%) e DIR (7%).
- **P4 — Estatística & Escala Temporal:** concentra 48% em EST (14%), TMP (13%), ALV (9%), AUT (8%) e VAL (6%).
- **P5 — Mérito Científico (sem barreira de acesso/computação):** zera CMP (0%) e DIR (0%), concentrando peso no mérito semântico, estatístico e fuzzy para isolar o efeito das barreiras práticas de acesso.

![Análise de sensibilidade multicritério das 14 bases candidatas](../results/dataset_selection/figures/multicriteria_sensitivity.png)

### Tabela de Resultados da Sensibilidade (Resultado Computacional)

| Base de dados | P1 (Equil.) | P2 (Fuzzy) | P3 (Aberto) | P4 (Estat.) | P5 (Mérito puro) | Faixa de Ranking (min–máx) |
|---|---:|---:|---:|---:|---:|---|
| **Default of Credit Card Clients (UCI 350)** | **4,429 (1º)** | 4,325 (2º) | **4,440 (1º)** | 4,295 (2º) | 4,300 (3º) | **1º – 3º** |
| **FICO HELOC (xML Challenge 2018)** | 4,214 (2º) | **4,475 (1º)** | 4,205 (2º) | 4,260 (3º) | **4,530 (1º)** | **1º – 3º** |
| **Freddie Mac SFLLD** | 4,071 (3º) | 4,260 (3º) | 4,115 (3º) | **4,465 (1º)** | 4,460 (2º) | **1º – 3º** |
| **Home Credit Default Risk** | 3,821 (4º) | 4,055 (4º) | 3,765 (4º) | 4,000 (4º) | 4,150 (4º) | **4º – 4º** |
| **Lending Club Loan Data** | 3,786 (5º) | 3,995 (5º) | 3,650 (7º) | 3,965 (5º) | 4,050 (5º) | 5º – 7º |
| **SBA National Loan (PJ)** | 3,679 (6º) | 3,375 (7º) | 3,755 (5º) | 3,765 (6º) | 3,475 (7º) | 5º – 7º |
| **Bondora P2P Lending** | 3,429 (8º) | 3,625 (6º) | 3,365 (8º) | 3,590 (7º) | 3,660 (6º) | 6º – 8º |
| **South German Credit (UCI 573)** | 3,500 (7º) | 3,095 (9º) | 3,715 (6º) | 3,195 (9º) | 3,130 (9º) | 6º – 9º |
| **Give Me Some Credit** | 3,250 (9º) | 3,320 (8º) | 3,215 (9º) | 3,355 (8º) | 3,315 (8º) | 8º – 9º |
| **BCB SCR.data (Eliminada E2)** | 2,643 (10º) | 2,335 (10º) | 3,055 (10º) | 2,520 (10º) | 2,335 (10º) | 10º – 10º |
| **PAKDD 2010 (Eliminada E1/E5)** | 2,214 (12º) | 1,990 (12º) | 2,160 (12º) | 2,330 (11º) | 2,095 (11º) | 11º – 12º |
| **Credit Risk Lao Tse (Eliminada E3)** | 2,000 (13º) | 2,085 (11º) | 1,960 (13º) | 2,010 (13º) | 1,935 (12º) | 11º – 13º |
| **Australian Credit (Eliminada E1)** | 2,357 (11º) | 1,545 (14º) | 2,570 (11º) | 2,015 (12º) | 1,600 (13º) | 11º – 14º |
| **Nubank 2018 (Reprovada E3/E4)** | 1,786 (14º) | 1,580 (13º) | 1,725 (14º) | 1,735 (14º) | 1,510 (14º) | **13º – 14º** |

---

## 4. Interpretação Crítica da Sensibilidade e Justificativas Individuais

1. **Estabilidade do bloco líder (Top 3 invariante):** Independentemente do perfil de pesos (P1 a P5), o bloco de liderança é invariavelmente composto por **UCI Default of Credit Card Clients (UCI 350)**, **FICO HELOC** e **Freddie Mac SFLLD**, seguidos com estabilidade absoluta em 4º lugar por **Home Credit Default Risk**.
2. **O trade-off decisivo entre UCI 350 e FICO HELOC:**
   - **FICO HELOC** vence quando o foco é **pureza semântica fuzzy (P2: 4,475; P5: 4,530)** porque seus 23 preditores de bureau já representam conceitos graduais de risco (utilização, maturidade de crédito, recência de atraso, consultas) sem variáveis demográficas sensíveis. Porém, **cai em P3 (4,205)** por causa do portal oficial desativado (HTTP 301) e do DUA original sem licença aberta de redistribuição.
   - **UCI 350** vence em **P1 (4,429)** e **P3 (4,440)** e **é a única base do bloco líder aprovada em todos os 5 portões (E1–E5)**, com acesso aberto imediato sob CC BY 4.0, 30.000 observações naturais, horizonte claro e forte potencial para atributos financeiros derivados de utilização, amortização e severidade/recorrência de atrasos. Sua penalização em CON (3,5) decorre honestamente da auditoria empírica que expôs os códigos não documentados `-2` e `0` em `PAY_0..PAY_6`.
3. **Por que Freddie Mac SFLLD não supera UCI 350 e FICO HELOC na prática imediata:** Embora lidere em **P4 (4,465)** graças à escala, autenticidade institucional e safras temporais desde 1999, é fortemente penalizada em **CMP (2,0)** e **DIR (2,0)** pelo cadastro/termos obrigatórios e volume massivo, além de refletir crédito hipotecário de longo prazo com conjunto menor de variáveis comportamentais contínuas que FICO HELOC ou UCI 350.
4. **Rebaixamento claro de South German Credit para a pergunta fuzzy:** Apesar de ter nota máxima em procedência corrigida (5,0), reprodutibilidade (5,0) e direitos (5,0), cai para **9º lugar sob P2 (3,095)** e **P5 (3,130)** porque 85% de seus atributos já estão pré-discretizados e o tamanho amostral (N = 1.000) somado à sobreamostragem caso-controle (700/300) restringe fortemente o estudo de conjuntos fuzzy contínuos.
5. **Confirmação quantitativa da inadequação de Nubank 2018 como base principal:** Ocupa a **13ª ou 14ª posição em todos os cinco perfis** (1,510–1,786), demonstrando que a troca de base principal é uma recomendação robusta a qualquer escolha razoável de pesos.
