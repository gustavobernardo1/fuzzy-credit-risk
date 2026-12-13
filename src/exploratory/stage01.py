"""Exploração restrita ao desenvolvimento. Sem ajuste de modelos finais."""
import json
from itertools import combinations
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import roc_auc_score, average_precision_score, adjusted_mutual_info_score
from sklearn.model_selection import StratifiedKFold
from src.data.split import development, SEED, TARGET

TABLE = Path("results/tables")
EXT = "external_data_provider_"
CHECK = EXT + "credit_checks_last_"
SEEN = EXT + "email_seen_before"
HOUR = "application_time_applied"
SKIP = {"ids", TARGET, "profile_phone_number", "target_fraud", EXT+"first_name",
        "lat_lon", "shipping_zip_code", "job_name", "reason", "zip", "profile_tags", "user_agent"}


def write(rows, name):
    pd.DataFrame(rows).to_csv(TABLE / (name+".csv"), index=False, float_format="%.10g", lineterminator="\n")


def diagnostic(x, y):
    """Estimador univariado com taxas suavizadas e faixas aprendidas em cada dobra."""
    scores = []
    folds = StratifiedKFold(5, shuffle=True, random_state=SEED)
    for i,(tr,va) in enumerate(folds.split(x,y)):
        a,b = x.iloc[tr], x.iloc[va]
        if a.dtype.kind in "if" and a.nunique() > 12:
            cuts = np.unique(a.quantile(np.arange(.1,1,.1)).dropna())
            a,b = (pd.cut(z, [-np.inf,*cuts,np.inf], labels=False) for z in (a,b))
        a,b = (z.astype("string").fillna("NA") for z in (a,b))
        prior = y.iloc[tr].mean()
        t = y.iloc[tr].groupby(a).agg(["sum","size"])
        rate = (t["sum"]+20*prior)/(t["size"]+20)
        p = b.map(rate).fillna(prior)
        scores.append(dict(fold=i+1, auc=roc_auc_score(y.iloc[va], p),
                           ap=average_precision_score(y.iloc[va],p)))
    return scores


def rates(x,y,name):
    tab = y.groupby(x.astype("string").fillna("NA")).agg(["size","sum","mean"])
    z = 1.959964
    n,p = tab["size"], tab["mean"]
    center = (p+z*z/(2*n))/(1+z*z/n)
    delta = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n))/(1+z*z/n)
    return tab.assign(low=center-delta, high=center+delta, variable=name).rename_axis("group").reset_index()


