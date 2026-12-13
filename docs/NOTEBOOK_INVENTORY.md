# Inventário do notebook original

- Arquivo: `references/original_notebook/Análise de Risco de Crédito com Machine Learning.ipynb`
- SHA-256 verificado: `567351a9e58cb004227f9cdf9b26ba88e9f00516d3fd3c8981e3810587caf647`
- Tamanho: 977.971 bytes
- Formato Jupyter: 4.0
- Células: 60 (29 Markdown e 31 de código)
- Saídas armazenadas: 31 em 27 células (11 fluxos, 12 resultados de expressões e 8 exibições, com 8 PNGs)
- O campo `execution_count` está nulo nas células de código.

A numeração começa em 1 e segue a ordem do JSON. As dimensões e os hashes das figuras vêm dos bytes dos PNGs armazenados. Cada hash de fonte usa o texto concatenado da célula em UTF-8. As amostras tabulares são representadas por suas dimensões. As métricas conservam as casas decimais armazenadas.

## Célula 1 · Markdown

**Fonte (1 linhas).** Atalho visual para abrir o notebook no Colab.

SHA-256 da fonte: `d34247b18da23c1619412809ae856810e990e37bdf2976dd71a2cdac9a021b9a`.

**Saídas armazenadas.** Nenhuma.

## Célula 2 · Markdown

**Fonte (16 linhas).** Apresenta o problema da inadimplência, o objetivo de predição e as etapas do trabalho. Inclui uma referência visual externa.

SHA-256 da fonte: `3ca02f40486bf3f1358d4309c11314d349cc280967201aceba2d9ceb243573d8`.

**Saídas armazenadas.** Nenhuma.

## Célula 3 · Markdown

**Fonte (2 linhas).** Abre a análise exploratória e anuncia a configuração do ambiente e a leitura dos dados.

SHA-256 da fonte: `a39d2209f0aeb92946f57bc7cac32faeaa4c10a027a73ab97a443649d42a69d1`.

**Saídas armazenadas.** Nenhuma.

## Célula 4 · código

**Fonte (5 linhas).** Contém comandos de instalação para as dependências do Basemap e do pyproj.

SHA-256 da fonte: `2e4ef77a0f64f3b4c90fe5df417fd8b49b5df46862d246391088e6f71745f96d`.

**Saída 1.** `stream` / `stdout`. Log de instalação de dependências do Basemap, com 16 linhas.


## Célula 5 · código

**Fonte (30 linhas).** Importa as bibliotecas de análise, visualização e modelagem, configura gráficos em linha, indica a leitura de um CSV e pede a primeira amostra.

SHA-256 da fonte: `41e82a572be17d2d9235944b2c149b8ed38d5c20d41a323132016df904bc9c57`.

**Saída 1.** `stream` / `stderr`. 4 ocorrências de `FutureWarning` no fluxo de avisos armazenado.

**Saída 2.** `execute_result` / `text/html`, `text/plain`. Amostra de 5 linhas × 43 colunas.


## Célula 6 · Markdown

**Fonte (3 linhas).** Apresenta a variável alvo (nula ou booleana na amostra) e introduz a inspeção do esquema.

SHA-256 da fonte: `2a9c6a5198cc2a9e1e939edf9f2e505ad06fa1c58d2c47f80a0ea40d26e693f1`.

**Saídas armazenadas.** Nenhuma.

## Célula 7 · código

**Fonte (1 linhas).** Solicita o esquema do DataFrame, os tipos, a contagem de linhas e a presença de valores por coluna.

SHA-256 da fonte: `e81b80fc7e1cd5e86d113bc9efd9c9d636f901ccd57fa8a133cfdf92f92bc058`.

**Saída 1.** `stream` / `stdout`. Esquema com 45.000 linhas e 43 colunas (18 `float64`, 4 `int64`, 21 `object`). `target_default` tem 41.741 valores presentes.


## Célula 8 · Markdown

**Fonte (1 linhas).** Comenta a dimensão da base e introduz a medição de valores ausentes por coluna.

