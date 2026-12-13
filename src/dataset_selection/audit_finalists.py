"""Auditoria empírica preliminar das bases finalistas acessíveis (UCI ID 350 e UCI ID 573).

Regras metodológicas rigorosas:
1. Verifica SHA-256 dos arquivos brutos contra data/metadata/stage02_sources.json.
2. Separa e congela reserva de teste estratificada 80/20 (semente 20261212) ANTES de análises
   descritivas aprofundadas ou supervisionadas.
3. Todas as estatísticas analíticas, diagnósticos de consistência financeira, perfis de variáveis
   e visualizações utilizam EXCLUSIVAMENTE o conjunto de desenvolvimento.
4. Nenhum registro individual é exportado.
"""
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from .acquire_finalists import MANIFEST, sha256_file

SEED = 20261212
SPLIT_LOCK = Path("data/metadata/stage02_splits.json")
INTERIM_DIR = Path("data/interim/stage02_candidates")
OUT_DIR = Path("results/dataset_selection")
FIG_DIR = OUT_DIR / "figures"

UCI350_MAP = {
    "ID": "ID",
    "X1": "LIMIT_BAL",
    "X2": "SEX",
    "X3": "EDUCATION",
    "X4": "MARRIAGE",
    "X5": "AGE",
    "X6": "PAY_0",
    "X7": "PAY_2",
    "X8": "PAY_3",
    "X9": "PAY_4",
    "X10": "PAY_5",
    "X11": "PAY_6",
    "X12": "BILL_AMT1",
    "X13": "BILL_AMT2",
    "X14": "BILL_AMT3",
    "X15": "BILL_AMT4",
    "X16": "BILL_AMT5",
    "X17": "BILL_AMT6",
    "X18": "PAY_AMT1",
    "X19": "PAY_AMT2",
    "X20": "PAY_AMT3",
    "X21": "PAY_AMT4",
    "X22": "PAY_AMT5",
    "X23": "PAY_AMT6",
    "Y": "default_next_month",
}

UCI573_MAP = {
    "laufkont": "status",
    "laufzeit": "duration",
    "moral": "credit_history",
    "verw": "purpose",
    "hoehe": "amount",
    "sparkont": "savings",
    "beszeit": "employment_duration",
    "rate": "installment_rate",
    "famges": "personal_status_sex",
    "buerge": "other_debtors",
    "wohnzeit": "present_residence",
    "verm": "property",
    "alter": "age",
    "weitkred": "other_installment_plans",
    "wohn": "housing",
    "bishkred": "number_credits",
    "beruf": "job",
    "pers": "people_liable",
    "telef": "telephone",
    "gastarb": "foreign_worker",
    "kredit": "credit_risk",
}


def fingerprint_indices(indices) -> str:
    payload = "".join(f"{int(i)}\n" for i in sorted(indices)).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    if n == 0:
        return (np.nan, np.nan)
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    margin = (z * np.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n)) / denom
    return (max(0.0, center - margin), min(1.0, center + margin))


def verify_and_load_raw() -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    manifest = json.loads(MANIFEST.read_text("utf-8"))

    p350 = Path(manifest["datasets"]["uci_default_credit_card"]["files"]["default_of_credit_card_clients.csv"]["path"])
    expected_350 = manifest["datasets"]["uci_default_credit_card"]["files"]["default_of_credit_card_clients.csv"]["sha256"]
    if sha256_file(p350) != expected_350:
        raise ValueError("SHA-256 divergente para UCI 350.")

    p573 = Path(
        manifest["datasets"]["uci_south_german_credit"]["files"]["south_german_credit_update.zip"]["extracted"]["SouthGermanCredit.asc"]["path"]
    )
    expected_573 = manifest["datasets"]["uci_south_german_credit"]["files"]["south_german_credit_update.zip"]["extracted"]["SouthGermanCredit.asc"]["sha256"]
    if sha256_file(p573) != expected_573:
        raise ValueError("SHA-256 divergente para UCI 573.")

    df350 = pd.read_csv(p350).rename(columns=UCI350_MAP)
    df573 = pd.read_csv(p573, sep=r"\s+").rename(columns=UCI573_MAP)
    return df350, df573, {"uci350_sha256": expected_350, "uci573_sha256": expected_573}


