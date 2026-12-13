# Rastreabilidade Bibliográfica, Histórico de Buscas e Mapa de Evidências

**Data de consolidação:** 12 de dezembro de 2026  
**Escopo:** Registro integral e auditável de todas as consultas bibliográficas, verificações em fontes primárias, níveis de acesso efetivamente obtidos, discrepâncias detectadas em documentos anteriores do projeto e mapa consolidado de evidências.

---

## 1. Artefatos Estruturados de Rastreabilidade

Todos os registros primários desta investigação estão armazenados em formato legível por máquina e incluídos no pacote consolidado:

- **Bibliografia BibTeX 100% verificada (87 entradas):** [references.bib](../../results/literature/references.bib) (cópia espelho em [references/literature/references.bib](../../references/literature/references.bib))
- **Registro detalhado de todas as 87 fontes consultadas (autores, título, ano, DOI, URL original, URL consultada, data UTC real de acesso, versão, páginas/seções, informações utilizadas e limitações):** [sources_registry.csv](../../results/literature/sources_registry.csv)
- **Histórico cronológico das buscas e coletas executadas:** [search_history.csv](../../results/literature/search_history.csv)
- **Matriz de auditoria de reprodutibilidade (18 trabalhos × 13 dimensões):** [reproducibility_audit.csv](../../results/literature/reproducibility_audit.csv)
- **Mapa consolidado de evidências (12 famílias: S1–S5 e F1–F7):** [evidence_map.csv](../../results/literature/evidence_map.csv)
- **Base JSON consolidada com metadados CrossRef/OpenAlex:** [verified_corpus_final.json](../../references/literature/verified_corpus_final.json)
- **Registro estruturado das discrepâncias detectadas na Etapa 2:** [stage2_discrepancies_verified.json](../../references/literature/stage2_discrepancies_verified.json)

---

## 2. Composição do Corpus Verificado e Níveis de Acesso

**Fato documentado (resultado computacional da verificação via CrossRef API, OpenAlex API, arXiv, KU Leuven Lirias, Frontiers, Atlantis Press e IEEE OA em `2026-12-12`):**

| Nível de acesso efetivamente obtido | Quantidade | Percentual | Regra de uso neste relatório |
|---|---:|---:|---|
| **Acesso integral** (PDF ou HTML integral lido em primeira mão) | **13** | 14,9% | Auditoria completa de equações, algoritmos, tabelas, notas de rodapé, protocolos de divisão e possíveis vazamentos. |
| **Somente resumo e metadados verificados** (CrossRef + OpenAlex com resumo estruturado) | **40** | 46,0% | Taxonomia, histórico conceitual, posicionamento metodológico e limitações explícitas; detalhes internos sob paywall marcados como não auditáveis em 1ª mão. |
| **Somente metadados verificados** (CrossRef + OpenAlex sem resumo exposto via API) | **34** | 39,1% | Referências clássicas fundamentais (ex.: Zadeh 1965/1975, Bezdek 1981, Tanaka 1982, Hand 2009, Gacto 2011) e registros bibliográficos confirmados sem extrapolar conteúdo não lido. |
| **Total de referências primariamente verificadas** | **87** | **100,0%** | **Zero referências inventadas; zero datas inventadas; zero DOIs não verificados.** |

### Lista Completa dos 13 Trabalhos Lidos em Acesso Integral (12/12/2026)

1. `lessmann2015bench` — Lessmann, Baesens, Seow & Thomas (2015), *EJOR* (manuscrito de autor KU Leuven Lirias, 30 pp., `10.1016/j.ejor.2015.05.030`).
2. `chen2018heloc` — Chen, Lin, Rudin, Shaposhnik, Wang & Wang (2018), `arXiv:1811.12615v1` (12 pp., FICO HELOC).
3. `latinovic2018bcfl` — Latinovic, Dragovic, Bogojevic Arsic & Petrovic (2018), *IJCIS* 11:414–427 (PDF OA Atlantis Press, 14 pp., `10.2991/ijcis.11.1.31`).
4. `cho2019lendingfsvm` — Cho, Chang & Song (2019), *IEEE Access* 7:16925–16939 (PDF OA IEEE, 15 pp., `10.1109/ACCESS.2019.2896474`).
5. `nori2019interpretml` — Nori, Jenkins, Koch & Caruana (2019), `arXiv:1909.09223v1` (9 pp., InterpretML / EBM).
6. `navaspalencia2020optbin` — Navas-Palencia (2020 / v3 dez 2022), `arXiv:2001.08025v3` (23 pp., OptBinning).
7. `gunnarsson2021dl` — Gunnarsson, vanden Broucke, Baesens, Óskarsdóttir & Lemahieu (2021), *EJOR* (preprint KU Leuven Lirias, 30 pp., `10.1016/j.ejor.2021.03.006`).
8. `yang2021gaminet` — Yang, Zhang & Sudjianto (2021), *Pattern Recognition* (`arXiv:2003.07132v2`, 36 pp., GAMI-Net).
9. `kozodoi2022fairness` — Kozodoi, Jacob & Lessmann (2022), *EJOR* (`arXiv:2103.01907v4`, 24 pp., Fairness em Credit Scoring).
10. `raymaekers2022woe` — Raymaekers, Verbeke & Verdonck (2022), *Decision Support Systems* (preprint KU Leuven Lirias, 32 pp., `10.1016/j.dss.2022.113787`).
11. `qu2025tabicl` — Qu, Holzmüller, Varoquaux & Le Morvan (2025), `arXiv:2502.05564v1` (HTML integral, TabICL).
12. `tfm_credit_2026` — Baesens, Goethals, Lessmann et al. (2026), `arXiv:2605.18147v1` (HTML integral, *Foundation Models for Credit Risk Prediction: A Game Changer?*).
13. `bfmghc2026taiwan` — Li, Si, Liu & Song (2026), *Frontiers in Neurorobotics* (HTML OA integral, `10.3389/fnbot.2026.1899676`, BFMGHC).

