# Dicionário de aquisição • 43 campos

**Fato documentado.** As definições resumem [o enunciado de terceiros](https://github.com/luanprates/nubank-challenge/blob/677e743a85f11e95c3748cd2613fd4ef847cfcca/questions.md). Correspondências aproximadas estão sinalizadas. Apenas os dois alvos faltam no teste público. O enunciado situa as entradas na aquisição em geral. Não há registro individual do instante de medição.

**Limitação comum a cada ficha.** Para todos os campos, o processo preciso de coleta, a construção ou fórmula e a geração artificial são desconhecidos além do que se explicita. Nenhuma margem de erro individual foi documentada. A imprecisão de cada observação é desconhecida. Nenhuma sentinela foi confirmada. Os candidatos a códigos especiais são hipóteses. Valores faltantes não recebem automaticamente pertinência ou zero. As unidades monetárias e periodicidades não estão estabelecidas.

**Resultado computacional.** NA histórico vem da saída 7 do notebook (45.000 linhas). Demais estatísticas usam somente desenvolvimento (33.392). K conta valores brutos distintos não nulos. Os limites são empíricos, com finitos, retirados os negativos do indicador de e-mail e extraída só a hora de HH:MM:SS. NA e infinitos são contados separadamente. Detalhes em [perfil](results/tables/profile.csv), [taxas](results/tables/rates.csv) e [faltantes](results/tables/missing.csv).

**Evidência experimental.** AUC e AP são médias de validação univariada exploratória, não medidas de ganho incremental. O traço significa teste omitido por papel, cardinalidade ou privacidade. **Hipótese** designa leitura e ressalvas. **Decisão metodológica** designa a [triagem A–E](docs/FUZZY_CANDIDATES.md). A ausência de predicado justificável favorece o controle clássico ou a exclusão.

## ids

- **Definição** — Identificador do solicitante. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — código individual. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 0. No desenvolvimento, K = 33392, NA = 0, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Chave de integridade. Único não comprova independência familiar.
- **Triagem E** — Sem gradação. Usar apenas para controle.

## target_default

- **Definição** — Indicador de inadimplência. Origem — rótulo do desafio, apuração desconhecida. Tempo — desfecho indisponível para predição.
- **Domínio e escala** — False ou True. Tipo lido bool, binária nominal, sem gradação ou unidade.
- **Observação** — NA histórico 3259. No desenvolvimento, K = 2, NA = 0, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Desfecho sem horizonte, atraso mínimo ou regra de censura conhecidos. Ausente fica sem rótulo.
- **Triagem D/E** — Preservar binário. Nunca usar como entrada.

## score_1

- **Definição** — Classe de score de crédito 1. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 7 códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 562. No desenvolvimento, K = 7, NA = 0, infinitos = 0. AUC / AP = 0,654 / 0,246.
- **Interpretação e limites** — Resumo opaco. Cada classe contém cinco códigos de score_2 no desenvolvimento.
- **Triagem D/B** — Indicadores. Grau de qualidade só com ordem, significado e data confirmados.

## score_2

- **Definição** — Classe de score de crédito 2. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 35 códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 562. No desenvolvimento, K = 35, NA = 0, infinitos = 0. AUC / AP = 0,662 / 0,261.
- **Interpretação e limites** — Mais granular. Determina score_1 nesta amostra, sem provar a fórmula.
- **Triagem D/B** — Controle categórico isolado e ablação conjunta. Ordem de risco aprendida pode vazar o alvo.

## score_3

- **Definição** — Score de crédito 3. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — múltiplos de dez. Tipo lido float64, índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos. Faixa analisada de 0 a 910.
- **Observação** — NA histórico 562. No desenvolvimento, K = 86, NA = 0, infinitos = 0. AUC / AP = 0,540 / 0,174.
- **Interpretação e limites** — Zero pode ser extremo válido ou código. Direção de risco ignorada.
- **Triagem D/B** — Comparar ordem numérica e faixas. Só interpretar níveis com âncoras externas.

## score_4

- **Definição** — Score de crédito 4. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — real. Tipo lido float64, índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos. Faixa analisada de 86,1915723 a 113,9782342.
- **Observação** — NA histórico 0. No desenvolvimento, K = 33392, NA = 0, infinitos = 0. AUC / AP = 0,506 / 0,163.
- **Interpretação e limites** — Concentrado perto de 100. Extremos relativos sem significado financeiro conhecido.
- **Triagem D** — Sem ganho univariado claro. Dispersão não mede erro individual.

## score_5

- **Definição** — Score de crédito 5. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — real entre 0 e 1 observado. Tipo lido float64, índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos. Faixa analisada de 0,000100866821 a 0,9999733703.
- **Observação** — NA histórico 0. No desenvolvimento, K = 33392, NA = 0, infinitos = 0. AUC / AP = 0,503 / 0,161.
- **Interpretação e limites** — Aparência uniforme. Não há evidência de que seja probabilidade.
- **Triagem D** — Escala limitada não implica pertinência. Preservar como controle ou ablar.

## score_6

- **Definição** — Score de crédito 6. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — real. Tipo lido float64, índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos. Faixa analisada de 60,66303925 a 142,1924002.
- **Observação** — NA histórico 0. No desenvolvimento, K = 33392, NA = 0, infinitos = 0. AUC / AP = 0,495 / 0,161.
- **Interpretação e limites** — Centro próximo de 100, mais disperso que score_4. Natureza dos extremos desconhecida.
- **Triagem D** — Testar remoção. Sem predicado financeiro justificado.

## risk_rate

- **Definição** — Risco atribuído ao solicitante. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — real. Tipo lido float64, índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos. Faixa analisada de 0,02 a 0,9.
- **Observação** — NA histórico 562. No desenvolvimento, K = 80, NA = 0, infinitos = 0. AUC / AP = 0,573 / 0,190.
- **Interpretação e limites** — Pode condensar decisão de modelo anterior. Nem horizonte nem calibração conhecidos.
- **Triagem B/E** — Risco relativo alto só com procedência e instante válidos. Isolar para evitar circularidade.

## last_amount_borrowed

- **Definição** — Montante do último empréstimo. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — real positivo observado. Tipo lido float64, magnitude numérica ordenada, tratada como contínua. Unidade e escala de razão a confirmar. Faixa analisada de 1005,18 a 35059,6.
- **Observação** — NA histórico 29956. No desenvolvimento, K = 10853, NA = 22108, infinitos = 0. AUC / AP = 0,521 / 0,168.
- **Interpretação e limites** — Montante elevado não mede saldo atual. Ausência coincide com prazo. Associação com income.
- **Triagem B** — Empréstimo grande em contexto comparável. Ombro crescente ou log contínuo. Exigir moeda e época.

## last_borrowed_in_months

- **Definição** — Duração do último empréstimo, descrição mal formatada. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 36 ou 60, meses sugeridos pelo nome. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 36 a 60.
- **Observação** — NA histórico 29956. No desenvolvimento, K = 2, NA = 22108, infinitos = 0. AUC / AP = 0,556 / 0,184.
- **Interpretação e limites** — Prazo maior pode representar outro produto. Não interpretar como tempo desde a contratação.
- **Triagem D** — Dois suportes favorecem indicador com classe ausente. Sem evidência para interpolar.

## credit_limit

- **Definição** — Sem entrada no dicionário de aquisição. Origem — origem e instante desconhecidos. Tempo — bloqueada.
- **Domínio e escala** — real não negativo observado. Tipo lido float64, magnitude numérica ordenada, tratada como contínua. Unidade e escala de razão a confirmar. Faixa analisada de 0 a 448269.
- **Observação** — NA histórico 13800. No desenvolvimento, K = 15856, NA = 10558, infinitos = 0. AUC / AP = 0,518 / 0,169.
- **Interpretação e limites** — Pode ser limite anterior ou concedido. Zero difere de ausência. Associação com contas e renda.
- **Triagem E/B** — Bloquear. Só estudar limite alto se comprovadamente prévio e contextualizado.

## reason

- **Definição** — Motivo da consulta de CPF. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 566. No desenvolvimento, K = 11852, NA = 2, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Muitos níveis. Não equivale necessariamente a finalidade do crédito. Potencial identificação.
- **Triagem D/E** — Sem escala. Suspender até decodificação e suporte mínimo.

## income

- **Definição** — Estimativa de renda do provedor. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — real positivo observado. Tipo lido float64, magnitude numérica ordenada, tratada como contínua. Unidade e escala de razão a confirmar. Faixa analisada de 4835,29 a 5000027,83.
- **Observação** — NA histórico 562. No desenvolvimento, K = 31482, NA = 0, infinitos = 0. AUC / AP = 0,546 / 0,177.
- **Interpretação e limites** — Proxy de recursos. Cauda longa. Período, moeda, erro e modelo desconhecidos.
- **Triagem A/C** — Renda relativamente baixa ou alta. Ombros assimétricos em log contra spline. C depende de erros validados. Risco socioeconômico.

## facebook_profile

- **Definição** — Indicação de perfil na rede. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — False ou True. Tipo lido object, binária nominal, sem gradação ou unidade.
- **Observação** — NA histórico 4458. No desenvolvimento, K = 2, NA = 3359, infinitos = 0. AUC / AP = 0,606 / 0,204.
- **Interpretação e limites** — Indicador digital sujeito a cobertura desigual. Falta não significa False.
- **Triagem E/D** — Não gradual. Potencial discriminação por acesso digital. Excluir do núcleo.

## state

- **Definição** — Residência por estado. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 48 códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 562. No desenvolvimento, K = 48, NA = 0, infinitos = 0. AUC / AP = 0,531 / 0,172.
- **Interpretação e limites** — Geografia codificada. Cardinalidade não autoriza mapear UFs. Distinguir entrega.
- **Triagem E** — Proxy territorial. Não impor proximidade entre códigos.

## zip

- **Definição** — Código postal residencial. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 562. No desenvolvimento, K = 811, NA = 0, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Granularidade desconhecida. Pode refletir região e renda.
- **Triagem E** — Evitar segregação geográfica, sem distância numérica defensável.

## channel

- **Definição** — Canal de solicitação. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — um código. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 562. No desenvolvimento, K = 1, NA = 0, infinitos = 0. AUC / AP = 0,500 / 0,160.
- **Interpretação e limites** — Constante. Distinguir marketing_channel.
- **Triagem E** — Sem variação observada. Descartar.

## job_name

- **Definição** — Profissão. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 3336. No desenvolvimento, K = 24923, NA = 2051, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Não mede estabilidade ou remuneração. Possível proxy social e muitos níveis raros.
- **Triagem E** — Não ordenar profissões. Ausência pode refletir diferenças de cobertura.

## real_state

- **Definição** — Informação habitacional. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 5 códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 562. No desenvolvimento, K = 5, NA = 0, infinitos = 0. AUC / AP = 0,522 / 0,167.
- **Interpretação e limites** — Não é estado geográfico. Posse ou aluguel não decodificados. Níveis raros.
- **Triagem D/E** — Sem escala patrimonial. Revisar viés antes de eventual uso categórico.

## ok_since

- **Definição** — Trecho incompleto menciona dias. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — inteiros observados. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 141.
- **Observação** — NA histórico 26545. No desenvolvimento, K = 99, NA = 19573, infinitos = 0. AUC / AP = 0,505 / 0,162.
- **Interpretação e limites** — Evento inicial e fim desconhecidos. Zero e cauda não indicam recuperação comprovada.
- **Triagem E/B** — Só discutir recência após identificar evento e referência.

## n_bankruptcies

- **Definição** — Contagem de falências anteriores. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — inteiros. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 5.
- **Observação** — NA histórico 697. No desenvolvimento, K = 6, NA = 105, infinitos = 0. AUC / AP = 0,504 / 0,161.
- **Interpretação e limites** — Histórico adverso raro. Extremos têm poucos casos, janelas e enquadramento desconhecidos.
- **Triagem D/B** — Preferir ocorrência. Recorrência elevada exige mais suporte e revisão ética.

## n_defaulted_loans

- **Definição** — Empréstimos passados não pagos, correspondência provável com n_defaulted_loads. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 0, 1, 2, 3 ou 5. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 5.
- **Observação** — NA histórico 574. No desenvolvimento, K = 5, NA = 10, infinitos = 0. AUC / AP = 0,499 / 0,159.
- **Interpretação e limites** — Poucos positivos. Confirmar que o episódio alvo não entra na contagem.
- **Triagem D/B** — Histórico recorrente só após verificar janela e cauda. Comparar zero versus algum.

## n_accounts

- **Definição** — Quantidade de contas. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — inteiros. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 49.
- **Observação** — NA histórico 562. No desenvolvimento, K = 43, NA = 0, infinitos = 0. AUC / AP = 0,510 / 0,163.
- **Interpretação e limites** — Amplitude de relacionamento, sem indicar dívida, atividade ou saldo. Conferir n_issues.
- **Triagem A** — Poucas ou muitas contas. Ombros monotônicos de saturação contra contagem e spline. Influência de acesso financeiro.

## n_issues

- **Definição** — Reclamações de terceiros sobre contas. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — inteiros. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 49.
- **Observação** — NA histórico 11544. No desenvolvimento, K = 43, NA = 8832, infinitos = 0. AUC / AP = 0,516 / 0,164.
- **Interpretação e limites** — Quase réplica de n_accounts quando presente. Reclamação não implica inadimplência.
- **Triagem E/B** — Suspender por inconsistência. Intensidade só com contagem e denominador válidos.

## application_time_applied

- **Definição** — Horário da solicitação. Origem — fluxo digital inferido. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — HH:MM:SS, inclui 24 e 60. Tipo lido object, hora discreta com minutos e segundos, circular se válida, sem ordem linear global. Faixa analisada de 0 a 24.
- **Observação** — NA histórico 0. No desenvolvimento, K = 28020, NA = 0, infinitos = 0. AUC / AP = 0,552 / 0,184.
- **Interpretação e limites** — Sem dia e fuso. Relógio inválido em parte da amostra. Não autoriza separação cronológica.
- **Triagem B** — Madrugada com distância circular contra seno e cosseno. Rever turnos de trabalho e artefatos.

## application_time_in_funnel

- **Definição** — Duração do fluxo de solicitação. Origem — fluxo digital inferido. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — inteiros, unidade desconhecida. Tipo lido int64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 500.
- **Observação** — NA histórico 0. No desenvolvimento, K = 501, NA = 0, infinitos = 0. AUC / AP = 0,507 / 0,165.
- **Interpretação e limites** — Zero e teto podem indicar truncamento. Mede interação, não intenção.
- **Triagem B** — Processo curto ou demorado. Testar ombros assimétricos contra log1p e faixas. Risco de conexão e acessibilidade.

## email

- **Definição** — Domínio do provedor de e-mail. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 6 domínios. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 0. No desenvolvimento, K = 6, NA = 0, infinitos = 0. AUC / AP = 0,520 / 0,169.
- **Interpretação e limites** — Inclui grafias raras. Correção automática pode fundir provedores distintos.
- **Triagem D/E** — Sem ordem. Proxy de inclusão digital, evitar no núcleo.

## external_data_provider_credit_checks_last_2_year

- **Definição** — Consultas de crédito em dois anos. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — zero quando presente. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 0.
- **Observação** — NA histórico 22628. No desenvolvimento, K = 1, NA = 16821, infinitos = 0. AUC / AP = 0,497 / 0,159.
- **Interpretação e limites** — Cobertura parcial e incompatibilidade com janelas curtas. Zero pode ser preenchimento.
- **Triagem E** — Constante observada. Não construir tendência.

## external_data_provider_credit_checks_last_month

- **Definição** — Consultas em um mês. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 0 a 3. Tipo lido int64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 3.
- **Observação** — NA histórico 0. No desenvolvimento, K = 4, NA = 0, infinitos = 0. AUC / AP = 0,505 / 0,161.
- **Interpretação e limites** — Pode exceder o ano. Não interpretar como procura intensa sem validar escopo.
- **Triagem D/B** — Poucos níveis. Controle discreto. Frequência alta só com janela coerente.

## external_data_provider_credit_checks_last_year

- **Definição** — Consultas em um ano. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 0 ou 1 quando presente. Tipo lido float64, quantidade discreta ordenada, razão se o zero for genuíno. Unidade dada pelo evento ou duração. Faixa analisada de 0 a 1.
- **Observação** — NA histórico 15124. No desenvolvimento, K = 2, NA = 11210, infinitos = 0. AUC / AP = 0,499 / 0,159.
- **Interpretação e limites** — Contagem restrita e incompleta. Sem garantia de encaixe das janelas.
- **Triagem D/E** — Indicador se validado. Não suavizar dois níveis.

## external_data_provider_email_seen_before

- **Definição** — Consulta anterior do e-mail, descrita como texto. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — −999, −1 e 0 a 59. Tipo lido float64, índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos. Faixa analisada de 0 a 59.
- **Observação** — NA histórico 2233. No desenvolvimento, K = 62, NA = 1683, infinitos = 0. AUC / AP = 0,561 / 0,194.
- **Interpretação e limites** — Formato numérico contradiz leitura booleana. Negativos são candidatos a sentinela, unidade ignorada.
- **Triagem E/B** — Não atribuir dias ou frequência. Só definir recência com metadados.

## external_data_provider_first_name

- **Definição** — Primeiro nome. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — valores de alta cardinalidade. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 0. No desenvolvimento, K = 26392, NA = 0, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Quase identificador e proxy demográfico.
- **Triagem E** — Excluir. Não inferir atributos protegidos.

## external_data_provider_fraud_score

- **Definição** — Score externo de fraude. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — inteiros de 0 a 1000. Tipo lido int64, índice numérico. Ordem dos números observável, sentido financeiro, escala e unidade desconhecidos. Faixa analisada de 0 a 1000.
- **Observação** — NA histórico 0. No desenvolvimento, K = 1001, NA = 0, infinitos = 0. AUC / AP = 0,500 / 0,159.
- **Interpretação e limites** — Não é o rótulo de fraude. Direção, atualização e desempenho desconhecidos.
- **Triagem D/E** — Isolar até validar disponibilidade e utilidade. Sem significado de probabilidade.

## lat_lon

- **Definição** — Par de coordenadas. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — pares textuais. Tipo lido object, par de números com estrutura espacial, sem ordem unidimensional ou unidade confirmada.
- **Observação** — NA histórico 1363. No desenvolvimento, K = 19220, NA = 1040, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Localização sem precisão, referente e sistema de coordenadas confirmados.
- **Triagem E** — Evitar exposição e segregação. Não imputar endereço por sorteio.

## marketing_channel

- **Definição** — Origem de marketing. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 9 canais. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 3578. No desenvolvimento, K = 9, NA = 2633, infinitos = 0. AUC / AP = 0,537 / 0,175.
- **Interpretação e limites** — Exposição a campanha ou convite, diferente de channel. Pode mudar com seleção.
- **Triagem D/E** — Indicadores apenas em sensibilidade. Não ordenar canais por risco observado.

## profile_phone_number

- **Definição** — Número de telefone. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — texto individual. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 0. No desenvolvimento, K = 33392, NA = 0, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Chave potencial de repetição, formato não é magnitude.
- **Triagem E** — Apenas verificar duplicação. Risco de identificação.

## reported_income

- **Definição** — Renda declarada pelo solicitante. Origem — autodeclaração documentada. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — valores finitos positivos e +inf. Tipo lido float64, magnitude numérica ordenada, tratada como contínua. Unidade e escala de razão a confirmar. Faixa analisada de 403 a 6,3555e+15.
- **Observação** — NA histórico 0. No desenvolvimento, K = 30498, NA = 0, infinitos = 51. AUC / AP = 0,498 / 0,158.
- **Interpretação e limites** — Picos extremos e baixa concordância com income. Não inferir mentira ou erro individual.
- **Triagem B/C** — Faixas relativas só após saneamento e validação. C requer limites de erro por observação. Comparar log robusto.

## shipping_state

- **Definição** — Estado para entrega. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — 25 códigos. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 0. No desenvolvimento, K = 25, NA = 0, infinitos = 0. AUC / AP = 0,526 / 0,175.
- **Interpretação e limites** — Destino não é necessariamente residência. Cobertura regional desigual possível.
- **Triagem E** — Evitar discriminação territorial. Não converter taxas em pertinências.

## shipping_zip_code

- **Definição** — Código postal de entrega. Origem — fonte específica desconhecida. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — inteiro usado como código. Tipo lido int64, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 0. No desenvolvimento, K = 23486, NA = 0, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Cardinalidade elevada, aritmética sem sentido. Pode revelar localização.
- **Triagem E** — Excluir. Distância entre inteiros não mede distância física.

## profile_tags

- **Definição** — Correspondência provável com tags do provedor. Origem — provedor, conforme descrição ou prefixo. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — coleções serializadas. Tipo lido object, conjunto de rótulos nominais, sem ordem total ou unidade.
- **Observação** — NA histórico 0. No desenvolvimento, K = 19964, NA = 0, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Etiquetas opacas. Ordem textual pode inflar cardinalidade. Origem temporal incerta.
- **Triagem D/E** — Indicadores múltiplos só com vocabulário treinado na dobra e revisão de conteúdo.

## user_agent

- **Definição** — Informação sobre dispositivo. Origem — fluxo digital inferido. Tempo — aquisição presumida, a verificar.
- **Domínio e escala** — strings. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 722. No desenvolvimento, K = 297, NA = 522, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Pode refletir equipamento e acesso. Ausência pode ser técnica.
- **Triagem E** — Proxy tecnológico, sem conceito de solvência.

## target_fraud

- **Definição** — Marcação de dois tipos de fraude. Origem — rótulo do desafio, apuração desconhecida. Tempo — desfecho indisponível para predição.
- **Domínio e escala** — fraud_id ou fraud_friends_family. Tipo lido object, categorias nominais discretas, sem ordem ou unidade.
- **Observação** — NA histórico 43478. No desenvolvimento, K = 2, NA = 32302, infinitos = 0. AUC / AP = —.
- **Interpretação e limites** — Ausência significa sem fraude segundo o texto, não prova inexistência. Forte associação com o alvo.
- **Triagem E** — Outro desfecho. Proibido como preditor e para filtrar a coorte primária.
