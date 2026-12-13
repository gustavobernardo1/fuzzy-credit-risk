# Seleção preliminar de conceitos

## O que se pretende medir

**Fato documentado.** Na formulação de [Zadeh (1965)](https://doi.org/10.1016/S0019-9958(65)90241-X), um conjunto fuzzy A em X admite μ_A de X em [0,1]. O caso clássico usa só 0 e 1. Pertinência expressa compatibilidade com o predicado. Uma conta exata de 12 pode ser parcialmente compatível com “muitas contas”. Isso independe da frequência de inadimplência entre pessoas com 12 contas. Dois predicados não precisam somar um.

**Decisão metodológica.** Adotar para número fuzzy a convenção de subconjunto normal, convexo em sentido fuzzy, semicontínuo superiormente e de suporte compacto em ℝ. Seus cortes {x | μ(x) ≥ α}, 0 < α ≤ 1, são intervalos fechados encaixados. Seria uma representação de valores plausíveis de uma observação imprecisa, distinta do conjunto linguístico aplicado ao valor pontual. Uma gaussiana não truncada como predicado não atende a essa convenção de suporte.

Vagueza concerne à fronteira de “alto”. Incerteza epistêmica inclui ignorar a unidade da renda. Aleatoriedade concerne ao mecanismo de resultados possíveis. Probabilidade quantifica eventos sob um modelo. Variabilidade é dispersão entre registros. Erro de medição é discrepância em relação ao valor de referência. Ausência é falta de registro. Um desvio-padrão populacional não dá o erro individual. Nem duas rendas discordantes garantem um intervalo que contenha a verdadeira.

## Critérios propostos para discussão

**Hipótese.** A significa plausibilidade linguística forte. B requer validação semântica ou empírica adicional. C é possibilidade de imprecisão individual a investigar, sem autorização para atribuir número fuzzy agora. D preserva representação clássica se elegível. E retira da lista principal de entradas, inclusive alvos. Classes sobrepostas explicitam alternativas condicionais. Nenhum escore de crédito vira probabilidade por estar entre zero e um.

- **Renda estimada e contas.** Há ordem e fronteiras vagas para pouco ou muito, mas os conceitos são relativos à população. Mais contas não significa monotonicamente mais risco. Testar ombros monotônicos lineares saturantes ou sigmoidais para extremos. No meio, trapézio se houver núcleo plausível, triângulo se houver pico único, sino generalizado ou gaussiana com larguras assimétricas se a transição for gradual. Log da renda pode expressar distâncias relativas, sujeito a suporte positivo. Para contas avaliar funções somente nos inteiros. Pouco sinal isolado limita a prioridade preditiva.
- **Tempo.** Se o relógio for validado, distância circular d(t,c)=min(|t−c|,24−|t−c|) em [0,24) evita descontinuidade à meia-noite. Um perfil periódico proporcional a exp{κ[cos(2π(t−c)/24)−1]} teria pico unitário para κ positivo. É família possível, sem centro ou largura escolhidos. Duração no fluxo requer tempo linear, com caudas possivelmente distintas. Não inferir urgência, fraude ou fragilidade digital.
- **Histórico e discrepância.** Eventos raros e prazo em dois níveis favorecem indicadores. Medidas de empréstimo relativas à renda só são admissíveis com unidade e período compatíveis. A razão observada pode refletir o denominador. Não a chamar de capacidade de pagamento. Não usar a discrepância para inferir desonestidade.

**Decisão metodológica.** Solicitar a especialistas âncoras, zonas de transição e casos de fronteira sem acesso aos desfechos de teste. Como controle, estimar quantis e larguras robustas no treino interno, com análise de estabilidade por reamostragem. Quantis fornecem posição relativa, não validam significado. Restringir ordem, cobertura e suportes mínimos. Empates podem colapsar conjuntos. Comparar com discretização nos mesmos pontos e com bases suaves convencionais de dimensão semelhante. Em cada domínio examinar se o vetor de pertinências separa valores distintos. Platôs podem perder extremos, enquanto funções adjacentes lineares complementares podem codificar exatamente a posição no segmento. Se a soma das pertinências for constante, há colinearidade com o intercepto. Avaliar remoção de coluna redundante ou regularização. Uma transformação determinística de X não cria informação adicional sobre Y. Pode mudar o viés de aproximação de uma classe restrita.

Para inferência futura, discutir mínimo versus produto para conjunção e máximo para agregação Mamdani. Avaliar centroide com cobertura e saída de reserva em caso de ativação nula. Em Sugeno comparar média ponderada de consequentes constantes e locais, controlando extrapolação. Nenhuma saída é probabilidade calibrada por construção. Registrar conflitos, cobertura, monotonicidade justificável e fidelidade das explicações. Uma grade com m termos por entrada e p entradas chega a m^p regras. Limitar interações, comparar módulos hierárquicos e poda interna. Congelar regras, formas e critérios somente após discussão humana.

## Matriz individual

**Decisão metodológica e evidência experimental.** Consultar [fichas](../DATA_DICTIONARY.md) para semântica e [método da exploração](EXPLORATORY_ANALYSIS.md) para as médias univariadas. Traço indica avaliação omitida. AUC próxima de 0,5 não exclui interações.

| Variável | Classe | AUC / AP | Justificativa e controle |
|---|---|---|---|
| ids | E | — | Sem gradação. Usar apenas para controle. |
| target_default | D/E | — | Preservar binário. Nunca usar como entrada. |
| score_1 | D/B | 0,654 / 0,246 | Indicadores. Grau de qualidade só com ordem, significado e data confirmados. |
| score_2 | D/B | 0,662 / 0,261 | Controle categórico isolado e ablação conjunta. Ordem de risco aprendida pode vazar o alvo. |
| score_3 | D/B | 0,540 / 0,174 | Comparar ordem numérica e faixas. Só interpretar níveis com âncoras externas. |
| score_4 | D | 0,506 / 0,163 | Sem ganho univariado claro. Dispersão não mede erro individual. |
| score_5 | D | 0,503 / 0,161 | Escala limitada não implica pertinência. Preservar como controle ou ablar. |
| score_6 | D | 0,495 / 0,161 | Testar remoção. Sem predicado financeiro justificado. |
| risk_rate | B/E | 0,573 / 0,190 | Risco relativo alto só com procedência e instante válidos. Isolar para evitar circularidade. |
| last_amount_borrowed | B | 0,521 / 0,168 | Empréstimo grande em contexto comparável. Ombro crescente ou log contínuo. Exigir moeda e época. |
| last_borrowed_in_months | D | 0,556 / 0,184 | Dois suportes favorecem indicador com classe ausente. Sem evidência para interpolar. |
| credit_limit | E/B | 0,518 / 0,169 | Bloquear. Só estudar limite alto se comprovadamente prévio e contextualizado. |
| reason | D/E | — | Sem escala. Suspender até decodificação e suporte mínimo. |
| income | A/C | 0,546 / 0,177 | Renda relativamente baixa ou alta. Ombros assimétricos em log contra spline. C depende de erros validados. Risco socioeconômico. |
| facebook_profile | E/D | 0,606 / 0,204 | Não gradual. Potencial discriminação por acesso digital. Excluir do núcleo. |
| state | E | 0,531 / 0,172 | Proxy territorial. Não impor proximidade entre códigos. |
| zip | E | — | Evitar segregação geográfica, sem distância numérica defensável. |
| channel | E | 0,500 / 0,160 | Sem variação observada. Descartar. |
| job_name | E | — | Não ordenar profissões. Ausência pode refletir diferenças de cobertura. |
| real_state | D/E | 0,522 / 0,167 | Sem escala patrimonial. Revisar viés antes de eventual uso categórico. |
| ok_since | E/B | 0,505 / 0,162 | Só discutir recência após identificar evento e referência. |
| n_bankruptcies | D/B | 0,504 / 0,161 | Preferir ocorrência. Recorrência elevada exige mais suporte e revisão ética. |
| n_defaulted_loans | D/B | 0,499 / 0,159 | Histórico recorrente só após verificar janela e cauda. Comparar zero versus algum. |
| n_accounts | A | 0,510 / 0,163 | Poucas ou muitas contas. Ombros monotônicos de saturação contra contagem e spline. Influência de acesso financeiro. |
| n_issues | E/B | 0,516 / 0,164 | Suspender por inconsistência. Intensidade só com contagem e denominador válidos. |
| application_time_applied | B | 0,552 / 0,184 | Madrugada com distância circular contra seno e cosseno. Rever turnos de trabalho e artefatos. |
| application_time_in_funnel | B | 0,507 / 0,165 | Processo curto ou demorado. Testar ombros assimétricos contra log1p e faixas. Risco de conexão e acessibilidade. |
| email | D/E | 0,520 / 0,169 | Sem ordem. Proxy de inclusão digital, evitar no núcleo. |
| external_data_provider_credit_checks_last_2_year | E | 0,497 / 0,159 | Constante observada. Não construir tendência. |
| external_data_provider_credit_checks_last_month | D/B | 0,505 / 0,161 | Poucos níveis. Controle discreto. Frequência alta só com janela coerente. |
| external_data_provider_credit_checks_last_year | D/E | 0,499 / 0,159 | Indicador se validado. Não suavizar dois níveis. |
| external_data_provider_email_seen_before | E/B | 0,561 / 0,194 | Não atribuir dias ou frequência. Só definir recência com metadados. |
| external_data_provider_first_name | E | — | Excluir. Não inferir atributos protegidos. |
| external_data_provider_fraud_score | D/E | 0,500 / 0,159 | Isolar até validar disponibilidade e utilidade. Sem significado de probabilidade. |
| lat_lon | E | — | Evitar exposição e segregação. Não imputar endereço por sorteio. |
| marketing_channel | D/E | 0,537 / 0,175 | Indicadores apenas em sensibilidade. Não ordenar canais por risco observado. |
| profile_phone_number | E | — | Apenas verificar duplicação. Risco de identificação. |
| reported_income | B/C | 0,498 / 0,158 | Faixas relativas só após saneamento e validação. C requer limites de erro por observação. Comparar log robusto. |
| shipping_state | E | 0,526 / 0,175 | Evitar discriminação territorial. Não converter taxas em pertinências. |
| shipping_zip_code | E | — | Excluir. Distância entre inteiros não mede distância física. |
| profile_tags | D/E | — | Indicadores múltiplos só com vocabulário treinado na dobra e revisão de conteúdo. |
| user_agent | E | — | Proxy tecnológico, sem conceito de solvência. |
| target_fraud | E | — | Outro desfecho. Proibido como preditor e para filtrar a coorte primária. |
