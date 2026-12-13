# Análise exploratória • etapa 1

## População e separação

**Resultado computacional.** A conferência estrutural antecedeu os diagnósticos supervisionados. Há 45.000 linhas, 35.080 negativas, 6.661 positivas e 3.259 sem resposta. Nenhum ID ou telefone repetido no treino, nenhuma duplicata integral ou de preditores após retirar identificadores diretos e alvos. O perfil financeiro especificado em [split.py](../src/data/split.py) repete-se 561 vezes além da primeira no bloco de 562 linhas sem renda estimada. Nenhum caso elegível pertence a esse bloco e os perfis com renda são únicos. Ausência conjunta não identifica uma mesma pessoa. Não há data completa nem chave de domicílio. [Reserva](../data/metadata/split.json) estratificada 80/20. O teste interno tem 8.349 casos sem avaliação. O desenvolvimento tem **33.392**, com **5.329 positivos (15,96%) e 28.063 negativos**. Todos os números a seguir usam esse desenvolvimento.

![Taxas, rendas e razão no desenvolvimento](../results/figures/development.png)

A linha tracejada marca a prevalência. Intervalos pontuais de Wilson de 95% pressupõem observações independentes dentro de cada grupo, sem correção por inspeção múltipla. Os eixos de renda mantêm os extremos finitos. A figura mostra associações marginais e não efeitos causais.

## Como reproduzir e ler os resultados

- **Resultado computacional.** [Perfil individual](../results/tables/profile.csv) contém cardinalidade e NA brutos, infinitos, quantis, média, desvio amostral, assimetria e contagens além de 1,5 intervalos interquartis dos quartis externos. A regra é um sinalizador, inadequada como exclusão automática, sobretudo quando IQR = 0. [Correlações](../results/tables/correlations.csv) calculam Pearson e Spearman em pares completos, omitindo constantes e códigos postais. A hora não entra como variável linear. [Dependência](../results/tables/dependence.csv) usa informação mútua ajustada ao acaso (AMI, normalização aritmética), inclusive para associações não monotônicas, com categoria própria para ausência, até dez grupos quantílicos para numéricas com mais de 50 níveis. Pode capturar ausência compartilhada ou perder padrões finos. Códigos individuais e campos de alta cardinalidade foram evitados.
- **Resultado computacional.** [Taxas por grupo](../results/tables/rates.csv) e [ausências](../results/tables/missing.csv) trazem tamanho, eventos, fração, limites de Wilson. NA na primeira tabela é categoria. True na segunda significa valor ausente antes das recodificações. Agrupamentos descritivos no desenvolvimento inteiro não são transformações prontas para treino. [Métricas e anomalias](../results/metrics/stage01.json) registram cinco quantis das divergências.
- **Evidência experimental exploratória.** Para 31 campos foram executadas [cinco dobras estratificadas comuns](../results/tables/folds.csv), semente 20181212. Em cada treino interno, separar numéricas com mais de 12 níveis pelos decis de treino, fundindo empates, e manter demais níveis como categorias. A hora inteira é tratada como numérica nesse diagnóstico. Cada categoria g recebe (positivos_g + 20π)/(n_g + 20), π prevalência de treino, inclusive categoria de ausentes. Nível inédito recebe π. Peso 20 fixo exploratório, sem busca. Reportar médias simples das AUCs e precisão média (AP) das validações. Infinitos e negativos do indicador de e-mail são mascarados neste diagnóstico. Nenhum ponto do próprio grupo de validação participa do ajuste. Esta triagem não determina o melhor modelo, não estima desempenho final e não justifica uso automático dos campos.

## Rendas

**Resultado computacional.** Em 33.341 pares finitos, a renda declarada supera a estimada em 65,97%. A diferença declarada menos estimada tem quartis −19.076,00, 32.707,68 e 84.828,58. A razão correspondente tem quartis 0,723, 1,505 e 2,569, com P1 e P99 de 0,032 e 10,647. Pearson é 0,00544, Spearman 0,00176. Retirando apenas para sensibilidade os valores declarados acima de 200.000, Spearman segue em 0,00144. Baixa associação linear e de postos não demonstra independência.

A estimada tem mediana 60.935,09, IQR 41.021,30, máximo 5.000.027,83 e assimetria 27,06. Na declarada há 51 infinitos. A mediana finita é 101.674 e o P99 é 199.470,4. Acima de 200.000 há somente cinco valores finitos distintos, em 249 registros, entre 1,2 milhão e 6.355.500.000.111.444. A média fica dominada por eles. O corte de 200.000 descreve a lacuna observada, sem implicar limite de renda plausível.

**Evidência experimental.** AUC/AP de 0,546/0,177 para estimada e 0,498/0,158 para declarada. Nos decis inferior e superior de renda estimada, 634/3.340 (18,98%) e 405/3.340 (12,13%) inadimplentes. **Conjectura.** Códigos especiais, escalas incompatíveis ou geração parcialmente independente são explicações concorrentes. A origem declarada difere da estimativa do provedor. Sem unidade, período e referência verdadeira, nem razão nem diferença estimam viés de declaração. Avaliar log-razão apenas como sensibilidade, contra ambas as parcelas separadas. O denominador sozinho pode induzir aparente sinal.

