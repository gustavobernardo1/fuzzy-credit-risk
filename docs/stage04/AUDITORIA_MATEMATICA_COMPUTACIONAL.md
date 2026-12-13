# Auditoria matemática, metodológica e computacional da Etapa 4

**Sessão 3 · 12/12/2026 · Parecer para os pesquisadores**

**Veredito.** Mamdani, Sugeno de ordens zero e um e ANFIS estão funcionais para o estudo dos mecanismos. XGB2 e XGB18 são referências exploratórias comparáveis aos controles com as mesmas entradas. A revisão não encontrou erro crítico nas versões registradas. A principal ressalva de rastreabilidade é a falta de hashes contemporâneos das subdivisões internas de D17. O material permite explicar as contas e as escolhas. A utilidade financeira, a compreensão por pessoas e a originalidade científica continuam em aberto.

## 1. Objeto e gravidade dos achados

Li o contexto integral (arquivo local), as [decisões](../../DECISIONS.md), o [protocolo](../../METHODOLOGY.md), a passagem de contexto (arquivo local), o [diário](../../RESEARCH_LOG.md) e as continuidades [fuzzy](../CONTINUIDADE_FUZZY.md) e [convencional](06_RESULTADOS_CONVENCIONAIS.md). O protocolo inicial refere-se à aquisição. Na Etapa 4 prevalecem as decisões específicas para a UCI 350. O código base está em 05de93b, com complementos locais fora desse commit. Os manifestos identificam os arquivos efetivos.

| Gravidade | Evidência e consequência | Tratamento |
|---|---|---|
| Crítica | Nenhuma falha detectada de cobertura na grade, uso de Y como entrada, ajuste na validação externa ou uso da reserva nas rotinas examinadas. | Manter o bloqueio e os registros. Essa conclusão cobre as rotinas e evidências disponíveis. |
| Importante, resolvido antes do registro fuzzy | No rascunho, uma gaussiana com desvio zero produzia divisão por zero e NaN. Desvios negativos eram aceitos. Com alvo constante 1, um gradiente de norma próxima de 2,66 × 10⁻³⁰ ainda gerava um passo completo. | A Sessão 1 validou parâmetros, projetou os passos e incluiu parada numérica. A auditoria confirmou a rejeição de desvios inválidos, o tratamento de cobertura nula e a ausência de movimento nesse caso constante. |
| Importante, limitação histórica | D17 arquivou o procedimento das dobras internas, sem hashes individuais. As assinaturas posteriores não provam sozinhas o que ocorreu no passado. | Reconstrução determinística e confronto com D18-XGB. Sem atribuir data retroativa às assinaturas ou repetir a busca. |
| Menor, documental | Os ZIPs precedem os complementos. O caderno ampliado usa a sigla local D18 também usada no projeto para fuzzy. O contexto anterior dava prioridade aos ZIPs. | Atualizadas as referências de continuidade, distinguindo D18 e D18-XGB. Mantidos textos e cadernos congelados. |
| Menor, precisão pedagógica | “Zero se ausente” no 04 é ambíguo. A frase sobre pouca ativação no 05 é categórica demais. | [Notas de leitura](../CONTINUIDADE_FUZZY.md) esclarecem a sentinela e a diferença entre condicionamento e identificabilidade. |
| Limitações deliberadas | Quatro regras, saturação das rampas, grade com peso uniforme, cinco passos, sem calibração fuzzy, sem estudo humano e sem teste temporal. | Conservar o caráter introdutório. Alterar essas escolhas exigiria nova deliberação. |

O [instantâneo inicial](../../experiments/stage04/auditoria_plano.json) precedeu a conclusão das sessões. A proposta de 20 épocas com uma dobra real ficou no rascunho. O [plano fuzzy definitivo](../../experiments/stage04/complemento_plano.json) e seu [registro](../../experiments/stage04/complemento_registro.json) usam somente exemplos sintéticos e cinco atualizações. Conferi novamente as versões finais. Nenhuma função, regra, divisão, estimativa histórica ou tabela experimental foi substituída pela auditoria.

## 2. Sistemas fuzzy

### Entradas e Mamdani

