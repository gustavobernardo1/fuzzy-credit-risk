# 08 · Onze leituras para orientar a conversa

**Seleção narrativa.** Partimos do registro de 87 entradas da revisão de Neon, de sua auditoria de reprodutibilidade e dos apontamentos matemáticos e bibliográficos de Astra. Selecionamos textos que resolvem uma dúvida da aula e acrescentamos duas aplicações convencionais com identificação explícita da UCI. As propostas avançadas da etapa 3 continuam como possibilidades. Não fizemos busca sistemática nova nem meta-análise.

[Registro com títulos, autoria, DOI, URLs, data, versão e localização](../../results/stage04/fontes.csv) · [BibTeX](../../results/stage04/referencias.bib) · [Mapa de evidências](../../results/stage04/evidencias.csv). Acesso em 12/12/2026, incluindo consultas registradas nas etapas anteriores. “Texto” indica verificação das partes citadas em versão integral disponível. “Parcial” delimita as páginas efetivamente usadas. “Resumo” não sustenta detalhes de protocolo. Resultados atribuídos aos autores não foram reproduzidos aqui.

## Conceitos e compreensão do modelo

### 1. [Zadeh (1965) · Fuzzy sets](https://doi.org/10.1016/S0019-9958%2865%2990241-X)

**Parcial, resumo e p. 338.** Formaliza classes de fronteira gradual por funções com valores em [0,1]. O resultado relevante é uma linguagem matemática que inclui o indicador clássico como caso particular. Artigo teórico, sem base de crédito ou código necessário à definição. Não determina onde começa um atraso recorrente. Ler para explicar como um dado exato admite grau parcial.

### 2. [Zadeh (1975) · A variável linguística, parte I](https://doi.org/10.1016/0020-0255%2875%2990036-5)

**Resumo e excerto editorial.** Define valores expressos em palavras, um universo, regras de formação e uma interpretação por conjuntos fuzzy. A formalização permite diferenciar o número de meses do significado de “muitos”. Base empírica e software não se aplicam à definição. A semântica local precisa de justificativa própria. Não atribuímos ao artigo a nossa função linear.

### 3. [Mamdani (1974) · Controle de uma planta dinâmica](https://doi.org/10.1049/piee.1974.0328)

