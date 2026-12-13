"""Tabelas editoriais construídas somente de agregados validados."""
from pathlib import Path
import pandas as pd

out = Path("results/stage04")
docs = Path("docs/stage04")
p = pd.read_csv(out/"perfil.csv",index_col=0)
f = pd.read_csv(out/"frequencias.csv")
t = pd.read_csv(out/"taxas.csv",dtype={"grupo":str})
rho = pd.read_csv(out/"postos.csv",index_col=0)
meses = "setembro agosto julho junho maio abril".split()
pay = ["PAY_0"]+[f"PAY_{i}" for i in range(2,7)]
bill = [f"BILL_AMT{i}" for i in range(1,7)]
paid = [f"PAY_AMT{i}" for i in range(1,7)]
linhas,matriz = [],[]


def fmt(x,n=0):
    return f"{x:,.{n}f}".translate(str.maketrans(".,",",."))


def registrar(nome,trad,definicao,dominio,leitura,derivada,triagem,conceito,motivo,controle,pergunta):
    i = len(linhas)
    cod = "ID" if i==0 else ("Y" if i==24 else f"X{i}")
    chave = cod if cod==nome else cod+" · "+nome
    linhas.append([chave,trad,definicao,dominio,leitura,derivada])
    matriz.append([chave,triagem,conceito,motivo,controle,pergunta])


registrar("ID","Identificador","Chave de registro","inteiro nominal, sem unidade","Sem interpretação financeira. Geração desconhecida","Só unicidade","Excluir","nenhum","Sem ordem econômica","Chave técnica","Uma chave distinta garante independência?")
registrar("LIMIT_BAL","Limite concedido","Crédito individual e familiar suplementar","NT$, inteiro positivo observado","Disponibilidade contratada, data de atualização desconhecida","Fatura/limite só para auditoria","Suspensa","limite alto","Medida ordenada, corte incerto","Excluir até datar","O valor já era conhecido em abril?")
registrar("SEX","Sexo registrado","1 masculino, 2 feminino","nominal {1,2}, código","Perfil sensível, sem mecanismo de risco demonstrado","Apenas estratos de auditoria","Excluir","nenhum","Categorias sem intensidade","Auditoria por grupo","Como investigar proxies?")
registrar("EDUCATION","Escolaridade","1 pós-graduação, 2 universidade, 3 ensino médio, 4 outros","categorias 1–4 e extras 0,5,6","Ordem incompleta. Não mede renda ou anos de estudo","Separar extras em auditoria","Excluir","nenhum defensável","Outros e extras sem ordem","Indicadores fora do ajuste","Quem definiu os extras?")
registrar("MARRIAGE","Estado civil","1 casado, 2 solteiro, 3 outros","nominal 1–3 e extra 0","Sem medida de dependência econômica","Estratos descritivos","Excluir","nenhum","Não mede compromissos","Categorias em auditoria","Há justificativa para monitorar grupos?")
registrar("AGE","Idade","Idade registrada em anos","inteiro não negativo, anos","Perfil sensível. Data de referência desconhecida","Faixas de auditoria","Excluir do modelo","jovem, em tese","Vaguidade possível, uso sem justificativa","Idade só descritiva","Que dano uma regra etária causaria?")
for i,c in enumerate(pay):
    pos = "setembro, estado mais recente" if i==0 else f"{i} mês(es) antes de setembro"
    registrar(c,"Estado de pagamento de "+meses[i],"Situação mensal, "+pos,"código misto, meses só em 1–9","Atraso positivo documentado. −2 e 0 sem definição","S recente" if i==0 else "Indicador positivo para R","Condicional","sinal recente forte" if i==0 else "atraso prolongado","Só o ramo positivo tem ordem de atraso","Indicadores por código","Separar ausência de positivo da intensidade?" if i==0 else "Há persistência do mesmo episódio em "+meses[i]+"?")
for lista,eh_fatura in [(bill,True),(paid,False)]:
    for i,c in enumerate(lista):
        mes = meses[i]
        if eh_fatura:
            registrar(c,"Fatura de "+mes,"Valor do demonstrativo","NT$, inteiro com sinal","Montante faturado, sem composição ou causa dos negativos","Sinal e variação mensal" if i<5 else "Sinal e base da variação até maio","Condicional","fatura positiva alta","Exposição relativa desconhecida, sinal importa","Valor com sinal","Qual referência de porte em "+mes+"?")
        else:
            registrar(c,"Pagamento de "+mes,"Valor pago no mês","NT$, inteiro ≥ 0 observado","Fluxo financeiro. Não identifica a dívida liquidada","Soma e indicador de zero","Condicional","pagamento volumoso","Magnitude ordenada, quitação desconhecida","Valor e zero separado","A qual ciclo corresponde "+mes+"?")
