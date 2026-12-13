# Revisão Preliminar da Literatura Científica — Etapa 2

**Data:** 12 de dezembro de 2026  
**Objetivo:** Mapear o estado da arte em *credit scoring*, previsão de inadimplência, sistemas de inferência fuzzy (Mamdani, Takagi–Sugeno, ANFIS, FRBCS), seleção de atributos fuzzy e interpretabilidade/XAI sobre as bases finalistas e correlatas, identificando falhas metodológicas recorrentes e oportunidades concretas de contribuição científica original.  
**Regra de integridade bibliográfica:** Todas as referências abaixo possuem DOI ou identificador primário verificado nesta etapa. Resultados numéricos publicados em diferentes estudos **não são tratados como diretamente comparáveis** quando empregam divisões, populações, métricas, balanceamentos ou protocolos distintos.

---

## 1. Fundamentos Teóricos de Sistemas Fuzzy e Interpretabilidade

1. **Zadeh, L. A. (1965).** *Fuzzy sets.* Information and Control, 8(3), 338–353.  
   DOI: `10.1016/S0019-9958(65)90241-X`  
   *Relevância:* Define pertinência gradual $\mu_A: X \to [0,1]$ como generalização de conjuntos clássicos, distinguindo vagueza conceitual de probabilidade.
2. **Zadeh, L. A. (1975).** *The concept of a linguistic variable and its application to approximate reasoning—I.* Information Sciences, 8(3), 199–249.  
   DOI: `10.1016/0020-0255(75)90036-5`  
   *Relevância:* Formaliza variáveis linguísticas e partições graduais que sustentam a representação seletiva de conceitos financeiros.
3. **Mamdani, E. H. (1974).** *Application of fuzzy algorithms for control of simple dynamic plant.* Proceedings of the Institution of Electrical Engineers, 121(12), 1585–1588.  
   DOI: `10.1049/piee.1974.0328`  
   *Relevância:* Arquitetura clássica de inferência com antecedentes e consequentes linguísticos (alta transparência semântica, porém sujeita à explosão combinatória de regras).
4. **Takagi, T., & Sugeno, M. (1985).** *Fuzzy identification of systems and its applications to modeling and control.* IEEE Transactions on Systems, Man, and Cybernetics, SMC-15(1), 116–132.  
   DOI: `10.1109/TSMC.1985.6313399`  
   *Relevância:* Inferência com antecedentes fuzzy e consequentes funcionais (constantes ou lineares locais), oferecendo melhor aproximação numérica com perda parcial de interpretabilidade linguística direta.
5. **Jang, J.-S. R. (1993).** *ANFIS: Adaptive-network-based fuzzy inference system.* IEEE Transactions on Systems, Man, and Cybernetics, 23(3), 665–685.  
   DOI: `10.1109/21.256541`  
   *Relevância:* Acopla aprendizagem híbrida (gradiente + mínimos quadrados) a sistemas Takagi–Sugeno. Na prática de *credit scoring*, frequentemente sofre com sobreajuste, maldição da dimensionalidade ($m^p$ regras) e perda de interpretabilidade quando as funções de pertinência se sobrepõem ou invertem após otimização livre.
6. **Ishibuchi, H., & Nojima, Y. (2007).** *Analysis of interpretability-accuracy tradeoff of fuzzy systems by multiobjective fuzzy genetics-based machine learning.* International Journal of Approximate Reasoning, 44(1), 4–31.  
   DOI: `10.1016/j.ijar.2006.01.004`  
   *Relevância:* Demonstra empiricamente o *trade-off* explícito entre número/comprimento de regras e acurácia em classificadores baseados em regras fuzzy (FRBCS).
7. **Gacto, M. J., Alcalá, R., & Herrera, F. (2011).** *Interpretability of linguistic fuzzy rule-based systems: An overview of interpretability measures.* Information Sciences, 181(20), 4340–4360.  
   DOI: `10.1016/j.ins.2011.02.021`  
   *Relevância:* Sistematiza a taxonomia de interpretabilidade em quatro quadrantes: complexidade da base de regras, complexidade da base de dados, semântica da base de dados (distinguibilidade, normalidade, cobertura, ordenação das pertinências) e semântica das regras (consistência e não contradição). Fundamenta a crítica à ideia ingênua de que "poucas regras = boa interpretabilidade".
