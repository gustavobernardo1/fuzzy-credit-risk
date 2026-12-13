# Reprodução e inventário

## Leitura

Abra [RELATORIO.html](RELATORIO.html) no navegador para ler o relatório com as figuras incorporadas ou [RELATORIO.md](RELATORIO.md) no repositório. As tabelas estão em results/stage03 e as decisões em [DECISIONS.md](../../DECISIONS.md). O pacote inclui o [trecho do diário](diario.md) relativo a esta rodada. A [bibliografia](referencias.bib), os [registros de consulta](fontes.md) e os [caminhos de evidência](evidencias.md) pertencem apenas à etapa 3.

## Pré-requisitos locais

Na raiz D:/Projetos/fuzzy-credit-risk, usar o ambiente .venv já existente com Python 3.12.4 e as versões de [requirements.txt](../../requirements.txt). Processamento sem rede. [local.ps1](../../scripts/local.ps1) define temporários, caches e uma linha de execução por biblioteca no processo atual. O projeto guarda os arquivos de entrada autorizados, que ficam fora do pacote.

- CSV oficial da UCI em data/raw/stage02_candidates/uci_default_credit_card/default_of_credit_card_clients.csv, SHA-256 45bcf4df62ff2e237a74eb155cabfb4bbbc171219a0637daef44fdad07503dd0.
- Lista de posições autorizadas da etapa 2 em data/interim/stage02_candidates/uci_default_credit_card_dev.txt, SHA-256 7d26baf21f40e763882fec50054ec6cb4889532d3f7c8dedbb797c1773e2a6f4.
- [Fonte](../../data/metadata/stage02_sources.json) e [partição](../../data/metadata/stage02_splits.json) originais. Os dois manifestos históricos são copiados byte a byte. Os totais já existentes nos metadados da etapa 2 não são usados para estimar qualquer estatística da reserva.

Um ZIP isolado é suficiente para ler as conclusões e auditar os agregados. A repetição com microdados requer os dois insumos locais acima. A ausência de um insumo ou divergência encerra a execução. Não recriar índices com o alvo completo, alterar o registro de integridade ou recodificar o CSV. A revisão Git de origem e os hashes individuais dos scripts de modelagem e configurações constam dos registros prévios de [C1](../../experiments/stage03/c1.lock.json), [C2](../../experiments/stage03/c2.lock.json), [C3 abortado](../../experiments/stage03/c3.lock.json) e [C3b](../../experiments/stage03/c3b.lock.json). Eles foram gravados separadamente antes de cada execução e não constituem registros públicos ou assinados. O pacote contém o código de análise fora do commit-base. O arquivo SHA256SUMS.txt dentro do ZIP cobre o conteúdo entregue.

## Comandos na raiz em PowerShell

Para repetir em pasta temporária e confrontar as tabelas existentes por hash, executar

~~~powershell
.\scripts\stage03.ps1 -Verificar
~~~

Para reconstruir os resultados na pasta de saída e executar os testes específicos, usar

~~~powershell
.\scripts\stage03.ps1
~~~

O script roda C1, C2 e C3b. C3 é preservado para auditoria da interrupção. A primeira execução de cada ciclo utilizou o comando separado de registro em src.stage03.protocol antes da execução efetiva. Não sobrescrever os registros. Não há ajuste na reserva. Os testes das etapas anteriores precisam do repositório local completo. Na raiz original, para a suíte completa, usar

~~~powershell
. .\scripts\local.ps1
& $python -m unittest discover -s tests -v
~~~

Para reconstruir a entrega após a verificação, usar

~~~powershell
. .\scripts\local.ps1
& $python -m src.stage03.package
~~~

A reprodução compara os 33 arquivos determinísticos num diretório temporário em D:. A duração em [tempos](../../results/stage03/c1/tempos.csv) inclui construção da matriz, ajuste e predição em cada braço de C1, sem bootstrap, calibração ou estresse. Sugeno inclui diagnóstico e recomputação por regras. Os tempos não são uma comparação controlada de latência. Igualdade entre computadores diferentes não foi verificada.

## Guia das saídas

- C1 tem 17 braços × 15 dobras. Os arquivos dobras, resumo, repeticoes e dispersao registram métricas por dobra, médias, médias por semente e desvios descritivos entre dobras. O valor ausente de calibração da referência constante sinaliza não identificabilidade. Em divisoes estão contagens e hashes dos índices locais ordenados, codificados como decimal com LF por posição.
- Nos arquivos contrastes, delta é a média do primeiro braço menos o segundo. Os limites inf e sup são percentis condicionais. Favorável significa menor Brier ou maior AP. Não contar as dobras como ensaios independentes. As probabilidades são arredondadas a dez casas apenas para as métricas de ordenação. O bootstrap compartilha pesos entre braços, dobras e repetições para cada posição.
- Em calibracao a primeira repetição cobre cada registro uma vez, por faixas de largura inicial 0,1 combinadas até pelo menos 30 observações. Intervalos de Wilson de 95% para proporções são descritivos, sem ajuste para dependência. Intercepto e inclinação são estimados conjuntamente em cada dobra. Em estresse, fracao usa mudança acima de 10⁻¹⁰ e os deltas são valores perturbados menos originais.
- Em regras, i vai de 0 a 2 e j de 0 a 3 na ordem da tabela no relatório. Massa é a soma dos pesos em validação e n_efetivo é (Σw)²/Σw². A dispersão em diagnosticos é o desvio ponderado das constantes por registro, depois agregado. O arquivo estados contém os deslocamentos, com 3 representando 3 ou mais. Esses parâmetros resumem modelos de dobras, sem ajuste final.
- C2 tem 10 braços × 15 dobras e quatro braços × cinco dobras agrupadas. EE, DE, FE, EF, DF e FF codificam R e P nessa ordem, com E para vizinho de empate inferior, D para superior e F para interpolação. no1, livre, caudas e centro são sensibilidades definidas em [C2](../../experiments/stage03/c2.json). por_R normaliza somas de validação pelas três repetições, sem triplicar a amostra.
- C3b tem seis braços × 15 dobras e 30 ajustes numéricos diagnósticos. FF é o aditivo, RP o módulo original, SR a interação estado e recorrência, SP a interação estado e volume. SR_rigido mantém P fuzzy. Uma observação com R≥2 integra a célula 2 em celulas. S=3 designa 3 ou mais. Não se exportam células com menos de 50 casos nesse diagnóstico.
- [Testes](../../tests/test_stage03.py) cobrem isolamento, hashes, dobras, bases, separação de zeros, reconstrução das regras, bootstrap, AP, decomposição, resultados, links e bibliografia. A suíte total passou em 12/12/2026. O arquivo [reproducao.json](../../results/stage03/reproducao.json) registra a segunda execução local.