SHA-256 da fonte: `dd4938d7908e9af72bacbcc5940392eaed170f6a6cea39629326f0ef48e658d9`.

**Saídas armazenadas.** Nenhuma.

## Célula 9 · código

**Fonte (1 linhas).** Calcula a porcentagem de ausentes por coluna e ordena os resultados de forma decrescente.

SHA-256 da fonte: `7d4f5150d60eafa0ac4040bbc093c364a20a88f37ad28a89e90c09b70a03b9a0`.

**Saída 1.** `execute_result` / `text/plain`. Percentuais para 43 colunas. 28 têm ausentes e 15 têm 0%. Acima de 50%: `target_fraud` 96,617778%; `last_amount_borrowed` 66,568889%; `last_borrowed_in_months` 66,568889%; `ok_since` 58,988889%; `external_data_provider_credit_checks_last_2_year` 50,284444%.


## Célula 10 · Markdown

**Fonte (3 linhas).** Comenta as colunas com maioria de valores ausentes e introduz a inspeção de cardinalidade.

SHA-256 da fonte: `fe4c0af66ac3c8df950e4db32784266945394f5052f560b73501e3d743da9257`.

**Saídas armazenadas.** Nenhuma.

## Célula 11 · código

**Fonte (1 linhas).** Conta valores distintos por coluna e ordena as cardinalidades.

SHA-256 da fonte: `d3b3a32f564d7bb92f6f8f3d7899ceaed2e8cc9cd8a3e278b390b794923d76df`.

**Saída 1.** `execute_result` / `text/plain`. Cardinalidade de 43 colunas. Um valor distinto em `external_data_provider_credit_checks_last_2_year`, `channel`. 5 colunas atingem o máximo de 45.000 valores distintos.


## Célula 12 · Markdown

**Fonte (3 linhas).** Comenta colunas constantes e categóricas de alta cardinalidade e introduz as estatísticas descritivas.

SHA-256 da fonte: `30761652ea52bbfc57bc278fea56554215df50ab85e32bae093b2fe430ad41af`.

**Saídas armazenadas.** Nenhuma.

## Célula 13 · código

**Fonte (1 linhas).** Solicita estatísticas descritivas para as variáveis numéricas.

SHA-256 da fonte: `7745a4eda74aa6c211159d1a4e6290262c8ec156c82eb14bac9667462363126b`.

**Saída 1.** `execute_result` / `text/html`, `text/plain`. Estatísticas descritivas de 22 colunas numéricas em 8 linhas. A média e o máximo de `reported_income` estão registrados como `inf`, e o mínimo de `external_data_provider_email_seen_before` é -999.


## Célula 14 · Markdown

**Fonte (3 linhas).** Destaca os infinitos na renda declarada e os negativos no indicador de e-mail e anuncia a contagem dos casos.

SHA-256 da fonte: `732b4d255b28796e1ee29fa5c7e0b5fb0673f15e7b92208d1771ddb9a32269cc`.

**Saídas armazenadas.** Nenhuma.

## Célula 15 · código

**Fonte (2 linhas).** Conta infinitos em `reported_income` e negativos em `external_data_provider_email_seen_before`.

SHA-256 da fonte: `97250c3f7a64e1c6b76956c153d42f5ad8bcf5df294de3ac027503e71394cdd6`.

**Saída 1.** `stream` / `stdout`. `reported_income`: 67 infinitos. Indicador de e-mail externo: 1.293 negativos.


## Célula 16 · Markdown

**Fonte (17 linhas).** Descreve os critérios para descartar colunas e linhas e tratar renda, indicador de e-mail, Facebook, domínios de e-mail, estados e alvo.

SHA-256 da fonte: `23f7d6dc20fc38cf12d8a758bb414fde241d0bf185f79267055624bd10f7e19c`.

**Saídas armazenadas.** Nenhuma.

## Célula 17 · código

**Fonte (31 linhas).** Remove 15 colunas e as linhas com renda infinita ou alvo ausente. Trata o indicador negativo, domínios e estados, preenche valores do indicador de Facebook e codifica o alvo como 0/1.

