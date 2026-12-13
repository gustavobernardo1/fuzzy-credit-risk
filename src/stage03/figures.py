"""Figuras da reunião geradas apenas das tabelas agregadas."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

from .protocol import OUT

FOLDER = OUT / "figuras"
INK, TEAL, BLUE, ORANGE, LINE = "#142f44", "#00776c", "#315ba5", "#b55120", "#dbe3e9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5, "text.color": INK,
                     "axes.labelcolor": INK, "axes.titleweight": "bold", "axes.titlepad": 14,
                     "axes.edgecolor": LINE, "xtick.color": INK, "ytick.color": INK,
                     "axes.spines.right": False, "axes.spines.top": False, "legend.frameon": False,
                     "axes.spines.left": False, "xtick.major.size": 0, "ytick.major.size": 0})


def read(name):
    return pd.read_csv(OUT / (name + ".csv"))


def title(fig, header, note):
    fig.text(.035, .937, header, weight="bold", fontsize=16, va="top")
    fig.text(.035, .848, note, fontsize=10.5, va="top", color="#456175")


def finish(fig, file, footer):
    fig.text(.035, .028, footer, fontsize=9.3, color="#456175")
    fig.savefig(FOLDER / (file + ".png"), dpi=160, facecolor="white")
    plt.close(fig)


def comparisons():
    specs = [
        ("c1", "fuzzy", "rigido", "Fuzzy − rígido inicial"),
        ("c2", "FF", "DE", "Fuzzy − rígido alternativo"),
        ("c1", "fuzzy", "log", "Fuzzy − logística com log"),
        ("c1", "fuzzy", "quadratico", "Fuzzy − quadrático"),
        ("c1", "sugeno", "fuzzy", "Sugeno − fuzzy aditivo"),
        ("c3b", "SR", "FF", "Estado × recorrência − aditivo"),
        ("c1", "boost_amplo", "boost", "Boosting mensal − compacto")]
    fig, ax = plt.subplots(figsize=(10.8, 5.25))
    fig.subplots_adjust(left=.335, right=.86, top=.764, bottom=.19)
    title(fig, "Onde caiu o erro de previsão?", "Diferença de Brier × 1.000   •   Valores à esquerda de zero favorecem o primeiro modelo de cada par.")
    ax.axvline(0, color=INK, lw=1.1)
    ax.set_xlim(-2, .45)
    ax.set_ylim(-.5, len(specs)-.5)
    ax.set_yticks(np.arange(len(specs)), [z[3] for z in specs][::-1])
    ax.grid(axis="x", color=LINE, linewidth=.7)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
    for i, (folder, a, b, _) in enumerate(reversed(specs)):
        tab = read(folder + "/contrastes")
        row = tab[(tab.a == a) & (tab.b == b) & (tab.metrica == "brier")].iloc[0]
        delta, lo, hi = 1000 * np.array([row.delta, row.inf, row.sup])
        color = {"c1": TEAL, "c2": ORANGE, "c3b": BLUE}[folder]
        ax.plot([lo, hi], [i]*2, color=color, lw=2.6, solid_capstyle="round")
        ax.scatter(delta, i, s=68, color=color, edgecolor="white", zorder=4)
        ax.text(.55, i, f"{delta:+.3f}".replace(".", ","), color=color, weight="bold", va="center")
    finish(fig, "contrastes", "15 dobras  •  Faixas de 95% por bootstrap pareado, condicionais aos ajustes  •  Desenvolvimento UCI 350")


def calibration():
    fig, axes = plt.subplots(1, 2, figsize=(11.1, 5.6))
    fig.subplots_adjust(left=.093, right=.966, top=.685, bottom=.197, wspace=.32)
    title(fig, "A calibração global pode esconder erros de sinais opostos",
          "Primeira repetição fora da amostra de ajuste   •   Diferença entre previsão média e frequência observada.")
    colors = [ORANGE, TEAL]
    a, b = axes
    a.set_title("Por faixa de previsão", loc="left")
    b.set_title("Estado de setembro igual a 2", loc="left")
    cal = read("c3b/calibracao")
    cells = read("c3b/celulas")
    for ax in axes:
        ax.grid(axis="y", color=LINE)
        ax.axhline(0, color=INK, lw=1)
        ax.set_axisbelow(True)
        ax.set_ylim(-13, 9)
        ax.set_yticks([-12, -8, -4, 0, 4, 8])
    for j, (arm, label) in enumerate([("FF", "Aditivo"), ("SR", "Estado × recorrência")]):
        data = cal[cal.modelo == arm]
        a.plot(100*data.media, 100*(data.media - data.taxa), color=colors[j], label=label,
               lw=2, marker=["o", "s"][j], ms=5)
        v = cells[(cells.S == 2) & (cells.modelo == arm)]
        b.bar(v.R + (j-.5)*.33, 100*v.erro, width=.31, color=colors[j])
    a.set_ylabel("Erro em pontos percentuais")
    a.set_xlabel("Probabilidade média prevista (%)", labelpad=8)
    b.set_xlabel("Meses com código positivo de abril a agosto", labelpad=8)
    b.set_xticks([0, 1, 2], ["0 (n=562)", "1 (n=352)", "2+ (n=1.216)"])
    a.legend(loc="lower left", fontsize=9)
    finish(fig, "calibracao", "Erro negativo indica subestimação. As faixas da esquerda podem reunir clientes diferentes em cada modelo.")


def mechanism():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5.75))
    fig.subplots_adjust(left=.09, right=.966, top=.69, bottom=.195, wspace=.36)
    title(fig, "O primeiro mês com código positivo faz diferença",
          "A fronteira entre 0 e 2 cai sobre um valor possível de R. A regra de desempate altera o grupo de 2.665 pessoas.")
    a.set_title("Efeito estimado de R no logito", loc="left")
    data = read("c2/por_R")
    for key, lab, color, mk in [("EE", "Rígido inicial", ORANGE, "s"), ("DE", "Rígido alternativo", BLUE, "^"),
                                ("FF", "Fuzzy", TEAL, "o"), ("livre", "Seis níveis", INK, "x")]:
        d = data[data.modelo == key]
        a.plot(d.R, d.delta_logito, marker=mk, label=lab, color=color, lw=1.8,
               linestyle="--" if key == "livre" else "-", ms=6)
    a.grid(axis="y", color=LINE)
    a.set_xlabel("R  •  meses de abril a agosto", labelpad=8)
    a.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
    a.set_ylabel("Variação em relação a R = 0")
    a.legend(loc="lower right", fontsize=9, frameon=True, edgecolor="none", framealpha=1)
    b.set_title("Previsão média para R = 1", loc="left")
    d = data[data.R == 1].set_index("modelo").loc[["EE", "DE", "FF"]]
    vals = d.previsto / d.n * 100
    b.barh([2, 1, 0], vals, height=.53, color=[ORANGE, BLUE, TEAL])
    b.set_yticks([2, 1, 0], ["Rígido inicial", "Alternativo", "Fuzzy"])
    for i, v in enumerate(vals):
        b.text(min(v-.65, 28), 2-i, f"{v:.2f}%".replace(".", ","), ha="right", va="center", color="white", weight="bold")
    b.axvline(100*d.eventos.iloc[0]/d.n.iloc[0], ls="--", color=INK, lw=1.3)
    b.set_xlim(0, 38)
    b.set_xlabel("Frequência observada de 30,32% (tracejado)", labelpad=8)
    finish(fig, "recorrencia", "Médias de 15 ajustes  •  Efeitos condicionais no modelo à esquerda, médias por grupo à direita  •  Sem interpretação causal")


if __name__ == "__main__":
    FOLDER.mkdir(exist_ok=True, parents=True)
    comparisons()
    calibration()
    mechanism()