**Fato documentado.** Na [implementação das entradas](../../src/stage04/base.py), $R=\sum_{j=7}^{11}1\{X_j>0\}$ conta meses de abril a agosto, de 0 a 5. Um episódio pode ocupar vários meses. $S=\max(0,X_6)$ guarda o código positivo de setembro, de 1 a 9, ou zero para −2, −1 e 0. O nível 9 reúne nove ou mais. Zero não comprova pontualidade. A compressão perde informação e difere do estado nominal da Etapa 3. Foram conferidas 37.500 combinações sintéticas de códigos, incluindo os limites e a sentinela.

**Demonstração de cobertura.** No domínio, $u=\min(R/4,1)$ e $v=\min(S/2,1)$. Os ombros formam os pares complementares $(1-u,u)$ e $(1-v,v)$. Cada par tem algum grau de pelo menos 1/2. Como as quatro combinações existem, uma regra pelo mínimo alcança pelo menos 1/2. Mais precisamente, $\min(a,b)\ge ab$ em $[0,1]^2$. Somando sobre as combinações, $\sum_i w_i\ge1$. O produto dá soma exatamente 1 para esses pares complementares. Os lados verticais usam comparações explícitas, evitando divisão por zero.

**Preservação.** O [texto executável original](../../src/stage04/03_inferencia_fuzzy_introdutoria.txt), o [caderno 03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb), a [grade](../../results/stage04/grade.csv), os [pares](../../results/stage04/pares.csv), figuras, oficina e [relatório 07](07_MODELO_FUZZY_INICIAL.md) coincidem byte a byte com os dois ZIPs históricos. O [registro D17](../../experiments/stage04/registro.json) confere. A reprodução isolada do 03 antes da interrupção conferiu seis células, texto, imagens e arquivos. Os hashes permaneceram iguais na retomada.

Para o centroide, as duas regras de alerta alto se unem pelo máximo. Um triângulo simétrico de base 2 cortado a altura $h$ tem área $h(2-h)$. Os suportes positivos são disjuntos e o momento de cada peça é seu centro vezes sua área. A fórmula independente confere os 60 alertas a nove casas. Há oito valores distintos e um platô em 5 para todo $S\ge2$. Cobertura total pode coexistir com muitos empates.

### Sugeno de ordem zero

O [módulo Sugeno](../../src/fuzzy/sugeno.py) respeita a ordem das regras. Com $z=(1,5,3,5)$, $\bar w_i=w_i/\sum_j w_j$ e $y=\sum_i\bar w_i z_i$, a saída é uma combinação convexa em $[1,5]$. Aqui as regras de mesmo consequente contribuem separadamente. A grade deu denominadores entre 1 e 2, pesos normalizados com tolerância absoluta de $10^{-12}$, dez alertas e cinco diferenças frente ao Mamdani maiores que $10^{-9}$. Uma configuração sem cobertura interrompe a inferência.

| Caso | Ativações pelo mínimo | Sugeno zero | Mamdani |
|---|---|---:|---:|
| A, (1,1) | 0,5 / 0,5 / 0,25 / 0,25 | 5 ÷ 1,5 = 10/3 | 3 |
| B, (3,0) | 0,25 / 0 / 0,75 / 0 | 2,5 | 26/11 |
| C, (4,1) | 0 / 0 / 0,5 / 0,5 | 4 | 4 |

O exemplo com produto dá 3,25 no caso A. O mínimo e o produto são escolhas pedagógicas. A monotonicidade constatada nos 60 pares vale para a grade e a configuração examinadas.

### Sugeno de primeira ordem

Para cada exemplo, concatenam-se os quatro blocos $\bar w_i[R,S,1]$. A multiplicação de $\Phi$ pelo vetor dos coeficientes empilhados reproduz a inferência $\sum_i\bar w_i(p_iR+q_iS+r_i)$. O ajuste usa a solução de mínimos quadrados de `lstsq` com `rcond=None`, sem inversão explícita. A penalização opcional é implementada por sistema aumentado e ficou desligada na referência.

**Identificabilidade.** O desenho $60\times12$ tem posto 12 e número de condição em norma 2 de aproximadamente 201,59. A eliminação com frações exatas dá um menor de módulo $1/12288$ nas linhas $(0,0..3),(1,0..3),(2,0..2),(5,0)$, usando todas as colunas. Logo a unicidade com antecedentes fixos independe do arredondamento do diagnóstico numérico. O erro máximo de recuperação dos 12 coeficientes conhecidos foi $6,99\times10^{-15}$ e o maior valor absoluto em $\Phi^\top(\Phi\hat\theta-t)$ frente ao Mamdani ficou abaixo de $4\times10^{-13}$.

