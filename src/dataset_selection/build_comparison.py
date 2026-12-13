"""Construção reprodutível da matriz comparativa, análise de sensibilidade multicritério
e catálogo estruturado de variáveis candidatas à representação fuzzy (Etapa 2).

Nota metodológica:
As pontuações (escala 0-5) são avaliações qualitativo-estruturadas explícitas e revisáveis,
ancoradas em rubricas documentadas em docs/DATASET_COMPARISON_MATRIX.md. A análise de
sensibilidade sob cinco perfis de pesos demonstra o quanto o ordenamento depende das prioridades
adotadas, evitando apresentar pesos arbitrários como verdades objetivas.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT_DIR = Path("results/dataset_selection")
FIG_DIR = OUT_DIR / "figures"

CRITERIA = [
    "semantic_quality",
    "authenticity_provenance",
    "empirical_consistency",
    "target_clarity",
    "temporal_availability",
    "fuzzy_candidates_count",
    "derived_features_potential",
    "statistical_quality",
    "benchmarks_availability",
    "reproducibility",
    "scientific_contribution_potential",
    "computational_viability",
    "usage_rights",
    "external_validation_potential",
]

# Perfis de peso (cada perfil soma exatamente 1.0)
WEIGHT_PROFILES = {
    "P1_equilibrado": {c: 1.0 / len(CRITERIA) for c in CRITERIA},
    "P2_prioridade_fuzzy_semantica": {
        "semantic_quality": 0.15,
        "authenticity_provenance": 0.06,
        "empirical_consistency": 0.07,
        "target_clarity": 0.10,
        "temporal_availability": 0.09,
        "fuzzy_candidates_count": 0.15,
        "derived_features_potential": 0.12,
        "statistical_quality": 0.06,
        "benchmarks_availability": 0.04,
        "reproducibility": 0.05,
        "scientific_contribution_potential": 0.05,
        "computational_viability": 0.02,
        "usage_rights": 0.02,
        "external_validation_potential": 0.02,
    },
    "P3_rigor_aberto_reprodutivel": {
        "semantic_quality": 0.08,
        "authenticity_provenance": 0.12,
        "empirical_consistency": 0.10,
        "target_clarity": 0.10,
        "temporal_availability": 0.08,
        "fuzzy_candidates_count": 0.07,
        "derived_features_potential": 0.06,
        "statistical_quality": 0.06,
        "benchmarks_availability": 0.05,
        "reproducibility": 0.10,
        "scientific_contribution_potential": 0.04,
        "computational_viability": 0.05,
        "usage_rights": 0.07,
        "external_validation_potential": 0.02,
    },
    "P4_estatistica_escala_temporal": {
        "semantic_quality": 0.07,
        "authenticity_provenance": 0.08,
        "empirical_consistency": 0.08,
        "target_clarity": 0.09,
        "temporal_availability": 0.13,
        "fuzzy_candidates_count": 0.07,
        "derived_features_potential": 0.07,
        "statistical_quality": 0.14,
        "benchmarks_availability": 0.06,
        "reproducibility": 0.05,
        "scientific_contribution_potential": 0.04,
        "computational_viability": 0.03,
        "usage_rights": 0.03,
        "external_validation_potential": 0.06,
    },
    "P5_merito_cientifico_sem_barreira_acesso": {
        "semantic_quality": 0.13,
        "authenticity_provenance": 0.10,
        "empirical_consistency": 0.09,
        "target_clarity": 0.11,
        "temporal_availability": 0.10,
        "fuzzy_candidates_count": 0.13,
        "derived_features_potential": 0.10,
        "statistical_quality": 0.09,
        "benchmarks_availability": 0.05,
        "reproducibility": 0.03,
        "scientific_contribution_potential": 0.05,
        "computational_viability": 0.00,
        "usage_rights": 0.00,
        "external_validation_potential": 0.02,
    },
}

DATASETS = [
    {
        "dataset_id": "uci_default_credit_card",
        "name": "Default of Credit Card Clients (UCI 350)",
        "domain_type": "Cartão de crédito PF (Taiwan, 2005)",
        "n_obs": "30.000",
        "n_features": "23",
        "access_status": "Aberto direto (UCI, CC BY 4.0) — Auditada empiricamente",
        "gate_E1_semantics": "Aprovado",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Aprovado (com ressalva em códigos -2/0)",
        "gate_E5_access_storage": "Aprovado",
        "overall_gate": "Aprovado (Finalista Auditada)",
        "semantic_quality": 4.0,
        "authenticity_provenance": 4.5,
        "empirical_consistency": 3.5,
        "target_clarity": 4.5,
        "temporal_availability": 4.5,
        "fuzzy_candidates_count": 4.0,
        "derived_features_potential": 4.5,
        "statistical_quality": 4.5,
        "benchmarks_availability": 5.0,
        "reproducibility": 5.0,
        "scientific_contribution_potential": 4.5,
        "computational_viability": 5.0,
        "usage_rights": 5.0,
        "external_validation_potential": 3.5,
    },
    {
        "dataset_id": "fico_heloc",
        "name": "FICO HELOC (xML Challenge 2018)",
        "domain_type": "Linha de crédito imobiliário PF (EUA)",
        "n_obs": "10.459",
        "n_features": "23",
        "access_status": "Impedido (Portal FICO 301; DUA original sem redistribuição aberta)",
        "gate_E1_semantics": "Aprovado",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Aprovado",
        "gate_E5_access_storage": "Barreira de acesso (DUA/portal desativado)",
        "overall_gate": "Finalista Condicional (Barreira de Acesso)",
        "semantic_quality": 5.0,
        "authenticity_provenance": 4.5,
        "empirical_consistency": 4.0,
        "target_clarity": 5.0,
        "temporal_availability": 4.5,
        "fuzzy_candidates_count": 5.0,
        "derived_features_potential": 4.0,
        "statistical_quality": 4.0,
        "benchmarks_availability": 5.0,
        "reproducibility": 3.0,
        "scientific_contribution_potential": 5.0,
        "computational_viability": 5.0,
        "usage_rights": 1.5,
        "external_validation_potential": 3.5,
    },
    {
        "dataset_id": "home_credit_default_risk",
        "name": "Home Credit Default Risk (Kaggle 2018)",
        "domain_type": "Crédito varejo / consumo PF (múltiplas tabelas)",
        "n_obs": "307.511 (treino) + 6 tabelas",
        "n_features": "121 (principal) / 215 total",
        "access_status": "Impedido (Requer login/regras Kaggle; ~2,6 GB descomprimido)",
        "gate_E1_semantics": "Aprovado (com scores EXT_SOURCE opacos)",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Ressalva (X dias / Y parcelas ocultos)",
        "gate_E5_access_storage": "Barreira de acesso e armazenamento",
        "overall_gate": "Candidata Condicional (Acesso/Escala/Alvo X-Y)",
        "semantic_quality": 4.0,
        "authenticity_provenance": 4.5,
        "empirical_consistency": 3.5,
        "target_clarity": 3.0,
        "temporal_availability": 4.0,
        "fuzzy_candidates_count": 4.5,
        "derived_features_potential": 5.0,
        "statistical_quality": 4.5,
        "benchmarks_availability": 5.0,
        "reproducibility": 3.0,
        "scientific_contribution_potential": 4.5,
        "computational_viability": 2.0,
        "usage_rights": 2.0,
        "external_validation_potential": 4.0,
    },
    {
        "dataset_id": "lending_club",
        "name": "Lending Club Loan Data (2007–2020)",
        "domain_type": "Empréstimo P2P PF (EUA)",
        "n_obs": "~2,2–2,9 milhões (total)",
        "n_features": "~140–150 (muitas pós-concessão)",
        "access_status": "Portal oficial encerrado (2020); espelhos Kaggle/Zenodo (~1,6 GB)",
        "gate_E1_semantics": "Aprovado",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado (com espelhos terceiros)",
        "gate_E4_target_temporal": "Ressalva forte (vazamento pós-concessão e censura)",
        "gate_E5_access_storage": "Barreira de fonte oficial e tamanho",
        "overall_gate": "Candidata Condicional (Vazamento/Escala/Fonte)",
        "semantic_quality": 4.5,
        "authenticity_provenance": 3.5,
        "empirical_consistency": 3.5,
        "target_clarity": 3.5,
        "temporal_availability": 3.5,
        "fuzzy_candidates_count": 4.5,
        "derived_features_potential": 4.5,
        "statistical_quality": 4.5,
        "benchmarks_availability": 5.0,
        "reproducibility": 2.5,
        "scientific_contribution_potential": 4.0,
        "computational_viability": 2.0,
        "usage_rights": 2.5,
        "external_validation_potential": 5.0,
    },
    {
        "dataset_id": "uci_south_german_credit",
        "name": "South German Credit (UCI 573)",
        "domain_type": "Crédito bancário varejo (Alemanha, 1973–1975)",
        "n_obs": "1.000",
        "n_features": "20",
        "access_status": "Aberto direto (UCI, CC BY 4.0) — Auditada empiricamente",
        "gate_E1_semantics": "Aprovado (corrigida por Grömping 2019)",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Ressalva (sem horizonte explícito; caso-controle)",
        "gate_E5_access_storage": "Aprovado",
        "overall_gate": "Aprovado com Restrições (Complementar Histórica)",
        "semantic_quality": 3.5,
        "authenticity_provenance": 5.0,
        "empirical_consistency": 4.5,
        "target_clarity": 3.0,
        "temporal_availability": 3.5,
        "fuzzy_candidates_count": 1.5,
        "derived_features_potential": 1.5,
        "statistical_quality": 2.0,
        "benchmarks_availability": 5.0,
        "reproducibility": 5.0,
        "scientific_contribution_potential": 2.5,
        "computational_viability": 5.0,
        "usage_rights": 5.0,
        "external_validation_potential": 2.0,
    },
    {
        "dataset_id": "freddie_mac_sflld",
        "name": "Freddie Mac Single-Family Loan-Level (SFLLD)",
        "domain_type": "Hipotecas residenciais PF (EUA, 1999–presente)",
        "n_obs": "~56 milhões (amostras 50k/ano)",
        "n_features": "~32 originação + ~32 mensais",
        "access_status": "Impedido (Exige cadastro + aceite de termos Freddie Mac)",
        "gate_E1_semantics": "Aprovado",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Aprovado",
        "gate_E5_access_storage": "Barreira de cadastro/termos e escala",
        "overall_gate": "Candidata Condicional (Cadastro/Escala)",
        "semantic_quality": 4.5,
        "authenticity_provenance": 5.0,
        "empirical_consistency": 4.5,
        "target_clarity": 5.0,
        "temporal_availability": 5.0,
        "fuzzy_candidates_count": 3.5,
        "derived_features_potential": 4.0,
        "statistical_quality": 5.0,
        "benchmarks_availability": 4.0,
        "reproducibility": 3.0,
        "scientific_contribution_potential": 4.5,
        "computational_viability": 2.0,
        "usage_rights": 2.0,
        "external_validation_potential": 5.0,
    },
    {
        "dataset_id": "bondora_p2p",
        "name": "Bondora Peer-to-Peer Lending (Europa)",
        "domain_type": "Empréstimo P2P PF (Estônia/Finlândia/Espanha)",
        "n_obs": "~200k–350k (depende do corte)",
        "n_features": "112+",
        "access_status": "Impedido (Endpoint oficial retorna HTTP 403 Forbidden)",
        "gate_E1_semantics": "Aprovado",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado (versão oficial descontinuada)",
        "gate_E4_target_temporal": "Ressalva (censura e campos pós-concessão)",
        "gate_E5_access_storage": "Barreira de acesso (HTTP 403)",
        "overall_gate": "Candidata Condicional (Acesso/Censura)",
        "semantic_quality": 4.0,
        "authenticity_provenance": 3.5,
        "empirical_consistency": 3.0,
        "target_clarity": 3.5,
        "temporal_availability": 3.5,
        "fuzzy_candidates_count": 4.0,
        "derived_features_potential": 4.0,
        "statistical_quality": 4.0,
        "benchmarks_availability": 3.5,
        "reproducibility": 2.5,
        "scientific_contribution_potential": 3.5,
        "computational_viability": 3.0,
        "usage_rights": 2.0,
        "external_validation_potential": 4.0,
    },
    {
        "dataset_id": "give_me_some_credit",
        "name": "Give Me Some Credit (Kaggle 2011)",
        "domain_type": "Crédito ao consumidor PF (EUA)",
        "n_obs": "150.000",
        "n_features": "10",
        "access_status": "Impedido (Requer login/regras Kaggle)",
        "gate_E1_semantics": "Aprovado",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Ressalva (instituição não identificada)",
        "gate_E4_target_temporal": "Aprovado (90+ dias em 2 anos)",
        "gate_E5_access_storage": "Barreira de acesso (Kaggle)",
        "overall_gate": "Candidata Secundária (Anomalias/Acesso)",
        "semantic_quality": 3.5,
        "authenticity_provenance": 2.5,
        "empirical_consistency": 2.0,
        "target_clarity": 4.5,
        "temporal_availability": 4.0,
        "fuzzy_candidates_count": 3.5,
        "derived_features_potential": 2.5,
        "statistical_quality": 3.5,
        "benchmarks_availability": 4.5,
        "reproducibility": 3.0,
        "scientific_contribution_potential": 3.0,
        "computational_viability": 4.5,
        "usage_rights": 2.0,
        "external_validation_potential": 2.5,
    },
    {
        "dataset_id": "sba_national",
        "name": "SBA National Loan Dataset (Li et al., 2018)",
        "domain_type": "Empréstimos garantidos PJ (EUA, 1987–2014)",
        "n_obs": "899.164",
        "n_features": "27",
        "access_status": "Suplemento JSE (43 MB ZIP, Taylor & Francis)",
        "gate_E1_semantics": "Aprovado (domínio PJ, não PF)",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Ressalva (possível vazamento em Term e falta de histórico)",
        "gate_E5_access_storage": "Aprovado (com atenção ao tamanho descomp.)",
        "overall_gate": "Descartada para Núcleo PF (Domínio PJ / Sem Histórico)",
        "semantic_quality": 3.5,
        "authenticity_provenance": 5.0,
        "empirical_consistency": 3.5,
        "target_clarity": 4.0,
        "temporal_availability": 3.0,
        "fuzzy_candidates_count": 2.0,
        "derived_features_potential": 2.5,
        "statistical_quality": 4.5,
        "benchmarks_availability": 3.5,
        "reproducibility": 4.5,
        "scientific_contribution_potential": 3.0,
        "computational_viability": 3.5,
        "usage_rights": 4.5,
        "external_validation_potential": 4.5,
    },
    {
        "dataset_id": "nubank_2018",
        "name": "Nubank Data Challenge 2018 (Referência Etapa 1)",
        "domain_type": "Aquisição de cartão de crédito (sintética/espelho)",
        "n_obs": "45.000 (41.741 rotulados)",
        "n_features": "40",
        "access_status": "Local verificada (espelho GitHub sem licença institucional)",
        "gate_E1_semantics": "Reprovado parcialmente (scores opacos, sem unidades)",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Reprovado (dados artificiais, gerador desconhecido)",
        "gate_E4_target_temporal": "Reprovado (sem horizonte, credit_limit duvidoso)",
        "gate_E5_access_storage": "Ressalva (sem licença confirmada)",
        "overall_gate": "Reprovada como Base Principal (Papel Metodológico/Auditoria)",
        "semantic_quality": 1.5,
        "authenticity_provenance": 1.0,
        "empirical_consistency": 1.0,
        "target_clarity": 1.0,
        "temporal_availability": 1.5,
        "fuzzy_candidates_count": 1.5,
        "derived_features_potential": 1.0,
        "statistical_quality": 3.0,
        "benchmarks_availability": 1.5,
        "reproducibility": 3.5,
        "scientific_contribution_potential": 2.0,
        "computational_viability": 4.5,
        "usage_rights": 1.0,
        "external_validation_potential": 1.0,
    },
    {
        "dataset_id": "credit_risk_kaggle_laotse",
        "name": "Credit Risk Dataset (Kaggle — Lao Tse)",
        "domain_type": "Crédito pessoal simulado",
        "n_obs": "32.581",
        "n_features": "11",
        "access_status": "Kaggle (simulação sem documentação geradora)",
        "gate_E1_semantics": "Aprovado nominalmente (sem validação real)",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Reprovado (explicitamente simulado, gerador oculto)",
        "gate_E4_target_temporal": "Reprovado (sem horizonte nem período)",
        "gate_E5_access_storage": "Barreira Kaggle",
        "overall_gate": "Eliminada (Sintética sem Procedência Científica)",
        "semantic_quality": 2.5,
        "authenticity_provenance": 0.5,
        "empirical_consistency": 2.0,
        "target_clarity": 1.0,
        "temporal_availability": 1.5,
        "fuzzy_candidates_count": 3.0,
        "derived_features_potential": 2.5,
        "statistical_quality": 3.0,
        "benchmarks_availability": 1.5,
        "reproducibility": 2.5,
        "scientific_contribution_potential": 1.0,
        "computational_viability": 4.5,
        "usage_rights": 2.0,
        "external_validation_potential": 0.5,
    },
    {
        "dataset_id": "pakdd_2010_brazil",
        "name": "PAKDD 2010 Credit Scoring (Brasil / Neurotech)",
        "domain_type": "Cartão private-label varejo (Brasil)",
        "n_obs": "50.000 (modelagem)",
        "n_features": "52–54",
        "access_status": "Portal oficial extinto; espelhos GitHub de terceiros",
        "gate_E1_semantics": "Reprovado (variáveis parcialmente anonimizadas/opacas)",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Ressalva (fonte original fora do ar)",
        "gate_E4_target_temporal": "Ressalva (definição de corte dependente de espelhos)",
        "gate_E5_access_storage": "Reprovado (sem repositório oficial ativo/licença)",
        "overall_gate": "Eliminada (Opacidade Semântica e Fonte Extinta)",
        "semantic_quality": 1.5,
        "authenticity_provenance": 2.5,
        "empirical_consistency": 2.0,
        "target_clarity": 2.5,
        "temporal_availability": 2.5,
        "fuzzy_candidates_count": 1.5,
        "derived_features_potential": 1.0,
        "statistical_quality": 3.5,
        "benchmarks_availability": 3.0,
        "reproducibility": 1.5,
        "scientific_contribution_potential": 2.0,
        "computational_viability": 4.5,
        "usage_rights": 1.0,
        "external_validation_potential": 2.0,
    },
    {
        "dataset_id": "uci_australian_credit",
        "name": "Statlog Australian Credit Approval (UCI 143)",
        "domain_type": "Aprovação de cartão de crédito (anonimizada)",
        "n_obs": "690",
        "n_features": "14",
        "access_status": "Aberto direto (UCI, CC BY 4.0)",
        "gate_E1_semantics": "Reprovado (100% anonimizada: A1..A14)",
        "gate_E2_microdata": "Aprovado",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Reprovado (aprovação, não inadimplência com horizonte)",
        "gate_E5_access_storage": "Aprovado",
        "overall_gate": "Eliminada (Zero Semântica Financeira)",
        "semantic_quality": 0.0,
        "authenticity_provenance": 4.0,
        "empirical_consistency": 3.5,
        "target_clarity": 1.5,
        "temporal_availability": 1.5,
        "fuzzy_candidates_count": 0.0,
        "derived_features_potential": 0.0,
        "statistical_quality": 1.5,
        "benchmarks_availability": 5.0,
        "reproducibility": 5.0,
        "scientific_contribution_potential": 0.5,
        "computational_viability": 5.0,
        "usage_rights": 5.0,
        "external_validation_potential": 0.5,
    },
    {
        "dataset_id": "bcb_scr_data",
        "name": "Banco Central do Brasil — SCR.data (Dados Abertos)",
        "domain_type": "Estatísticas macro-agregadas SFN (Brasil)",
        "n_obs": "Séries agregadas mensais",
        "n_features": "Dimensões UF/modalidade/faixa",
        "access_status": "Aberto oficial (Dados Abertos BCB)",
        "gate_E1_semantics": "Aprovado (macro)",
        "gate_E2_microdata": "Reprovado (agregado por sigilo bancário LC 105/2001)",
        "gate_E3_authenticity": "Aprovado",
        "gate_E4_target_temporal": "Reprovado para classificação individual",
        "gate_E5_access_storage": "Aprovado",
        "overall_gate": "Eliminada (Não é Microdado de Tomador)",
        "semantic_quality": 4.0,
        "authenticity_provenance": 5.0,
        "empirical_consistency": 4.5,
        "target_clarity": 1.0,
        "temporal_availability": 4.0,
        "fuzzy_candidates_count": 0.0,
        "derived_features_potential": 0.5,
        "statistical_quality": 1.0,
        "benchmarks_availability": 1.0,
        "reproducibility": 5.0,
        "scientific_contribution_potential": 1.0,
        "computational_viability": 4.5,
        "usage_rights": 5.0,
        "external_validation_potential": 0.5,
    },
]

# Catálogo de variáveis candidatas promissoras (originais e derivadas) nas principais bases
VARIABLE_CANDIDATES = [
    # --- UCI 350: Default of Credit Card Clients ---
    ("uci_default_credit_card", "LIMIT_BAL", "original", "Limite de crédito concedido (NT$)", "Limite baixo / moderado / elevado", "Sim", "Sim", "Sim", "Sim", "Moderado (comparar log/spline)", "Sim (log/spline)", "Quantis ou faixas bancárias em NT$", "Sim (com utilização e atraso)", "Sim (estático na janela)", "Baixo (proxy indireto de renda)", "B"),
    ("uci_default_credit_card", "PAY_0..PAY_6", "original", "Status mensal de pagamento abr–set/2005", "Adimplente / atraso leve / severo", "Sim (para >=1; atenção -2 e 0)", "Parcial (inteiros discretos)", "Sim (após separar -2/0)", "Sim (muito forte)", "Moderado em nível bruto; alto em agregados", "Indicadores/ordinais", "Escala de meses de atraso (1, 2, >=3)", "Sim (regras centrais de inadimplência)", "Sim (abr–set antes de out/2005)", "Baixo", "B/D"),
    ("uci_default_credit_card", "util_recent = BILL_AMT1 / LIMIT_BAL", "derivada", "Taxa de utilização recente do limite (set/2005)", "Utilização baixa / moderada / elevada / excedida", "Sim (muito forte)", "Sim (fronteiras ~30%, ~70%, ~100%)", "Sim", "Sim (comprometimento rotativo)", "Alto (ombro saturante >100%)", "Spline/truncagem", "Referências de bureau (30%, 70%, 100%) + quantis treino", "Sim (Utilização alta AND Atraso recente)", "Sim (mesma moeda NT$, set/2005)", "Baixo", "A"),
    ("uci_default_credit_card", "util_mean_6m = mean(BILL_AMT1..6) / LIMIT_BAL", "derivada", "Utilização média do limite nos 6 meses", "Endividamento rotativo baixo / moderado / crônico", "Sim", "Sim", "Sim", "Sim", "Alto (estabiliza ruído mensal)", "Média + spline", "Âncoras de utilização 0–100%+", "Sim (com tendência e recorrência)", "Sim (mesma moeda NT$, abr–set)", "Baixo", "A"),
    ("uci_default_credit_card", "pay_to_bill_6m = sum(PAY_AMT1..6) / sum(max(BILL_AMT,0))", "derivada", "Proporção acumulada paga sobre faturas positivas", "Cobertura de pagamento baixa / parcial / plena", "Sim", "Sim (mínimo vs parcial vs integral)", "Sim", "Sim (capacidade de amortização)", "Alto (ombros em 0 e 1)", "Razão truncada + indicador de zero", "Pagamento mínimo (~10%) vs total (100%)", "Sim (Cobertura baixa AND Utilização alta)", "Sim (atenção a 3,26% denom=0)", "Baixo", "A"),
    ("uci_default_credit_card", "delay_freq_6m = count(PAY_k >= 1) / 6", "derivada", "Frequência relativa de atrasos em 6 meses", "Sem atraso / atraso ocasional / recorrente", "Sim", "Sim (1/6 vs 3/6 vs 6/6)", "Sim", "Sim (reincidência)", "Alto", "Contagem discreta", "Âncoras naturais em {0, 1/6, ..., 1}", "Sim (Recorrência alta AND Severidade alta)", "Sim (abr–set/2005)", "Baixo", "A"),
    ("uci_default_credit_card", "delay_max_severity = max(max(PAY_k, 0))", "derivada", "Severidade máxima de atraso nos 6 meses", "Atraso ausente / leve / grave", "Sim", "Sim (1m vs 2m vs >=3m)", "Sim", "Sim (69% default em >=2m)", "Alto", "Ordinal truncada", "Limiares regulatórios (30d/60d/90d)", "Sim (regra núcleo)", "Sim (abr–set/2005)", "Baixo", "A"),
    ("uci_default_credit_card", "months_since_last_delay", "derivada", "Meses transcorridos desde o último atraso na janela", "Atraso muito recente / intermediário / antigo", "Sim", "Sim (recência gradual)", "Sim", "Sim (deterioração vs recuperação)", "Alto (com indicador 'sem atraso')", "Indicador + tempo", "Recência 0–5 meses + classe sem atraso", "Sim (Atraso recente AND Utilização alta)", "Sim (abr–set/2005)", "Baixo", "A"),
    ("uci_default_credit_card", "util_trend_6m = (BILL_AMT1 - BILL_AMT6) / LIMIT_BAL", "derivada", "Evolução da utilização do crédito em 6 meses", "Endividamento em queda / estável / crescente", "Sim", "Sim (transição em torno de 0)", "Sim", "Sim (trajetória de dívida)", "Alto", "Diferença linear / slope", "Simétrica em torno de 0 + quantis treino", "Sim (Utilização alta AND Tendência crescente)", "Sim (mesma moeda NT$)", "Baixo", "A"),
    ("uci_default_credit_card", "util_volatility_6m = std(BILL_AMT1..6) / LIMIT_BAL", "derivada", "Variabilidade relativa da fatura nos 6 meses", "Comportamento estável / moderado / volátil", "Sim", "Sim", "Sim", "Sim (instabilidade financeira)", "Moderado", "Desvio padrão / log1p", "Quantis de treino", "Sim (com nível médio de utilização)", "Sim (abr–set/2005)", "Baixo", "B"),
    ("uci_default_credit_card", "AGE", "original", "Idade do titular (anos)", "Jovem / adulto / maduro", "Sim", "Sim", "Sim", "Fraco/indireto", "Baixo", "Spline", "Não recomendado no núcleo por ética", "Evitar no núcleo", "Sim", "Alto (atributo protegido)", "E/D"),
    # --- FICO HELOC ---
    ("fico_heloc", "NetFractionRevolvingBurden", "original", "Razão saldo rotativo / limite de crédito (%)", "Utilização rotativa baixa / moderada / elevada", "Sim (muito forte)", "Sim", "Sim", "Sim (clássico de risco)", "Alto", "Spline", "Âncoras de bureau (30%, 70%, 100%) + códigos -7/-8/-9 separados", "Sim (com histórico e atrasos)", "Sim (bureau na aplicação)", "Baixo", "A"),
    ("fico_heloc", "NetFractionInstallBurden", "original", "Saldo parcelado / valor original do empréstimo (%)", "Saldo restante baixo / médio / elevado", "Sim", "Sim", "Sim", "Sim (amortização)", "Alto", "Spline", "Âncoras 0–100% + sentinelas separadas", "Sim", "Sim (bureau na aplicação)", "Baixo", "A"),
    ("fico_heloc", "MSinceOldestTradeOpen", "original", "Meses desde a abertura da linha mais antiga", "Histórico curto / intermediário / longo", "Sim", "Sim", "Sim", "Sim (maturidade de crédito)", "Alto", "Log/spline", "Âncoras de maturidade (24m, 60m, 120m+)", "Sim (Histórico curto AND Utilização alta)", "Sim", "Moderado (correlação com idade)", "A"),
    ("fico_heloc", "AverageMInFile", "original", "Idade média das linhas de crédito (meses)", "Relacionamento recente / estabelecido / maduro", "Sim", "Sim", "Sim", "Sim (estabilidade)", "Alto", "Log/spline", "Quantis/domínio + sentinelas", "Sim", "Sim", "Moderado (correlação com idade)", "A"),
    ("fico_heloc", "PercentTradesNeverDelq", "original", "Percentual de linhas nunca inadimplentes (%)", "Histórico irregular / misto / impecável", "Sim (muito forte)", "Sim (ex: 85–100%)", "Sim", "Sim", "Alto (ombro assimétrico perto de 100%)", "Spline/truncagem", "Âncoras de adimplência (80%, 95%, 100%)", "Sim (regra núcleo)", "Sim", "Baixo", "A"),
    ("fico_heloc", "MSinceMostRecentDelq", "original", "Meses desde a inadimplência mais recente", "Atraso recente / intermediário / antigo", "Sim", "Sim", "Sim", "Sim (recência de risco)", "Alto (separar -7 sem atraso)", "Indicador + tempo", "Limiares 6m, 12m, 24m + sentinela -7", "Sim", "Sim", "Baixo", "A"),
    ("fico_heloc", "NumInqLast6M / NumInqLast6Mexcl7days", "original", "Consultas de crédito nos últimos 6 meses", "Baixa / moderada / intensa busca de crédito", "Sim", "Sim (0 vs 1–2 vs >=4)", "Sim", "Sim (fome de crédito)", "Moderado/Alto", "Contagem/log1p", "Âncoras discretas (0, 2, 5+)", "Sim (Consultas altas AND Utilização alta)", "Sim", "Baixo", "A"),
    ("fico_heloc", "ExternalRiskEstimate", "original", "Score externo consolidado de bureau", "Score baixo / médio / alto", "Moderado (escala opaca)", "Sim", "Sim", "Forte (mas opaco)", "Baixo (substituiria interpretabilidade)", "Contínua direta", "Sem fórmula aberta — isolar em sensibilidade", "Evitar no núcleo interpretável", "Sim", "Baixo/opacidade", "D/B"),
    # --- South German Credit (UCI 573) ---
    ("uci_south_german_credit", "duration", "original", "Prazo do empréstimo (meses)", "Prazo curto / médio / longo", "Sim", "Sim", "Sim", "Sim (exposição temporal)", "Moderado/Alto", "Contínua/spline", "Âncoras de prazo (12m, 24m, 48m)", "Sim (com montante e status)", "Sim (concessão)", "Baixo", "A"),
    ("uci_south_german_credit", "amount", "original", "Montante em DM (transformação monotônica)", "Valor baixo / médio / elevado (relativo)", "Parcial (escala DM transformada)", "Sim", "Sim", "Sim (exposição)", "Moderado (sem escala monetária real)", "Log/spline", "Apenas quantis relativos (transformação desconhecida)", "Sim (com duration)", "Sim", "Baixo", "B"),
    ("uci_south_german_credit", "status / savings / installment_rate", "original", "Faixas pré-discretizadas (4–5 níveis)", "Saldo/poupança/prestação baixos vs altos", "Sim (mas já discretizadas)", "Perdida pela pré-discretização", "Sim", "Sim", "Baixo (não há valores contínuos brutos)", "Indicadores ordinais", "Sem suporte contínuo original", "Limitado (regras crisp equivalentes)", "Sim", "Baixo", "D"),
    # --- Home Credit Default Risk ---
    ("home_credit_default_risk", "annuity_to_income = AMT_ANNUITY / AMT_INCOME_TOTAL", "derivada", "Razão prestação / renda total", "Comprometimento baixo / moderado / excessivo", "Sim (muito forte)", "Sim (30% / 50%)", "Sim", "Sim (capacidade de pagamento)", "Alto", "Razão/spline", "Regras prudenciais de comprometimento de renda", "Sim (com histórico bureau)", "Sim (aplicação; confirmar periodicidade anual)", "Moderado (proxy renda)", "A"),
    ("home_credit_default_risk", "credit_to_income = AMT_CREDIT / AMT_INCOME_TOTAL", "derivada", "Razão empréstimo / renda", "Alavancagem baixa / moderada / elevada", "Sim", "Sim", "Sim", "Sim (endividamento)", "Alto", "Log-razão/spline", "Múltiplos de renda", "Sim", "Sim (aplicação)", "Moderado", "A"),
    ("home_credit_default_risk", "DAYS_EMPLOYED (saneado de 365243)", "original", "Tempo no emprego atual", "Emprego recente / estável / consolidado", "Sim", "Sim", "Sim", "Sim (estabilidade de renda)", "Alto (após isolar sentinela 365243)", "Log/spline + flag", "Âncoras 1 ano, 3 anos, 7 anos", "Sim (com comprometimento)", "Sim (negativo = dias passados)", "Moderado", "A"),
    # --- Lending Club ---
    ("lending_club", "dti", "original", "Debt-to-Income ratio (%)", "Endividamento baixo / moderado / excessivo", "Sim (muito forte)", "Sim", "Sim", "Sim", "Alto", "Spline", "Referências prudenciais (20%, 36%, 43%+)", "Sim (DTI alto AND RevolUtil alta)", "Sim (aplicação)", "Baixo", "A"),
    ("lending_club", "revol_util", "original", "Taxa de utilização rotativa (%)", "Utilização baixa / moderada / elevada", "Sim", "Sim", "Sim", "Sim", "Alto", "Spline", "Referências bureau (30%, 70%, 100%)", "Sim", "Sim (aplicação)", "Baixo", "A"),
    ("lending_club", "installment_to_monthly_inc = installment / (annual_inc / 12)", "derivada", "Razão prestação mensal / renda mensal", "Comprometimento baixo / moderado / alto", "Sim", "Sim", "Sim", "Sim", "Alto", "Razão/spline", "Limiares prudenciais de prestação/renda", "Sim", "Sim (aplicação; checar annual_inc > 0)", "Moderado", "A"),
    # --- Nubank 2018 (Referência Etapa 1) ---
    ("nubank_2018", "income", "original", "Estimativa de renda de provedor (unidade/período desconhecidos)", "Renda relativamente baixa / alta", "Parcial (sem moeda/período)", "Sim", "Sim", "Fraco (AUC 0,546)", "Baixo/Moderado", "Log/spline", "Apenas quantis relativos", "Muito limitado (poucas variáveis sólidas)", "Presumida (a verificar)", "Moderado", "A/C (Etapa 1)"),
    ("nubank_2018", "n_accounts", "original", "Quantidade de contas (quase idêntica a n_issues)", "Poucas / muitas contas", "Parcial (sem saldo/atividade)", "Sim", "Sim", "Muito fraco (AUC 0,510)", "Baixo", "Contagem/spline", "Quantis relativos", "Muito limitado", "Presumida (a verificar)", "Baixo", "A (Etapa 1)"),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    # Validar soma dos pesos == 1.0
    for pname, wmap in WEIGHT_PROFILES.items():
        s = sum(wmap.values())
        if not np.isclose(s, 1.0, atol=1e-9):
            raise ValueError(f"Pesos de {pname} somam {s}, esperado 1.0")

    df = pd.DataFrame(DATASETS)

    # Calcular escores e rankings em cada perfil de sensibilidade
    sens_rows = []
    for pname, wmap in WEIGHT_PROFILES.items():
        score_col = f"score_{pname}"
        df[score_col] = sum(df[c] * wmap[c] for c in CRITERIA).round(3)

    for pname in WEIGHT_PROFILES:
        score_col = f"score_{pname}"
        rank_col = f"rank_{pname}"
        df[rank_col] = df[score_col].rank(ascending=False, method="min").astype(int)

    rank_cols = [f"rank_{p}" for p in WEIGHT_PROFILES]
    score_cols = [f"score_{p}" for p in WEIGHT_PROFILES]
    df["rank_min"] = df[rank_cols].min(axis=1)
    df["rank_max"] = df[rank_cols].max(axis=1)
    df["rank_span"] = df["rank_max"] - df["rank_min"]
    df["score_mean_profiles"] = df[score_cols].mean(axis=1).round(3)

    df = df.sort_values(by=["score_P2_prioridade_fuzzy_semantica", "score_P1_equilibrado"], ascending=False).reset_index(drop=True)
    df.to_csv(OUT_DIR / "comparison.csv", index=False, encoding="utf-8")

    # Tabela resumida de sensibilidade
    sens = df[
        ["dataset_id", "name", "overall_gate"]
        + score_cols
        + rank_cols
        + ["rank_min", "rank_max", "rank_span"]
    ]
    sens.to_csv(OUT_DIR / "sensitivity_analysis.csv", index=False, encoding="utf-8")

    # Catálogo de variáveis candidatas
    vc_cols = [
        "dataset_id",
        "variable",
        "origin_type",
        "financial_meaning",
        "fuzzy_linguistic_concept",
        "c1_linguistic_defensible",
        "c2_vague_boundaries",
        "c3_natural_order",
        "c4_financial_relation",
        "c5_fuzzy_info_preservation",
        "c6_classical_alternative",
        "c7_mf_foundation",
        "c8_rule_combination",
        "c9_available_at_prediction",
        "c10_ethical_risk",
        "priority_class",
    ]
    df_vc = pd.DataFrame(VARIABLE_CANDIDATES, columns=vc_cols)
    df_vc.to_csv(OUT_DIR / "variable_candidates.csv", index=False, encoding="utf-8")

    # Figura comparativa de sensibilidade multicritério
    plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.25})
    fig, ax = plt.subplots(figsize=(11.5, 6.8), dpi=150)

    plot_df = df.iloc[::-1].reset_index(drop=True)
    y = np.arange(len(plot_df))

    profile_styles = {
        "score_P1_equilibrado": ("P1: Equilibrado (pesos iguais)", "o", "#1f78b4"),
        "score_P2_prioridade_fuzzy_semantica": ("P2: Prioridade Fuzzy & Semântica", "s", "#33a02c"),
        "score_P3_rigor_aberto_reprodutivel": ("P3: Rigor Aberto & Reprodutível", "^", "#6a3d9a"),
        "score_P4_estatistica_escala_temporal": ("P4: Estatística & Escala Temporal", "D", "#ff7f00"),
        "score_P5_merito_cientifico_sem_barreira_acesso": ("P5: Mérito Científico (sem barreira de acesso)", "P", "#e31a1c"),
    }

    # Segmento min-max por base
    for i, row in plot_df.iterrows():
        vals = [row[c] for c in score_cols]
        ax.hlines(i, min(vals), max(vals), color="#bbbbbb", linewidth=2.2, zorder=1)

    for col, (label, marker, color) in profile_styles.items():
        ax.scatter(plot_df[col], y, label=label, marker=marker, color=color, s=55, zorder=3, alpha=0.92)

    # Destacar visualmente status dos portões nos rótulos
    ylabels = []
    for _, row in plot_df.iterrows():
        tag = ""
        if "Auditada" in row["overall_gate"]:
            tag = " [Aprovada / Auditada]"
        elif "Complementar" in row["overall_gate"]:
            tag = " [Auditada / Restrições]"
        elif "Eliminada" in row["overall_gate"] or "Reprovada" in row["overall_gate"]:
            tag = " [Reprovada/Eliminada]"
        else:
            tag = " [Condicional: Acesso/Escala]"
        ylabels.append(f"{row['name']}{tag}")

    ax.set_yticks(y)
    ax.set_yticklabels(ylabels, fontsize=8.3)
    ax.set_xlim(0.5, 5.1)
    ax.set_xlabel("Escore multicritério ponderado (escala 0–5; ver rubricas em docs/DATASET_COMPARISON_MATRIX.md)")
    ax.set_title("Análise de Sensibilidade Multicritério — 14 Bases Candidatas sob 5 Perfis de Pesos", fontweight="bold")
    ax.legend(loc="lower right", frameon=True, fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "multicriteria_sensitivity.png", dpi=150)
    plt.close(fig)

    print("=== Ranking por perfil de sensibilidade ===")
    print(sens[["dataset_id", "score_P1_equilibrado", "score_P2_prioridade_fuzzy_semantica", "score_P3_rigor_aberto_reprodutivel", "score_P5_merito_cientifico_sem_barreira_acesso", "rank_min", "rank_max"]].to_string(index=False))


if __name__ == "__main__":
    main()
