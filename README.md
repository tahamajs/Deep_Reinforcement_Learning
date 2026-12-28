# Deep Reinforcement Learning (DRL) – Sharif University of Technology

This repository is the unified course hub for **Deep Reinforcement Learning** at Sharif University of Technology: lecture slides, notes, summaries, quizzes, core homeworks, computer assignments (CAs), paper replications, workshops, and standalone research projects. It is organized so you can **(1) study theory**, **(2) run reference implementations**, and **(3) extend codebases for research projects**.

For repository layout rules, naming standards, path portability rules, and the mandatory pre-commit verification checklist, see [`AGENTS.md`](AGENTS.md).

---

## Table of Contents

- [Quick Start](#quick-start)
- [Environment & Dependencies](#environment--dependencies)
- [Repository Map](#repository-map)
- [How to Pick Where to Begin](#how-to-pick-where-to-begin)
- [Assignment Workflows](#assignment-workflows)
- [Data & Assets](#data--assets)
- [Validation & Reproducibility Tips](#validation--reproducibility-tips)
- [Contribution Guidelines](#contribution-guidelines)
- [License & Attribution](#license--attribution)

---

## Quick Start

```bash
# 1) Create and activate an isolated environment (Python 3.8–3.12)
python3 -m venv .venv && source .venv/bin/activate
python3 -m pip install --upgrade pip

# 2) Install dependencies for the specific task you want to run
python3 -m pip install -r homeworks/HW3_Policy_Gradients/code/requirements.txt

# 3) Launch notebooks or scripts
jupyter lab                         # for .ipynb notebooks
python3 train.py --help             # when a script entrypoint is provided
```

- **GPU**: Optional for tabular and classic-control tasks; recommended for Atari, vision, or MuJoCo workloads. Match CUDA wheels to your installed driver.
- **Determinism**: Most scripts and notebooks accept explicit seeds; keep CuDNN deterministic when comparing runs.
- **Matplotlib cache**: When running headless plotting scripts, set `MPLCONFIGDIR=/tmp/mplconfig` instead of creating a `.mplconfig/` folder inside the repo.

---

## Environment & Dependencies

- **Per-task `requirements.txt`**: Always install from the specific folder (`homeworks/`, `paperAssignments/Assignments1_50/`, `clean_grad_rl/`, `projects/amasa_clean/`, etc.). Avoid a single monolithic environment.
- **Common stack**: PyTorch, Gymnasium / Classic Control, NumPy, Matplotlib, and Jupyter. Some assignments also require MuJoCo, Atari ROMs, or PettingZoo — check the local README before installing.
- **Version isolation**: If two tasks need conflicting versions, create separate virtualenvs (e.g., `.venv-hw8`, `.venv-ca28`) inside your local workspace and leave them untracked.

---

## Repository Map

All 15 top-level directories contain their own `README.md` describing contents and run instructions.

| Directory | Role | Contents (verified on disk) |
|---|---|---|
| [`archive/`](archive/) | Historical computer assignments | `CA01`–`CA19` in `Solutions/` (19 folders) and `CA1.ipynb`–`CA19.ipynb` in `No Answer/` (19 notebooks) |
| [`CA_extra/`](CA_extra/) | Supplemental session notebooks | 9 notebooks (`s20.ipynb`–`s28.ipynb`) for advanced and make-up sessions |
| [`clean_grad_rl/`](clean_grad_rl/) | Canonical 5-chain graduate DRL framework | `value`, `policy`, `actor_critic`, `model_based`, `marl` chains; configs, scripts, 6 test files, LaTeX sources, and 2 compiled PDFs |
| [`course_notes/`](course_notes/) | Written course theory notes | 17 Markdown topic notes (excluding `README.md`), including `index.md`, bandits, exploration, value/policy-based, model-based, MARL, offline, hierarchical, imitation, inverse, and meta-RL |
| [`guests/`](guests/) | Invited guest lecture materials | 25 Markdown speaker notes plus 21 PDFs under `guests/guests/` |
| [`homeworks/`](homeworks/) | Core course homework track | 18 subdirectories: `HW1`–`HW14`, `Weekly_Materials/`, `Tasks_Special_Projects/`, `Poster-Proposal-Template/`, and `archive/` |
| [`notes_related/`](notes_related/) | Supplemental PDF lecture notes | 18 numbered PDFs (`1.pdf`–`18.pdf`) |
| [`Other_Assignments/`](Other_Assignments/) | External / alternate assignment sets | 6 collections (`Deep-Learning-Assignments-2022/`, `Deep-RL-Assignments/`, `berkeley-deep-RL-pytorch-solutions/`, `deep-rl-class/`, `homework/`, `homework_fall2022/`) |
| [`paperAssignments/`](paperAssignments/) | Paper-driven coding assignments | `Assignments1_50/` (31 folders: `CA1`–`CA31`) and `prompts/` (4 Markdown specification files) |
| [`projects/`](projects/) | Standalone applied DRL projects | `amasa_clean/` (AMASA-Complex v2: safe/offline/hierarchical RL for suturing) and overview linking `clean_grad_rl/` |
| [`QuestionsAndNotes/`](QuestionsAndNotes/) | Session notes and Q&A PDFs | 34 PDFs covering sessions `S01`–`S19` (missing `DRL_S06_Q.pdf`, `DRL_S08.pdf`, `DRL_S08_Q.pdf`, `DRL_S11_Q.pdf`) |
| [`quizzes/`](quizzes/) | Quiz solution sheets | 18 PDFs spanning Quizzes 1–20 (Quizzes 14 and 18 not included) |
| [`Slides/`](Slides/) | Lecture slide decks | 19 PDFs (`1.pdf`–`19.pdf`) |
| [`summaries/`](summaries/) | One-page lecture summaries | 28 PDFs (`Lecture_1_Summary.pdf`–`Lecture_28_Summary.pdf`) |
| [`Workshops/`](Workshops/) | Hands-on workshop tutorials | 6 workshop folders (`Workshop-1-Material/`–`Workshop-6-Material/`) with 12 runnable `.ipynb` notebooks |

Key root files: [`AGENTS.md`](AGENTS.md) (engineering rules & verification checks) and [`LICENSE`](LICENSE) (MIT License).

---

## How to Pick Where to Begin

- **Taking the course**: Follow [`homeworks/`](homeworks/) in order (`HW1`–`HW14`), pairing each homework with matching decks in [`Slides/`](Slides/), [`summaries/`](summaries/), and [`course_notes/`](course_notes/).
- **Practicing concepts**: Start with blank notebooks in [`archive/No Answer/`](archive/No%20Answer/), then compare against [`archive/Solutions/`](archive/Solutions/).
- **Paper replication**: Explore [`paperAssignments/Assignments1_50/`](paperAssignments/Assignments1_50/) alongside [`paperAssignments/prompts/`](paperAssignments/prompts/).
- **Workshop sprint**: Open [`Workshops/README.md`](Workshops/README.md) and work through the 6 sessions sequentially.
- **External curricula**: Browse [`Other_Assignments/`](Other_Assignments/) (e.g., `berkeley-deep-RL-pytorch-solutions/` or `deep-rl-class/`).
- **Research & applied projects**: Start in [`clean_grad_rl/`](clean_grad_rl/) (multi-chain DRL benchmark framework) or [`projects/amasa_clean/`](projects/amasa_clean/) (safe/offline/hierarchical RL); see [`projects/README.md`](projects/README.md) for a side-by-side overview.

---

## Assignment Workflows

### Notebooks (`.ipynb`)
1. Install the folder's local `requirements.txt`.
2. Launch `jupyter lab` inside the assignment folder.
3. Run cells top-to-bottom; keep your completed copy separate from reference solutions and avoid committing local path leaks or stale traceback outputs.

### Python scripts (`.py`)
1. Install local dependencies.
2. Check `--help` for CLI flags (environment, seed, total steps, config overlays).
3. Write run outputs (plots, checkpoints, logs) to git-ignored directories such as `outputs/`, `runs/`, `logs/`, or `checkpoints/`.

### Multi-environment tasks
Some assignments require MuJoCo, Atari, or PettingZoo:
- Install MuJoCo and follow the assignment README for any required backend variables.
- For Atari tasks, install `ale-py` and ROMs as directed in the task folder.

---

## Data & Assets

- Large datasets and checkpoints are not bundled. Follow local README download instructions (e.g., D4RL datasets, Atari ROMs) before running.
- Store downloaded datasets under a git-ignored `data/` folder.
- Workshop 5 ships small assets in `Workshops/Workshop-5-Material/assets/`; keep paths relative.

---

## Validation & Reproducibility Tips

- **Seeds**: Use provided seeds for grading and log seeds for multi-seed comparisons.
- **Hardware variance**: Small numeric drift is expected between CPU and GPU; compare learning curves and aggregate metrics rather than single-step losses.
- **Smoke runs**: Prefer short budgets or smoke presets (e.g., `--mode smoke` or `--preset smoke`) before launching full sweeps.
- **Repo health checks**: Before committing changes, run the verification checklist in [`AGENTS.md`](AGENTS.md#9-mandatory-verification-checklist) (gitignore hygiene, link/path portability, Python AST parse, notebook JSON validation).

---

## Contribution Guidelines

- Follow all conventions in [`AGENTS.md`](AGENTS.md) — in particular, never create duplicate twin directories or commit generated caches, logs, checkpoints, or LaTeX build artifacts.
- Give each new assignment or project its own folder containing a concise `README.md`, a `requirements.txt`, and clear relative-path entrypoints.
- Use `python3` and relative paths everywhere; never hardcode machine-specific paths.
- Keep documentation counts and file references in sync with the repository tree.

---

## License & Attribution

Licensed under the MIT License (see [`LICENSE`](LICENSE)). Cite the course and original paper authors when reusing code, notes, or figures. Guest lecture materials remain the property of their presenters.