def explore(d):
    y = d[TARGET].astype(int)
    x = d.replace([np.inf,-np.inf], np.nan).copy()
    x[SEEN] = x[SEEN].mask(x[SEEN]<0)
    time = d[HOUR].str.split(":",expand=True).astype(int)
    x[HOUR] = time[0]
    rows, cv, groups, missing = [], [], [], []
    for name,raw in d.items():
        v = x[name]
        line = dict(variable=name, dtype=str(raw.dtype), distinct=raw.nunique(),
                    missing=raw.isna().sum(), inf=raw.isin([np.inf,-np.inf]).sum(),
                    usable=v.count())
        if v.dtype.kind in "if" and name!="shipping_zip_code":
            q = v.quantile([0,.01,.25,.5,.75,.99,1])
            line.update(zip(["min","p01","q1","median","q3","p99","max"],q))
            iqr = q[.75]-q[.25]
            line.update(mean=v.mean(),sd=v.std(),skew=v.skew(),iqr=iqr,
                        tukey=((v<q[.25]-1.5*iqr)|(v>q[.75]+1.5*iqr)).sum())
        if raw.isna().any():
            missing.append(rates(raw.isna(),y,name))
        if name not in SKIP:
            folds = diagnostic(v,y)
            cv.extend(dict(variable=name,**f) for f in folds)
            line.update(auc=np.mean([f["auc"] for f in folds]),ap=np.mean([f["ap"] for f in folds]))
            g = pd.qcut(v,10,duplicates="drop") if v.dtype.kind in "if" and v.nunique()>50 else v
            groups.append(rates(g,y,name))
        rows.append(line)
    write(rows,"profile")
    write(cv,"folds")
    write(pd.concat(missing),"missing")
    nums = x.select_dtypes(include="number").drop(columns=["shipping_zip_code",HOUR])
    pairs = []
    for a,b in combinations(nums,2):
        ab=nums[[a,b]].dropna()
        if ab.nunique().min()<2:
            continue
        pairs.append(dict(a=a,b=b,n=len(ab),pearson=ab.corr().iloc[0,1],
                          spearman=ab.corr(method="spearman").iloc[0,1]))
    write(pairs,"correlations")
    binned = {}
    for c,s in x.items():
        if c in SKIP or s.nunique()<2:
            continue
        if s.dtype.kind in "if" and s.nunique()>50:
            s = pd.qcut(s,10,duplicates="drop")
        binned[c]=pd.factorize(s)[0]
    write([dict(a=a,b=b,ami=adjusted_mutual_info_score(binned[a],binned[b]))
           for a,b in combinations(binned,2)],"dependence")
    income=x[["income","reported_income"]].dropna()
    r,e=income.reported_income,income.income
    diff,ratio=r-e,r/e
    checks = [x[CHECK+w] for w in ["month","year","2_year"]]
    metrics=dict(n=len(d), positive=int(y.sum()), prevalence=y.mean(),
                 invalid_clock=int(((time[0]>23)|(time[1]>59)|(time[2]>59)).sum()),
                 score1_per_score2_max=int(d.groupby("score_2").score_1.nunique().max()),
                 score2_per_score1=d.groupby("score_1").score_2.nunique().value_counts().to_dict(),
                 high_reported=r[r>200000].value_counts().to_dict(),
                 rho_without_high=r[r<=200000].corr(e,method="spearman"),
                 invalid_hour=int((time[0]>=24).sum()), invalid_minute=int((time[1]>=60).sum()),
                 invalid_second=int((time[2]>=60).sum()), negative_email=d.loc[d[SEEN]<0,SEEN].value_counts().to_dict(),
                 loan_missing_disagree=int((x.last_amount_borrowed.isna()!=x.last_borrowed_in_months.isna()).sum()),
                 income_pairs=len(r), reported_larger=(r>e).mean(), income_r=r.corr(e),income_rho=r.corr(e,method="spearman"),
                 all_issues_equal=int((x.n_accounts==x.n_issues).sum()),issues_n=int(x.n_issues.count()),
                 score3_multiple10=float((x.score_3%10==0).mean()),
                 notebook_expected_overlap=1-(1-1/6650)**(35025-8841))
    for key,(a,b) in zip(["month_year","month_2year","year_2year"],combinations(checks,2)):
        metrics[key]=[int((a>b).sum()),int((a.notna()&b.notna()).sum())]
    for name,v in [("diff",diff),("ratio",ratio),("log_ratio",np.log(ratio))]:
        metrics[name]=v.quantile([.01,.25,.5,.75,.99]).to_dict()
        groups.append(rates(pd.qcut(v,10),y.loc[v.index],name))
    for name,v in [("hour_group",pd.cut(time[0],[-1,6,23,24])),
                   ("clock_valid", (time[0]<24)&(time[1]<60)&(time[2]<60)),
                   ("fraud_record",x.target_fraud.notna()),("email_negative",d[SEEN]<0),
                   ("loan_history",x.last_amount_borrowed.notna()),
                   ("funnel_first10",x.application_time_in_funnel.lt(10))]:
        groups.append(rates(v,y,name))
    write(pd.concat(groups),"rates")
    Path("results/metrics/stage01.json").write_text(json.dumps(metrics, indent=2,allow_nan=False)+"\n",encoding="utf8")
    print(json.dumps(metrics,indent=2))
    plot(x,y,ratio)


def plot(x,y,ratio):
    fig,axes=plt.subplots(2,2,figsize=(11,7),layout="constrained")
    fig.suptitle("Desenvolvimento   /   33.392 solicitações",fontsize=17)
    for ax,c in zip(axes.flat[:2],[HOUR,"n_accounts"]):
        v=x[c] if c==HOUR else pd.cut(x[c],[-1,4,9,14,19,24,49],labels=["0–4","5–9","10–14","15–19","20–24","25+"])
        t=rates(v,y,c)
        if c==HOUR:
            t=t.iloc[np.argsort(t.group.astype(int).values)]
        else:
            t=t.set_index("group").loc[list(v.cat.categories)].reset_index()
        p=t["mean"]*100
        ax.errorbar(np.arange(len(t)),p,yerr=[p-t.low*100,t.high*100-p],fmt="o",ms=4,color="#126d74",capsize=2)
        ax.axhline(100*y.mean(),ls="--",lw=1,color="#9a4929")
        labels=t.group.tolist()
        ax.set_xticks(range(len(t)),[v if c!=HOUR or i%3==0 else "" for i,v in enumerate(labels)])
        ax.set_ylabel("Inadimplência (%) • IC Wilson 95%")
        ax.set_xlabel("Hora bruta (24 preservada)" if c==HOUR else "Contas")
    for col,label,color in [("income","Estimada","#126d74"),("reported_income","Declarada","#b85a2e")]:
        s=np.sort(x[col].dropna())
        axes[1,0].semilogx(s,np.arange(1,len(s)+1)/len(s),label=label,color=color)
    axes[1,0].legend(frameon=False)
    axes[1,0].set(xlabel="Renda em escala log • unidade desconhecida",ylabel="Fração acumulada")
    axes[1,1].hist(np.log(ratio),bins=65,color="#126d74")
    axes[1,1].axvline(0,color="#b85a2e")
    axes[1,1].set(xlabel="ln(declarada / estimada) • pares finitos",ylabel="Solicitações")
    for ax in axes.flat:
        ax.spines[["right","top"]].set_visible(False)
        ax.grid(axis="y",alpha=.17)
    fig.savefig("results/figures/development.png",dpi=140)
    plt.close(fig)


if __name__=="__main__":
    explore(development())
