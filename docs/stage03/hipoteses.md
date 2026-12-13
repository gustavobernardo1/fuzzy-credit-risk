# Perguntas e hipóteses • 12/12/2026

## C1 • antes de treinar

Origem local, pergunta do pesquisador, H1–H4 da primeira etapa, auditoria da segunda e leitura do resumo de Hunt, Haas e Brown (1995). O protocolo executável está em [C1](../../experiments/stage03/c1.json). As hipóteses concorrentes são exploratórias.

1. A recorrência de status positivos antes de setembro e a magnitude paga em seis meses podem admitir transições graduais. A hipótese oposta é que a agregação mensal e quebras discretas importam mais que interpolação. Comparar Brier pareado de chapéus contra vizinho mais próximo e separar cada transformação em relação ao log. O estado de setembro permanece nominal em todos esses braços.
2. O ganho aparente pode vir só da escala, saturação ou curvatura. Usar bruto, log, base quadrática e a identidade exata com B-splines lineares. A equivalência algébrica depende de nós, extrapolação, penalização e parametrização. A reprodução numérica é falsificável.
3. A associação de pagamento com risco pode mudar com a recorrência. Um módulo Sugeno de ordem zero no logito permite essa interação. Comparar com aditivo, grade rígida, produto tensorial clássico e boosting nos mesmos atributos. Mais parâmetros podem piorar a generalização.
4. A continuidade limita saltos no interior positivo. A alternativa é uma estabilidade média maior para o rígido se poucas observações cruzarem fronteiras. Contrastar médias e cauda sob reexpressão simulada de ±5%. O teste não estabelece erro monetário real.
5. Resumir pode apagar informação temporal. Abrir a janela mensal em braços convencionais e medir separadamente a adição dos resumos à janela. Um contraste amplo versus compacto não identifica efeito fuzzy.

Nenhuma margem prática foi validada. Interpretabilidade estrutural por regras, suporte, ativação e dispersão dos consequentes. Compreensão humana segue sem teste. Não procurar o melhor ponto de corte. A próxima questão dependerá do sinal e dos diagnósticos.

## C2 • depois de C1 e antes de executar o diagnóstico

Origem local em 12/12/2026. Frente ao log, a transformação isolada de R reduziu o Brier médio muito mais que a de P. No rígido, R=1 está exatamente no ponto médio de 0 e 2. O caso frequente R=0 pode esconder o sinal do primeiro mês positivo. Uma explicação concorrente é que a suavidade seja útil mesmo ao proteger esse contraste. Outra é que parte da AP se deva ao tamanho dos blocos de escores empatados.

Previsões refutáveis. Mover só o empate deve aproximar o Brier rígido do aditivo. Atribuir a cada escore empatado uma ordem uniforme pode reduzir a diferença de AP, sem atuar no Brier. Se o primeiro mês for a quebra relevante, uma função linear por partes com nó em 1 pode se aproximar de seis níveis livres. O agrupamento de perfis completos idênticos testa uma fonte alternativa de otimismo. Ver [C2](../../experiments/stage03/c2.json).

## C3 • depois de C2, antes de ajustar as interações

Origem local em 12/12/2026. O aditivo tem inclinação de calibração próxima de um e desvios locais em sentidos opostos. A contribuição de R=1 e o ganho pequeno do Sugeno R×P levantam a hipótese de que importa a combinação do estado atual S com a trajetória anterior R. Alternativas incluem associação de S com volume P, flutuação amostral ou simples aumento de flexibilidade. Preservar os três atributos. Comparar os três pares de interações e um controle rígido para R. Avaliar erro por cruzamento S e recorrência e Brier externo às dobras de ajuste. [C3](../../experiments/stage03/c3.json) termina esta rodada independentemente do sinal.
