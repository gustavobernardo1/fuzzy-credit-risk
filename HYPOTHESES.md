# Hipóteses ainda não testadas de forma confirmatória

**Hipóteses.** Cada diferença é avaliada com as mesmas observações. Registrar antes a margem de relevância, sentido e tratamento de multiplicidade. Resultados incompatíveis com ganho também devem ser publicados internamente.

| ID | Contraste | O que enfraqueceria a hipótese |
|---|---|---|
| H1 | G4 melhora AP contra G3 com mesmo número de termos e classificador. | Ganho incerto, abaixo da margem ou invertido. |
| H2 | A melhora de G4 excede a de splines de complexidade semelhante de G2. | Mesma vantagem com qualquer base suave. |
| H3 | Transições suaves reduzem a queda de AP e o aumento de Brier sob pequenas perturbações, comparadas às fronteiras rígidas. | Maior sensibilidade a larguras, deslocamento ou caudas. |
| H4 | G5 fornece explicações mais fáceis de verificar, mantendo desempenho dentro de margem aceitável. | Conflitos, cobertura baixa, muitas regras ou pior compreensão em avaliação cega. |
| H5 | A contribuição das rendas e contas muda quando retiramos scores opacos. | Nenhuma interação prática na ablação pareada. |
| H6 | Parte do aparente ganho da reamostragem histórica provém de repetições entre partições. | Separação por origem de observação não reduz a vantagem em simulação controlada. |
| H7 | A diferença entre rendas agrega sinal condicional às rendas brutas em um modelo restrito. | Efeito reproduzido por income sozinha ou desaparece ao sanear picos. Uma razão determinística não acrescenta informação à dupla completa. |
