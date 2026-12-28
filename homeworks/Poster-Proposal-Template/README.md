# Poster Proposal Template

LaTeX template for the **Deep Reinforcement Learning (Sp25)** poster session research proposal (Sharif University of Technology).

## Files

| File | Description |
|---|---|
| [`main.tex`](main.tex) | Main LaTeX source (`article`, 11pt, A4) with custom course header/footer, color palette, `tcolorbox` environments (`questionbox`, `answerbox`), and placeholder sections for **Topic**, **Abstract (~300 words)**, **Relevant Papers (MLA citation format)**, and **Student(s) Information**. |
| [`figs/sharif-logo.png`](figs/sharif-logo.png) | Sharif University of Technology logo displayed in the header. |
| [`figs/riml-logo.png`](figs/riml-logo.png) | RIML Lab logo displayed in the header. |
| [`figs/dlr-logo.png`](figs/dlr-logo.png) | Deep RL course logo displayed in the header. |

## How to Compile

Run from this directory (`homeworks/Poster-Proposal-Template/`) so the relative `figs/*.png` paths resolve correctly.

### Using `latexmk` (recommended)

```bash
latexmk -pdf main.tex
```

Clean auxiliary build files afterward:

```bash
latexmk -c
```

### Using `pdflatex`

```bash
pdflatex main.tex
pdflatex main.tex
```

*(Running `pdflatex` twice ensures page references and hyperlinks settle properly.)*

## Required Packages

`geometry`, `amsmath`, `amsfonts`, `amssymb`, `mathtools`, `fancyhdr`, `setspace`, `parskip`, `graphicx`, `caption`, `array`, `multirow`, `hyperref`, `enumitem`, `cancel`, `xcolor`, `fontenc`, `tgtermes`, `tocloft`, `titlesec`, `tikz`, `tcolorbox`.

## Repository Hygiene

Do **not** commit LaTeX build artifacts (`*.aux`, `*.bbl`, `*.blg`, `*.fdb_latexmk`, `*.fls`, `*.lof`, `*.log`, `*.lot`, `*.out`, `*.toc`, `*.synctex.gz`, `*.xdv`). Copy this folder elsewhere or clean auxiliary outputs before committing.