SHA-256 da fonte: `705637d2523242ada30f5cc8b18f9b6cd8b13ac9984604f1d51d3c9864c317c9`.

**Saída 1.** `execute_result` / `text/html`, `text/plain`. Amostra de 5 linhas × 28 colunas.


## Célula 18 · Markdown

**Fonte (16 linhas).** Explica o preenchimento numérico pela mediana e o preenchimento categórico por amostragem de acordo com as frequências observadas.

SHA-256 da fonte: `524ce0e3121b5e5783a1b1e50d017061e546be52878f995a017b54460feb6fbb`.

**Saídas armazenadas.** Nenhuma.

## Célula 19 · código

**Fonte (23 linhas).** Define a função de imputação categórica proporcional, com uso da categoria mais frequente para preencher valores restantes.

SHA-256 da fonte: `581b62236031fd38bf258dd2162ad34163a653318c215c1560349cbc09265d0f`.

**Saídas armazenadas.** Nenhuma.

## Célula 20 · Markdown

**Fonte (5 linhas).** Anuncia a aplicação da imputação nas colunas categóricas e numéricas.

SHA-256 da fonte: `4794a9f86658c4fe6e0dd6b09efbb0abd197713e081e0116244fe1632c5b3d6a`.

**Saídas armazenadas.** Nenhuma.

## Célula 21 · código

**Fonte (5 linhas).** Aplica a imputação proporcional às colunas selecionadas e preenche ausentes numéricos pelas medianas.

SHA-256 da fonte: `01dd17cdc5175737e1970c614d61e9a0da1848f6ba8f20b390f1d65c0620107c`.

**Saídas armazenadas.** Nenhuma.

## Célula 22 · Markdown

**Fonte (1 linhas).** Introduz a conferência dos valores ausentes após a imputação.

SHA-256 da fonte: `50639884a542c1daef12f51c070dbc54bd48dbed5a450f42d252e2b3a98b933d`.

**Saídas armazenadas.** Nenhuma.

## Célula 23 · código

**Fonte (1 linhas).** Conta os valores ausentes em cada coluna da base tratada.

SHA-256 da fonte: `858a57b43c482c4bbfa4a7c15fa30fc8ae67a0176ca992b0bab6106f7b6c9911`.

**Saída 1.** `execute_result` / `text/plain`. 0 valores ausentes nas 28 colunas listadas.


## Célula 24 · Markdown

**Fonte (5 linhas).** Abre a engenharia de atributos e descreve as transformações da hora da solicitação e das etiquetas de perfil.

SHA-256 da fonte: `83cd35dca92d079bc0aa71a6a81bb02ec55ac27ceebf047b1975c983eece333e`.

**Saídas armazenadas.** Nenhuma.

## Célula 25 · código

**Fonte (9 linhas).** Extrai a hora inteira da solicitação, trata a posição do valor 24 e limpa a representação textual das etiquetas de perfil.

SHA-256 da fonte: `51eff39c5b1302cca7cfedd60de66f3d219eb411bed64c31f41f18664a30b373`.

**Saída 1.** `execute_result` / `text/html`, `text/plain`. Amostra de 5 linhas × 28 colunas.


## Célula 26 · Markdown

**Fonte (1 linhas).** Introduz o gráfico da taxa de inadimplência por estado de entrega.

SHA-256 da fonte: `eaa0086daf1bd0f87f8388bc86adb26ff8b04b0ad6fffb58045d17a98b4ab49b`.

**Saídas armazenadas.** Nenhuma.

## Célula 27 · código

**Fonte (10 linhas).** Gera barras da média do alvo por estado de entrega, ordenadas pela média.

SHA-256 da fonte: `a84bf5d06516b551b8058a8069fce04306e6c30c27061b2d22d26df0394bb922`.

**Saída 1.** `display_data` / `image/png`, `text/plain`. Barras da taxa de inadimplência por estado de entrega. PNG de **712 × 424 px**, 14.776 bytes decodificados. Eixos na representação textual: 1. SHA-256: `550738dbd9f506899979bded26be74e45963278984eaee8151fdc4d1e90e8e43`.


