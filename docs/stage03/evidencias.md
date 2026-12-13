# Buscas e mapa de evidências

## Histórico de 12/12/2026 • São Paulo

Busca web direcionada e leitura das fontes identificadas em [fontes](fontes.md), com chaves do [BibTeX](referencias.bib). Busca de apoio ao experimento, sem protocolo de revisão sistemática. Sem envio de arquivos ou uso de serviços pagos. Páginas e artigos completos só onde indicado. Nenhuma publicação de outro agente incorporada ou alterada.

| Pergunta | Consultas e tentativas relevantes | Seleção e limite |
|---|---|---|
| Origem, meses e códigos | site:archive.ics.uci.edu 350 default of credit card clients Taiwan X6 · credit card clients Yeh Lien 2009 default probability October 2005 PDF · "25,000" "5529" October payment Yeh Lien | UCI350, YehLien2009. A URL com sinais de soma falhou no leitor, a rota /dataset/350/defa abriu. Página da editora apenas em trecho indexado, §3.1 conferido no PDF. |
| Alternativa e acesso | Give Me Some Credit Kaggle 150000 96 98 income 90 days two years research paper doi variables · páginas oficiais Data e Overview · GET da listagem sem sessão | GMSC, Martin2026, Chen2025. Resumos de blogs, espelhos e repositórios pessoais não foram usados para medir a base. Não se verificaram a interpretação de 96 nem a alegação de um denominador substituído por um. |
| Fundamentos | Zadeh Fuzzy sets 1965 338 353 fuzzy sets grade membership · Takagi Sugeno 1985 identification fuzzy systems 116 DOI modeling control · B-spline basis functions fuzzy systems equivalence B-spline fuzzy controllers rules | Zadeh1965, TakagiSugeno1985, Hunt1995. O OCR não encontrou “weighted”. A leitura das pp. 116–117 identifica o formato de regras e a agregação. O resumo de Hunt basta para recusar novidade genérica. |
| Avaliação | Van Calster calibration Achilles heel predictive analytics intercept slope 2019 · página 1.7 de average_precision_score | VanCalster2019 e SklearnAP. PMC e PubMed apresentaram verificação de navegador para o artigo de calibração. Conferência em trecho editorial Springer e registro indexado. A implementação local foi testada. |

## Mapa de evidências

| Afirmação | Origem verificável | Natureza e objeção |
|---|---|---|
| 30 mil na UCI, 25 mil no artigo | UCI350 e YehLien2009 §3.1 | Fato documental. O mecanismo da diferença continua desconhecido. |
| Autenticação impediu a listagem pública do Kaggle nesta sessão | GMSC, GET em 12/12 às 19h07, HTTP 401 em JSON | Observação de acesso. Não estabelece proibição universal nem licença. |
| Evento e anomalias do Give Me Some Credit | Martin2026 §3.1 e Chen2025 tabela 1 | Relatos de terceiros. Não reproduzidos. |
| Campos elegíveis, 5.309 eventos, zeros e perfis repetidos | [Leitor](../../src/stage03/protocol.py) e [execução](../../results/stage03/c1/execucao.json) | Resultado local. Uma colisão de perfil não identifica pessoa repetida. |
| Brier e AP melhores que a referência rígida inicial | [C1](../../results/stage03/c1/contrastes.csv) | Evidência exploratória condicionada ao desenho. O controle quadrático limita a atribuição à linguagem fuzzy. |
| Equivalência de bases e módulo Sugeno | Hunt1995, TakagiSugeno1985, [derivação](matematica.md), [controle numérico](../../results/stage03/c1/diagnosticos.csv) | Precedência na literatura, prova local do caso particular e verificação própria. |
| Peso do empate em R e da ordem nos blocos de AP | [Por recorrência](../../results/stage03/c2/por_R.csv), [empates](../../results/stage03/c2/empates.csv), [agrupamento](../../results/stage03/c2/agrupado.csv) | Diagnóstico adaptativo. A nova ordenação aleatória é hipotética. |
| Erros locais de sinais opostos e interação | [Células](../../results/stage03/c3b/celulas.csv), [contrastes](../../results/stage03/c3b/contrastes.csv) e [diagnóstico de solver](../../results/stage03/c3b/equivalencia.csv) | Achado local sujeito a seleção. As células favorecem por construção o par usado na segmentação. |
| Robustez depende da definição | [Estresse](../../results/stage03/c1/estresse.csv) | Intervenção sintética unilateral nos preditores, sem modelo causal ou medição de erro real. |

Os materiais das etapas 1 e 2 são fontes internas de contexto. Foram lidos o protocolo, as decisões, a passagem de contexto, a síntese, o diagnóstico do notebook, os limites, as questões, o estudo e recomendação das bases, as tabelas de auditoria, os trechos metodológicos da revisão preliminar e o código de acesso e divisão. A bibliografia desta etapa documenta as verificações externas próprias. Nenhuma métrica alheia serviu de linha de base numérica.
