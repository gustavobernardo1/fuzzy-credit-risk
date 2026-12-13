# 05 · Quando vale a pena usar um conjunto fuzzy?

**Resposta de trabalho.** Primeiro escreva uma frase que alguém gostaria de usar numa regra. Em “o histórico é recorrente”, a quantidade de meses pode ser conhecida exatamente e ainda assim dois observadores discordarem sobre o ponto a partir do qual o termo cabe. Em “a escolaridade tem código 5”, a dificuldade é saber o que o código significa. Uma curva de pertinência não recupera essa definição.

## Até onde vai a literatura

- [Zadeh, 1965](https://doi.org/10.1016/S0019-9958%2865%2990241-X) fornece a linguagem dos graus de pertinência. [Zadeh, 1975](https://www.sciencedirect.com/science/article/pii/0020025575900365?via=ihub) associa termos linguísticos a subconjuntos fuzzy de um universo. Isto exige dizer a que se aplica o adjetivo.
- [Gacto, Alcalá e Herrera, 2011](https://www.sciencedirect.com/science/article/pii/S0020025511001034) distinguem complexidade e semântica tanto nas partições como nas regras. A discussão inclui cobertura e distinguibilidade. Duas funções quase idênticas com nomes opostos não formam um bom vocabulário só por serem poucas.
- [Hunt, Haas e Brown, 1995](https://pubmed.ncbi.nlm.nih.gov/7496588/) dão precedente para equivalências funcionais com splines. A derivação local da etapa 3 mostra um caso explícito. Uma mesma curva admite interpretações diferentes.

**Limite da busca.** No material consultado não encontramos uma escala universal validada que decida quais colunas de crédito fuzzificar. As referências sustentam conceitos e requisitos de interpretação. O roteiro e a classificação a seguir foram formulados para nossa reunião. Não são teste psicométrico, consenso entre especialistas ou sistema de pontos.

## Roteiro proposto pelos pesquisadores para discussão

| Passo | O que demonstrar | O que fazer se faltar |
|---|---|---|
| 1. Identificar | Fonte, mês, unidade, instante de disponibilidade e população | Suspender a entrada se houver risco de usar informação posterior |
| 2. Dizer a frase | Escrever um predicado e sua negação em linguagem comum. Separar vagueza, erro de medição e código opaco | Preservar categoria, pedir documentação ou excluir |
| 3. Definir o universo | Distinguir quantidade, ordem parcial, categoria, sentinela e censura. Explicar o que seria “mais” | Não interpolar números de rótulo. Restringir o predicado a um ramo definido |
| 4. Justificar o contexto | Que obrigação ou exposição torna a magnitude relevante? Quem usaria o termo? | Se não há denominador defensável, nomear só a quantidade absoluta ou suspender |
| 5. Propor âncoras | Pedir casos claros, limítrofes e contraditórios a dois avaliadores sem mostrar Y. Confrontar divergências. Quantis de treino servem como referência populacional | Não converter conveniência numérica em verdade financeira |
| 6. Conferir a representação | Cobrir o domínio, distinguir termos vizinhos, testar inversões e procurar dois valores distintos que tenham o mesmo vetor | Explicitar o que se perde, em especial em caudas e zeros |
| 7. Escrever uma regra | Verificar cobertura dos antecedentes, conflitos e se o consequente tem interpretação operacional | Manter o atributo clássico se a regra apenas repete um corte contratual |
| 8. Testar depois | Fixar a pergunta, o orçamento e as dobras. Comparar com valor original, degrau e função suave. Se a meta for compreensão, testar explicações com pessoas | Reportar ausência de ganho ou dúvida. Não ajustar linguagem pelo teste |

### Ensaio de decisão

Tomem R=2 em cinco meses. Uma pessoa pode chamar o histórico de ocasional e outra de recorrente. Perguntem se dois meses consecutivos e dois espaçados deveriam ter o mesmo grau. Se a resposta for negativa, **a contagem já perdeu a distinção**. Mudar a largura do trapézio não a recuperará. Na rampa de aula, R=4 e 5 também têm vetor idêntico. Já os inteiros de 0 a 4 podem ser recuperados multiplicando o grau de “muita” por quatro.

Como contraponto, um zero de pagamento é uma igualdade exata. Um indicador rígido preserva o fato. “Pagamento pequeno em relação à dívida” exigiria definir a dívida correta. Usar somente o volume e trocar o nome para “capacidade” adicionaria uma interpretação sem suporte.

**Separar os veredictos.** Uma escala pode ser linguisticamente defensável e perder AP. Um identificador pode ordenar bem por uma coincidência da coleta e continuar inadmissível. A comparação do [piloto](07_MODELO_FUZZY_INICIAL.md) muda também o mecanismo de inferência. Para isolar a codificação, o modelo a jusante teria de permanecer o mesmo. Na etapa 3, uma spline reproduziu a transformação linear por trechos, objeção concreta à atribuição automática de vantagem à linguagem fuzzy.

## Matriz para anotar em dupla

Use “condicional” como convite a resolver a ressalva. “Suspensa” mantém o campo fora do treino até que a lacuna seja resolvida. Termos são hipóteses. Alternativa clássica significa representação precisa, inclusive quando a opção é excluir. O [CSV editável](../../results/stage04/matriz.csv) permite registrar discordâncias em uma cópia. Consulte o [dicionário](03_ANALISE_DAS_VARIAVEIS.md) antes de preencher.

<!-- tabelas -->

| Campo | Leitura inicial | Termo possível | Justificativa e ressalva | Alternativa clássica | Pergunta |
|---|---|---|---|---|---|
| ID | Excluir | nenhum | Sem ordem econômica | Chave técnica | Uma chave distinta garante independência? |
| X1 · LIMIT_BAL | Suspensa | limite alto | Medida ordenada, corte incerto | Excluir até datar | O valor já era conhecido em abril? |
| X2 · SEX | Excluir | nenhum | Categorias sem intensidade | Auditoria por grupo | Como investigar proxies? |
| X3 · EDUCATION | Excluir | nenhum defensável | Outros e extras sem ordem | Indicadores fora do ajuste | Quem definiu os extras? |
| X4 · MARRIAGE | Excluir | nenhum | Não mede compromissos | Categorias em auditoria | Há justificativa para monitorar grupos? |
| X5 · AGE | Excluir do modelo | jovem, em tese | Vaguidade possível, uso sem justificativa | Idade só descritiva | Que dano uma regra etária causaria? |
| X6 · PAY_0 | Condicional | sinal recente forte | Só o ramo positivo tem ordem de atraso | Indicadores por código | Separar ausência de positivo da intensidade? |
| X7 · PAY_2 | Condicional | atraso prolongado | Só o ramo positivo tem ordem de atraso | Indicadores por código | Há persistência do mesmo episódio em agosto? |
| X8 · PAY_3 | Condicional | atraso prolongado | Só o ramo positivo tem ordem de atraso | Indicadores por código | Há persistência do mesmo episódio em julho? |
| X9 · PAY_4 | Condicional | atraso prolongado | Só o ramo positivo tem ordem de atraso | Indicadores por código | Há persistência do mesmo episódio em junho? |
| X10 · PAY_5 | Condicional | atraso prolongado | Só o ramo positivo tem ordem de atraso | Indicadores por código | Há persistência do mesmo episódio em maio? |
| X11 · PAY_6 | Condicional | atraso prolongado | Só o ramo positivo tem ordem de atraso | Indicadores por código | Há persistência do mesmo episódio em abril? |
| X12 · BILL_AMT1 | Condicional | fatura positiva alta | Exposição relativa desconhecida, sinal importa | Valor com sinal | Qual referência de porte em setembro? |
| X13 · BILL_AMT2 | Condicional | fatura positiva alta | Exposição relativa desconhecida, sinal importa | Valor com sinal | Qual referência de porte em agosto? |
| X14 · BILL_AMT3 | Condicional | fatura positiva alta | Exposição relativa desconhecida, sinal importa | Valor com sinal | Qual referência de porte em julho? |
| X15 · BILL_AMT4 | Condicional | fatura positiva alta | Exposição relativa desconhecida, sinal importa | Valor com sinal | Qual referência de porte em junho? |
| X16 · BILL_AMT5 | Condicional | fatura positiva alta | Exposição relativa desconhecida, sinal importa | Valor com sinal | Qual referência de porte em maio? |
| X17 · BILL_AMT6 | Condicional | fatura positiva alta | Exposição relativa desconhecida, sinal importa | Valor com sinal | Qual referência de porte em abril? |
| X18 · PAY_AMT1 | Condicional | pagamento volumoso | Magnitude ordenada, quitação desconhecida | Valor e zero separado | A qual ciclo corresponde setembro? |
| X19 · PAY_AMT2 | Condicional | pagamento volumoso | Magnitude ordenada, quitação desconhecida | Valor e zero separado | A qual ciclo corresponde agosto? |
| X20 · PAY_AMT3 | Condicional | pagamento volumoso | Magnitude ordenada, quitação desconhecida | Valor e zero separado | A qual ciclo corresponde julho? |
| X21 · PAY_AMT4 | Condicional | pagamento volumoso | Magnitude ordenada, quitação desconhecida | Valor e zero separado | A qual ciclo corresponde junho? |
| X22 · PAY_AMT5 | Condicional | pagamento volumoso | Magnitude ordenada, quitação desconhecida | Valor e zero separado | A qual ciclo corresponde maio? |
| X23 · PAY_AMT6 | Condicional | pagamento volumoso | Magnitude ordenada, quitação desconhecida | Valor e zero separado | A qual ciclo corresponde abril? |
| Y | Resposta | nenhum | Evento observado | Alvo binário | Que critério de mora foi usado? |
| R | Prioritária para discussão | recorrência alta | Contagem exata, fronteira vaga | Inteiro ou indicadores | Um episódio longo conta quantas vezes? |
| S | Exemplo condicional | sinal forte | Positivos ordenados, restante colapsado | PAY_0 nominal | Quais distinções a sentinela apaga? |
| Fatura/limite | Suspensa | utilização alta | Falta sincronizar numerador e limite | Omitir no modelo | Qual o limite vigente no fechamento? |
| Soma paga | Condicional | volume elevado | Agrega fluxos e perde sequência | Soma e flag de zero | Em relação a qual obrigação? |
| Pagamento/fatura | Suspensa | cobertura alta | Denominador pode ser nulo e ciclo é incerto | Montantes separados | Há vínculo de liquidação? |
