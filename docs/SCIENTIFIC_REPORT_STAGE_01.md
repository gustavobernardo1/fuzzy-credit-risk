# Fuzzy Credit Risk
## Relatório científico da etapa 1 • 12 de dezembro de 2026

**Pergunta científica.** Na classificação de inadimplência ao solicitar crédito, representar seletivamente conceitos graduais melhora discriminação, calibração, robustez ou compreensão em relação a alternativas clássicas comparáveis?

## Resumo executivo

**Resultado computacional e decisão metodológica.** A acurácia histórica de 98% não fornece uma referência válida de generalização. O notebook utiliza imputação anterior à separação, seleciona um corte horário observando a resposta completa e reamostra positivos antes de constituir o teste utilizado. O projeto preservou o anexo, identificou uma cópia byte a byte do CSV atualmente disponibilizado no endereço citado e reservou 8.349 casos internos sem avaliação. Os dados não têm confirmação institucional ou caracterização completa de geração.

**Hipótese.** A renda estimada e a quantidade de contas oferecem os predicados graduais mais defensáveis. Sua discriminação isolada foi modesta. Os dois scores categóricos ordenaram melhor os casos em diagnóstico exploratório, mas não há sentido linguístico comprovado para os códigos. Não se demonstrou vantagem fuzzy. Não houve escolha definitiva de parâmetros, regras, modelos ou limiares, nem treinamento extensivo.

## 1. Procedência, escopo e trabalho realizado

