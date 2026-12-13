"""Extrato conferido das etapas anteriores e complementos da etapa 4."""
from pathlib import Path
import csv
import json
import re

out = Path("results/stage04")
rows = []
data = "2026-12-12"
orig = Path("results/literature/sources_registry.csv")
with orig.open(encoding="utf-8-sig") as f:
    anterior = {r["key"]:r for r in csv.DictReader(f)}
bib = Path("docs/stage03/referencias.bib").read_text("utf8")


def incluir(k,autor,titulo,ano,doi,url,versao,local,uso,limite,cap,original="",veiculo=""):
    rows.append([k,autor,titulo,ano,doi or "não identificado",original or ("https://doi.org/"+doi if doi else url),
                 url,data,versao,local,uso,limite,cap,veiculo])


def legado(k,url,versao,local,uso,limite,cap):
    bloco = bib.split("{"+k+",")[1].split("\n}")[0]
    b = {k:v.strip("{}") for k,v in re.findall(r"  (\w+) = \{(.+)\}",bloco)}
    incluir(k,b["author"],b["title"].replace("\\_","_"),b["year"],b.get("doi",""),url,versao,
            local,uso,limite,cap,b["url"],b.get("journal",b.get("howpublished","")))


def neon(k,url,versao,local,uso,limite,cap,autores=None):
    r = anterior[k]
    incluir(k,autores or r["authors"].replace("; "," and "),r["title"],r["year"],r["doi"],
            url or r["consulted_url"],versao,local,uso,limite,cap,r["original_url"],r["venue"])