## Célula 28 · Markdown

**Fonte (3 linhas).** Comenta o gráfico por estado de entrega e introduz o agrupamento pela hora da solicitação.

SHA-256 da fonte: `045779a3eafeb0bc9515bde7b92a10b8b37cbef536bb192fca8a57ec43c84fd7`.

**Saídas armazenadas.** Nenhuma.

## Célula 29 · código

**Fonte (11 linhas).** Gera barras da média do alvo por hora da solicitação, em ordem horária.

SHA-256 da fonte: `d753bb39e5bd71ab187b5df5041603d9d70cfd88e4862b828e3e29dc9615093f`.

**Saída 1.** `display_data` / `image/png`, `text/plain`. Barras da taxa de inadimplência por hora. PNG de **712 × 424 px**, 12.246 bytes decodificados. Eixos na representação textual: 1. SHA-256: `3c5545ee22da79dd28cf6490808146f5c76cb57ee76713468aa2014c6570a62f`.


## Célula 30 · Markdown

**Fonte (1 linhas).** Comenta as primeiras horas da manhã no gráfico e introduz a categoria de madrugada.

SHA-256 da fonte: `3f1e89eacd4bce49bc389441a4ecc1716416382b974351c8c87962e740850c17`.

**Saídas armazenadas.** Nenhuma.

## Célula 31 · código

**Fonte (1 linhas).** Agrupa as horas de 0 a 6 na categoria `overnight`.

SHA-256 da fonte: `f8929a070dff8bd54834454c98397f8739bf2bf1baee09a1f8dc2db68bc2ca41`.

**Saídas armazenadas.** Nenhuma.

## Célula 32 · Markdown

**Fonte (1 linhas).** Introduz a análise de três variáveis categóricas.

SHA-256 da fonte: `d927f97ee4bf843e307e47c0c4968ef98fcf03741a266b2e686dc39cf8d909a2`.

**Saídas armazenadas.** Nenhuma.

## Célula 33 · código

**Fonte (19 linhas).** Gera três gráficos de barras horizontais da média do alvo por domínio de e-mail, indicador de Facebook e canal de marketing.

SHA-256 da fonte: `5c657a36825846d234d4c316c4f53f105cfe65116d936aa45416778b7dfc6f3e`.

**Saída 1.** `display_data` / `image/png`, `text/plain`. Painel de barras para três variáveis categóricas. PNG de **1432 × 568 px**, 30.989 bytes decodificados. Eixos na representação textual: 3. SHA-256: `acc351e1f2eabbce540bd2ebf09e90f55d27c3a8c8626114bea41b7b034d5f7c`.


## Célula 34 · Markdown

**Fonte (7 linhas).** Comenta os três gráficos categóricos e introduz os gráficos de dispersão para variáveis numéricas.

SHA-256 da fonte: `69190063309aabbdc5488faf17d8a51af13a49231cfc9f8daa1ae4d3adade9ed`.

**Saídas armazenadas.** Nenhuma.

## Célula 35 · código

**Fonte (17 linhas).** Gera nove dispersões da média do alvo por valor de variáveis numéricas, incluindo limite de crédito, renda, falências e indicadores externos. Contém uma chamada para salvar a figura.

SHA-256 da fonte: `9372fb0fcf87211c5e9a1e83988b1fe465443348ce74c50f8f75d946318a0084`.

**Saída 1.** `display_data` / `image/png`, `text/plain`. Painel de nove dispersões para variáveis numéricas. PNG de **1432 × 1072 px**, 97.787 bytes decodificados. Eixos na representação textual: 9. SHA-256: `b82d8c67fd216f1996bf517a883dcabe56e79420887df1607b7b8f8a362a41e2`.


## Célula 36 · Markdown

**Fonte (6 linhas).** Comenta os gráficos numéricos e introduz o uso de coordenadas para mapear os casos de inadimplência.

SHA-256 da fonte: `5f7d783c1f136646872e77727f58a2598c6e91c8d51d0e1ed5e2950a6558ec8b`.

**Saídas armazenadas.** Nenhuma.

## Célula 37 · código

