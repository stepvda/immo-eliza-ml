# -*- coding: utf-8 -*-
"""Render math formulas (matplotlib mathtext) to themed PNGs."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets_v2")
os.makedirs(OUT, exist_ok=True)

PANEL = "#141B26"      # formula-panel background (matches pptx panel)
INK = "#F3F5F8"
ACCENT = "#F2B035"

plt.rcParams.update({
    "mathtext.fontset": "cm",   # Computer Modern -> crisp, classic math
    "font.family": "serif",
})

# key -> list of TeX lines (rendered stacked, centered)
FORMULAS = {
    "supervised": [r"$\hat{y} = f(x)$",
                   r"$\min_{f}\ \ \mathcal{L}\,(\,y,\ f(x)\,)$"],
    "regression": [r"$y \in \mathbb{R}\ \ \ (\mathrm{a\ number,\ in\ euros})$"],
    "split": [r"$n_{\mathrm{train}} : n_{\mathrm{test}}\ =\ 80 : 20$"],
    "biasvar": [r"$E\,[(y-\hat{f})^{2}]\ =\ \mathrm{Bias}^{2} + \mathrm{Var} + \sigma^{2}$"],
    "r2": [r"$R^{2} = 1 - \frac{\sum_i (y_i-\hat{y}_i)^{2}}{\sum_i (y_i-\bar{y})^{2}}$"],
    "mae": [r"$\mathrm{MAE} = \frac{1}{n}\sum_i \left|\,y_i-\hat{y}_i\,\right|$"],
    "rmse": [r"$\mathrm{RMSE} = \sqrt{\frac{1}{n}\sum_i (y_i-\hat{y}_i)^{2}}$"],
    "metrics3": [r"$R^{2} = 1 - \frac{\sum (y_i-\hat{y}_i)^{2}}{\sum (y_i-\bar{y})^{2}}$",
                 r"$\mathrm{MAE} = \frac{1}{n}\sum |y_i-\hat{y}_i|$",
                 r"$\mathrm{RMSE} = \sqrt{\frac{1}{n}\sum (y_i-\hat{y}_i)^{2}}$"],
    "pipeline": [r"$\hat{y} = \mathrm{model}\,(\,\mathrm{preprocess}(x)\,)$"],
    "median": [r"$x_{\mathrm{missing}}\ \leftarrow\ \mathrm{median}(x_{\mathrm{observed}})$"],
    "leakage": [r"$\mathrm{price\_per\_sqm} = \frac{\mathrm{price}}{\mathrm{surface}}\ \Rightarrow\ \mathrm{leak}$"],
    "zscore": [r"$z = \frac{x-\mu}{\sigma}$"],
    "linear": [r"$\hat{y} = \beta_0 + \sum_j \beta_j x_j = X\beta$",
               r"$\hat{\beta} = (X^{\top}X)^{-1}X^{\top}y$"],
    "tree": [r"$\Delta = I(\mathrm{parent}) - \frac{n_L}{n}I(L) - \frac{n_R}{n}I(R)$",
             r"$I = \frac{1}{n}\sum_i (y_i-\bar{y})^{2}$"],
    "bagging": [r"$\mathrm{Var}(\bar{f}) = \rho\,\sigma^{2} + \frac{1-\rho}{B}\,\sigma^{2}$"],
    "boosting": [r"$F_m(x) = F_{m-1}(x) + \nu\,h_m(x)$",
                 r"$r_i = y_i - F_{m-1}(x_i)$"],
    "train": [r"$\hat{\theta} = \mathrm{arg\,min}_{\theta}\ \sum_i \mathcal{L}\,(y_i,\ f_\theta(x_i))$"],
    "ridge": [r"$\min_{\beta}\ \sum_i (y_i - X_i\beta)^{2} + \alpha\sum_j \beta_j^{2}$"],
    "cv": [r"$\mathrm{CV} = \frac{1}{k}\sum_{i=1}^{k}\mathrm{score}_i\ \ \ (k=4)$"],
    "predict": [r"$\hat{y}_{\mathrm{new}} = \mathrm{pipeline}.\mathrm{predict}(x_{\mathrm{new}})$"],
}


def render(key, lines):
    n = len(lines)
    fig = plt.figure(figsize=(6.6, 0.95 * n + 0.5), facecolor=PANEL)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off"); ax.set_facecolor(PANEL)
    ys = [0.5] if n == 1 else [1 - (i + 0.5) / n for i in range(n)]
    fs = 30 if n == 1 else 25
    for y, ln in zip(ys, lines):
        ax.text(0.5, y, ln, ha="center", va="center", color=INK,
                fontsize=fs, transform=ax.transAxes)
    path = os.path.join(OUT, f"formula_{key}.png")
    fig.savefig(path, facecolor=PANEL, dpi=200, bbox_inches="tight", pad_inches=0.18)
    plt.close(fig)
    return path


if __name__ == "__main__":
    for k, lines in FORMULAS.items():
        render(k, lines)
        print("  formula_", k, sep="")
    print(f"done. {len(FORMULAS)} formulas -> {OUT}")
