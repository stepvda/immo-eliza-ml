# 🎬 Immo Eliza ML — Video Presentation

A complete, narrated walkthrough of the `immo-eliza-ml` project — from raw scraped
listings to a trustworthy price — with the machine-learning theory filled in behind
every step. Built from the project's own [README](../README.md), code, and the
supporting ML course material.

## Deliverables (in this folder)

**v1 — the walkthrough**

| File | What it is |
|---|---|
| **`Immo_Eliza_ML_Explained.pptx`** | 27-slide deck (16:9). Speaker notes contain the full narration script. |
| **`Immo_Eliza_ML_Explained.mp4`** | Narrated video (1920×1080, H.264/AAC), natural neural voice — **29 min 47 s**, 27 slides. |
| **`Immo_Eliza_ML_Explained.srt`** | Word-synced subtitles for the video. |

**v2 — the teaching edition** (adds code, formulas & definitions)

| File | What it is |
|---|---|
| **`Immo_Eliza_ML_Explained_v2.pptx`** | 27 slides. Every concept slide carries a four-part card: **IN PLAIN TERMS** (the term defined), **THE FORMULA** (the maths + a plain reading), **IN THE CODE** (a real `src/` snippet), **VISUAL** (a diagram). |
| **`Immo_Eliza_ML_Explained_v2.mp4`** | Narrated video (1920×1080). The narration speaks every definition, reads each formula in plain terms, and walks the code. |
| **`Immo_Eliza_ML_Explained_v2.srt`** | Subtitles for the v2 video. |

| | |
|---|---|
| `build/` | The reproducible pipeline that generated everything (see below). |

## What the video covers

1. **The problem** — two markets (sale & rent), why regression, one reusable design.
2. **Foundations** — what "learning" means, the train/test split, bias–variance, and the R²/MAE/RMSE metrics.
3. **The pipeline** — cleaning, the two leakage traps, the 29-feature set, and the `ColumnTransformer` preprocessor.
4. **The four models** — Linear, Decision Tree, Random Forest (bagging), XGBoost (gradient boosting).
5. **Train · tune · evaluate** — fitting, 4-fold cross-validated search, and honest test-set scoring.
6. **Results & prediction** — reading the scorecard, the overfitting/luxury-tail stories, and pricing 20 unseen homes.

Every number is taken verbatim from `README.md` and `models/evaluation_results.csv`,
and the full narration was adversarially fact-checked slide-by-slide against that
ground truth.

## How it was built (`build/`)

A fully scripted, dark-themed pipeline:

```bash
cd build
python make_figures.py    # 1. generate the 12 charts/diagrams (uses the real eval CSV)  -> build/assets/
python build_pptx.py      # 2. assemble the 27-slide .pptx (content + narration in deck.py)
                          # 3. render slides:  soffice --convert-to pdf  +  pdftoppm -> PNGs
python build_video.py     # 4. edge-tts (en-US-AvaNeural) narration  ->  ffmpeg segments  ->  concat -> .mp4
```

- `deck.py` — the single source of truth: every slide's on-screen content **and** its narration script.
- `make_figures.py` — matplotlib figures (results bars from the real evaluation CSV, plus schematic diagrams).
- `build_pptx.py` — turns `deck.py` + `assets/` into the PowerPoint (python-pptx).
- `build_video.py` — text-to-speech + ffmpeg assembly (mirrors the proven segment→concat recipe).

For **v2**, additionally:

```bash
python codegen_v2.py      # render 16 real src/ code snippets (Pygments, custom theme) -> assets_v2/
python formulas_v2.py     # render 20 math formulas (matplotlib mathtext)              -> assets_v2/
python build_pptx_v2.py   # assemble the v2 deck (concept cards) from deck_v2.py
python build_video_v2.py  # TTS + ffmpeg -> Immo_Eliza_ML_Explained_v2.mp4
```

- `deck_v2.py` — v2 source of truth (adds `terms`, `formula`, `formula_read`, `code`, `visual` per concept).
- `codegen_v2.py` / `formulas_v2.py` — render the code-snippet and formula images.
- `build_pptx_v2.py` — adds the four-zone concept-card layout.

**Tooling:** `python-pptx`, `matplotlib`, `pygments`, `edge-tts`, `ffmpeg`, LibreOffice (`soffice`), `pdftoppm`.

Every number is verbatim from the project's data; both narrations — and, in v2, every
math formula and term definition — were adversarially fact-checked slide-by-slide by a
multi-agent review (v2 came back with **zero** confirmed issues).