Com $S=0$, desaparecem todas as inclinações em S e os dois blocos de sinal forte. Restam quatro colunas. Nas linhas $R=0,1,2,5$ o menor dessas colunas tem módulo $1/8$, confirmando posto 4 e nulidade 8. Mudar só o intercepto da segunda regra não altera o ajuste nesse recorte, mas altera a saída em (0,2). O aviso e a solução de norma mínima são apropriados. Ativação fraca pode dificultar a estimação, sem implicar por si só deficiência de posto.

Os [coeficientes](../../results/stage04_complemento/sugeno1_coeficientes_mamdani.csv) dão 3,082597 em A e 2,405775 em B. O RMSE de aproximação ao Mamdani foi 0,058424. A ordem zero fixa deu 0,092799. O conjunto de planos inclui as constantes, logo o mínimo quadrático sem penalização não pode ser pior no mesmo treino. Esse argumento não se estende à generalização. Em 24 dos 60 pares, a [saída afim](../../results/stage04_complemento/grade_sugeno1.csv) excedeu 5, chegando a 5,013273. Os limites convexos agora são os planos avaliados no ponto.

### ANFIS

O [código](../../src/fuzzy/anfis.py) e o [caderno 06](../../notebooks/stage04/06_anfis_introdutorio.ipynb) concordam nas cinco camadas. São quatro sigmoides $\mu=1/(1+e^{-a(x-c)})$, quatro produtos de graus, divisão pela soma dos produtos, planos afins ponderados e soma das quatro contribuições. No centro inicial (2,1), cada grau vale 1/2 e cada peso vale 1/4. Com planos de teste $R,S,R+S,4$, o resultado manual e computacional é 2,5. Com os parâmetros finais do caderno, as contribuições em (1,1) são 0,170396, 1,884869, 0,280191 e 0,697498. A soma é 3,032954.

**Gradiente.** Para $E=\frac12\sum_n(y_n-t_n)^2$, escreva $D_n=\sum_i w_{ni}$. Com os planos fixos,

$$\frac{\partial E}{\partial w_{ni}}=(y_n-t_n)\frac{f_{ni}-y_n}{D_n},\qquad
\partial_a\mu=(x-c)\mu(1-\mu),\qquad \partial_c\mu=-a\mu(1-\mu).$$

Multiplica-se pela pertinência do outro antecedente e somam-se todas as regras que compartilham o termo. Isso evita dividir por um grau individual. Os [testes independentes](../../tests/test_auditoria_stage04.py) construíram o desenho por fórmula escalar com pares não complementares. Diferenças centrais com passo $10^{-6}$ conferiram os oito parâmetros em quatro condições. Com os planos reestimados, o termo indireto desaparece pelas equações normais, localmente com posto constante.

| Maior erro absoluto | Planos fixos | Planos reestimados a cada perturbação |
|---|---:|---:|
| Sigmoide | 1,32 × 10⁻⁸ | 7,26 × 10⁻⁹ |
| Gaussiana opcional | 7,23 × 10⁻⁹ | 6,48 × 10⁻⁹ |

**Treino híbrido.** A época zero estima os planos iniciais. Cada um dos cinco passos usa $-0{,}1g/\|g\|_2$ antes da projeção, com parada para norma desprezível. Há seis soluções lineares, incluindo a reestimação final. Conferi a direção e o comprimento do primeiro passo e a ortogonalidade do resíduo após o reajuste. As normas de mudança foram 0,499337 nas premissas e 0,609451 nos planos. O [histórico](../../results/stage04_complemento/anfis_historico_mamdani.csv) manteve posto 12 nas seis soluções. O condicionamento passou de 321,62 para 313,77. O posto é condicional às premissas, sem prova de unicidade dos 20 parâmetros em conjunto.

**Estabilidade e limitação.** A sigmoide usa `logaddexp`. A projeção preserva o sinal de $a$ e $|a|\ge10^{-6}$. A escala de transição $1/|a|$ é positiva e tem limite superior. Na gaussiana opcional, $\sigma\ge10^{-6}$. Não há garantia de cobertura para parâmetros arbitrários em ponto flutuante. O código rejeita soma nula e interrompe a derivação com denominador subnormal. Na grade final, a soma dos produtos variou de 0,717349 a 1,009093. A normalização continua necessária. O RMSE caiu de 0,120318 para 0,088047 no treino. A saída passou de 5 em 27 pares e atingiu 5,081236. Passo constante não garante descida em geral.