**Fato documentado.** A análise estática cobriu 60 células (29 de texto e 31 de código), 31 saídas e oito imagens do anexo “Análise de Risco de Crédito com Machine Learning”. As células 2 e 5 remetem ao [CSV do Dropbox](https://dl.dropboxusercontent.com/s/xn2a4kzf0zer0xu/acquisition_train.csv?dl=0). A [revisão de luanprates](https://github.com/luanprates/nubank-challenge/tree/677e743a85f11e95c3748cd2613fd4ef847cfcca) inclui [enunciado e dicionário](https://github.com/luanprates/nubank-challenge/blob/677e743a85f11e95c3748cd2613fd4ef847cfcca/questions.md), rubrica e arquivos de aquisição. O enunciado se apresenta como Data Challenge 2018 do Nubank e afasta correspondência dos registros com pessoas reais. Não especifica algoritmo de geração, grau de síntese, amostragem, horizonte ou critério operacional do rótulo. Não foi confirmada licença para redistribuição ou cópia institucional autenticada. Não atribuir desempenho a uma carteira real.

**Resultado computacional.** Verificação dos identificadores Git e hashes SHA-256 em 12/12/2026, após download por HTTPS. Os arquivos de aquisição e a documentação local foram preservados em modo somente leitura. A cópia atual do Dropbox coincide com o treino, sem prova de imutabilidade histórica.

| Arquivo | Dimensão | SHA-256 |
|---|---|---|
| Notebook | 977.971 bytes | 567351a9e58cb004227f9cdf9b26ba88e9f00516d3fd3c8981e3810587caf647 |
| acquisition_train.csv | 45.000 × 43 | b00adcff538e20554c5e2e98efaddd2870cb511370a4ccd617bf22d61655bfb4 |
| acquisition_test.csv | 19.592 × 41 | 43087d00c219e2a684a50dc87fc28a26f0a26dcf681ba20a3224b51bca6ae5d8 |

O teste público não tem os dois alvos. Não há interseção de identificadores com treino. Os gastos posteriores à aquisição foram excluídos do escopo de coleta. A replicação do estudo histórico não foi executada.

**Execução e autoria operacional.** GPT-6.3 Astra coordenou e executou a auditoria, validação das fontes, divisão, exploração, análise matemática, testes e integração. GPT-6.2 Sol verificou o anexo e deixou a implementação inicial do inventário antes de atingir sua cota. A coordenação revisou e concluiu o trabalho. A delegação ao Gemini 4 Neon via Antigravity foi aceita, sem parecer entregue. Foi solicitado encerramento após a pesquisa direta. Não houve revisão científica independente concluída por esse provedor. A pesquisa permaneceu local, sem publicação de repositório ou envio dos arquivos de dados para análise externa.

## 2. O que inviabiliza os 98% como referência

**Fatos documentados no código e nas saídas.** A célula 17 remove 15 variáveis, exclui rendas infinitas e respostas ausentes e converte True em 1. Restam 35.025 controles e 6.650 eventos. As células 19–21 usam medianas e frequências de toda a amostra. O sorteio categórico é indexado a partir de zero e alinhado ao índice filtrado. O complemento pela moda pode dominar. Zero faltantes na saída 23 não atesta imputação proporcional. As células 29–31 escolhem o corte até 6 horas olhando todas as respostas. As células 45–47 aprendem vocabulário e indicadores antes da divisão.

Na célula 49 há um ramo natural e outro balanceado. O segundo retorna à base limpa completa, sorteia 35.025 positivos com reposição e só depois separa treino e teste. Não houve subamostragem executada. A padronização usa o treino externo, mas antecede as dobras internas. Na célula 51 o ramo natural usa a matriz sem padronização. A validação de cinco dobras compara logística, árvore, Random Forest e XGBoost em amostras e prevalências distintas. A floresta balanceada marca AUC interna 0,987680 e a natural 0,699608. Não se pode isolar daí o efeito do balanceamento.

As buscas 53–57 variam critério, quantidade de árvores, profundidade e tamanhos mínimos de divisão e folha. A profundidade 9 não é propagada ao modelo final. Não há sementes que permitam recuperar os índices ou a sequência completa de escolhas. A célula 59 usa 400 árvores e obtém acurácia arredondada de 0,98 em 17.513 entradas balanceadas. Sua ROC-AUC 0,9803027 é calculada sobre previsões binárias. Nesse caso a área trapezoidal é a média de sensibilidade e especificidade e não mede o ranking produzido pelas probabilidades.

**Resultado matemático sob hipóteses explícitas.** Com 8.841 positivos no teste e apenas 6.650 origens possíveis, no mínimo 2.191 ocorrências repetem uma origem dentro do teste. Sob sorteio uniforme independente com reposição e divisão aleatória independente, a probabilidade de uma ocorrência positiva do teste ter sua origem no treino é 1 − (1 − 1/6650)^(35025−8841) ≈ 98,05%. Essa é uma expectativa do mecanismo. A sobreposição realizada é desconhecida. Não há correção aritmética da acurácia a partir dessa taxa.

## 3. Separação e exploração

**Decisão metodológica.** Foram identificados 35.080 negativos, 6.661 positivos e 3.259 sem alvo. Só os 41.741 rotulados são elegíveis. Não há duplicações integrais, de identificador, telefone ou da combinação dos demais preditores. Perfis financeiros repetidos restringiram-se ao bloco sem renda estimada, fora da coorte rotulada. Sem data completa ou chave de grupo defensável, aplicou-se divisão aleatória estratificada 80/20 com semente 20181212 e hashes dos índices. Desenvolvimento de 33.392 casos, 5.329 positivos (15,96%). Teste interno de 8.349, sem métricas ou ajuste. É uma reserva nova no mesmo universo anteriormente explorado pelo autor. Não substitui teste externo ou prospectivo.

**Evidência experimental exploratória.** Em 31 campos, cinco dobras estratificadas comuns de desenvolvimento. Calculam-se no treino local decis para numéricas com mais de 12 valores e taxas suavizadas por grupo (eventos + 20 vezes a prevalência de treino)/(n + 20), usando a prevalência como reserva para níveis inéditos. Médias de ROC-AUC e precisão média (AP) nas validações. Não se ajustou arquitetura multivariada. Triagem pós-inspeção sem correção de multiplicidade, inadequada para conclusões confirmatórias.

| Campo ou contraste | Resultado computacional em desenvolvimento | Alcance |
|---|---|---|
| Renda estimada e declarada | 33.341 pares finitos. Spearman 0,00176. Estimada com AUC 0,546 e declarada com 0,498. | Comparabilidade não estabelecida. A estimada pode representar nível relativo de recursos. |
| Divergência de renda | Declarada maior em 65,97%. Diferença mediana 32.707,68 e razão mediana 1,505, com quartis 0,723 e 2,569. | Não identifica fraude, erro, moeda ou período. Há 51 infinitos e 249 valores finitos acima de 200.000 em apenas cinco picos. |
| Scores | Os 35 códigos do segundo exigem só sete classes no primeiro. Cada código do segundo aponta para exatamente uma classe do primeiro. AUCs respectivas 0,662 e 0,654. | Redundância observada. Scores 4–6 ficam entre 0,495 e 0,506. A aparência paramétrica não identifica o gerador. |
| Contas e reclamações | 24.048 igualdades em 24.560 pares. Pearson 0,99924. | Suspeita de construção comum ou problema de metadados. Não duplicar sinal. |
| Histórico de empréstimo | Prazos 36 e 60 com 12,47% e 28,89% de eventos, respectivamente. 22.108 ausências coincidentes de valor e prazo. | Comparar níveis discretos. Possível confusão por produto. Ausência não significa inexistência. |
| Consultas | Mês supera ano em 13.890 de 22.182 pares. | Janelas incompatíveis se cumulativas e com mesma referência. |
| Comportamento | 2.333 horários fora do relógio convencional. Hora bruta de 0 a 6 com 20,31% de eventos e de 7 a 23 com 13,96%. | Investigar codificação, turnos e acesso. Não equiparar hora 24 e 0 por padrão. |
| Outros rótulos e proxies | Fraude marcada tem 74,68% de inadimplência contra 13,98% sem marca. | Desfecho vedado. Nome, telefone, região, rede social e dispositivo podem expor padrões de cobertura e discriminação. |

**Limitações.** O instrumento de coleta é pouco conhecido. O limite inicial é decidido depois da aprovação segundo o enunciado, mas a coluna credit_limit não é definida. Bloqueá-la preventivamente é diferente de afirmar vazamento temporal provado. Ausências podem refletir estrutura, coleta, disponibilidade ou seleção. As correlações não autorizam causalidade. Os poucos eventos anteriores de falência e não pagamento tornam as caudas instáveis.

## 4. Fundamentos e deliberações

**Fato documentado e hipótese de trabalho.** Na definição de [Zadeh, 1965](https://doi.org/10.1016/S0019-9958(65)90241-X), a pertinência generaliza o indicador de conjunto clássico para [0,1]. Uma contagem exata pode corresponder parcialmente a “muitas contas”. A vagueza está na fronteira linguística. Uma probabilidade descreve eventos sob um modelo. Erro de medição, dados faltantes, desconhecimento e dispersão coletiva não são graus de pertinência. Um número fuzzy para uma observação individual exigiria intervalos plausíveis aninhados sustentados por informação de medição. Nenhuma variável tem hoje esse suporte.

**Decisão metodológica preliminar.** Priorizar income e n_accounts como conceitos graduais. Considerar ombros saturantes ou sigmoidais nas extremidades e platô, pico ou sino assimétrico no interior conforme justificativa humana ou estabilidade das transições. Comparar com indicadores, escala logarítmica, splines e discretização de dimensão comparável. Para horário válido, distância circular pode preservar continuidade à meia-noite. A transformação de um dado não cria informação, mas pode alterar a capacidade de aproximação do modelo ou perder resolução. Nenhuma forma foi escolhida.

**Planejamento.** G0 histórico isolado é opcional. G1 recompõe os quatro modelos originais corrigidos. G2 fornece baselines competitivas. G3 controla discretização rígida. G4 troca seletivamente os termos por pertinências no mesmo classificador. G5 considera Mamdani, Sugeno e arquiteturas hierárquicas ou adaptativas só se justificadas. G6 separa efeitos de grupos e interações. Uma grade de m termos em p entradas pode gerar m^p regras. Medir ativação, conflitos, explicabilidade, custo, estabilidade e sensibilidade. Usar dobras e orçamentos comuns, validação aninhada e todo ajuste, inclusive imputação, reamostragem, calibração e funções, dentro do treino apropriado.

Propõe-se discutir AP e Brier como candidatas a métrica primária, com ROC-AUC contínua, área PR, perda logarítmica, curvas de calibração, matriz, precisão, recall, especificidade, F1, balanced accuracy e MCC. Planejar diferenças pareadas e bootstrap de casos compartilhados com IC de 95%, correção de multiplicidade e resultados negativos. Sem custos comerciais inventados. Congelar finalistas e abrir a reserva uma única vez.

**Decisões do pesquisador.** Escolher prioridade e margem prática, população que dá sentido aos termos, referência de especialistas versus quantis, admissibilidade de scores e proxies, formas e restrições de pertinência, teto de regras e necessidade de inferência completa. Solicitar documentação sobre horizonte, geração, direitos, janelas, unidade das rendas e instante dos campos. Recomenda-se G1 e G2 antes dos testes pareados G3/G4.

## 5. Reprodução e materiais

**Resultado computacional.** Windows em D:/Projetos/fuzzy-credit-risk, CPython 3.12.4, NumPy 2.2.6, pandas 2.3.3, SciPy 1.15.3, scikit-learn 1.7.2 e Matplotlib 3.10.7. Versões transitivas em requirements.txt. Código da exploração em 758915100662f1ecca18538a3109b8f2062a23ed. Em PowerShell, na raiz, com o único notebook original em references/original_notebook e curl.exe disponível, executar

~~~powershell
.\scripts\reproduce.ps1
~~~

O fluxo verifica dependências, fontes e reserva, lê o notebook sem executá-lo, gera o inventário, os diagnósticos, a figura, as fichas e a matriz. Duas execuções completas no mesmo computador resultaram em 12 testes aprovados por rodada e 11 artefatos idênticos por SHA-256. Isso não testa transferência entre máquinas. Dados brutos, ambiente, temporários e anexo não estão no Git. O relatório é uma síntese da etapa, sem necessidade de acesso à conversa ou aos microdados para sua leitura.

O projeto contém o dicionário detalhado DATA_DICTIONARY.md, protocolo METHODOLOGY.md, decisões e hipóteses na raiz. Em docs ficam procedência, auditoria, inventário, exploração, candidatas, limitações e questões pendentes. Os arquivos de results contêm seis tabelas, uma figura e métricas. O registro executável é descrito em experiments/stage01.json.

## Apêndice • síntese das 43 variáveis

A identifica força conceitual, B condicionantes, C possível imprecisão individual ainda sem suporte, D tratamento clássico e E exclusão do núcleo de preditores. As classes podem se combinar. A coluna de interpretação contém decisões preliminares. As definições são resumos do enunciado de terceiros, com incertezas explicitadas. A construção detalhada das variáveis permanece desconhecida. Nenhum score recebeu unidade ou significado inventado.

| Campo | Defini??o ou refer?ncia prov?vel | Classe | Interpreta??o |
|---|---|---|---|
| ids | Identificador do solicitante | E | Sem gradação. Usar apenas para controle. |
| target_default | Indicador de inadimplência | D/E | Preservar binário. Nunca usar como entrada. |
| score_1 | Classe de score de crédito 1 | D/B | Indicadores. Grau de qualidade só com ordem, significado e data confirmados. |
| score_2 | Classe de score de crédito 2 | D/B | Controle categórico isolado e ablação conjunta. Ordem de risco aprendida pode vazar o alvo. |
| score_3 | Score de crédito 3 | D/B | Comparar ordem numérica e faixas. Só interpretar níveis com âncoras externas. |
| score_4 | Score de crédito 4 | D | Sem ganho univariado claro. Dispersão não mede erro individual. |
| score_5 | Score de crédito 5 | D | Escala limitada não implica pertinência. Preservar como controle ou ablar. |
| score_6 | Score de crédito 6 | D | Testar remoção. Sem predicado financeiro justificado. |
| risk_rate | Risco atribuído ao solicitante | B/E | Risco relativo alto só com procedência e instante válidos. Isolar para evitar circularidade. |
| last_amount_borrowed | Montante do último empréstimo | B | Empréstimo grande em contexto comparável. Ombro crescente ou log contínuo. Exigir moeda e época. |
| last_borrowed_in_months | Duração do último empréstimo, descrição mal formatada | D | Dois suportes favorecem indicador com classe ausente. Sem evidência para interpolar. |
| credit_limit | Sem entrada no dicionário de aquisição | E/B | Bloquear. Só estudar limite alto se comprovadamente prévio e contextualizado. |
| reason | Motivo da consulta de CPF | D/E | Sem escala. Suspender até decodificação e suporte mínimo. |
| income | Estimativa de renda do provedor | A/C | Renda relativamente baixa ou alta. Ombros assimétricos em log contra spline. C depende de erros validados. Risco socioeconômico. |
| facebook_profile | Indicação de perfil na rede | E/D | Não gradual. Potencial discriminação por acesso digital. Excluir do núcleo. |
| state | Residência por estado | E | Proxy territorial. Não impor proximidade entre códigos. |
| zip | Código postal residencial | E | Evitar segregação geográfica, sem distância numérica defensável. |
| channel | Canal de solicitação | E | Sem variação observada. Descartar. |
| job_name | Profissão | E | Não ordenar profissões. Ausência pode refletir diferenças de cobertura. |
| real_state | Informação habitacional | D/E | Sem escala patrimonial. Revisar viés antes de eventual uso categórico. |
| ok_since | Trecho incompleto menciona dias | E/B | Só discutir recência após identificar evento e referência. |
| n_bankruptcies | Contagem de falências anteriores | D/B | Preferir ocorrência. Recorrência elevada exige mais suporte e revisão ética. |
| n_defaulted_loans | Empréstimos passados não pagos, correspondência provável com n_defaulted_loads | D/B | Histórico recorrente só após verificar janela e cauda. Comparar zero versus algum. |
| n_accounts | Quantidade de contas | A | Poucas ou muitas contas. Ombros monotônicos de saturação contra contagem e spline. Influência de acesso financeiro. |
| n_issues | Reclamações de terceiros sobre contas | E/B | Suspender por inconsistência. Intensidade só com contagem e denominador válidos. |
| application_time_applied | Horário da solicitação | B | Madrugada com distância circular contra seno e cosseno. Rever turnos de trabalho e artefatos. |
| application_time_in_funnel | Duração do fluxo de solicitação | B | Processo curto ou demorado. Testar ombros assimétricos contra log1p e faixas. Risco de conexão e acessibilidade. |
| email | Domínio do provedor de e-mail | D/E | Sem ordem. Proxy de inclusão digital, evitar no núcleo. |
| external_data_provider_credit_checks_last_2_year | Consultas de crédito em dois anos | E | Constante observada. Não construir tendência. |
| external_data_provider_credit_checks_last_month | Consultas em um mês | D/B | Poucos níveis. Controle discreto. Frequência alta só com janela coerente. |
| external_data_provider_credit_checks_last_year | Consultas em um ano | D/E | Indicador se validado. Não suavizar dois níveis. |
| external_data_provider_email_seen_before | Consulta anterior do e-mail, descrita como texto | E/B | Não atribuir dias ou frequência. Só definir recência com metadados. |
| external_data_provider_first_name | Primeiro nome | E | Excluir. Não inferir atributos protegidos. |
| external_data_provider_fraud_score | Score externo de fraude | D/E | Isolar até validar disponibilidade e utilidade. Sem significado de probabilidade. |
| lat_lon | Par de coordenadas | E | Evitar exposição e segregação. Não imputar endereço por sorteio. |
| marketing_channel | Origem de marketing | D/E | Indicadores apenas em sensibilidade. Não ordenar canais por risco observado. |
| profile_phone_number | Número de telefone | E | Apenas verificar duplicação. Risco de identificação. |
| reported_income | Renda declarada pelo solicitante | B/C | Faixas relativas só após saneamento e validação. C requer limites de erro por observação. Comparar log robusto. |
| shipping_state | Estado para entrega | E | Evitar discriminação territorial. Não converter taxas em pertinências. |
| shipping_zip_code | Código postal de entrega | E | Excluir. Distância entre inteiros não mede distância física. |
| profile_tags | Correspondência provável com tags do provedor | D/E | Indicadores múltiplos só com vocabulário treinado na dobra e revisão de conteúdo. |
| user_agent | Informação sobre dispositivo | E | Proxy tecnológico, sem conceito de solvência. |
| target_fraud | Marcação de dois tipos de fraude | E | Outro desfecho. Proibido como preditor e para filtrar a coorte primária. |
