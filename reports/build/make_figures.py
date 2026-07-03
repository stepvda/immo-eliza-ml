# -*- coding: utf-8 -*-
"""Generate all figures for the Immo Eliza deck (dark theme)."""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
from matplotlib.lines import Line2D

BG = "#0E1116"; PANEL = "#161B22"; PANEL2 = "#1E2430"
INK = "#E8EAED"; MUTED = "#9AA4B2"; ACCENT = "#F2B035"; ACCENT2 = "#3FB6A8"
GOOD = "#5BD6A6"; WARN = "#E86A5B"; LINE = "#2A3140"
GRID = "#232A36"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
    "text.color": INK, "axes.edgecolor": LINE, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.titlecolor": INK,
    "figure.dpi": 200,
})

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
CSV = "/Users/nstephane/Dev/AI_Data_Science_training/immo-eliza-ml/models/evaluation_results.csv"

ALGO_ORDER = ["linear_regression", "decision_tree", "random_forest", "xgboost"]
ALGO_LABEL = {"linear_regression": "Linear\nRegression", "decision_tree": "Decision\nTree",
              "random_forest": "Random\nForest", "xgboost": "XGBoost"}


def new_fig(w, h):
    fig = plt.figure(figsize=(w, h), facecolor=BG)
    return fig


def save(fig, name):
    p = os.path.join(OUT, name)
    fig.savefig(p, facecolor=BG, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    print("  wrote", name)


def rbox(ax, x, y, w, h, fc, ec=None, lw=1.6, rad=0.06, alpha=1.0, z=2):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.002,rounding_size={rad}",
                       fc=fc, ec=ec or fc, lw=lw, alpha=alpha, zorder=z, mutation_aspect=1)
    ax.add_patch(p)
    return p


def arrow(ax, x1, y1, x2, y2, color=MUTED, lw=2.2, z=1, style="-|>", ms=14):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms,
                        color=color, lw=lw, zorder=z, shrinkA=2, shrinkB=2)
    ax.add_patch(a)


def clean_ax(ax):
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")


# --------------------------------------------------------------------------- #
# 1. train/test split
# --------------------------------------------------------------------------- #
def fig_split():
    fig = new_fig(8.4, 3.0); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 4)
    total = 10.4; x0 = 0.8
    tr = total * 0.8
    rbox(ax, x0, 1.3, tr, 1.5, ACCENT2, rad=0.12)
    rbox(ax, x0 + tr + 0.12, 1.3, total - tr - 0.12, 1.5, ACCENT, rad=0.12)
    ax.text(x0 + tr / 2, 2.05, "TRAINING  ·  80%", ha="center", va="center",
            color=BG, fontsize=15, fontweight="bold")
    ax.text(x0 + tr + 0.12 + (total - tr - 0.12) / 2, 2.05, "TEST\n20%", ha="center",
            va="center", color=BG, fontsize=12.5, fontweight="bold")
    ax.text(x0 + tr / 2, 0.75, "the model learns here", ha="center", color=MUTED, fontsize=11)
    ax.text(x0 + tr + 0.12 + (total - tr - 0.12) / 2, 0.75, "locked away",
            ha="center", color=MUTED, fontsize=10.5)
    ax.text(x0, 3.35, "Split first — touch the test set exactly once, at the very end",
            ha="left", color=INK, fontsize=13, fontweight="bold")
    save(fig, "fig_split.png")


# --------------------------------------------------------------------------- #
# 2. bias-variance
# --------------------------------------------------------------------------- #
def fig_biasvariance():
    fig = new_fig(8.6, 4.6); ax = fig.add_axes([0.1, 0.14, 0.86, 0.78])
    ax.set_facecolor(BG)
    x = np.linspace(0.2, 10, 400)
    bias = 9.0 * np.exp(-0.55 * x) + 0.3
    var = 0.18 * np.exp(0.42 * x) * 0.14
    noise = np.full_like(x, 1.0)
    total = bias + var + noise
    ax.plot(x, bias, color=ACCENT2, lw=2.6, label="Bias²  (too simple)")
    ax.plot(x, var, color=WARN, lw=2.6, label="Variance  (too complex)")
    ax.plot(x, total, color=ACCENT, lw=3.4, label="Total error")
    ax.axhline(1.0, color=MUTED, lw=1.2, ls=(0, (4, 4)))
    ax.text(9.7, 1.15, "irreducible noise", color=MUTED, fontsize=10, ha="right")
    imin = int(np.argmin(total))
    ax.scatter([x[imin]], [total[imin]], s=90, color=ACCENT, zorder=5,
               edgecolor=BG, linewidth=1.5)
    ax.annotate("sweet spot", (x[imin], total[imin]), (x[imin] + 0.4, total[imin] + 2.3),
                color=INK, fontsize=12, fontweight="bold",
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6))
    ax.text(0.4, 8.7, "UNDERFIT", color=ACCENT2, fontsize=11, fontweight="bold")
    ax.text(8.2, 8.7, "OVERFIT", color=WARN, fontsize=11, fontweight="bold")
    ax.set_xlabel("model complexity  (simple  to  complex)", fontsize=12)
    ax.set_ylabel("prediction error", fontsize=12)
    ax.set_ylim(0, 10); ax.set_xlim(0, 10)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(LINE); ax.spines["bottom"].set_color(LINE)
    leg = ax.legend(loc="upper center", frameon=False, fontsize=11, ncol=1,
                    bbox_to_anchor=(0.5, 1.0))
    for t in leg.get_texts():
        t.set_color(INK)
    save(fig, "fig_biasvariance.png")