8. **Sanz, J. A., Fernández, A., Bustince, H., & Herrera, F. (2013).** *IVTURS: A linguistic fuzzy rule-based classification system based on a new interval-valued fuzzy reasoning method with tuning and rule selection.* IEEE Transactions on Fuzzy Systems, 21(3), 399–411.  
   DOI: `10.1109/TFUZZ.2013.2243153`  
   *Relevância:* Exemplo de referência em FRBCS modernos com ajuste e seleção de regras visando preservar legibilidade linguística.
9. **Alonso, J. M., Castiello, C., Magdalena, L., & Mencar, C. (2021).** *Explainable Fuzzy Systems: Paving the Way from Interpretable Fuzzy Systems to Explainable AI Systems.* Studies in Computational Intelligence, Vol. 970, Springer.  
   DOI: `10.1007/978-3-030-71098-9`  
   *Relevância:* Conecta diretamente sistemas fuzzy interpretáveis à agenda contemporânea de XAI (explicabilidade intrínseca vs. *post-hoc*).

---

## 2. Benchmarks Convencionais e Interpretabilidade em Risco de Crédito

10. **Baesens, B., Setiono, R., Mues, C., & Vanthienen, J. (2003).** *Using neural network rule extraction and decision tables for credit-risk evaluation.* Management Science, 49(3), 312–329.  
    DOI: `10.1287/mnsc.49.3.312.12739`  
    *Relevância:* Estudo seminal de extração de regras e tabelas de decisão compreensíveis em risco de crédito.
11. **Yeh, I.-C., & Lien, C.-H. (2009).** *The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients.* Expert Systems with Applications, 36(2), 2473–2480.  
    DOI: `10.1016/j.eswa.2007.12.020`  
    *Relevância:* Artigo de origem da base **UCI Default of Credit Card Clients (ID 350)**. Propõe o *Sorting Smoothing Method* para avaliar a qualidade probabilística (*calibration/accuracy of PD*) em vez de acurácia binária pura — antecipando a preocupação moderna com calibração probabilística (Brier/log-loss) no lugar de apenas discriminação.
12. **Lessmann, S., Baesens, B., Seow, H.-V., & Thomas, L. C. (2015).** *Benchmarking state-of-the-art classification algorithms for credit scoring: An update of research.* European Journal of Operational Research, 247(1), 124–136.  
    DOI: `10.1016/j.ejor.2015.05.030`  
    *Relevância:* Grande estudo comparativo em múltiplas bases (incluindo German Credit e Australian Credit), mostrando que *ensembles* heterogêneos e *gradient boosting* superam classificadores individuais em AUC, Brier e *H-measure*, mas que regressão logística regularizada permanece altamente competitiva em bases tabulares pequenas/moderadas.
13. **Grömping, U. (2019).** *South German Credit Data: Correcting a Widely Used Data Set.* Report 4/2019, Reports in Mathematics, Physics and Chemistry, Beuth University of Applied Sciences Berlin (ISSN 2190-3913); dataset DOI: `10.24432/C5QG88` (e registro anterior `10.24432/C5X89F`).  
    *Relevância:* Expõe erros graves de codificação no tradicional Statlog German Credit (inclusive inversões de sentido em histórico de crédito e conta corrente), invalidando interpretações semânticas de dezenas de artigos antigos de regras fuzzy e *fairness* que utilizaram a tabela de códigos defeituosa.
14. **Rudin, C. (2019).** *Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead.* Nature Machine Intelligence, 1(5), 206–215.  
    DOI: `10.1038/s42256-019-0048-x`  
    *Relevância:* Argumento estrutural a favor de modelos intrinsecamente interpretáveis em decisões de alto impacto como crédito, criticando explicações *post-hoc* (como LIME/SHAP) por falta de fidelidade garantida.
15. **Chen, C., Lin, K., Rudin, C., Shaposhnik, Y., Wang, S., & Wang, T. (2018).** *An Interpretable Model with Globally Consistent Explanations for Credit Risk.* arXiv preprint (vencedor do FICO xML Challenge 2018).  
    DOI: `10.48550/arXiv.1811.12615`  
    *(Versão expandida em periódico: Rudin, C., & Shaposhnik, Y., 2023, Journal of Machine Learning Research, 24(16), 1–44; SSRN DOI `10.2139/ssrn.3395422`; e síntese metodológica em Rudin et al., 2022, Statistics Surveys, 16, 1–85, DOI `10.1214/21-SS133`.)*  
    *Relevância:* Demonstra diretamente sobre a base **FICO HELOC** que um modelo aditivo hierárquico de duas camadas (subescalas financeiras interpretáveis) alcança desempenho preditivo essencialmente equivalente ao de *gradient boosting* e redes neurais, mantendo explicações globalmente consistentes.