## 3. XGBoost e isolamento da reserva

**Protocolo.** O [plano original](../../experiments/stage04/plano.json), o [plano adicional](../../experiments/stage04/xgb_plano.json) e o [registro XGB](../../experiments/stage04/xgb_registro.json) concordam no desenvolvimento e nas divisões. O leitor confere o SHA-256 da fonte, as posições autorizadas e o hash do complemento por aritmética de índices. O CSV é percorrido em bytes e somente as linhas autorizadas entram no parser. Não foram carregados rótulos, calculadas estatísticas ou produzidas previsões da reserva de 6.000 casos. O bloqueio é procedural. As evidências locais não certificam acessos fora dessas rotinas.

- As cinco externas estratificadas de semente 20181213 coincidem com [C1](../../results/stage03/c1/divisoes.csv). Em cada uma, 19.200 treinam e 4.800 validam. Cada posição de desenvolvimento valida uma vez.
- O [código original](../../src/stage04/02_machine_learning_convencional.txt) usa três dobras embaralhadas com semente 20261212 mais o número externo de 1 a 5. A [reconstrução](../../src/stage04/xgb/protocolo.py) mantém a ordem e estratifica pelo mesmo vetor local. Conferi os índices em ordem, o mapeamento para o desenvolvimento e as 15 assinaturas de pares treino/validação de D18-XGB. Cada treino interno contém 12.800 posições e cada validação 6.400. Nenhuma posição externa retida entra nessas subdivisões.
- [XGB2 e XGB18](../../src/stage04/xgb/02_machine_learning_convencional_xgb.txt) recebem R e S ou os mesmos 18 campos de RF18. O segundo usa seis estados nominais com indicadores densos aprendidos no treino local e doze montantes originais. Um estado novo zera seu bloco. Log18 transforma e padroniza os montantes localmente. ID, limite, demografia e Y ficam fora das entradas. Sem reamostragem ou parada antecipada na validação externa.
- XGBoost 3.4.1, CPU, um trabalhador, objetivo logístico, histogramas, 80 árvores, taxa 0,1 e profundidades 2 e 4. A busca maximiza o negativo do Brier médio interno, com a primeira opção no empate. O vencedor é reajustado no treino externo. O orçamento registrado é $2\times5\times(2\times3+1)=70$ ajustes, além dos 105 originais. Os [registros de seleção](../../results/stage04/ajustes_com_xgb.csv) confirmam profundidade 2 em todas as dobras de XGB2 e 4, 4, 2, 4, 2 em XGB18.

**Verificação computacional.** Os 30 registros de seleção, 15 avaliações e três resumos originais são exatamente iguais nas colunas reaproveitadas. A acurácia adicional decorre das contagens. Conferi as [25 linhas externas](../../results/stage04/dobras_ml_com_xgb.csv), médias por dobra, somas das matrizes, corte $p\ge0{,}5$, tabelas impressas e imagens incorporadas. O [executor XGB](../../src/stage04/xgb/executar.py) também ajusta a densidade de marcas de um gráfico a partir dos agregados. Isso explica por que a reprodução visual oficial inclui uma etapa após as células.

Na retomada, [dois reajustes dirigidos](../../scripts/auditoria_stage04.py) usaram somente as profundidades já escolhidas na dobra 1. Recalculei AP por blocos, AUC por contagem de pares com meio crédito ao empate, Brier escalar e métricas de classificação pelas contagens. Erro absoluto máximo frente ao CSV de $1,11\times10^{-16}$ em XGB2 e zero em XGB18. As matrizes coincidiram exatamente. Para as demais dobras, a conferência foi de código, divisões, seleção e agregados. Sem previsões individuais arquivadas, não se recalcularam diretamente todas as áreas, curvas ou perdas internas.