# --------------------------------------------------------------------------- #
# 3. pipeline conveyor
# --------------------------------------------------------------------------- #
def fig_pipeline():
    fig = new_fig(9.6, 2.9); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 20); ax.set_ylim(0, 6)
    steps = [("Raw\nfeatures", MUTED), ("Clean", ACCENT2), ("Preprocess\nimpute·encode·scale", ACCENT2),
             ("Estimator\nmodel", ACCENT), ("Price €", GOOD)]
    w = 3.1; gap = 0.9; x = 0.7; yc = 3.0
    centers = []
    for i, (label, col) in enumerate(steps):
        ww = w if i not in (2,) else 3.7
        rbox(ax, x, yc - 0.95, ww, 1.9, PANEL2, ec=col, lw=2.2, rad=0.1)
        ax.text(x + ww / 2, yc, label, ha="center", va="center", color=INK,
                fontsize=11.5, fontweight="bold")
        centers.append((x, x + ww))
        x += ww + gap
    for i in range(len(steps) - 1):
        arrow(ax, centers[i][1], yc, centers[i + 1][0], yc, color=MUTED, lw=2.4)
    # brace: single fit()/predict()
    ax.text(10.4, 5.35, "one scikit-learn Pipeline  ·  fit()  ·  predict()",
            ha="center", color=ACCENT, fontsize=12.5, fontweight="bold")
    ax.plot([1.0, 19.0], [4.7, 4.7], color=LINE, lw=1.4)
    save(fig, "fig_pipeline.png")


# --------------------------------------------------------------------------- #
# 4. architecture
# --------------------------------------------------------------------------- #
def fig_architecture():
    fig = new_fig(9.8, 4.3); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 20); ax.set_ylim(0, 9)
    scripts = [
        ("preprocessing", "clean + split", ACCENT2),
        ("create_models", "8 empty pipelines", ACCENT2),
        ("train_models", "fit to 1_trained", ACCENT),
        ("evaluate", "score on test", INK),
        ("tune_models", "CV search to 2_tuned", ACCENT),
        ("predict", "price new homes", GOOD),
    ]
    w = 2.85; gap = 0.42; x = 0.55; yc = 5.6
    cs = []
    for name, sub, col in scripts:
        rbox(ax, x, yc - 0.9, w, 1.8, PANEL2, ec=col, lw=2.0, rad=0.09)
        ax.text(x + w / 2, yc + 0.28, name, ha="center", va="center", color=INK,
                fontsize=10.6, fontweight="bold")
        ax.text(x + w / 2, yc - 0.42, sub, ha="center", va="center", color=MUTED, fontsize=8.6)
        cs.append((x, x + w)); x += w + gap
    for i in range(len(scripts) - 1):
        arrow(ax, cs[i][1], yc, cs[i + 1][0], yc, color=MUTED, lw=1.9, ms=11)
    # stages row
    ax.text(10.0, 8.4, "4 algorithms  ×  2 markets  =  8 models  ·  saved at 3 stages",
            ha="center", color=INK, fontsize=12, fontweight="bold")
    stages = [("0_empty", MUTED), ("1_trained", ACCENT), ("2_tuned", GOOD)]
    sx = 5.2
    for nm, col in stages:
        rbox(ax, sx, 2.1, 3.2, 1.0, PANEL, ec=col, lw=1.8, rad=0.1)
        ax.text(sx + 1.6, 2.6, nm, ha="center", va="center", color=col, fontsize=11, fontweight="bold")
        sx += 3.5
    ax.text(10.0, 1.2, "models/  ·  four algorithm families, three training stages",
            ha="center", color=MUTED, fontsize=9.5)
    save(fig, "fig_architecture.png")


