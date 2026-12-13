# 04 · O que significa pertencer parcialmente?

**Ponto de partida.** Conte exatamente três meses com registro positivo entre cinco. A contagem é 3. A frase “o sinal foi recorrente” admite gradação. Já a pergunta “haverá default no próximo mês?” envolve um evento futuro. Podemos formalizar as duas questões sem confundi-las.

## 1. Do conjunto clássico ao fuzzy

Seja $U=\{0,1,2,3,4,5\}$. O conjunto clássico $C=\{3,4,5\}$ tem função característica $\mathbf{1}_C:U\to\{0,1\}$ com valor 1 quando $r\in C$ e 0 fora de C. É adequado se o enunciado exige “ao menos três registros”. Passar de 2 para 3 muda a resposta inteira.

Um conjunto fuzzy A em U é especificado por uma função de pertinência $\mu_A:U\to[0,1]$. O caso clássico está contido nessa definição. [Zadeh (1965)](https://doi.org/10.1016/S0019-9958%2865%2990241-X) introduz essa ampliação. Para estudar “recorrente”, suponha $\mu_A(r)=\min(1,r/4)$. A escolha de 4 é uma hipótese da aula.

| r observado | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Ao menos três | 0 | 0 | 0 | 1 | 1 | 1 |
| Recorrente | 0 | 0,25 | 0,50 | 0,75 | 1 | 1 |

Aos três meses conhecemos r com precisão e o grau é 0,75. Não existe “três quartos de um mês incerto”. Também não existe aqui uma estimativa de 75% de default. O [grupo observado](../../results/stage04/taxas.csv) com R=3 tem 466 eventos em 851 casos, cerca de 54,76%. Outra população poderia ter frequência diferente sem mudar a definição linguística.

## 2. Quatro perguntas que costumam se misturar

| Pergunta | Natureza | Resposta adequada |
|---|---|---|
| Três meses já são muitos? | Vaguidade da fronteira | Discutir o predicado e possíveis graus |
| A medição foi arredondada? | Imprecisão da observação | Procurar resolução, intervalo ou modelo de erro |
| O que significa −2? | Lacuna documental | Preservar o código e buscar uma definição |
| Ocorrerá o evento no mês seguinte? | Incerteza sobre Y | Estimar e validar probabilidades ou estudar ordenação |

Uma probabilidade P atribui massa a eventos, com $P(\Omega)=1$ e aditividade enumerável para eventos disjuntos. Uma pertinência avalia cada elemento segundo um conceito. Nenhum axioma obriga $\sum_{r\in U}\mu_A(r)=1$. Tampouco dois adjetivos precisam somar um. No exemplo, “pouca” é deliberadamente o complemento de “muita”. Se dois eventos disjuntos têm probabilidades 0,2 e 0,3, a probabilidade da união é 0,5. Se dois predicados têm graus 0,2 e 0,3, a união pelo máximo vale 0,3. As perguntas e as operações são distintas.

## 3. Termos e formas

[Zadeh (1975)](https://www.sciencedirect.com/science/article/pii/0020025575900365?via=ihub) descreve uma variável linguística por nome, conjunto de termos, universo, regra sintática e relação semântica. No exemplo, o nome é recorrência, os termos básicos são pouca e muita, o universo são as seis contagens. Uma gramática poderia admitir “muito” antes de um termo. Uma semântica possível para esse modificador é elevar o grau ao quadrado. Assim 0,75 passaria a 0,5625. Trata-se de uma convenção opcional.

Para $a<b<c$, o triângulo é

$$\mu(x)=\max\left(0,\min\left(\frac{x-a}{b-a},\frac{c-x}{c-b}\right)\right).$$

Tem pico único em b. Um trapézio sobe de a a b, permanece em 1 até c e desce a zero em d. Um núcleo largo representa vários valores plenamente compatíveis. Se a=b ou c=d, implementamos um lado vertical por casos, evitando dividir por zero. Para um conceito extremo, um ombro mantém o grau em 1 até a borda do universo. Em domínio discreto, os valores entre inteiros no gráfico só guiam os olhos.

O núcleo é $\{x:\mu(x)=1\}$. A região positiva é $\{x:\mu(x)>0\}$. Denominamos suporte fechado o fecho dessa região. Para $0<\alpha\le1$, o corte $A_\alpha=\{x:\mu(x)\ge\alpha\}$ é clássico. Se $\beta>\alpha$, então $A_\beta\subseteq A_\alpha$. Na recorrência da aula, $A_{0,75}=\{3,4,5\}$. Um único corte descarta os graus.

## 4. Por que nem todo conjunto fuzzy é um número fuzzy

Adotamos a convenção da [Definição 2.1 de Roldán López de Hierro et al. (2023)](https://doi.org/10.1016/j.inffus.2023.101905). Em $\mathbb R$, exigimos normalidade (algum ponto atinge 1), semicontinuidade superior (cortes positivos fechados), suporte fechado compacto e convexidade fuzzy

$$\mu(\lambda x+(1-\lambda)y)\ge\min\{\mu(x),\mu(y)\},\qquad 0\le\lambda\le1.$$

A desigualdade coloca no mesmo corte todos os pontos entre dois de seus elementos. Com as demais hipóteses, cada corte positivo é um intervalo compacto não vazio. Há convenções que relaxam a limitação do suporte.

**Exemplo sintético.** Uma estimativa “por volta de 100” pode, se houver justificativa, ser representada por um número triangular (90,100,110). Seus cortes são $[90+10\alpha,110-10\alpha]$. Para $\alpha=0,5$ obtemos [95,105], sem interpretação automática de confiança estatística. Por outro lado, “alto” num semieixo ilimitado, com grau 1 para todo x acima de 100, não tem suporte compacto. O predicado continua útil. Na UCI não atribuímos incerteza de medição aos montantes a partir da dispersão entre clientes.

## 5. Operadores

Pelas [definições 2.1–2.2 de Qiu, Zhang e Li (2013)](https://doi.org/10.1080/03081079.2012.758879), uma t-norma $T:[0,1]^2\to[0,1]$ é comutativa, associativa, não decrescente em cada argumento e tem neutro 1. Uma t-conorma S satisfaz as três primeiras propriedades e tem neutro 0. Por monotonicidade $0\le T(0,x)\le T(0,1)=0$. Um antecedente impossível zera a conjunção. Com negação padrão $N(x)=1-x$, a dual é $S(a,b)=1-T(1-a,1-b)$.

| Operador | Exemplo | Com 0,6 e 0,4 |
|---|---|---:|
| E | mínimo | 0,4 |
| E | produto | 0,24 |
| OU | máximo | 0,6 |
| OU | soma algébrica $a+b-ab$ | 0,76 |

A escolha tem consequência. Repetir o mesmo antecedente com mínimo mantém 0,6. Com produto dá 0,36. Usar produto como conjunção não pressupõe independência de eventos. É preciso explicitar o operador.

## 6. Da regra ao número

Considere “se a recorrência é muita e o sinal de setembro é fraco, então o alerta é médio”. Dadas entradas precisas, avaliam-se os predicados, combina-se cada antecedente e agrega-se a contribuição das regras. A ativação $w_j$ quantifica o atendimento à condição da regra j.

**Mamdani.** A saída de cada regra é um conjunto fuzzy $B_j$. Na [variante mínimo–máximo](https://la.mathworks.com/help/fuzzy/fuzzy-inference-process.html), a implicação operacional recorta o consequente e a agregação une as curvas. A defuzzificação por centroide é

$$g(z)=\max_j\min(w_j,\mu_{B_j}(z)),\qquad s=\frac{\int z g(z)\,dz}{\int g(z)\,dz}.$$

As integrais são no universo de saída. Exigimos massa positiva e momento finito. O centroide é o ponto de equilíbrio da área, podendo cair entre dois picos. Não é necessariamente o máximo. Em caso de área zero o nosso código interrompe. A alternativa de tomar a média dos máximos responderia a outra pergunta. [Mamdani (1974)](https://doi.org/10.1049/piee.1974.0328) é o antecedente histórico. A implementação específica está no [caderno 03](../../notebooks/stage04/03_inferencia_fuzzy_introdutoria.ipynb).

**Takagi–Sugeno.** Em vez da área de um consequente, cada regra fornece uma função local, por exemplo $f_j(x)=b_j+a_j^\top x$. Na ordem zero ela é constante. Com pesos não negativos e soma positiva,

$$s=\frac{\sum_j w_j f_j(x)}{\sum_j w_j}.$$

Pesos 0,25 e 0,75 e consequentes constantes 1 e 5 dão 4. O cálculo é uma média de saídas locais. Ele não é a fórmula geral do centroide Mamdani. [Takagi e Sugeno (1985)](https://doi.org/10.1109/TSMC.1985.6313399) tratam de identificação de sistemas. Em ambos os casos, interpretar s como probabilidade exigiria trabalho adicional.

## 7. Uma prova curta para levar à reunião

Se $a<b$ e $x\in[a,b]$, ponha $u=(b-x)/(b-a)$ e $v=(x-a)/(b-a)$. Então $u+v=1$ e $au+bv=x$. Dois graus recuperam exatamente o dado neste trecho. Fora do trecho, saturar em (0,1) junta todos os valores maiores. Se os graus forem usados em uma combinação linear, o resultado é uma reta por trecho. Isso explica como uma spline pôde reproduzir o piloto anterior.

Uma transformação determinística não inventa informação. Para $Z=T(X)$, escreva $\eta(X)=E[Y\mid X]$. O melhor preditor quadrático com Z é $E[\eta(X)\mid Z]$. A diferença entre os erros quadráticos ótimos com Z e com X é $E[\operatorname{Var}(\eta(X)\mid Z)]\ge0$, pela decomposição da variância condicional. Um modelo restrito ainda pode melhorar porque mudam aproximação e regularização. O [roteiro de triagem](05_CRITERIOS_DE_REPRESENTACAO_FUZZY.md) usa essa distinção. As derivações e os exemplos numéricos acima são locais.