**Fonte (8 linhas).** Separa latitude e longitude a partir de `lat_lon`, converte as coordenadas para números e aplica arredondamento.

SHA-256 da fonte: `85ef4d40ea3ccf3f63bd891690ede2db0e24a61db2eba22585b1e014e35da193`.

**Saída 1.** `execute_result` / `text/html`, `text/plain`. Amostra de 5 linhas × 31 colunas.


## Célula 38 · Markdown

**Fonte (1 linhas).** Apresenta o Basemap como biblioteca para o mapa.

SHA-256 da fonte: `6cff9c33e045cd6e24e762c97a3286536948002b05e10bd37441a7c55a825da7`.

**Saídas armazenadas.** Nenhuma.

## Célula 39 · código

**Fonte (18 linhas).** Seleciona os casos com alvo 1 e gera um mapa de pontos com Basemap. Contém uma chamada para salvar a figura.

SHA-256 da fonte: `eb76e9c65affc893a763c1b8cb1cdd66ac53af2fdff6c0dbd3b9ae890b5535e1`.

**Saída 1.** `display_data` / `image/png`, `text/plain`. Mapa de pontos dos casos com alvo 1. PNG de **793 × 791 px**, 421.748 bytes decodificados. Eixos na representação textual: 1. SHA-256: `85329e47b18215bb3c56c54571c719025d094dfccb738c821bddc9c1b3a0b694`.


## Célula 40 · Markdown

**Fonte (5 linhas).** Comenta a distribuição regional no mapa e anuncia a remoção das colunas geográficas.

SHA-256 da fonte: `ecc3573b9de491aa9c46d2cb6554963a628f0efdf69c977d220382e0e3936862`.

**Saídas armazenadas.** Nenhuma.

## Célula 41 · código

**Fonte (1 linhas).** Remove `lat_lon`, `latitude` e `longitude` da base tratada.

SHA-256 da fonte: `3200e904f67608b74ce88ae771ae6eb93df945a05c7e6f5cff4b7befe188edc2`.

**Saídas armazenadas.** Nenhuma.

## Célula 42 · Markdown

**Fonte (1 linhas).** Introduz a contagem por classe da variável alvo.

SHA-256 da fonte: `6a406c0254039fed0b26b5d842c51e1d16e4bf606a59a4243b161b171f91e0cc`.

**Saídas armazenadas.** Nenhuma.

## Célula 43 · código

**Fonte (5 linhas).** Gera um gráfico de contagem do alvo e solicita as contagens por classe.

SHA-256 da fonte: `06b7833bd068d40336aa27c5f6a665a397f510c3f13039198b36215329cf2beb`.

**Saída 1.** `display_data` / `image/png`, `text/plain`. Barras de contagem por classe na base tratada. PNG de **633 × 485 px**, 7.284 bytes decodificados. Eixos na representação textual: 1. SHA-256: `807311476d91bbb4a40cf90f1913865352216c5bc5501e7280fbc1e464c4d0c5`.

**Saída 2.** `execute_result` / `text/plain`. Classe 0: 35.025. Classe 1: 6.650. Total: 41.675.


## Célula 44 · Markdown

**Fonte (8 linhas).** Comenta as frequências das classes e descreve a expansão das etiquetas de perfil em indicadores.

SHA-256 da fonte: `c5aff08e27d82259d8f1058bda39ad88edfbaa9164568ea3466540c86af93ecd`.

**Saídas armazenadas.** Nenhuma.

## Célula 45 · código

**Fonte (19 linhas).** Separa as etiquetas, cria uma coluna indicadora para cada etiqueta distinta e remove a coluna original.

SHA-256 da fonte: `71c90e1b3b647f951592a79e0a2be3b468d682bb1d18b03bd01ef21cee36b76b`.

**Saída 1.** `execute_result` / `text/html`, `text/plain`. Amostra de 5 linhas × 56 colunas.


## Célula 46 · Markdown

**Fonte (5 linhas).** Introduz a codificação das variáveis categóricas e a criação de colunas indicadoras.