# --------------------------------------------------------------------------- #
# 5. column transformer routing
# --------------------------------------------------------------------------- #
def fig_columntransformer():
    fig = new_fig(8.8, 4.4); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 20); ax.set_ylim(0, 12)
    rbox(ax, 0.5, 5.0, 3.0, 2.0, PANEL2, ec=INK, lw=2.0, rad=0.1)
    ax.text(2.0, 6.0, "29 raw\nfeatures", ha="center", va="center", color=INK,
            fontsize=11.5, fontweight="bold")
    rows = [
        (9.2, ACCENT2, "12 numeric", "impute median, then standardise"),
        (6.0, ACCENT, "7 categorical", "\"missing\" label, then one-hot"),
        (2.8, GOOD, "10 binary", "impute 0, then pass through"),
    ]
    for y, col, a, b in rows:
        arrow(ax, 3.6, 6.0, 7.3, y + 0.6, color=col, lw=2.0, ms=12)
        rbox(ax, 7.5, y, 4.0, 1.25, PANEL2, ec=col, lw=2.0, rad=0.1)
        ax.text(9.5, y + 0.62, a, ha="center", va="center", color=col, fontsize=11, fontweight="bold")
        rbox(ax, 12.0, y, 6.6, 1.25, PANEL, ec=LINE, lw=1.4, rad=0.1)
        ax.text(15.3, y + 0.62, b, ha="center", va="center", color=INK, fontsize=10.5)
    ax.text(10.0, 11.2, "ColumnTransformer  ·  handle_unknown='ignore'  ·  fitted on train only",
            ha="center", color=ACCENT, fontsize=12, fontweight="bold")
    save(fig, "fig_columntransformer.png")


# --------------------------------------------------------------------------- #
# 6. decision tree sketch
# --------------------------------------------------------------------------- #
def fig_tree():
    fig = new_fig(7.6, 4.4); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 12); ax.set_ylim(0, 10)
    def node(x, y, txt, col, w=3.0, h=1.0):
        rbox(ax, x - w/2, y - h/2, w, h, PANEL2, ec=col, lw=2.0, rad=0.14)
        ax.text(x, y, txt, ha="center", va="center", color=INK, fontsize=10, fontweight="bold")
    def leaf(x, y, txt):
        rbox(ax, x - 1.15, y - 0.5, 2.3, 1.0, PANEL, ec=GOOD, lw=1.8, rad=0.2)
        ax.text(x, y, txt, ha="center", va="center", color=GOOD, fontsize=11, fontweight="bold")
    node(6, 9, "surface > 120 m² ?", ACCENT)
    node(3, 6, "in Brussels ?", ACCENT2)
    node(9, 6, "EPC ≥ C ?", ACCENT2)
    for (x1,y1,x2,y2,lab,dx) in [(6,8.5,3.3,6.5,"no",-1.0),(6,8.5,8.7,6.5,"yes",1.0),
                                  (3,5.5,1.6,3.5,"no",0),(3,5.5,4.4,3.5,"yes",0),
                                  (9,5.5,7.6,3.5,"no",0),(9,5.5,10.4,3.5,"yes",0)]:
        arrow(ax, x1, y1, x2, y2, color=MUTED, lw=1.8, ms=10)
    ax.text(4.4, 7.5, "no", color=MUTED, fontsize=9); ax.text(7.5, 7.5, "yes", color=MUTED, fontsize=9)
    leaf(1.6, 3.0, "€185k"); leaf(4.4, 3.0, "€330k")
    leaf(7.6, 3.0, "€260k"); leaf(10.4, 3.0, "€520k")
    ax.text(6, 1.5, "each leaf predicts the average price of the homes that land there",
            ha="center", color=MUTED, fontsize=10.5, style="italic")
    save(fig, "fig_tree.png")