*(Nota operacional: Em conformidade com a política de "sem cópias grandes" em AGENTS.md (arquivo local), todos os PDFs temporários de terceiros baixados para leitura integral — em especial `cho2019lendingfsvm.pdf` de 17,6 MB — foram removidos do disco após a leitura e extração das evidências, preservando-se apenas os logs leves de acesso e metadados verificados.)*

---

## 3. Discrepâncias Factuais Detectadas em Documentos Anteriores do Projeto

Em cumprimento estrito à diretriz de revisão independente (GEMINI.md (arquivo local): *"Confronte o enunciado com o que os documentos do projeto afirmam. Separe transcrição, inferência e divergência"*), a checagem primária detectou **quatro divergências factuais** em [docs/LITERATURE_REVIEW_PRELIMINARY.md](../LITERATURE_REVIEW_PRELIMINARY.md) e na indexação preliminar:

| ID | Referência | Afirmação anterior / indexada | Fato verificado em fonte primária | Fonte de verificação |
|---|---|---|---|---|
| **D1** | **Akkoç (2012)** | Citado na Etapa 2 com DOI `10.1016/j.ejor.2012.04.017`. | O DOI `10.1016/j.ejor.2012.04.017` pertence a um artigo **não relacionado** (*"Optimizing contracted resource capacity with two advance cancelation options"*, EJOR 2012). O DOI verdadeiro de Akkoç (2012) em *EJOR* 222(1):168–178 é **`10.1016/j.ejor.2012.04.009`**. | CrossRef API & OpenAlex API |
| **D2** | **Zhou (2022)** | Atribuído na Etapa 2 ao periódico *Mathematical Problems in Engineering* (`10.1155/2022/3950210`). | O DOI `10.1155/2022/3950210` (*"Credit Risk Assessment Modeling Method Based on Fuzzy Integral"*, Y. Zhou) foi publicado em ***Mobile Information Systems*** (2022), e não em *Mathematical Problems in Engineering*. | CrossRef API & OpenAlex API |
| **D3** | **Latinovic et al. (2018)** | Referenciado inicialmente sob chave `ignjatovic2018bcfl` (`10.2991/ijcis.11.1.31`). | A leitura integral do PDF da Atlantis Press confirmou que os autores reais são **M. Latinovic, I. Dragovic, V. Bogojevic Arsic & B. Petrovic (2018)**, *IJCIS* 11(1):414–427 (chave corrigida para `latinovic2018bcfl`). | PDF integral Atlantis Press & CrossRef |
| **D4** | **Baesens et al. (2026)** | Indexado no OpenAlex sob o título *"Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison"*. | O texto integral oficial `arXiv:2605.18147v1` (18 mai 2026, 12 autores) possui título oficial ***"Foundation Models for Credit Risk Prediction: A Game Changer?"***. Registramos ambos para rastreabilidade inequívoca. | HTML integral arXiv:2605.18147v1 & OpenAlex |

*(Em respeito à separação de escopo com o outro agente, [docs/LITERATURE_REVIEW_PRELIMINARY.md](../LITERATURE_REVIEW_PRELIMINARY.md) não foi alterado diretamente; as correções ficam formalmente documentadas aqui para eventual incorporação posterior.)*

---

## 4. Resumo do Mapa de Evidências (12 Famílias)

A tabela completa está em [evidence_map.csv](../../results/literature/evidence_map.csv). A visão estrutural abaixo sintetiza onde a evidência é forte versus onde predominam lacunas metodológicas ou achados negativos:

- **Evidência experimental robusta (alta reprodutibilidade / múltiplos benchmarks):**
  - `S1` Scorecards / OptBinning / WoE 2.0 (calibração nativa e auditabilidade regulatória, com limitação de degraus rígidos);
  - `S2` GAMs modernos / EBM / GAMI-Net / Two-Layer ARM (forte equilíbrio interpretabilidade × desempenho, porém ainda pouco avaliados em calibração de PD sob custo assimétrico);
  - `S3` GBDT (XGBoost, LightGBM, CatBoost) e Ensembles Heterogêneos (referência consolidada de precisão e calibração em dados tabulares de crédito);
  - `S4` Tabular Foundation Models (`TabPFNv2`, `TabICL`) — avanço recente real em ROC-AUC zero-shot (especialmente $N \le 8.000$), porém com **achado negativo grave de calibração** em `TabICL` e opacidade total;
  - `S5` Calibração, métricas financeiras (H-measure, EMPC) e equidade (`Separation` vs. lucro).
- **Evidência heterogênea, frequentemente frágil ou enviesada (abordagens fuzzy):**
  - `F3` FRBCS evolutivos / multi-objetivo (FARC-HD, IVTURS, MOEA) e taxonomia de interpretabilidade (Gacto et al., 2011) — **melhor fundamentação conceitual fuzzy**, porém carentes de benchmarks modernos em bases grandes ($N \ge 30.000$) contra EBM/GAMI-Net/GBDT calibrados;
  - `F1` Mamdani / IBA especialista, `F2` ANFIS/Neuro-fuzzy, `F4` FSVM/IEFSVM, `F5` Regressão Logística Fuzzy, `F6` Clustering/Manifold Fuzzy (`BFMGHC 2026`) e `F7` Integrais/Ensembles Fuzzy — sofrem em graus variados de **baixa disponibilidade de código, amostras pequenas/privadas ou subamostradas, ausência de calibração probabilística, falta de testes estatísticos com ROPE, métricas incorretas e alegações não verificadas de interpretabilidade**.