SHA-256 da fonte: `8e82dd31a762fe67539758489fca850f34b1770909a44d24bb806d54b8826dce`.

**Saídas armazenadas.** Nenhuma.

## Célula 47 · código

**Fonte (12 linhas).** Aplica `LabelEncoder` às colunas selecionadas e expande as categorias em indicadores com `get_dummies`.

SHA-256 da fonte: `209e0c479e50b492f547b0776034c544f42c7efa9436827da248eab2886400dc`.

**Saída 1.** `execute_result` / `text/html`, `text/plain`. Amostra de 5 linhas × 158 colunas. O HTML truncado tem 81 posições por linha, incluindo a reticência.


## Célula 48 · Markdown

**Fonte (1 linhas).** Descreve a divisão em treino e teste, a padronização e a sobreamostragem.

SHA-256 da fonte: `5e635816902cb81222ae53f34df9f8b1dce17822a50d0c6455363f8828d2d6f8`.

**Saídas armazenadas.** Nenhuma.

## Célula 49 · código

**Fonte (37 linhas).** Divide e padroniza a base original. Sobreamostra a classe minoritária com reposição, concatena as classes, divide e padroniza a base balanceada e exibe as frequências.

SHA-256 da fonte: `912217f629293a92f6bd7df05a6a93ec9c1ddde26a4efccdede7b226320e1101`.

**Saída 1.** `stream` / `stdout`. Classe 0: 35.025. Classe 1: 35.025. Total: 70.050.

**Saída 2.** `display_data` / `image/png`, `text/plain`. Barras de contagem por classe após a sobreamostragem. PNG de **522 × 393 px**, 8.453 bytes decodificados. Eixos na representação textual: 1. SHA-256: `c408d17f70edeb1b5befcbd566474bbe60395c3162d6b958f14032d5f77c1326`.


## Célula 50 · Markdown

**Fonte (17 linhas).** Apresenta quatro algoritmos, a comparação com e sem balanceamento por validação cruzada e as quatro métricas.

SHA-256 da fonte: `8974f95ae481d138ed15f62b8154da8828149a3dcd3aaa3b1f364f6fbae677fb`.

**Saídas armazenadas.** Nenhuma.

## Célula 51 · código

**Fonte (28 linhas).** Compara regressão logística, árvore de decisão, Random Forest e XGBoost nos dois conjuntos de treino, com cinco partições por configuração. Calcula a média de acurácia, precisão, revocação e ROC AUC.

SHA-256 da fonte: `7a30cef4a824760b43fa6baa8206497f10962a11db307097cd132a9c4f3553a3`.

**Saída 1.** `execute_result` / `text/html`, `text/plain`. Médias armazenadas para 8 configurações.

| Configuração | Acurácia | Precisão | Revocação | ROC AUC |
| --- | --- | --- | --- | --- |
| logreg_balanceado | 0.662733 | 0.662658 | 0.658570 | 0.723513 |
| logreg | 0.838687 | 0.000000 | 0.000000 | 0.496262 |
| trees_balanceado | 0.877020 | 0.816734 | 0.971166 | 0.877322 |
| trees | 0.744689 | 0.234108 | 0.256442 | 0.547520 |
| forest_balanceado | 0.958030 | 0.951162 | 0.965360 | 0.987680 |
| forest | 0.839007 | 0.557986 | 0.010511 | 0.699608 |
| xgb_balanceado | 0.672326 | 0.672940 | 0.666514 | 0.739178 |
| xgb | 0.841246 | 0.615513 | 0.044031 | 0.724776 |


## Célula 52 · Markdown

**Fonte (11 linhas).** Comenta a tabela de modelos e introduz a busca de cinco hiperparâmetros de Random Forest.

SHA-256 da fonte: `61552f395ab3f0766d75982f70e99ae8c21ea938b544575bee90be32b6649a20`.

**Saídas armazenadas.** Nenhuma.

## Célula 53 · código

**Fonte (10 linhas).** Busca o critério de divisão entre `gini` e `entropy` por ROC AUC, com validação estratificada de cinco partições.

SHA-256 da fonte: `49ca6ea8101ea3b321bae7e12018f2f12a1585a3e6008a7e55250a8348eb89d5`.