# --------------------------------------------------------------------------- #
# 7. bagging
# --------------------------------------------------------------------------- #
def fig_bagging():
    fig = new_fig(8.4, 3.8); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 16); ax.set_ylim(0, 9)
    ax.text(2.4, 8.3, "bootstrap resamples", ha="center", color=MUTED, fontsize=10)
    ys = [7.0, 5.3, 3.6, 1.9]
    for i, y in enumerate(ys):
        rbox(ax, 0.8, y - 0.55, 3.2, 1.1, PANEL2, ec=ACCENT2, lw=1.8, rad=0.14)
        ax.text(2.4, y, f"tree {i+1}", ha="center", va="center", color=INK, fontsize=10.5, fontweight="bold")
        arrow(ax, 4.1, y, 8.6, 4.5, color=LINE, lw=1.6, ms=9)
    ax.text(2.4, 0.9, "… 300 trees", ha="center", color=MUTED, fontsize=10)
    rbox(ax, 8.7, 3.6, 3.4, 1.9, PANEL, ec=ACCENT, lw=2.4, rad=0.12)
    ax.text(10.4, 4.55, "AVERAGE", ha="center", va="center", color=ACCENT, fontsize=13, fontweight="bold")
    arrow(ax, 12.2, 4.5, 14.4, 4.5, color=MUTED, lw=2.4)
    rbox(ax, 13.2, 3.7, 2.6, 1.7, PANEL2, ec=GOOD, lw=2.2, rad=0.14)
    ax.text(14.5, 4.55, "steady\nprice", ha="center", va="center", color=GOOD, fontsize=11, fontweight="bold")
    ax.text(8.0, 1.2, "independent errors cancel out, so variance drops", ha="center",
            color=MUTED, fontsize=10.5, style="italic")
    save(fig, "fig_bagging.png")


# --------------------------------------------------------------------------- #
# 8. boosting
# --------------------------------------------------------------------------- #
def fig_boosting():
    fig = new_fig(9.2, 3.4); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 20); ax.set_ylim(0, 7)
    blocks = [("F₀", "mean price", MUTED), ("+ h₁", "fit residuals", ACCENT2),
              ("+ h₂", "fit residuals", ACCENT2), ("+ h₃", "fit residuals", ACCENT2),
              ("…", "", MUTED), ("F_M", "final price", GOOD)]
    w = 2.7; gap = 0.55; x = 0.5; yc = 3.6; cs = []
    for lab, sub, col in blocks:
        rbox(ax, x, yc - 0.95, w, 1.9, PANEL2, ec=col, lw=2.0, rad=0.12)
        ax.text(x + w/2, yc + 0.28, lab, ha="center", va="center", color=INK, fontsize=13, fontweight="bold")
        if sub:
            ax.text(x + w/2, yc - 0.45, sub, ha="center", va="center", color=MUTED, fontsize=8.8)
        cs.append((x, x+w)); x += w + gap
    for i in range(len(blocks)-1):
        arrow(ax, cs[i][1], yc, cs[i+1][0], yc, color=MUTED, lw=1.9, ms=11)
    ax.text(10.0, 6.4, "each new tree predicts what's still wrong  ·  F = F + learning_rate × next_tree",
            ha="center", color=ACCENT, fontsize=11.5, fontweight="bold")
    ax.text(10.0, 1.1, "sequential  ·  reduces bias  ·  gradient descent in function space",
            ha="center", color=MUTED, fontsize=10, style="italic")
    save(fig, "fig_boosting.png")


# --------------------------------------------------------------------------- #
# 9. cross-validation
# --------------------------------------------------------------------------- #
def fig_cv():
    fig = new_fig(8.4, 3.4); ax = fig.add_axes([0, 0, 1, 1]); clean_ax(ax)
    ax.set_xlim(0, 16); ax.set_ylim(0, 9)
    k = 4; cellw = 2.6; x0 = 3.4; gap = 0.12
    for fold in range(k):
        y = 7.2 - fold * 1.7
        ax.text(2.9, y + 0.45, f"fold {fold+1}", ha="right", color=MUTED, fontsize=10)
        for c in range(k):
            x = x0 + c * (cellw + gap)
            is_test = (c == fold)
            col = ACCENT if is_test else ACCENT2
            rbox(ax, x, y, cellw, 0.9, col, rad=0.06, alpha=0.95)
            ax.text(x + cellw/2, y + 0.45, "validate" if is_test else "train",
                    ha="center", va="center", color=BG, fontsize=8.5, fontweight="bold")
    ax.text(8.0, 8.4, "4-fold cross-validation  ·  every row validated once  ·  scores averaged",
            ha="center", color=INK, fontsize=11.5, fontweight="bold")
    ax.text(8.0, 0.5, "search hyper-parameters here — the test set is never touched",
            ha="center", color=MUTED, fontsize=10, style="italic")
    save(fig, "fig_cv.png")