uci = "https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients"
legado("UCI350",uci,"Ficha oficial, doação 2016","Variables Table, Additional Variable Information, Citation, License","Campos, moeda, calendário, licença, população","Sem definição de −2 e 0 ou data do limite","02–07")
legado("YehLien2009","https://bradzzz.gitbooks.io/ga-seattle-dsi/content/dsi/dsi_05_classification_databases/2.1-lesson/assets/datasets/DefaultCreditCardClients_yeh_2009.pdf#page=3","Artigo publicado, PDF consultado na etapa 3 e resumo UCI","Resumo e §3.1 p. 2475","Seis métodos, suavização, Taiwan e outubro","25 mil no texto, identidade com depósito não estabelecida","02, 08")
legado("Zadeh1965","https://www.dcsc.tudelft.nl/~sc42050/2017/Materials/Zadeh_1965_fuzzy_sets.pdf#page=1","Cópia acadêmica e resumo editorial da etapa 3","Introdução p. 338","Pertinência em [0,1]","Leitura parcial, sem âncoras financeiras","04, 05, 08")
neon("zadeh1975","https://www.sciencedirect.com/science/article/pii/0020025575900365?via=ihub","Trecho editorial indexado","Resumo, definição da quíntupla","Termos e regra semântica","Sem auditoria integral","04, 05, 08")
neon("mamdani1974","","Resumo OpenAlex preservado na etapa 3","Resumo","Motor a vapor e interpretação de regras","Sem reprodução, detalhes do centroide não inferidos do resumo","04, 08")
legado("TakagiSugeno1985","https://person.dibris.unige.it/masulli-francesco/lectures/ML-CI/papers/fuzzy-sets-systems-clustering/Takagi-sugeno.pdf#page=1","Artigo digitalizado e resumo da etapa 3","pp. 116–117, eq. 1, resumo","Modelos locais e inferência","OCR imperfeito, consulta parcial","04, 08")
neon("gacto2011interp","https://www.sciencedirect.com/science/article/pii/S0020025511001034","Resumo e excertos editoriais indexados","Introdução, descrição da seção 6","Complexidade, semântica, cobertura e distinguibilidade","Sem protocolo universal de escolha","05, 08")
legado("Hunt1995","https://pubmed.ncbi.nlm.nih.gov/7496588/","Registro PubMed consultado na etapa 3","Resumo PMID 7496588","Precedente de equivalência funcional","Condições completas não auditadas","04, 05, 08")
neon("lessmann2015bench","","Manuscrito aceito integral, auditoria Neon","`2–6, tabelas 1–6","Benchmark, variação entre métricas","Parte dos dados proprietária, código não localizado no manuscrito","08")
neon("bfmghc2026taiwan","","HTML integral arquivado, conferência dos trechos","Tabela 1, `3, 4, 6.1–6.2, fig. 2 e disponibilidade","Uso fuzzy da UCI e resultado de ordenação","Isolamento de agrupamento por dobra não confirmado","02, 08")
neon("tfm_credit_2026","","Preprint arXiv v1 integral, autoria conferida no HTML","Cabeçalho, resumo, tabelas 1 e 4","PD2 e comportamento agregado em discriminação e Brier","Estudo multibase, sem código próprio confirmado","02, 08","Bart Baesens and Andreas Goethals and Stefan Lessmann and Simon De Vos and Cristián Bravo and David Martens and Victor Medina-Olivares and Christophe Mues and Maria Óskarsdóttir and Seppe vanden Broucke and Tim Verdonck and Wouter Verbeke")
incluir("Bhandary2025","Bhandary, Rakshith and Ghosh, Bidyut Kumar","Credit Card Default Prediction: An Empirical Analysis on Predictive Performance Using Statistical and Machine Learning Methods",2025,"10.3390/jrfm18010023","https://www.mdpi.com/1911-8074/18/1/23","Artigo HTML integral disponível","Resumo, pré-processamento, validação, Data Availability","Seis modelos e identificação pelo DOI da UCI","Protocolo próprio e código não verificado","02, 08",veiculo="Journal of Risk and Financial Management 18(1), 23")
incluir("Ellis2026","Ellis, Colin","The Fairness Illusion? A Cross-Dataset Audit of Accuracy and Demographic Bias in Credit Scoring Based on Machine Learning",2026,"10.3390/jrfm19090674","https://www.mdpi.com/1911-8074/19/9/674","Artigo HTML integral disponível","Resumo, `3.1 e 5, Data Availability","Quatro modelos, equidade e UCI","Contagem de atributos divergente da ficha","02, 08",veiculo="Journal of Risk and Financial Management 19(9), 674")
incluir("Qiu2013","Qiu, Dong and Zhang, Wei and Li, Cheng","On decomposable measures constructed by using stationary fuzzy pseudo-ultrametrics",2013,"10.1080/03081079.2012.758879","https://www.chengli.io/publications/qiu2013decomposable.pdf#page=3","PDF publicado, consulta parcial","§2, definições 2.1–2.2","Axiomas e exemplos de normas e conormas","Não seleciona operador para crédito","04",veiculo="International Journal of General Systems 42(4), 395–404")
incluir("Roldan2023","Roldán López de Hierro, Antonio Francisco and Bustince, Humberto and Rueda, María del Mar and Roldán, Concepción and De Miguel, Laura and Guerra, Carlos","On the notion of fuzzy dispersion measure and its application to triangular fuzzy numbers",2023,"10.1016/j.inffus.2023.101905","https://academica-e.unavarra.es/bitstreams/861af3f4-1bb8-47a3-be36-bbf0e527c073/download#page=3","PDF publicado, consulta parcial","Definição 2.1 e nota seguinte","Número fuzzy e suporte limitado","Há convenções alternativas","04",veiculo="Information Fusion 100, 101905")
incluir("Inferencia","{MathWorks}","Fuzzy Inference Process","s.d.","","https://la.mathworks.com/help/fuzzy/fuzzy-inference-process.html","Documentação técnica indexada","Implication, Aggregation, Defuzzification","Mínimo, máximo e centroide","Exemplo de engenharia, não valida o piloto","04, 07")
legado("SklearnAP","https://scikit-learn.org/1.7/modules/generated/sklearn.metrics.average_precision_score.html","Manual 1.7 e implementação 1.7.2 da etapa 3","Definição e nota de interpolação","AP por blocos","Não estima custo ou calibração","06, 07")
meta = json.loads(Path("data/metadata/stage02_sources.json").read_text("utf8"))
for k,r in meta["datasets"].items():
    nome = next(iter(r["files"]))
    incluir(k,"Yeh, I-Cheng" if k.endswith("card") else "{UCI Machine Learning Repository, sem autor na citação}",r["name"],2009 if k.endswith("card") else 2020,r["doi"],r["files"][nome]["url"],"Pacote oficial congelado na etapa 2","Manifesto, esquema e citação da ficha oficial","Aquisição e triagem","Ver hashes no manifesto","02, 03",r["repository_url"])
