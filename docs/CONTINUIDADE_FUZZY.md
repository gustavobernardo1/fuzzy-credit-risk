# Continuidade do complemento fuzzy · 12/12/2026

Comece pelo contexto, seção 7 (arquivo local), pelo [Mamdani original](stage04/07_MODELO_FUZZY_INICIAL.md) e pela [auditoria da Sessão 3](stage04/AUDITORIA_MATEMATICA_COMPUTACIONAL.md). A [decisão D18](../DECISIONS.md) cobre somente o estudo dos mecanismos. A Sessão 4 pode usar as versões locais abaixo. A escolha de variáveis, regras e pertinências para a investigação continua aberta.

**Notas de leitura da auditoria.** No caderno 04, “zero se ausente” significa ausência de código positivo em setembro. A entrada reúne −2, −1 e 0. O leitor rejeita valores faltantes. No 05, pouca ativação pode reduzir a precisão da estimação. A unicidade depende do posto do desenho completo. No 06, a escala de transição da sigmoide é 1/|a|. O piso em |a| limita essa escala por cima. O desvio positivo da gaussiana opcional recebe um piso diretamente.

## Cadernos executados

| Caderno | O que conferir |
|---|---|
| [04 · Sugeno de ordem zero](../notebooks/stage04/04_sugeno_ordem_zero.ipynb) | Em (1, 1), os pesos são 0,5, 0,5, 0,25 e 0,25. Com constantes 1, 5, 3 e 5, a saída vale 5/1,5 = 10/3. Há cobertura nos 60 pares e o menor denominador é 1. |
| [05 · Sugeno de primeira ordem](../notebooks/stage04/05_sugeno_primeira_ordem.ipynb) | O desenho tem posto 12 na grade. Com S = 0, o posto é 4 e dois planos ficam inativos. A solução de norma mínima é uma entre várias possíveis. |
| [06 · ANFIS](../notebooks/stage04/06_anfis_introdutorio.ipynb) | Observe as cinco camadas em (1, 1). Após cinco passos, as normas das mudanças foram 0,499337 nas premissas e 0,609451 nos consequentes. O posto 12 vale para os planos condicionados às premissas. Não prova unicidade do ajuste conjunto. |

**Limitação.** A [grade teórica](../results/stage04/grade.csv) tem peso igual por par. O erro mede a aproximação dos alertas do Mamdani nos pontos de treino. Não há avaliação preditiva, validação financeira ou estimativa de probabilidade. Os planos podem extrapolar a escala dos centros. O passo fixo pode aumentar o erro e a perda de cobertura numérica interrompe a execução.

## Reproduzir na raiz em D:

~~~powershell
. .\scripts\local.ps1
& $python -m src.fuzzy.executar
& $python -m unittest discover -s tests -p test_fuzzy.py -v
~~~

O [executor](../src/fuzzy/executar.py) usa Python puro e preserva os cadernos 01–03. Nenhum CSV de clientes é necessário para esses comandos. Ambiente local do [registro](../experiments/stage04/complemento_registro.json) com Python 3.12.4, NumPy 2.2.6 para os modelos, pandas 2.3.3 e Matplotlib 3.10.7 para tabelas e figuras. A infraestrutura da Etapa 4 também usa SciPy 1.15.3 e scikit-learn 1.7.2. [Dependências fixadas](../requirements.txt).

Para experimentar, faça uma cópia do notebook na mesma pasta, selecione um kernel Python compatível com IPython e edite os parâmetros locais. O modo interativo grava em `.cache/estudo_fuzzy`. A reprodução oficial verifica os hashes das fontes e recusa substituir um caderno com células editadas. Preserve o [plano](../experiments/stage04/complemento_plano.json) e o registro original.

## Arquivos e fontes

- Retomados os módulos [Sugeno](../src/fuzzy/sugeno.py), [ANFIS](../src/fuzzy/anfis.py), [figuras](../src/fuzzy/figuras.py), executor, fontes [04](../src/fuzzy/04_sugeno_ordem_zero.txt), [05](../src/fuzzy/05_sugeno_primeira_ordem.txt) e [06](../src/fuzzy/06_anfis_introdutorio.txt), plano e [testes](../tests/test_fuzzy.py). Atualizados D18 e o [diário](../RESEARCH_LOG.md).
- Novos cadernos, registro, este documento e [manifesto dos 13 arquivos reproduzidos](../results/stage04_complemento/SHA256SUMS.txt). Os ZIPs anteriores permanecem separados.
- T. Takagi e M. Sugeno (1985), [Fuzzy Identification of Systems and Its Applications to Modeling and Control](https://doi.org/10.1109/TSMC.1985.6313399), IEEE TSMC 15(1), 116–132. [Texto consultado](https://person.dibris.unige.it/masulli-francesco/lectures/ML-CI/papers/fuzzy-sets-systems-clustering/Takagi-sugeno.pdf), pp. 119–120, equações 10–19. Média normalizada e identificação dos planos. Aqui o ajuste usa `lstsq` em lote.
- J.-S. R. Jang (1993), [ANFIS: Adaptive-Network-Based Fuzzy Inference System](https://doi.org/10.1109/21.256541), IEEE TSMC 23(3), 665–685. [Texto consultado](https://www.cic.ipn.mx/~pescamilla/SistInt/Jang1993.pdf), pp. 668–671, figura 4 e tabela I. Cinco camadas e treino híbrido. O caderno 06 explicita as adaptações de pertinência, regras, ajuste, passo e restrições.

Consulta em 12/12/2026 a trechos dos artigos publicados disponíveis em PDF. As implementações locais usam exemplos próprios, sem importar código ou dados dos artigos.
