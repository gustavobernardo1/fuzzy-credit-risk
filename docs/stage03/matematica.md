# Notas de derivação • etapa 3

Deduções para os modelos desta rodada em 12/12/2026. O antecedente de equivalência funcional é Hunt, Haas e Brown (1995). A prova abaixo usa somente as definições particulares implementadas em [models.py](../../src/stage03/models.py). As chaves bibliográficas estão no [registro](fontes.md).

## 1. O que uma transformação determinística pode ganhar

Seja X o vetor observado, Z = T(X), Y binário e η(X) = E[Y dado X]. Para qualquer previsão q(Z), a expansão do quadrado e o fato de que E[Y − η(X) dado X] = 0 dão

    E[(Y − q(Z))²] = E[Var(Y dado X)] + E[(η(X) − q(Z))²].

A melhor função de Z é E[η(X) dado Z]. A perda ótima extra por restringir a entrada a Z é E[Var(η(X) dado Z)] ≥ 0. Isto vale condicionalmente a um treino fixo para uma observação nova independente. Não há informação nova se T for determinística. Um classificador restrito pode melhorar por mudança da classe de funções, variância ou regularização. Saturação pode apagar sinal. Exemplo com massas iguais em x=6,7, ambos saturados em 5, e Y=1 apenas para x=7. O Brier ótimo passa de 0 para 1/4.

Para risco verdadeiro π, a perda esperada em uma previsão p vale π(1−π)+(p−π)². Essa identidade justifica a escolha do Brier. O valor 0 seria previsão perfeita. Uma redução de 0,001 nessa escala não significa uma queda de 0,1 ponto percentual na inadimplência.

## 2. Base linear e grau de pertinência

Dados a < m < b, use z = min(b,max(a,x)), u₁ = max(0,(m−z)/(m−a)), u₃ = max(0,(z−m)/(b−m)) e u₂ = 1−u₁−u₃. Para z ≤ m só u₁ e u₂ podem ser positivos, com soma 1. Para z ≥ m vale o análogo. Em ambos os intervalos,

    a u₁ + m u₂ + b u₃ = z.

Logo a codificação recupera x dentro do intervalo. Nas caudas recupera apenas o extremo. Em R recupera todos os inteiros de 0 a 5, enquanto o vizinho rígido junta níveis. Para P, o valor zero recebe sua própria coordenada e os três graus operam em log(1+P) apenas para P positivo. Em cada segmento, a combinação θᵀu é a reta entre os valores nodais. As três funções são exatamente as B-splines de grau 1 com vetor de nós (a,a,m,b,b) sobre z. O mesmo vale após a máscara que separa P=0. Não se precisa postular imprecisão da observação.

**Comparador quadrático.** Com t=(z−a)/(b−a), usar ((1−t)²,2t(1−t),t²). Há os mesmos dois contrastes contínuos por entrada, sem quebra de derivada no centro. O termo central não chega a 1. Os dois espaços não coincidem, pois uma função com quina em m não é um polinômio quadrático e t² não é linear em nenhum intervalo aberto. Igual dimensão nominal não garante complexidade efetiva igual sob penalização.

**Controle da penalização.** Para uma partição de d elementos, H tem d−1 linhas ortonormais de Helmert perpendiculares ao vetor de uns. Usa-se Hu e intercepto. Toda função θᵀu é média de θ mais (Hθ)ᵀHu, pois HᵀH = I − 11ᵀ/d. Assim a norma quadrática no bloco de contrastes não privilegia uma categoria omitida. Uma troca de coordenadas invertível em geral não conserva essa norma. Exemplo escalar, substituir z por 2z requer dividir o coeficiente por dois e reduz a penalidade ao quarto. A igualdade dos espaços preditivos sozinha não implica igualdade de ajustes regularizados. Aqui as duas implementações usam os mesmos contrastes e a mesma penalização.

## 3. Módulo Takagi–Sugeno e controle tensorial

Sejam u(R) e v(P) os vetores de 3 e 4 termos que somam 1. Com produto como conjunção, wᵢⱼ = uᵢvⱼ e soma dos pesos igual a 1. O módulo de ordem zero agrega constantes cᵢⱼ em escala de logito. O estado S contribui com deslocamento dₛ. A previsão é

    g(R,P) = Σᵢⱼ wᵢⱼ cᵢⱼ / Σᵢⱼ wᵢⱼ
    p = σ(dₛ + g),     σ(t) = 1/(1+exp(−t)).