for n,(arq,r) in enumerate(json.loads(Path("data/metadata/sources.json").read_text("utf8")).items()):
    if arq.endswith("README.md"):
        continue
    incluir("Espelho"+str(n),"{Espelho de luanprates, autoria institucional não autenticada}",Path(arq).name,"s.d.","",r["url"],"Revisão 677e743a85f11e95c3748cd2613fd4ef847cfcca","Enunciado, rubrica ou estrutura e hashes","Escopo e proveniência, desafio identificado como 2018","Sem licença localizada","01","https://github.com/luanprates/nubank-challenge/tree/677e743a85f11e95c3748cd2613fd4ef847cfcca")
incluir("Anexo","{Autoria não autenticada}","Análise de Risco de Crédito com Machine Learning","s.d.","","Anexo local, sem URL pública comprovada","Jupyter 4.0, SHA-256 no relatório 01","Células 1–60, em especial 17–23 e 48–60","Auditoria estática","Ordem de execução desconhecida","01")
incluir("Dropbox","{Autoria não autenticada}","acquisition_train.csv","s.d.","","https://dl.dropboxusercontent.com/s/xn2a4kzf0zer0xu/acquisition_train.csv?dl=0","Fluxo HTTPS da etapa 1","Bytes integrais para hash","Identidade na consulta","Sem hash da época do notebook","01","http://dl.dropboxusercontent.com/s/xn2a4kzf0zer0xu/acquisition_train.csv?dl=0")
with (out/"fontes.csv").open("w",encoding="utf8",newline="") as f:
    w = csv.writer(f)
    w.writerow("chave autores titulo ano doi original consultada acesso versao secoes uso limites relatorios veiculo".split())
    w.writerows(rows)
with (out/"evidencias.csv").open("w",encoding="utf8",newline="") as f:
    w = csv.writer(f)
    w.writerow(["relatorios","fonte","evidencia","ressalva"])
    for r in rows:
        w.writerow([r[12],r[0],r[10],r[11]])
    for r in [("01","Etapa 1, inventário e results/tables","Contagens, riscos e associação univariada","Sem reexecução do anexo"),
              ("02","results/dataset_selection/comparison.csv","Triagem de 14 bases","Pesos propostos"),
              ("03, 05","perfil, taxas, postos, frequencias e composicao","Associação e distribuição","Só desenvolvimento"),
              ("04, 05","Etapa 3, matematica.md e C1","Equivalência local","Caso particular"),
              ("06","dobras_ml, ajustes e resumo_ml","Validação aninhada","Uma repetição"),
              ("07","grade e pares","Cobertura e diferenças pareadas","Hipótese didática"),
              ("07","C1, C2, C3b","Ponte com pilotos anteriores","C3 interrompido"),
              ("09, 10","Relatórios 01 a 08, D15–D17","Síntese de estudo","Sem validação final")]:
        w.writerow(r)
with (out/"referencias.bib").open("w",encoding="utf8",newline="\n") as f:
    for k,a,t,y,d,o,u,ac,v,l,uso,lim,cap,j in rows:
        campos = dict(author=a,title="{"+t.replace("_","\\_")+"}",urldate=ac)
        if y!="s.d.": campos["year"]=y
        if d.startswith("10."): campos["doi"]=d
        if o.startswith("http"): campos["url"]=o
        if j: campos["howpublished"]=j.replace("&","\\&")
        campos["note"]=v.replace("_","\\_")
        f.write("@misc{"+k+",\n"+",\n".join("  "+x+" = {"+str(y)+"}" for x,y in campos.items())+"\n}\n\n")