registrar("Y","Default no mês seguinte","1 sim, 0 não","binária {0,1}, indicador","Evento publicado. Critério operacional incompleto","Somente taxas agregadas","Resposta","nenhum","Evento observado","Alvo binário","Que critério de mora foi usado?")
matriz += [
    ["R","Prioritária para discussão","recorrência alta","Contagem exata, fronteira vaga","Inteiro ou indicadores","Um episódio longo conta quantas vezes?"],
    ["S","Exemplo condicional","sinal forte","Positivos ordenados, restante colapsado","PAY_0 nominal","Quais distinções a sentinela apaga?"],
    ["Fatura/limite","Suspensa","utilização alta","Falta sincronizar numerador e limite","Omitir no modelo","Qual o limite vigente no fechamento?"],
    ["Soma paga","Condicional","volume elevado","Agrega fluxos e perde sequência","Soma e flag de zero","Em relação a qual obrigação?"],
    ["Pagamento/fatura","Suspensa","cobertura alta","Denominador pode ser nulo e ciclo é incerto","Montantes separados","Há vínculo de liquidação?"]]


def tabela(colunas,dados):
    return "\n".join(["| "+" | ".join(colunas)+" |","|"+"---|"*len(colunas)]+
                     ["| "+" | ".join(map(str,row))+" |" for row in dados])


def anexar(arq,txt):
    path = next(docs.glob(arq+"_*.md"))
    base = path.read_text("utf8").split("<!-- tabelas -->")[0].rstrip()
    path.write_text(base+"\n\n<!-- tabelas -->\n\n"+txt+"\n","utf8",newline="\n")


cols = ["Campo","Tradução","Definição UCI","Domínio, tipo e unidade","Significado e limite","Derivação possível"]
df = pd.DataFrame(linhas,columns=cols)
df["Fonte"] = "UCI350 · Variables Table e Additional Variable Information"
df["Ausentes"] = 0
df.to_csv(out/"dicionario.csv",index=False)
mcols = ["Campo","Leitura inicial","Termo possível","Justificativa e ressalva","Alternativa clássica","Pergunta"]
pd.DataFrame(matriz,columns=mcols).to_csv(out/"matriz.csv",index=False)
anexar("05",tabela(mcols,matriz))
num = []
for c,row in p.iterrows():
    q = t[t.variavel==c]
    outro = "AGE" if c=="LIMIT_BAL" else "LIMIT_BAL"
    if c in bill+paid:
        lista = bill if c in bill else paid
        j = lista.index(c)
        outro = lista[j+1 if j<5 else j-1]
    num.append([c,fmt(row["min"])+" a "+fmt(row["max"]),
                " / ".join(fmt(row[x],2) for x in ["25%","50%","75%"]),
                f"{int(row.zeros)} / {int(row.negativos)}",f"{int(row.abaixo)} / {int(row.acima)}",
                " / ".join(fmt(v*100,2) for v in q.taxa),
                outro+" · "+fmt(rho.loc[c,outro],3)])
cat = []
for c in ["SEX","EDUCATION","MARRIAGE"]+pay:
    g = t[t.variavel==c].set_index("grupo")
    ordem = sorted(g.index,key=lambda k:int(k.rstrip("+")))
    desc = " · ".join(k+" → "+fmt(g.loc[k,"n"])+" ("+fmt(100*g.loc[k,"taxa"],2)+"%)" for k in ordem)
    if c in pay:
        i = pay.index(c)
        outro = pay[i+1 if i<5 else i-1]
        assoc = "Positivo × "+outro+" positivo, ρ "+fmt(rho.loc[c+"_pos",outro+"_pos"],3)
    else:
        h = pd.read_csv(out/"composicao.csv")
        h = h[h.variavel==c]
        assoc = "Idade mediana por código na mesma ordem, "+" / ".join(fmt(a,1) for a in h.AGE)
    cat.append([c,desc,assoc])
anexar("03","## Dicionário dos 25 campos\n\n"+tabela(cols,linhas)+
        "\n\n## Quantidades no desenvolvimento\n\nQuartis com interpolação linear. As quatro taxas são percentuais de Y = 1 nos grupos do menor para o maior, com empates preservados. As cercas estão explicadas acima. A última coluna dá a correlação de postos com o campo indicado.\n\n"+
        tabela(["Campo","Mín. a máx.","Q1 / mediana / Q3","Zeros / negativos","Extremos inf. / sup.","Taxas Q1 a Q4 (%)","Par e ρ"],num)+
        "\n\n## Códigos no desenvolvimento\n\nCada entrada mostra código → n (taxa de evento). 4+ reúne somente os atrasos positivos de 4 em diante para evitar taxas com poucos casos. Nos estados PAY_3 e PAY_4 o código 1 ocorre apenas três e duas vezes, respectivamente. Não interpretar essas proporções como estimativas estáveis. Todos os níveis e contagens permanecem em [frequências](../../results/stage04/frequencias.csv).\n\n"+
        tabela(["Campo","Distribuição e associação com Y","Relação com outro campo"],cat))