A regressão estima efeitos principais α,β, interação Γ e intercepto b na base U=H₃u, V=H₄v. Ao escolher cᵢⱼ = b + αᵀH₃eᵢ + βᵀH₄eⱼ + (H₃eᵢ)ᵀΓH₄eⱼ, a expansão da soma dá b + αᵀU + βᵀV + UᵀΓV. Dessa forma a inferência é idêntica à predição do produto tensorial com a mesma ligação. A verificação computacional reconstrói as constantes nos vértices e executa a inferência. O braço tensor ajusta outra instância da regressão a partir de BSpline. Com S × R vale o mesmo argumento, substituindo um dos vetores pelo indicador nominal de seis categorias.

**Quando há interação?** Num retângulo de vértices, o contraste cᵢⱼ − cᵢₗ − cₖⱼ + cₖₗ desaparece para toda tabela aditiva. A recíproca segue fixando k=l=1 e resolvendo para cᵢⱼ. Assim priorizar interações específicas é uma hipótese testável. O teste dos contrastes aqui é preditivo, sem inferência causal.

**Dois contraexemplos.** Com pesos iguais, consequentes 0 e 2 e deslocamento zero, σ(1) ≈ 0,7311 enquanto (σ(0)+σ(2))/2 ≈ 0,6904. Agregar probabilidades e aplicar a ligação depois da agregação não comutam. Para u=v=(0,75 e 0,25), a primeira regra tem peso produto 0,5625. Com mínimo normalizado o peso passa a 0,75/1,5=0,5. Se apenas essa constante é 1, as saídas já diferem. A prova não se transfere automaticamente a outras normas triangulares, regras ausentes, Mamdani ou consequentes variáveis.

## 4. Robustez e seu limite

Para um estado S e uma recorrência R fixos, o logito positivo é linear por segmentos em x=log(1+P). Seja L a maior inclinação absoluta, dada pelo maior salto de constantes adjacentes dividido pela respectiva distância entre nós, tomando o máximo também entre linhas da grade. As médias convexas preservam essa cota. Como σ′≤1/4, para fator f>0 e P>0,

    |p(fP)−p(P)| ≤ L |log((1+fP)/(1+P))| / 4 ≤ L |log f| / 4.

O singleton zero permanece zero sob multiplicação. Esta prova não cobre uma mudança entre zero e positivo nem perturbações de código. Um degrau de altura h>0 não admite cota Lipschitz global no domínio contínuo. No entanto, só quem cruza um corte se move. Para deslocamento pequeno ε com densidade contínua ρ no ponto c, o deslocamento absoluto esperado de um degrau é h ρ(c)|ε| + o(|ε|), pela massa do intervalo que cruza c. Sob distribuição uniforme em [0,1], uma rampa p(x)=x e um degrau unitário interno têm a mesma variação média de primeira ordem para um deslocamento positivo com saturação, embora a variação máxima de um seja ε e do outro 1. Por isso relatamos também a cauda.

## 5. AP e empates

A AP por bloco soma incrementos de recall vezes a precisão após cada bloco de escores empatados. Para n itens anteriores, h positivos anteriores e bloco de m itens com k positivos, sua contribuição é k(h+k)/[(n+m)N₊]. Se todos os desempates internos forem equiprováveis, a chance de um positivo na posição j é k/m. Condicional a isso, o número esperado de positivos nas j−1 posições anteriores do bloco é (j−1)(k−1)/(m−1). Por linearidade a contribuição esperada é

    k/(m N₊) Σⱼ₌₁ᵐ [h + 1 + (j−1)(k−1)/(m−1)] / (n+j).

Para m=1 o termo fracionário no numerador é zero. A implementação usa somas harmônicas por bloco e foi conferida por enumeração exata em amostra sintética. Exemplo mínimo com um positivo e um negativo empatados no topo e nenhum outro item. AP por bloco vale 0,5, a média de desempates vale 0,75. Nem ganho de informação nem nova previsão. Trata-se de duas perguntas sobre ordenação. O Brier independe dessa permutação de posições na fila.

## 6. Por que a inclinação global pode enganar

No diagnóstico logístico da calibração, o par (0,1) satisfaz as equações de escore quando os resíduos somam zero e também somam zero ponderados pelo logito previsto. Essas duas equações não anulam todos os erros condicionais. Exemplo com três grupos do mesmo tamanho, logitos −1,0,1 e probabilidades verdadeiras iguais às previstas mais (δ,−2δ,δ), para δ=0,05. As duas somas desaparecem, a matriz de informação é positiva definida e a solução populacional é (0,1), apesar de erro de dez pontos percentuais no meio. Isto motiva cruzar estados e histórico em C3b.

As demonstrações são desenvolvimentos locais para explicar esta comparação. Não se reivindica que sejam teoremas inéditos.