**Interpretação científica.** O [resumo](../../results/stage04/resumo_ml_com_xgb.csv) confirma 78 eventos detectados a menos e 94 falsos positivos a menos em XGB2 frente a RF2 no corte ilustrativo. XGB18 teve AP 0,002439 menor e Brier 0,000012 menor que RF18. São diferenças exploratórias. A comparação entre dois e dezoito campos muda a informação. Treinos sobrepostos, perfis repetidos e decisões informadas por exploração prévia limitam a inferência. Não há validação temporal, margem de equivalência, custo ou superioridade demonstrada. Os alertas sintéticos de 04–06 não entram nesse ranking.

## 4. Evidência de execução e reprodução

**47 testes direcionados aprovados** na retomada. Foram 7 independentes desta auditoria, 26 do complemento fuzzy, 10 da Etapa 4 original e 4 do XGBoost. A descoberta sem execução encontrou 78 testes no projeto. Os 77 relatados pelas sessões anteriores incluem os sete já presentes desta auditoria. [Reserve.test_split](../../tests/test_stage01.py#L43) permanece no arquivo, com o mesmo objeto Git c8798512fbbd8d13d68073f8ef55a8df064780e8 no HEAD, índice e árvore local. Foi omitido porque lê todo o CSV legado. A retomada não repetiu a suíte histórica.

Conferidos os registros de revisão, [13 hashes fuzzy](../../results/stage04_complemento/SHA256SUMS.txt), correspondência entre fontes e células, saídas sem erros, imagens e ligações locais. Os dois ZIPs foram apenas lidos. A revisão inicial interrompida não sustenta uma alegação de reprodução integral. O primeiro instrumento perdeu o nome de um método durante a instrumentação, corrigido na [V2](../../experiments/stage04/auditoria_registro_v2.json). A V2 foi interrompida. A [V3](../../experiments/stage04/auditoria_registro_v3.json) tentou analisar Markdown como Python e parou antes dos ajustes. A [V4](../../experiments/stage04/auditoria_registro_v4.json) extrai apenas código, mantém a revisão anterior arquivada e fixa o orçamento reduzido. Falhas do instrumento foram separadas de falhas dos modelos.

Na raiz do projeto, para conferir sem repetir buscas ou executar o legado, use o ambiente local com [dependências XGB](../../requirements-stage04-xgb.txt).

~~~powershell
. .\scripts\local.ps1
& $python -m unittest discover -s tests -p "test_auditoria_stage04.py"
& $python -m unittest discover -s tests -p "test_fuzzy.py"
& $python -m unittest discover -s tests -p "test_stage04*.py"
& $python -m scripts.auditoria_stage04
& $python -m pip check
git diff --check
~~~

Acrescentar `--dobra1` ao módulo de auditoria reproduz os dois reajustes. Sem essa opção, o módulo confere hashes e divisões. Os testes fuzzy realizam somente ajustes sintéticos.

## 5. Passagem para a Sessão 4

| Arquivo utilizável | Parecer e uso |
|---|---|
| [03 · Mamdani](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb) e [oficina](OFICINA.html) | Original preservado. Separar o centroide e a ordenação em desenvolvimento. |
| [04 · Sugeno zero](../../notebooks/stage04/04_sugeno_ordem_zero.ipynb) | Funcional. Mostrar por que somar dois pesos difere de agregar os cortes pelo máximo. |
| [05 · Sugeno afim](../../notebooks/stage04/05_sugeno_primeira_ordem.ipynb) | Funcional. Usar o recorte de posto 4 e explicitar que o plano pode exceder 5. |
| [06 · ANFIS](../../notebooks/stage04/06_anfis_introdutorio.ipynb) | Funcional. Separar época zero, cinco atualizações, reestimação e erro no treino. |
| [02 original](../../notebooks/stage04/02_machine_learning_convencional.ipynb) e [02 ampliado](../../notebooks/stage04/02_machine_learning_convencional_xgb.ipynb) | Fontes e resultados consistentes. O ampliado depende dos agregados originais. Usar também o [relatório 06](06_RESULTADOS_CONVENCIONAIS.md). |

Os cadernos trazem saídas do executor Python do projeto. Não houve teste de interface em kernel Jupyter nesta auditoria. Para a produção didática, preservar os originais e trabalhar em cópias. Identificar como escolhas pedagógicas as rampas, os centros e a prioridade do sinal recente. A possibilidade de acompanhar a conta não demonstra compreensão humana. A classificação financeira de clientes, a seleção de variáveis fuzzy e a validação de regras permanecem fora desta entrega. Não foram produzidas aulas nem reconstruídos pacotes.