# --------------------------------------------------------------------------- #
# 10 & 11. results bars (real data)
# --------------------------------------------------------------------------- #
def _results(df, market, fname, ymax, title_note):
    sub = df[df.market == market].set_index("algorithm")
    fig = new_fig(9.4, 4.6); ax = fig.add_axes([0.08, 0.16, 0.9, 0.72]); ax.set_facecolor(BG)
    labels = [ALGO_LABEL[a] for a in ALGO_ORDER]
    default = [sub.loc[a, "trained_test_r2"] for a in ALGO_ORDER]
    tuned = [sub.loc[a, "tuned_test_r2"] for a in ALGO_ORDER]
    x = np.arange(len(ALGO_ORDER)); bw = 0.36
    b1 = ax.bar(x - bw/2, default, bw, color=ACCENT2, label="default (trained)")
    b2 = ax.bar(x + bw/2, tuned, bw, color=ACCENT, label="tuned")
    for bars in (b1, b2):
        for r in bars:
            ax.text(r.get_x() + r.get_width()/2, r.get_height() + 0.012,
                    f"{r.get_height():.2f}", ha="center", va="bottom",
                    color=INK, fontsize=10, fontweight="bold")
    # highlight winner
    win = ALGO_ORDER.index("xgboost")
    ax.scatter([win + bw/2], [tuned[win] + 0.085], marker="*", s=240, color=ACCENT,
               zorder=6, edgecolor=BG, linewidth=0.6)
    ax.text(win + bw/2, tuned[win] + 0.135, "best", ha="center", color=ACCENT,
            fontsize=10.5, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=11)
    ax.set_ylim(0, ymax); ax.set_ylabel("Test R²  (share of variance explained)", fontsize=11.5)
    ax.set_yticks(np.arange(0, ymax + 0.001, 0.2))
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(LINE); ax.spines["bottom"].set_color(LINE)
    leg = ax.legend(loc="upper left", frameon=False, fontsize=11)
    for t in leg.get_texts():
        t.set_color(INK)
    save(fig, fname)


def fig_results():
    df = pd.read_csv(CSV)
    _results(df, "sale", "fig_results_sale.png", 1.0, "sale")
    _results(df, "rent", "fig_results_rent.png", 1.0, "rent")


# --------------------------------------------------------------------------- #
# 12. overfitting: train vs test R² (sale)
# --------------------------------------------------------------------------- #
def fig_overfit():
    df = pd.read_csv(CSV)
    sub = df[df.market == "sale"].set_index("algorithm")
    fig = new_fig(9.0, 4.4); ax = fig.add_axes([0.08, 0.16, 0.9, 0.72]); ax.set_facecolor(BG)
    labels = [ALGO_LABEL[a] for a in ALGO_ORDER]
    train = [sub.loc[a, "trained_train_r2"] for a in ALGO_ORDER]
    test = [sub.loc[a, "trained_test_r2"] for a in ALGO_ORDER]
    x = np.arange(len(ALGO_ORDER)); bw = 0.36
    ax.bar(x - bw/2, train, bw, color=WARN, label="train R² (default)")
    ax.bar(x + bw/2, test, bw, color=ACCENT2, label="test R² (default)")
    for i, a in enumerate(ALGO_ORDER):
        ax.text(x[i]-bw/2, train[i]+0.012, f"{train[i]:.2f}", ha="center", va="bottom", color=INK, fontsize=9.5, fontweight="bold")
        ax.text(x[i]+bw/2, test[i]+0.012, f"{test[i]:.2f}", ha="center", va="bottom", color=INK, fontsize=9.5, fontweight="bold")
    # annotate the tree gap
    ti = ALGO_ORDER.index("decision_tree")
    ax.annotate("", (ti - bw/2, train[ti]), (ti + bw/2, test[ti]),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=1.6))
    ax.text(ti, 0.80, "memorised!\ngap = overfitting", ha="center", color=WARN, fontsize=10, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=11)
    ax.set_ylim(0, 1.12); ax.set_ylabel("R²  ·  sale market", fontsize=11.5)
    ax.set_yticks(np.arange(0, 1.01, 0.2))
    ax.grid(axis="y", color=GRID, lw=1); ax.set_axisbelow(True)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(LINE); ax.spines["bottom"].set_color(LINE)
    leg = ax.legend(loc="lower left", frameon=False, fontsize=11)
    for t in leg.get_texts():
        t.set_color(INK)
    save(fig, "fig_overfit.png")


if __name__ == "__main__":
    print("Generating figures →", OUT)
    fig_split()
    fig_biasvariance()
    fig_pipeline()
    fig_architecture()
    fig_columntransformer()
    fig_tree()
    fig_bagging()
    fig_boosting()
    fig_cv()
    fig_results()
    fig_overfit()
    print("done.")
