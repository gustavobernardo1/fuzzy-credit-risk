# Protocolo experimental

## Estimando e reserva

**Decisão metodológica vigente.** Estimar discriminação e qualidade probabilística de target_default = True na população de solicitações rotuladas desta cópia, no momento da aplicação. Não há base para horizonte mensal, causalidade, aprovação automática ou perda monetária. Excluir 3.259 respostas ausentes do ajuste sem convertê-las em negativos. Renda inválida permanece como observação com informação problemática. A política de elegibilidade deve ser comum a todos os braços comparáveis.

O arquivo [split.json](data/metadata/split.json) fixa SHA-256 da fonte e dos índices posicionais zero-based ordenados, cada inteiro seguido de LF. train_test_split sobre índices rotulados na ordem original, test_size=0,20, estratificação pelo alvo e semente 20181212. Sem datas completas nem chave confiável de dependência, estratificar após [checagens estruturais](docs/EXPLORATORY_ANALYSIS.md). Se novas chaves revelarem grupos, suspender e registrar novo desenho com grupos intactos ou bloqueio temporal antes de prosseguir. Não escolher a semente mais favorável. Arquivos brutos são acessados para validação, partição e conferência estrutural. A interface development lê apenas posições autorizadas para a exploração. O bloqueio é procedural, não criptográfico.

**Limitação.** O notebook preexistente explorou a coorte completa. O teste interno é virgem de ajustes desta investigação, mas não independente da inspiração histórica. A divisão aleatória não mede deriva temporal, generalização institucional ou efeito em recusados. Um teste externo rotulado seria preferível. O CSV de teste público não tem verdade observada.

## Desenho proposto, ainda sem treino comparativo

| Grupo | Pergunta e controle |
|---|---|
| G0 | Reconstrução histórica em ambiente separado, somente desenvolvimento ou simulação. Preservar defeitos para quantificação. A reprodução integral na coorte fica adiada até encerrar o teste. Nunca compor ranking confirmatório. |
| G1 | Regressão logística liblinear, árvore, Random Forest e XGBoost como na célula 51. Ramo natural e sobreamostragem dentro do ajuste. Registrar cada desvio de paridade com o original, incluindo variáveis suspensas e escala. Sem busca ampla. |
| G2 | Controles de prevalência, logística regularizada, árvore, floresta, boosting e base spline quando necessário. Seleção interna com orçamento igual. |
| G3 | Mesmo subconjunto de variáveis, mesmo número de termos e pontos de referência de G4. Indicadores rígidos com convenção prévia para empates. |
| G4 | Substituir apenas candidatas acordadas por pertinências. Mesmo classificador e orçamento de G3. Variante de concatenação entra em G6. |
| G5 | Mamdani e Sugeno sob limite de regras. Hierarquia ou neuro-fuzzy só se cobertura, tamanho e transparência justificarem. Medir ativação nula. |
| G6 | Remoção por blocos e por variável, combinações e comparação de informação original versus transformada. Medir expansão combinatória e tempo. |

**Decisão metodológica proposta para ratificação.** Antes de rodar, registrar coorte, conjunto permitido, métrica primária, margem prática, orçamento, sementes, comparações e critérios de parada. G1 corrigido é a referência histórica direta. Para isolar representação, usar o mesmo núcleo de entradas, partições, tratamento de ausências, classificador e orçamento em G2–G4. Separar sensibilidade com scores opacos da análise principal. Não misturar mudança de representação e de modelo no mesmo contraste causalmente interpretado. Não refazer a seleção de variáveis após ver o teste.

1. No desenvolvimento, propor cinco dobras externas comuns, com cinco internas para seleção, em três repetições externas com sementes 20181213–20181215. Derivar sementes filhas registradas e guardar índices por experimento. A triagem anterior em desenvolvimento inteiro torna as estimativas internas exploratórias.
2. Em cada treino interno aprender categorias, vocabulários de tags, medianas, indicadores, pesos, escalas, faixas, âncoras fuzzy e seleção. Reamostrar só o treino local, após ajustar as transformações na distribuição de treino original. Nunca alterar prevalência de validação ou teste. Comparar custo de classe e sobreamostragem em braços distintos.
3. Calibrar com predições fora da amostra dentro do treino em prevalência natural. Comparar identidade e calibração sigmoide, isotônica apenas com suporte. Tratar correção de prior como hipótese condicionada ao mecanismo, não garantia. Escolher limiar antes da avaliação externa, por objetivo acordado ou cenário 0,5 explicitamente convencional. Não otimizar limiar na mesma amostra de avaliação.
4. Congelar todas as escolhas e os finalistas, reajustar no desenvolvimento e abrir o teste uma única vez para o relatório conjunto. Registrar data, revisão Git e responsável. Mudanças posteriores exigem nova validação independente.

## Avaliação proposta

**Hipótese de trabalho.** Priorizar AP (soma dos incrementos de recall ponderados pela precisão, sem interpolação trapezoidal) e Brier para discriminação sob desbalanceamento e erro probabilístico. Definir antes qual é primária ou como controlar duas coprimárias. Reportar também área trapezoidal PR com convenção explícita, ROC-AUC em escores, log loss com limites numéricos registrados, confiabilidade com contagens e intervalos, intercepto e inclinação de calibração. Brier agrega calibração e resolução. Matriz de confusão absoluta e por classe, precisão, recall, especificidade, F1, balanced accuracy, MCC e acurácia auxiliar. Reportar prevalência, denominadores e métricas indefinidas. Nenhuma utilidade em reais sem exposição, perdas e decisões verificáveis.

**Decisão metodológica proposta.** Comparar diferenças pareadas nas mesmas solicitações. No teste congelado, propor 2.000 réplicas bootstrap de índices compartilhados, semente 20181216, limites percentis de 95%, reamostrando grupos se necessário. Documentar amostras degeneradas. Interpretar como incerteza condicional aos modelos ajustados, sem pretender capturar variação de treino. DeLong para AUCs correlacionadas sob independência entre casos, McNemar para discordâncias de erros em limiar fixo. Não tratar dobras sobrepostas como réplicas independentes. Definir família e aplicar Holm quando houver testes confirmatórios múltiplos. Indicar resultados inconclusivos. Ausência de significância não prova equivalência.

Testar ruído, arredondamento, faltas simuladas, deslocamentos de distribuição e largura/posição das pertinências sob cenários documentados. Medir deltas por cenário, estabilidade da ordenação e calibração, memória, tempo, número de parâmetros, termos, regras, antecedentes por regra, cobertura e conflitos. Usar casos limítrofes cegos e concordância humana com explicações para interpretabilidade. Evitar confundir poucas regras com qualidade explicativa. Manter resultados negativos. Nenhum desses ensaios confirmatórios foi realizado.