**Saída 1.** `stream` / `stdout`. Melhor ROC AUC armazenada: 0.9861359409206981. `criterion` selecionado: `gini`.


## Célula 54 · código

**Fonte (8 linhas).** Busca o número de árvores de 50 a 450, em passos de 50, por ROC AUC.

SHA-256 da fonte: `5389a2932f8df2213bf6495e47686d2910a6b443d2e5a82303ef30f88b006bac`.

**Saída 1.** `stream` / `stdout`. Melhor ROC AUC armazenada: 0.9874987742559391. `n_estimators` selecionado: `400`.


## Célula 55 · código

**Fonte (8 linhas).** Busca a profundidade máxima de 1 a 9 por ROC AUC, com 400 árvores.

SHA-256 da fonte: `8f56d1b24d035ef94e1f39b3a63e8fd36487feba84ccc975fddf0b90dddcfe0f`.

**Saída 1.** `stream` / `stdout`. Melhor ROC AUC armazenada: 0.7652671250910943. `max_depth` selecionado: `9`.


## Célula 56 · código

**Fonte (8 linhas).** Busca o mínimo de amostras para divisão entre 2, 4, 6 e 8 por ROC AUC.

SHA-256 da fonte: `c5dfd5ba06fc1c6476f8621b5659669c1b03d7e2d229081b254a96c8afb9b6e1`.

**Saída 1.** `stream` / `stdout`. Melhor ROC AUC armazenada: 0.9876456384401593. `min_samples_split` selecionado: `2`.


## Célula 57 · código

**Fonte (8 linhas).** Busca o mínimo de amostras por folha entre 1, 3 e 5 por ROC AUC.

SHA-256 da fonte: `099492181162eb0a058c7764f6c1463b2bf78511b3ec3cca4b1c01843070a432`.

**Saída 1.** `stream` / `stdout`. Melhor ROC AUC armazenada: 0.9875772351859455. `min_samples_leaf` selecionado: `1`.


## Célula 58 · Markdown

**Fonte (1 linhas).** Introduz a avaliação final com o conjunto de teste.

SHA-256 da fonte: `9a0bef01120064750d158b886bbb9d9bce472bb9e23e41e8df0cd260f7dd68a3`.

**Saídas armazenadas.** Nenhuma.

## Célula 59 · código

**Fonte (14 linhas).** Treina Random Forest com critério `gini`, 400 árvores, divisão mínima de 2 amostras e folha mínima de 1. Avalia o teste balanceado com relatório de classificação, ROC AUC sobre as classes preditas e matriz de confusão normalizada por classe real.

SHA-256 da fonte: `cef27dc07f06b18b46e74ceff863a2dce5a7743abbed30b45ce599e4e6a572a5`.

**Saída 1.** `stream` / `stdout`. Relatório de classificação para 17.513 casos de teste. Acurácia: 0.98. ROC AUC: 0.9803027167954068.

| Classe ou média | Precisão | Revocação | F1 | Suporte |
| --- | --- | --- | --- | --- |
| 0 | 0.99 | 0.97 | 0.98 | 8.672 |
| 1 | 0.98 | 0.99 | 0.98 | 8.841 |
| Média macro | 0.98 | 0.98 | 0.98 | 17.513 |
| Média ponderada | 0.98 | 0.98 | 0.98 | 17.513 |

**Saída 2.** `display_data` / `image/png`, `text/plain`. Mapa de calor da matriz de confusão normalizada. PNG de **373 × 284 px**, 8.271 bytes decodificados. Eixos na representação textual: 2. SHA-256: `8e366fceffb37002efeb43bd27a995badb77cc07c2c55a51b2133cebce5ae8bc`.


## Célula 60 · Markdown

**Fonte (13 linhas).** Recapitula as etapas e os resultados apresentados e encerra com um convite a comentários.

SHA-256 da fonte: `6c16c02e1b0ef23e270042b39784733cf509630bc4061baeaa119dd9df1c2d5b`.

**Saídas armazenadas.** Nenhuma.