def freeze_splits(df350: pd.DataFrame, df573: pd.DataFrame, hashes: dict) -> dict:
    INTERIM_DIR.mkdir(parents=True, exist_ok=True)
    splits_meta = {}

    for key, df, target_col, id_cols, raw_sha in [
        ("uci_default_credit_card", df350, "default_next_month", ["ID"], hashes["uci350_sha256"]),
        ("uci_south_german_credit", df573, "credit_risk", [], hashes["uci573_sha256"]),
    ]:
        y = df[target_col]
        if y.isna().any():
            raise ValueError(f"Alvo com NA inesperado em {key}")

        x_cols = [c for c in df.columns if c not in id_cols + [target_col]]
        dev_idx, hold_idx = train_test_split(
            df.index.to_numpy(),
            test_size=0.20,
            stratify=y.to_numpy(),
            random_state=SEED,
        )
        dev_sorted = sorted(int(i) for i in dev_idx)
        hold_sorted = sorted(int(i) for i in hold_idx)

        dev_file = INTERIM_DIR / f"{key}_dev.txt"
        if not dev_file.exists():
            with dev_file.open("w", encoding="utf-8", newline="\n") as out:
                out.write("".join(f"{i}\n" for i in dev_sorted))

        dev_fp = fingerprint_indices(dev_sorted)
        hold_fp = fingerprint_indices(hold_sorted)
        if sha256_file(dev_file) != dev_fp:
            raise ValueError(f"Arquivo de índices de desenvolvimento diverge em {key}")

        # Checagem estrutural no arquivo completo (sem estatísticas supervisionadas do holdout)
        splits_meta[key] = {
            "seed": SEED,
            "raw_sha256": raw_sha,
            "n_total": int(len(df)),
            "n_cols": int(df.shape[1]),
            "n_predictors": int(len(x_cols)),
            "n_dev": int(len(dev_sorted)),
            "n_holdout": int(len(hold_sorted)),
            "dev_indices_sha256": dev_fp,
            "holdout_indices_sha256": hold_fp,
            "missing_total_cells": int(df.isna().sum().sum()),
            "exact_duplicate_rows": int(df.duplicated().sum()),
            "duplicate_covariate_rows": int(df[x_cols].duplicated().sum()),
            "duplicate_covariate_plus_target": int(df[x_cols + [target_col]].duplicated().sum()),
            "id_unique": bool(df[id_cols[0]].is_unique) if id_cols else None,
            "target_counts_full": {str(k): int(v) for k, v in y.value_counts().sort_index().items()},
        }

    if SPLIT_LOCK.exists():
        saved = json.loads(SPLIT_LOCK.read_text("utf-8"))
        if saved != splits_meta:
            raise ValueError("stage02_splits.json diverge da partição recalculada.")
    else:
        SPLIT_LOCK.parent.mkdir(parents=True, exist_ok=True)
        SPLIT_LOCK.write_text(json.dumps(splits_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return splits_meta


def load_development(key: str, full_df: pd.DataFrame, splits_meta: dict) -> pd.DataFrame:
    dev_file = INTERIM_DIR / f"{key}_dev.txt"
    if sha256_file(dev_file) != splits_meta[key]["dev_indices_sha256"]:
        raise ValueError(f"Bloqueio de integridade violado para {key}.")
    idx = [int(line) for line in dev_file.read_text("utf-8").splitlines() if line.strip()]
    return full_df.iloc[idx].copy()


def build_variable_profile(df_dev: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    rows = []
    for col in cols:
        s = df_dev[col]
        q = s.quantile([0.0, 0.01, 0.25, 0.50, 0.75, 0.99, 1.0])
        iqr = q[0.75] - q[0.25]
        low_out = int((s < (q[0.25] - 1.5 * iqr)).sum()) if iqr > 0 else 0
        high_out = int((s > (q[0.75] + 1.5 * iqr)).sum()) if iqr > 0 else 0
        rows.append(
            {
                "variable": col,
                "dtype": str(s.dtype),
                "n_dev": int(len(s)),
                "missing": int(s.isna().sum()),
                "n_unique": int(s.nunique(dropna=True)),
                "min": float(q[0.0]),
                "p01": float(q[0.01]),
                "p25": float(q[0.25]),
                "median": float(q[0.50]),
                "p75": float(q[0.75]),
                "p99": float(q[0.99]),
                "max": float(q[1.0]),
                "mean": float(s.mean()),
                "std": float(s.std(ddof=1)),
                "skew": float(s.skew()),
                "n_below_zero": int((s < 0).sum()),
                "n_zero": int((s == 0).sum()),
                "iqr_low_flags": low_out,
                "iqr_high_flags": high_out,
            }
        )
    return pd.DataFrame(rows)


def audit_uci350(dev: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    predictors = [c for c in dev.columns if c not in ["ID", "default_next_month"]]
    profile = build_variable_profile(dev, predictors)

    pay_cols = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
    bill_cols = [f"BILL_AMT{i}" for i in range(1, 7)]
    pamt_cols = [f"PAY_AMT{i}" for i in range(1, 7)]

    checks = []

    def add_check(category: str, check_name: str, count: int, denom: int, detail: str):
        pct = (100.0 * count / denom) if denom > 0 else np.nan
        checks.append(
            {
                "category": category,
                "check": check_name,
                "count": int(count),
                "denominator": int(denom),
                "percent": round(float(pct), 4) if pd.notna(pct) else np.nan,
                "detail": detail,
            }
        )

    n = len(dev)
    # 1. Códigos não documentados na ficha original da UCI
    for col in pay_cols:
        n_m2 = int((dev[col] == -2).sum())
        n_0 = int((dev[col] == 0).sum())
        add_check(
            "codigos_nao_documentados",
            f"{col}_igual_-2",
            n_m2,
            n,
            "Valor -2 ausente da documentação original UCI (associado empiricamente a inatividade/saldo zerado).",
        )
        add_check(
            "codigos_nao_documentados",
            f"{col}_igual_0",
            n_0,
            n,
            "Valor 0 ausente da documentação original UCI (associado empiricamente a crédito rotativo adimplente).",
        )

    edu_undoc = int(dev["EDUCATION"].isin([0, 5, 6]).sum())
    add_check(
        "codigos_nao_documentados",
        "EDUCATION_em_0_5_6",
        edu_undoc,
        n,
        f"Contagens: 0={int((dev['EDUCATION']==0).sum())}, 5={int((dev['EDUCATION']==5).sum())}, 6={int((dev['EDUCATION']==6).sum())} (documentação UCI prevê apenas 1-4).",
    )
    mar_undoc = int((dev["MARRIAGE"] == 0).sum())
    add_check(
        "codigos_nao_documentados",
        "MARRIAGE_igual_0",
        mar_undoc,
        n,
        "Código 0 não documentado na ficha oficial UCI (prevê apenas 1-3).",
    )

    # 2. Plausibilidade financeira e consistência entre variáveis
    neg_bills_any = int((dev[bill_cols] < 0).any(axis=1).sum())
    add_check(
        "plausibilidade_financeira",
        "qualquer_BILL_AMT_negativo",
        neg_bills_any,
        n,
        "Fatura negativa (possível crédito em conta / pagamento excedente / estorno).",
    )
    neg_pay_any = int((dev[pamt_cols] < 0).any(axis=1).sum())
    add_check(
        "plausibilidade_financeira",
        "qualquer_PAY_AMT_negativo",
        neg_pay_any,
        n,
        "Pagamento negativo (esperado zero).",
    )
    lim_le_zero = int((dev["LIMIT_BAL"] <= 0).sum())
    add_check(
        "plausibilidade_financeira",
        "LIMIT_BAL_menor_ou_igual_zero",
        lim_le_zero,
        n,
        "Denominador nulo ou negativo para razão de utilização (esperado zero).",
    )

    util1 = dev["BILL_AMT1"] / dev["LIMIT_BAL"]
    add_check(
        "plausibilidade_financeira",
        "utilizacao_set2005_acima_100pct",
        int((util1 > 1.0).sum()),
        n,
        f"BILL_AMT1 > LIMIT_BAL (overlimit/juros acumulados). Máximo={util1.max():.3f}, P99={util1.quantile(0.99):.3f}.",
    )
    add_check(
        "plausibilidade_financeira",
        "utilizacao_set2005_negativa",
        int((util1 < 0.0).sum()),
        n,
        f"BILL_AMT1 < 0. Mínimo={util1.min():.3f}.",
    )

    # Consistência entre PAY_0 == -2 e BILL_AMT1 == 0
    m2_mask = dev["PAY_0"] == -2
    m2_bill_pos = int((dev.loc[m2_mask, "BILL_AMT1"] > 0).sum())
    add_check(
        "consistencia_interna",
        "PAY_0_igual_-2_com_BILL_AMT1_positivo",
        m2_bill_pos,
        int(m2_mask.sum()),
        "Fatura positiva apesar de status -2 ('sem consumo'); mostra que -2 não equivale estritamente a fatura zero.",
    )
    m2_bill_zero = int((dev.loc[m2_mask, "BILL_AMT1"] == 0).sum())
    add_check(
        "consistencia_interna",
        "PAY_0_igual_-2_com_BILL_AMT1_zero",
        m2_bill_zero,
        int(m2_mask.sum()),
        "Status -2 com fatura exatamente zero em setembro/2005.",
    )

    # Consistência entre atraso declarado (PAY_0 >= 1) e pagamento anterior (PAY_AMT1)
    # Nota temporal: BILL_AMT2 (agosto) é paga em setembro (PAY_AMT1) ou BILL_AMT1 vs PAY_AMT1
    delay_mask = dev["PAY_0"] >= 1
    delay_zero_bill = int((dev.loc[delay_mask, "BILL_AMT1"] <= 0).sum())
    add_check(
        "consistencia_interna",
        "PAY_0_atraso_com_BILL_AMT1_nao_positivo",
        delay_zero_bill,
        int(delay_mask.sum()),
        "Casos com atraso >= 1 mês em set/2005 e BILL_AMT1 <= 0 (possível encargo/fechamento ou inconsistência de corte).",
    )

    # Consistência temporal dos atrasos: salto impossível de > +1 mês em meses consecutivos
    # Se PAY_k = atraso no mês t, então em t (ex: PAY_0) não deveria saltar > +1 mês em relação a PAY_2?
    # Cuidado: PAY_0 é set/2005 e PAY_2 é ago/2005 (o nome pula PAY_1, mas são meses consecutivos!).
    # Em cartões, um cliente pode ir de 0 (ou -1) para 2 se pular ciclo de faturamento ou houver regra de 30/60d,
    # mas medir saltos > 1 entre meses consecutivos quantifica a regularidade da escala.
    jumps = 0
    for cur, prev in [("PAY_0", "PAY_2"), ("PAY_2", "PAY_3"), ("PAY_3", "PAY_4"), ("PAY_4", "PAY_5"), ("PAY_5", "PAY_6")]:
        c_pos = dev[cur].clip(lower=0)
        p_pos = dev[prev].clip(lower=0)
        jumps_pair = int(((c_pos - p_pos) > 1).sum())
        jumps += jumps_pair
        add_check(
            "coerencia_temporal",
            f"salto_atraso_maior_1_{prev}_para_{cur}",
            jumps_pair,
            n,
            f"Aumento > 1 mês de atraso positivo entre meses consecutivos ({prev} -> {cur}).",
        )

    # Todas as 6 faturas e 6 pagamentos iguais a zero (clientes completamente inativos na janela)
    inactive_6m = int(((dev[bill_cols] == 0).all(axis=1) & (dev[pamt_cols] == 0).all(axis=1)).sum())
    add_check(
        "plausibilidade_financeira",
        "inativo_total_6_meses",
        inactive_6m,
        n,
        "Todas as 6 faturas e 6 pagamentos iguais a zero (sem movimentação observada na janela abr-set/2005).",
    )

    # Estatísticas das derivadas preliminares (somente desenvolvimento!)
    max_delay = dev[pay_cols].clip(lower=0).max(axis=1)
    freq_delay = (dev[pay_cols] >= 1).sum(axis=1) / 6.0
    mean_util = dev[bill_cols].mean(axis=1) / dev["LIMIT_BAL"]
    bill_sum_pos = dev[bill_cols].clip(lower=0).sum(axis=1)
    pay_sum = dev[pamt_cols].sum(axis=1)
    zero_bill_denom = int((bill_sum_pos == 0).sum())
    add_check(
        "derivadas_denominadores",
        "soma_faturas_positivas_zero",
        zero_bill_denom,
        n,
        "Denominador nulo ao calcular razão pagamento_total / fatura_total nos 6 meses.",
    )

    # Taxas de default no desenvolvimento por nível de PAY_0 (com IC Wilson)
    pay0_rates = []
    for val, grp in dev.groupby("PAY_0"):
        k = int(grp["default_next_month"].sum())
        cnt = int(len(grp))
        lo, hi = wilson_ci(k, cnt)
        pay0_rates.append(
            {
                "PAY_0": int(val),
                "n": cnt,
                "defaults": k,
                "default_rate": round(k / cnt, 4),
                "wilson_lo": round(lo, 4),
                "wilson_hi": round(hi, 4),
            }
        )

    summary = {
        "n_dev": int(n),
        "default_rate_dev": round(float(dev["default_next_month"].mean()), 6),
        "defaults_dev": int(dev["default_next_month"].sum()),
        "non_defaults_dev": int((dev["default_next_month"] == 0).sum()),
        "pay0_rates_dev": pay0_rates,
        "derived_preview_dev": {
            "util_set2005_quantiles": {k: round(float(v), 4) for k, v in util1.quantile([0.05, 0.25, 0.5, 0.75, 0.95, 0.99]).items()},
            "mean_util_6m_quantiles": {k: round(float(v), 4) for k, v in mean_util.quantile([0.05, 0.25, 0.5, 0.75, 0.95, 0.99]).items()},
            "pct_any_delay_6m": round(float((max_delay >= 1).mean() * 100.0), 2),
            "pct_severe_delay_ge2_6m": round(float((max_delay >= 2).mean() * 100.0), 2),
            "freq_delay_mean": round(float(freq_delay.mean()), 4),
        },
        "inactive_6m_default_rate_dev": round(
            float(dev.loc[(dev[bill_cols] == 0).all(axis=1) & (dev[pamt_cols] == 0).all(axis=1), "default_next_month"].mean()), 4
        )
        if inactive_6m > 0
        else None,
    }

    return profile, pd.DataFrame(checks), summary


def audit_uci573(dev: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    predictors = [c for c in dev.columns if c != "credit_risk"]
    profile = build_variable_profile(dev, predictors)

    # Domínios documentados no codetable.txt oficial de Grömping (2019)
    valid_codes = {
        "status": {1, 2, 3, 4},
        "credit_history": {0, 1, 2, 3, 4},
        "purpose": {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10},
        "savings": {1, 2, 3, 4, 5},
        "employment_duration": {1, 2, 3, 4, 5},
        "installment_rate": {1, 2, 3, 4},
        "personal_status_sex": {1, 2, 3, 4},
        "other_debtors": {1, 2, 3},
        "present_residence": {1, 2, 3, 4},
        "property": {1, 2, 3, 4},
        "other_installment_plans": {1, 2, 3},
        "housing": {1, 2, 3},
        "number_credits": {1, 2, 3, 4},
        "job": {1, 2, 3, 4},
        "people_liable": {1, 2},
        "telephone": {1, 2},
        "foreign_worker": {1, 2},
        "credit_risk": {0, 1},
    }

    checks = []
    n = len(dev)

    def add_check(category: str, check_name: str, count: int, denom: int, detail: str):
        pct = (100.0 * count / denom) if denom > 0 else np.nan
        checks.append(
            {
                "category": category,
                "check": check_name,
                "count": int(count),
                "denominator": int(denom),
                "percent": round(float(pct), 4) if pd.notna(pct) else np.nan,
                "detail": detail,
            }
        )

    out_of_codebook_total = 0
    for col, allowed in valid_codes.items():
        invalid = int((~dev[col].isin(allowed)).sum())
        out_of_codebook_total += invalid
    add_check(
        "conformidade_codetable",
        "valores_fora_do_codetable_oficial",
        out_of_codebook_total,
        n * len(valid_codes),
        "Verificação de todas as 17 variáveis codificadas + alvo contra codetable.txt de Grömping (2019).",
    )

    # Verifica purpose == 7 (education), ausente na amostra corrigida
    add_check(
        "cobertura_categorias",
        "purpose_igual_7_education",
        int((dev["purpose"] == 7).sum()),
        n,
        "Categoria 7 (education) prevista no codetable.txt com frequência zero no desenvolvimento (purpose=8 'vacation' tem 8 casos).",
    )

    # Variáveis verdadeiramente contínuas vs pré-discretizadas
    continuous_cols = ["duration", "amount", "age"]
    add_check(
        "estrutura_fuzzy",
        "variaveis_continuas_reais_de_20",
        len(continuous_cols),
        len(predictors),
        "Apenas 3/20 variáveis são contínuas (duration, amount [transformada monotonicamente] e age); 17/20 são categóricas/ordinais pré-discretizadas.",
    )

    # Plausibilidade de amount / duration (prestação mensal aproximada em DM transformado)
    add_check(
        "plausibilidade_financeira",
        "duration_menor_ou_igual_zero",
        int((dev["duration"] <= 0).sum()),
        n,
        "Prazo em meses <= 0 (esperado zero).",
    )
    add_check(
        "plausibilidade_financeira",
        "amount_menor_ou_igual_zero",
        int((dev["amount"] <= 0).sum()),
        n,
        "Montante em DM transformado <= 0 (esperado zero).",
    )
    add_check(
        "plausibilidade_financeira",
        "age_menor_18_ou_maior_100",
        int(((dev["age"] < 18) | (dev["age"] > 100)).sum()),
        n,
        f"Faixa etária observada no desenvolvimento: [{int(dev['age'].min())}, {int(dev['age'].max())}] anos.",
    )

    # Checagem da direção do risco em installment_rate (1: >=35%, 4: <20%) e status (1: sem conta, 4: >=200 DM)
    # Lembrando: credit_risk == 0 é BAD (inadimplente)!
    bad = (dev["credit_risk"] == 0).astype(int)
    status_rates = []
    for val, grp in dev.groupby("status"):
        k = int((grp["credit_risk"] == 0).sum())
        cnt = int(len(grp))
        lo, hi = wilson_ci(k, cnt)
        status_rates.append(
            {
                "status": int(val),
                "n": cnt,
                "bad_credits": k,
                "bad_rate": round(k / cnt, 4),
                "wilson_lo": round(lo, 4),
                "wilson_hi": round(hi, 4),
            }
        )

    inst_rates = []
    for val, grp in dev.groupby("installment_rate"):
        k = int((grp["credit_risk"] == 0).sum())
        cnt = int(len(grp))
        lo, hi = wilson_ci(k, cnt)
        inst_rates.append(
            {
                "installment_rate": int(val),
                "n": cnt,
                "bad_credits": k,
                "bad_rate": round(k / cnt, 4),
                "wilson_lo": round(lo, 4),
                "wilson_hi": round(hi, 4),
            }
        )

    summary = {
        "n_dev": int(n),
        "bad_rate_dev": round(float(bad.mean()), 6),
        "bad_dev": int(bad.sum()),
        "good_dev": int((dev["credit_risk"] == 1).sum()),
        "continuous_predictors": continuous_cols,
        "status_bad_rates_dev": status_rates,
        "installment_rate_bad_rates_dev": inst_rates,
        "age_range_dev": [int(dev["age"].min()), int(dev["age"].max())],
        "duration_range_dev": [int(dev["duration"].min()), int(dev["duration"].max())],
        "amount_range_dev": [int(dev["amount"].min()), int(dev["amount"].max())],
    }

    return profile, pd.DataFrame(checks), summary


def make_figures(dev350: pd.DataFrame, dev573: pd.DataFrame, sum350: dict, sum573: dict) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.25})

    # Figura 1: Auditoria empírica UCI 350 (Desenvolvimento, n=24.000)
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.0), dpi=150)

    # Painel A: PAY_0 vs taxa de inadimplência (destacando códigos -2 e 0 não documentados)
    p0 = pd.DataFrame(sum350["pay0_rates_dev"])
    p0_plot = p0[p0["n"] >= 15].copy()
    colors = ["#d95f02" if v in (-2, 0) else ("#1b9e77" if v == -1 else "#7570b3") for v in p0_plot["PAY_0"]]
    ax = axes[0, 0]
    yerr = [p0_plot["default_rate"] - p0_plot["wilson_lo"], p0_plot["wilson_hi"] - p0_plot["default_rate"]]
    ax.bar(p0_plot["PAY_0"].astype(str), p0_plot["default_rate"] * 100, color=colors, yerr=[e * 100 for e in yerr], capsize=3, alpha=0.9)
    ax.axhline(sum350["default_rate_dev"] * 100, color="black", linestyle="--", linewidth=1, label=f"Prevalência ({sum350['default_rate_dev']*100:.1f}%)")
    ax.set_title("A. Taxa de inadimplência por PAY_0 (set/2005, n≥15)")
    ax.set_xlabel("Código PAY_0 (laranja = não documentado na ficha UCI)")
    ax.set_ylabel("Inadimplência em out/2005 (%)")
    ax.legend(loc="upper left", frameon=True, fontsize=8)

    # Painel B: Distribuição da taxa de utilização derivada (BILL_AMT1 / LIMIT_BAL)
    util = (dev350["BILL_AMT1"] / dev350["LIMIT_BAL"]).clip(-0.2, 1.5)
    ax = axes[0, 1]
    ax.hist(util, bins=40, color="#2b8cbe", edgecolor="white", alpha=0.85)
    ax.axvline(0.0, color="#555555", linestyle=":", linewidth=1)
    ax.axvline(1.0, color="#cb181d", linestyle="--", linewidth=1.2, label="100% do limite")
    ax.set_title("B. Utilização derivada BILL_AMT1 / LIMIT_BAL (trunc. [-0,2; 1,5])")
    ax.set_xlabel("Razão fatura / limite de crédito")
    ax.set_ylabel("Frequência (desenvolvimento)")
    ax.legend(loc="upper right", frameon=True, fontsize=8)

    # Painel C: Frequência relativa de atrasos nos 6 meses vs taxa de inadimplência
    pay_cols = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]
    n_delays = (dev350[pay_cols] >= 1).sum(axis=1)
    agg = dev350.groupby(n_delays)["default_next_month"].agg(["count", "sum"]).reset_index()
    agg.columns = ["k_months", "n", "d"]
    cis = [wilson_ci(int(r.d), int(r.n)) for r in agg.itertuples()]
    agg["rate"] = agg["d"] / agg["n"]
    agg["lo"] = [c[0] for c in cis]
    agg["hi"] = [c[1] for c in cis]
    ax = axes[1, 0]
    ax.errorbar(
        agg["k_months"],
        agg["rate"] * 100,
        yerr=[(agg["rate"] - agg["lo"]) * 100, (agg["hi"] - agg["rate"]) * 100],
        fmt="-o",
        color="#386cb0",
        capsize=4,
    )
    ax.axhline(sum350["default_rate_dev"] * 100, color="black", linestyle="--", linewidth=1)
    ax.set_xticks(range(0, 7))
    ax.set_title("C. Meses com atraso (abr–set/2005) vs inadimplência")
    ax.set_xlabel("Número de meses com PAY_k ≥ 1 (em 6 meses)")
    ax.set_ylabel("Inadimplência em out/2005 (%)")

    # Painel D: Severidade máxima de atraso nos 6 meses vs taxa de inadimplência
    max_d = dev350[pay_cols].clip(lower=0).max(axis=1).clip(upper=4)
    agg2 = dev350.groupby(max_d)["default_next_month"].agg(["count", "sum"]).reset_index()
    agg2.columns = ["max_delay", "n", "d"]
    cis2 = [wilson_ci(int(r.d), int(r.n)) for r in agg2.itertuples()]
    agg2["rate"] = agg2["d"] / agg2["n"]
    agg2["lo"] = [c[0] for c in cis2]
    agg2["hi"] = [c[1] for c in cis2]
    ax = axes[1, 1]
    labels = ["0 (sem atraso)", "1 mês", "2 meses", "3 meses", "≥4 meses"]
    ax.bar(
        labels[: len(agg2)],
        agg2["rate"] * 100,
        yerr=[(agg2["rate"] - agg2["lo"]) * 100, (agg2["hi"] - agg2["rate"]) * 100],
        color="#6a51a3",
        capsize=4,
        alpha=0.88,
    )
    ax.axhline(sum350["default_rate_dev"] * 100, color="black", linestyle="--", linewidth=1)
    ax.set_title("D. Severidade máxima de atraso (abr–set/2005)")
    ax.set_xlabel("Maior atraso registrado nos 6 meses")
    ax.set_ylabel("Inadimplência em out/2005 (%)")

    fig.suptitle(
        "Auditoria Empírica Preliminar — UCI Default of Credit Card Clients (Desenvolvimento, n = 24.000)",
        fontsize=11,
        fontweight="bold",
    )
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(FIG_DIR / "uci350_audit_overview.png", dpi=150)
    plt.close(fig)

    # Figura 2: Auditoria empírica UCI 573 (South German Credit, desenvolvimento n=800)
    fig, axes = plt.subplots(2, 2, figsize=(11.0, 7.6), dpi=150)

    # Painel A: Estrutura dos 20 preditores (pré-discretização severa)
    ax = axes[0, 0]
    cats = ["Contínuas\nreais", "Contínua\ntransformada*", "Ordinais\npré-discretizadas", "Categóricas\nnominais/bin."]
    counts = [2, 1, 6, 11]  # duration, age (2); amount (1); savings, emp, inst, res, n_cred, people_liable (6); rest (11)
    ax.bar(cats, counts, color=["#1b9e77", "#d95f02", "#7570b3", "#666666"], alpha=0.9)
    for i, v in enumerate(counts):
        ax.text(i, v + 0.25, str(v), ha="center", fontweight="bold")
    ax.set_ylim(0, 13)
    ax.set_title("A. Composição dos 20 preditores (*amount transformada)")
    ax.set_ylabel("Número de variáveis")

    # Painel B: Distribuição de duration
    ax = axes[0, 1]
    ax.hist(dev573["duration"], bins=20, color="#2b8cbe", edgecolor="white", alpha=0.85)
    ax.set_title("B. Prazo do crédito — duration (meses)")
    ax.set_xlabel("Meses")
    ax.set_ylabel("Frequência (n = 800)")

    # Painel C: Distribuição de amount (DM transformado monotonicamente)
    ax = axes[1, 0]
    ax.hist(dev573["amount"], bins=25, color="#e6550d", edgecolor="white", alpha=0.85)
    ax.set_title("C. Montante — amount (DM; transf. monotônica desconhecida)")
    ax.set_xlabel("Valor registrado")
    ax.set_ylabel("Frequência (n = 800)")

    # Painel D: Taxa de inadimplência (kredit=0) por status de conta corrente
    sr = pd.DataFrame(sum573["status_bad_rates_dev"])
    ax = axes[1, 1]
    status_labels = ["1: Sem conta", "2: < 0 DM", "3: 0–200 DM", "4: ≥ 200 DM"]
    ax.bar(
        status_labels,
        sr["bad_rate"] * 100,
        yerr=[(sr["bad_rate"] - sr["wilson_lo"]) * 100, (sr["wilson_hi"] - sr["bad_rate"]) * 100],
        color="#31a354",
        capsize=4,
        alpha=0.88,
    )
    ax.axhline(sum573["bad_rate_dev"] * 100, color="black", linestyle="--", linewidth=1, label=f"Taxa na amostra ({sum573['bad_rate_dev']*100:.1f}%, caso-controle)")
    ax.set_title("D. Taxa de crédito ruim (kredit=0) por status (corrigido)")
    ax.set_ylabel("Crédito ruim (%)")
    ax.legend(loc="upper right", frameon=True, fontsize=8)

    fig.suptitle(
        "Auditoria Empírica Preliminar — South German Credit UCI 573 (Desenvolvimento, n = 800)",
        fontsize=11,
        fontweight="bold",
    )
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(FIG_DIR / "uci573_audit_overview.png", dpi=150)
    plt.close(fig)


def run_audit() -> dict:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df350, df573, hashes = verify_and_load_raw()
    splits_meta = freeze_splits(df350, df573, hashes)

    dev350 = load_development("uci_default_credit_card", df350, splits_meta)
    dev573 = load_development("uci_south_german_credit", df573, splits_meta)

    prof350, chk350, sum350 = audit_uci350(dev350)
    prof573, chk573, sum573 = audit_uci573(dev573)

    prof350.to_csv(OUT_DIR / "uci350_profile.csv", index=False)
    chk350.to_csv(OUT_DIR / "uci350_consistency_checks.csv", index=False)
    prof573.to_csv(OUT_DIR / "uci573_profile.csv", index=False)
    chk573.to_csv(OUT_DIR / "uci573_consistency_checks.csv", index=False)

    make_figures(dev350, dev573, sum350, sum573)

    audit_report = {
        "stage": "02",
        "seed": SEED,
        "splits": splits_meta,
        "uci_default_credit_card_dev": sum350,
        "uci_south_german_credit_dev": sum573,
    }
    (OUT_DIR / "audit_summary.json").write_text(
        json.dumps(audit_report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(audit_report, indent=2, ensure_ascii=False))
    return audit_report


if __name__ == "__main__":
    run_audit()
