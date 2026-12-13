# Origem e integridade da base

## Cadeia de evidência em 12 de dezembro de 2026

**Fato documentado.** O anexo de 977.971 bytes, preservado sem reexecução, remete nas células 2 e 5 a [acquisition_train.csv no Dropbox](https://dl.dropboxusercontent.com/s/xn2a4kzf0zer0xu/acquisition_train.csv?dl=0), originalmente por HTTP. A célula 1 aponta ao projeto de otavio-s-s. O [espelho de luanprates](https://github.com/luanprates/nubank-challenge) contém o [enunciado](https://github.com/luanprates/nubank-challenge/blob/master/questions.md), a [rubrica](https://github.com/luanprates/nubank-challenge/blob/master/rubric.md) e o [treino](https://github.com/luanprates/nubank-challenge/blob/master/data/acquisition_train.csv). Congelei a [revisão consultada](https://github.com/luanprates/nubank-challenge/tree/677e743a85f11e95c3748cd2613fd4ef847cfcca). A rubrica especifica previsão de default por identificador. A decisão de crédito é uma tarefa distinta.

**Resultado computacional.** A aquisição consultou a árvore pela API GitHub e baixou os bytes por HTTPS com curl do Windows. A tentativa com urllib falhou na cadeia de certificado e não foi usada. Nenhuma verificação TLS foi desabilitada. Os cinco blobs conferiram com o identificador Git (SHA-1 do cabeçalho de blob e conteúdo). [Manifesto](../data/metadata/sources.json) registra URLs fixas, colunas na ordem, bytes, contagem de registros e SHA-256. O script verifica arquivos presentes e baixa somente os faltantes, marcando-os como somente leitura. O teste de integridade é a proteção contra mudança, não há garantia física de inviolabilidade.

| Artefato | Dimensão ou papel | SHA-256 |
|---|---|---|
| Notebook anexo e cópia | 60 células | 567351a9e58cb004227f9cdf9b26ba88e9f00516d3fd3c8981e3810587caf647 |
| acquisition_train.csv | 45.000 × 43 | b00adcff538e20554c5e2e98efaddd2870cb511370a4ccd617bf22d61655bfb4 |
| acquisition_test.csv | 19.592 × 41 | 43087d00c219e2a684a50dc87fc28a26f0a26dcf681ba20a3224b51bca6ae5d8 |
| questions.md | enunciado | 0ac39db30731f5db44035787573687a3e37d25f4163965c8dc77bfd425f21b3f |
| rubric.md | critérios | 166c2c0993d7f9550032d5e0b3d2a56c876736eee6797161a95b9675a34a0c72 |
| README.md do espelho | título | 88df17694bf18ff7f832ca81392899cee4cd719dc79bbf48c8460b6622a73ff3 |

**Resultado computacional.** O fluxo HTTPS do Dropbox, lido sem criar um segundo CSV, produziu o mesmo SHA-256 do treino. Dimensões, ordem das 43 colunas e 41.741 rótulos presentes concordam com a saída 7. Sem hash histórico no notebook não se certifica cada byte à época da execução. Não há interseção de IDs entre os CSVs. O público não traz target_default nem target_fraud e não fornece avaliação independente com verdade conhecida.

## Alcance da atribuição

**Fato documentado.** O documento se identifica como Data Challenge 2018 do Nubank, descreve aquisição, gastos e fraude, e declara que os registros seguem características de dados reais sem se referir a pessoas reais. [Relato curricular de participante](https://br.linkedin.com/in/adrianofreitas/en) associa o desafio a Udacity e Nubank. É evidência secundária sobre o evento. As buscas pelo título, nome do CSV e parceria, inclusive nos domínios do Nubank e no GitHub institucional, não produziram uma publicação primária que autentique estes bytes. O repositório pessoal não é prova de autoria institucional.

**Limitação.** Não é possível discriminar síntese integral, perturbação de dados, recombinação ou mistura. A palavra anonimização no notebook é inferência. Algoritmo gerador, amostragem, população, janelas de default e de observação, tratamento de recusados e ligação temporal entre fontes permanecem desconhecidos. Nenhum arquivo de licença ou termos explícitos de redistribuição foi localizado na árvore ou no enunciado. Acesso público não foi tratado como permissão para republicar. Manter uso local e esclarecer direitos antes de divulgar dados, notebook ou documentos de terceiros.

**Decisão metodológica.** A árvore traz ainda data/spend_train.csv (62.572.693 bytes), sem download por ser comportamento posterior, fora do escopo. Os modelos de submissão listados no texto não estão nessa revisão. Há referências contraditórias a spends_test e à presença de alvos no teste. Prevalecem a árvore e os cabeçalhos. Não há correspondência literal para credit_limit. O limite inicial é posterior à aprovação segundo o enunciado, mas a identidade dessa coluna não está demonstrada. A forma truncada de ok_since, a grafia n_defaulted_loads e o alias provável tags exigem a cautela registrada no [dicionário](../DATA_DICTIONARY.md).