16. **Gunnarsson, B. R., Vanden Broucke, S., Baesens, B., Óskarsdóttir, M., & Lemahieu, W. (2021).** *Deep learning for credit scoring: Do or don't?* European Journal of Operational Research, 295(1), 292–305.  
    DOI: `10.1016/j.ejor.2021.03.006`  
    *Relevância:* Confirma que *gradient boosted decision trees* (XGBoost/LightGBM) permanecem o padrão-ouro em dados tabulares de crédito, superando ou igualando arquiteturas profundas com custo muito menor.
17. **Moscato, V., Picariello, A., & Sperlí, G. (2021).** *A benchmark of machine learning approaches for credit score prediction.* Expert Systems with Applications, 165, 113986.  
    DOI: `10.1016/j.eswa.2020.113986`  
    *Relevância:* Benchmark comparativo focado em empréstimos P2P (Lending Club) combinando modelos clássicos, técnicas de balanceamento e explicabilidade.
18. **Serrano-Cinca, C., Gutiérrez-Nieto, B., & López-Palacios, L. (2015).** *Determinants of default in P2P lending.* PLoS ONE, 10(10), e0139427.  
    DOI: `10.1371/journal.pone.0139427`  
    *Relevância:* Análise empírica clássica dos determinantes financeiros de inadimplência em P2P (grau de risco, finalidade, renda, DTI, histórico).
19. **Li, M., Mickel, A., & Taylor, S. (2018).** *“Should This Loan be Approved or Denied?”: A Large Dataset with Class Assignment Guidelines.* Journal of Statistics Education, 26(1), 55–66.  
    DOI: `10.1080/10691898.2018.1434342`  
    *Relevância:* Origem da base nacional SBA de crédito a pequenas empresas (PJ).

---

## 3. Sistemas Fuzzy, Neuro-Fuzzy e Híbridos em Risco de Crédito

20. **Hoffmann, F., Baesens, B., Martens, J., Put, F., & Vanthienen, J. (2002).** *Comparing a genetic fuzzy and a neurofuzzy classifier for credit scoring.* International Journal of Intelligent Systems, 17(11), 1067–1083.  
    DOI: `10.1002/int.10052`  
    *Relevância:* Contrasta classificadores fuzzy evolutivos e neuro-fuzzy (NEFCLASS) em bases de crédito, evidenciando o compromisso entre número de regras e precisão.
21. **Hoffmann, F., Baesens, B., Mues, C., Van Gestel, T., & Vanthienen, J. (2007).** *Inferring descriptive and approximate fuzzy rules for credit scoring using evolutionary algorithms.* European Journal of Operational Research, 177(1), 540–555.  
    DOI: `10.1016/j.ejor.2005.09.044`  
    *Relevância:* Distingue regras fuzzy *descritivas* (partição linguística compartilhada globalmente — mais interpretáveis) de regras *aproximativas* (pertinências livres por regra — mais precisas, porém opacas), mostrando que a perda de precisão das regras descritivas pode ser pequena quando bem selecionadas.
22. **Akkoç, S. (2012).** *An empirical comparison of conventional techniques, neural networks and the three stage hybrid Adaptive Neuro Fuzzy Inference System (ANFIS) model for credit scoring analysis: The case of Turkish credit card data.* European Journal of Operational Research, 222(1), 168–178.  
    DOI: `10.1016/j.ejor.2012.04.017`  
    *Relevância:* Propõe seleção prévia de atributos (via regressão logística e MARS) antes do ajuste de um ANFIS em cartões de crédito, buscando mitigar a explosão de regras.
23. **Zhou, M. (2022).** *Credit risk assessment modeling method based on fuzzy integral and SVM.* Mathematical Problems in Engineering, 2022, 3950210.  
    DOI: `10.1155/2022/3950210`  
    *Relevância:* Exemplo de abordagem híbrida recente integrando agregação por integral fuzzy e máquinas de vetores de suporte.