## Scores e redundância

| Campo | Resultado computacional | AUC / AP exploratórias |
|---|---|---|
| score_1 | 7 códigos | 0,654 / 0,246 |
| score_2 | 35 códigos | 0,662 / 0,261 |
| score_3 | 86 níveis, múltiplos de dez de 0 a 910 | 0,540 / 0,174 |
| score_4 | média 100,015 e desvio 3,181 | 0,506 / 0,163 |
| score_5 | média 0,500 e desvio 0,288 | 0,503 / 0,161 |
| score_6 | média 99,932 e desvio 10,050 | 0,495 / 0,161 |
| risk_rate | 80 níveis, mediana 0,29 | 0,573 / 0,190 |

**Resultado computacional.** Cada código de score_2 se associa a um único score_1 e cada score_1 a cinco códigos de score_2, AMI 0,667. Dependência direcional observada, ordem desconhecida. Os scores 4–6 são individualmente únicos em cada linha. **Conjectura.** Os momentos de score_5 são compatíveis com uniforme unitária, e 4 e 6 têm centros e simetria sugestivos de geração paramétrica. Momentos não identificam distribuições ou algoritmo. Manter resultados próximos ao acaso, inclusive os negativos. **Decisão metodológica.** Ablar 1 e 2 em conjunto e separadamente. Sem acesso à construção e à cronologia, uma boa ordenação não confere significado linguístico.

## Histórico financeiro

**Resultado computacional.** Entre 24.560 observações com n_issues, 24.048 (97,92%) igualam n_accounts, r = 0,99924, ρ = 0,99904. A descrição de reclamações não explica tamanha igualdade. Não somar as duas. Há 140 históricos com pelo menos um empréstimo não pago e apenas 42 registros com duas ou mais falências. AUCs respectivas de 0,499 e 0,504. A incerteza nas caudas impede apoiar monotonicidade.

Montante e prazo anteriores estão simultaneamente ausentes em 22.108 casos e nunca divergem quanto à presença. AMI 0,598 pode refletir o padrão comum. Em pares completos, ρ = 0,367. O montante tem mediana 12.010,36 e ρ = 0,480 com renda estimada. Para prazo 36, 1.132/9.076 (12,47%, IC 11,81–13,17%). Para 60, 638/2.208 (28,89%, IC 27,04–30,82%). Sem prazo, 16,10%. Esse contraste merece controle clássico e exame de seleção por produto. O limite tem 10.558 faltantes, mediana observada 25.336 e ρ = 0,383 com renda estimada. Excluído por tempo desconhecido.

Nas janelas de consulta, mês supera ano em 13.890/22.182 pares, mês supera biênio em 12.417/16.571 e ano supera biênio em 5.533/11.051. O biênio só vale zero quando observado. **Hipótese.** Se contassem eventos idênticos em janelas aninhadas com mesmo término, seriam violações necessárias. A diferença pode refletir escopos, indisponibilidade ou geração artificial. Não construir velocidade de consultas.

## Comportamento, ausências e vieses

**Resultado computacional.** Há 2.333 relógios inválidos na convenção de 24 horas, com sobreposição entre hora 24 (1.277), minuto 60 (559) e segundo 60 (535). Pela hora bruta, 0–6 apresenta 20,31% de eventos e 7–23, 13,96%. A categoria 24 tem 14,49%. O contraste foi inspirado no notebook e é exploratório. Não fundir 24 com 0 sem documentação. O funil varia de 0 a 500 em 501 níveis. Em valores abaixo de 10 há 261/935 positivos (27,91%) contra 15,61% no restante. Esse corte descritivo não é regra futura. A AUC de 0,507 para os decis ilustra como uma faixa extrema estreita pode desaparecer na agregação.

Há 488 códigos −1 e 467 códigos −999 em consultas anteriores de e-mail, além de 1.683 NA. Taxas brutas de 13,51% nos negativos e 19,61% nos NA. Preservar causas distintas como possibilidade. Para profissão, a taxa com falta é 19,75%, contra 15,69% com registro. A ausência de informações do empréstimo pode representar inexistência, falha conjunta do provedor ou produto sem histórico. Em Facebook, os grupos falso, ausente e verdadeiro têm 11,42%, 15,57% e 23,80%. Imputar falso apaga a distinção. O contraste de fraude marcada (74,68%) e sem marca (13,98%) descreve dois desfechos, nunca uma entrada.

**Limitação.** Padrões observados não distinguem MCAR, MAR e MNAR de forma geral. Motivos de rótulo ausente permanecem desconhecidos. Comparar futuramente indicadores de falta, categorias explícitas, imputação interna e cenários de seleção. Acesso digital, dispositivo, região, renda e ocupação podem representar desigualdades de cobertura ou política. Não inferir grupos protegidos por nome, CEP ou localização. A base não permite atestar equidade ou transferência para pessoas reais.