**Resumo preservado em OpenAlex.** Implementa em computador um interpretador de condicionais fuzzy para controlar em tempo real um motor a vapor de laboratório. O resumo documenta a aplicação prática, sem permitir extrair daqui precisão ou superioridade. Dados instrumentais e programa não foram verificados. A contribuição para nosso exemplo é o raciocínio por regras. Os detalhes de corte e centroide seguem a [referência técnica](https://la.mathworks.com/help/fuzzy/fuzzy-inference-process.html).

### 4. [Takagi e Sugeno (1985) · Identificação de sistemas](https://doi.org/10.1109/TSMC.1985.6313399)

**Parcial, pp. 116–117 e resumo.** Constroem um modelo por regiões fuzzy com relações locais lineares e identificação a partir de entradas e saídas. Discutem tratamento de água e conversor siderúrgico. O resultado de interesse é a composição das saídas locais. Não verificamos dados ou código industrial. Serve para entender por que a saída de uma regra pode ser uma função, diferentemente do consequente por área do nosso exemplo.

### 5. [Gacto, Alcalá e Herrera (2011) · Interpretabilidade de sistemas linguísticos](https://doi.org/10.1016/j.ins.2011.02.021)

**Resumo e excertos da introdução.** Organizam medidas de interpretabilidade cruzando complexidade e semântica com base de regras e partições. Tratam de cobertura e distinguibilidade. Revisão metodológica, sem necessidade de uma coorte única ou código para aplicar a distinção. A taxonomia não valida a matriz de avaliação nem mede a compreensão humana dos termos. Ela fundamenta a investigação da interpretabilidade semântica.

### 6. [Hunt, Haas e Brown (1995) · Inferência fuzzy e splines](https://pubmed.ncbi.nlm.nih.gov/7496588/)

**Resumo.** Estudam equivalência funcional entre sistemas de inferência e redes de splines. O resultado reportado estabelece casos em que as representações coincidem. Não extrapolamos as condições a todo Mamdani. Exemplos empíricos e código não conferidos. A demonstração particular do relatório 04 e o controle numérico C1 evitam atribuir à linguagem um efeito que a interpolação também produz.

## Crédito, modelos e reprodutibilidade

### 7. [Yeh e Lien (2009) · Probabilidade de default em cartões](https://doi.org/10.1016/j.eswa.2007.12.020)

**Texto, §3.1, e resumo da UCI.** Comparam seis técnicas e estimam uma referência por ordenação e suavização. Relatam maior coeficiente de determinação para a rede neural na regressão das frequências suavizadas sobre as previsões, com intercepto próximo de 0 e inclinação próxima de 1. A referência é estimada e não observa a probabilidade individual verdadeira. O artigo reporta 25 mil casos em Taiwan. O depósito público tem 30 mil. Código original não localizado na auditoria. É a fonte histórica para entender o horizonte e uma razão para discutir calibração.

### 8. [Lessmann, Baesens, Seow e Thomas (2015) · Comparação de classificadores de crédito](https://doi.org/10.1016/j.ejor.2015.05.030)

**Texto, manuscrito aceito auditado por Neon, `2–6.** Comparam 41 classificadores em oito bases de crédito, sob múltiplas métricas. Combinações heterogêneas aparecem entre os melhores resultados médios e a ordenação depende da métrica. Três bases eram proprietárias segundo o registro. Não se identificou no manuscrito código suficiente para refazer tudo. A descrição do pré-processamento exige conferir em que momento foi ajustado. A lição é registrar orçamento e divisões e manter alternativas simples.

### 9. [Bhandary e Ghosh (2025) · Métodos estatísticos e ML na UCI](https://www.mdpi.com/1911-8074/18/1/23)

**Texto, resumo, processamento, validação e declaração de dados.** Comparam seis classificadores para os 30 mil usuários da UCI, incluindo regressão logística e Random Forest. Relatam melhor desempenho da rede profunda entre as alternativas modernas examinadas. Descrevem divisão 80/20 e validação de dez dobras. Não estabelecemos equivalência entre o isolamento das transformações deles e o nosso. A base tem DOI explícito. Não verificamos repositório de código. Exemplo concreto para debater o que muda ao trocar protocolo.

### 10. [Li, Si, Liu e Song (2026) · BFMGHC](https://doi.org/10.3389/fnbot.2026.1899676)

**Texto, tabela 1, `3–4 e 6, figura 2.** Avaliam um classificador com agrupamento, granularidade fuzzy, geometria local e boosting na UCI 350, Bank Marketing e Statlog German. Relatam ROC-AUC de 0,7850 na primeira em dez dobras. Os dados são públicos. Não localizamos código de reprodução nos trechos auditados. O isolamento do agrupamento por dobra e o orçamento dos controles não ficam estabelecidos. Essa dúvida não prova vazamento. Pertinência a agrupamentos difere de regras com adjetivos financeiros. O artigo confirma uso fuzzy na mesma base.

### 11. [Baesens et al. (2026) · Modelos fundacionais de risco](https://arxiv.org/html/2605.18147v1)

**Texto, preprint v1, resumo e tabelas 1 e 4.** Comparam modelos tabulares pré-treinados e alternativas clássicas em 14 conjuntos de probabilidade de default e sete de perda dado default. A UCI de Taiwan aparece como PD2. Relatam bons resultados de ordenação dos modelos pré-treinados, especialmente em amostras menores. Na tabela agregada, o bom ranking de TabICL convive com Brier pior que o de alguns concorrentes. Não atribuir esse resultado a PD2 isoladamente. Há dados privados e não confirmamos um pacote único de reprodução. É leitura posterior sobre por que discriminação não basta.

## Complementos e controle documental

**Equidade.** [Ellis (2026)](https://www.mdpi.com/1911-8074/19/9/674), texto `3.1 e 5, compara quatro famílias em validação repetida na UCI e em dados hipotecários HMDA. Relata pequenas diferenças de equidade entre modelos na UCI. A granularidade demográfica limita a detecção de disparidades. Ambas as fontes são públicas e o código é indicado sob solicitação. A declaração de 24 atributos após excluir a chave diverge do esquema de 23 preditores mais resposta. Não inferimos daí uso do alvo como preditor.

**Verificação de versão.** A linha tfm_credit_2026 do registro anterior traz 13 nomes, incluindo Tony Van Gestel. O cabeçalho do [HTML v1](https://arxiv.org/html/2605.18147v1) tem 12 e não o inclui. A bibliografia desta etapa segue a versão efetivamente consultada, sem alterar o registro antigo. Outro cuidado foi recusar como prova de leitura integral uma captura que só exibe “Client Challenge”. A classificação de acesso exige conteúdo verificável.

**Reprodução.** A pergunta a fazer ao ler qualquer tabela é se a transformação, a seleção e a avaliação usaram observações separadas. Sem código ou detalhes suficientes, registrar “não confirmado” é mais preciso que presumir procedimento correto ou erro. Nenhum resultado externo foi usado como meta para escolher as regras.