---

## 4. Falhas Metodológicas Recorrentes na Literatura de Credit Scoring Fuzzy

A análise crítica da literatura levantada revela **seis falhas metodológicas sistemáticas** que nossa pesquisa precisa evitar rigorosamente:

1. **Ausência de controle de discretização rígida e de bases suaves clássicas (G3 e G2):** A grande maioria dos artigos compara um sistema fuzzy/ANFIS apenas contra regressão logística linear simples ou árvore rasa, sem testar se um ganho aparente sobre o modelo linear provém simplesmente de não linearidade capturável igualmente por *splines*, *GAMs* ou discretização rígida nos mesmos pontos de corte (hipóteses H1 e H2 de [HYPOTHESES.md](../HYPOTHESES.md)).
2. **Fuzzificação universal e acrítica:** Muitos estudos aplicam partições triangulares ou *Fuzzy C-Means* sobre todas as variáveis numéricas (inclusive códigos ordinais, variáveis anonimizadas como `A1..A14` do Australian Credit ou códigos com sentinelas não tratadas como `-2` em UCI 350 e `-7/-8/-9` em FICO HELOC), destruindo o significado linguístico.
3. **Vazamento por reamostragem (SMOTE/oversampling) e normalização antes da validação cruzada:** Especialmente comum em artigos aplicados sobre UCI Default of Credit Card Clients e Kaggle, inflando artificialmente AUC/F1 e destruindo a calibração probabilística (exatamente o defeito auditado no notebook da Etapa 1).
4. **Uso do Statlog German Credit defeituoso (pré-Grömping 2019) como prova de interpretabilidade:** Dezenas de artigos publicaram regras linguísticas em *German Credit* baseadas em codificações invertidas, sem perceber que os códigos atribuídos ao histórico de crédito e conta corrente estavam errados.
5. **Foco exclusivo em acurácia ou ROC-AUC, ignorando calibração probabilística e robustez:** Raros estudos fuzzy reportam **Brier score**, **Average Precision (AP)** sob prevalência natural, curvas de confiabilidade ou estabilidade sob pequenas perturbações de entrada (hipótese H3).
6. **Alegação não testada de interpretabilidade:** Muitos trabalhos declaram superioridade explicativa apenas por usarem regras `SE–ENTÃO`, sem medir cobertura, conflito entre regras, ativação nula, distinguibilidade das pertinências (Gacto et al., 2011) ou compreensão humana em casos limítrofes.

---

## 5. Lacunas Abertas e Oportunidades de Contribuição Científica Original

À luz dessas limitações, nossa investigação posiciona-se com **quatro contribuições originais claras e testáveis**:

1. **Isolamento causal da representação fuzzy seletiva (Protocolo G2 vs. G3 vs. G4):** Contrastar a representação fuzzy seletiva *exclusivamente em atributos financeiramente fundamentados* contra (i) discretização rígida nos mesmos pontos âncora (G3) e (ii) bases suaves convencionais como *splines* de complexidade equivalente (G2), mantendo fixos classificador, partições, pré-processamento e orçamento computacional.
2. **Avaliação multidimensional rigorosa sob prevalência natural:** Ir além de ROC-AUC, incorporando **Average Precision (AP)**, **calibração probabilística (Brier score, log-loss, intercepto/inclinação)**, **robustez a perturbações/arredondamento** nas fronteiras (H3) e **métricas formais de qualidade da base de regras** (Gacto et al., 2011: cobertura, conflito, ativação nula, distinguibilidade).
3. **Saneamento semântico explícito de códigos especiais e regimes:** Tratar rigorosamente os regimes não documentados (`-2` e `0` em UCI 350; `-7/-8/-9` em FICO HELOC caso incorporada), evitando que sentinelas contaminem pertinências contínuas — lacuna amplamente negligenciada na literatura aplicada.
4. **Engenharia de atributos comportamentais interpretáveis em janela mensal (UCI 350):** Investigar sistematicamente se conceitos comportamentais derivados de séries de 6 meses (utilização rotativa, cobertura de pagamento, recorrência, severidade, recência e tendência de endividamento) oferecem um domínio onde transições suaves e regras linguísticas compostas produzem vantagens reais — ou documentar honestamente resultados nulos/negativos caso contrapontos clássicos sejam igualmente eficazes.
