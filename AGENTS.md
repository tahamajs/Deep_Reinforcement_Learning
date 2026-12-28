# AGENTS.md — Repository Rules & Engineering Standards

This file is the canonical rulebook for all AI agents and human contributors working in **`Deep_Reinforcement_Learning_SUT`**. Follow every rule strictly. When adding, refactoring, or cleaning files, run the verification checklist in **Section 9** before finishing.

---

## 1. Repository Map & Canonical Locations

| Path | Role | Canonical? |
|---|---|---|
| `clean_grad_rl/` | Multi-chain graduate DRL framework (value, policy, actor-critic, model-based, MARL) | **YES** (never recreate `projects/grad_rl/`) |
| `projects/amasa_clean/` | AMASA-Complex v2 safe/offline/hierarchical RL project | **YES** (never recreate `projects/amasa/`) |
| `paperAssignments/Assignments1_50/` | Paper-driven coding assignments `CA1`–`CA31` | **YES** (never recreate `Assignments1-50/`) |
| `paperAssignments/prompts/` | Assignment prompt Markdown specs | **YES** |
| `CA_extra/` | Supplemental session notebooks `s20.ipynb`–`s28.ipynb` | **YES** (never recreate `CA_extra_versions/`) |
| `homeworks/` | Core course track `HW1`–`HW14`, weekly materials, special projects, templates | **YES** |
| `archive/` | Historical CAs `CA01`–`CA19` (`Solutions/` and `No Answer/`) | **YES** |
| `Other_Assignments/` | External/alternate assignment collections (6 sets) | **YES** (never recreate `Other_Assisments/`) |
| `Workshops/` | 6 workshop folders with runnable notebooks | **YES** |
| `course_notes/`, `notes_related/`, `QuestionsAndNotes/`, `quizzes/`, `Slides/`, `summaries/`, `guests/` | Course theory materials & guest lectures | **YES** |

### Hard Rules on Duplicates
- **NEVER** create parallel "clean", "v2", "pre_clean", "copy", "bak", or hyphen/underscore twin directories (e.g., `Assignments1-50` vs `Assignments1_50`, `amasa` vs `amasa_clean`, `grad_rl` vs `clean_grad_rl`, `CA_extra` vs `CA_extra_versions`).
- Before removing any suspected duplicate directory, **always** compare trees by SHA-256 hash and merge unique/newer/richer files into the canonical tree first.
- Keep **one** canonical copy of each file or project; rely on git history for older snapshots.

---

## 2. Forbidden Files & `.gitignore` Contract

Never commit any of the following generated, temporary, binary, or machine-local artifacts:

- **Python caches & virtualenvs:** `__pycache__/`, `*.py[cod]`, `.venv*/`, `/.venv`, `/env*/`, `/venv*/`, `**/.venv*/`, `.pytest_cache/`, `.mypy_cache/`, `htmlcov/`, `.coverage*`
- **TensorBoard & training run outputs:** `events.out.tfevents*`, `logs/`, `checkpoints/`, `/data/`, `/plots/`, `/outputs/`, `vars.pkl`, `*.log`, `*.tfevents*`
- **LaTeX build outputs:** `*.aux`, `*.bbl`, `*.blg`, `*.fdb_latexmk`, `*.fls`, `*.lof`, `*.log`, `*.lot`, `*.out`, `*.toc`, `*.pdf_tex`, `*.xdv`, `*.synctex.gz`
- **Matplotlib / tool caches:** `.mplconfig/`, `.ipynb_checkpoints/`, `.cache/`
- **Temporary / draft / OS files:** `*_tmp.html`, `*.tmp`, `*.bak`, `*.orig`, `*.swp`, `.DS_Store`, `Thumbs.db`
- **Secrets & credentials:** `.env`, API keys, tokens (`sk-...`, `ghp_...`, `WANDB_API_KEY=...`)

### Critical `.gitignore` Rule (DO NOT BREAK)
- **NEVER** write unanchored `env*/` in `.gitignore` — it silently ignores legitimate Python source directories named `envs/` (this previously dropped `clean_grad_rl/grad_rl/envs/` and `projects/amasa_clean/amasa/envs/`!).
- Always anchor virtualenv patterns to repo root (`/env*/`, `/venv*/`, `/.venv`) or dot-prefixed dirs (`**/.venv*/`).
- Always verify with `git check-ignore -v <path>` when creating new source directories named `env*`, `data*`, `log*`, `output*`, or `plot*`.
- Never commit files that match `.gitignore` (check with `git ls-files -i -c --exclude-standard` — target is **0**).
- Exception: small intentional checked-in example artifacts (e.g., `paperAssignments/Assignments1_50/CA24/outputs/example_run/`) must be explicitly un-ignored via `!` in the local `.gitignore`.

---

## 3. Naming Conventions

- **No typos:** e.g., `Other_Assignments/` (never `Other_Assisments/`).
- **No trailing/leading/double spaces** in file or folder names (e.g., `DRL_S07_Q.pdf`, never `DRL_S07_Q .pdf`).
- **No browser-duplicate suffixes** like `(1)` (e.g., `play.py`, never `play (1).py`).
- **No Windows-hostile characters** (`:`, `*`, `?`, `"`, `<`, `>`, `|`, `\`) in filenames — always use underscores or hyphens instead of colons (e.g., `Homework_1_Code.py`, never `Homework 1: Code.py`).
- **Zero-pad numbered series consistently** when filenames share a prefix (e.g., `DRL_S01.pdf`–`DRL_S19.pdf`, `CA01`–`CA19`).
- **Python package/module directory names** must use underscores (`_`), **never** hyphens (`-`), so `python3 -m <pkg.module>` works (e.g., `Assignments1_50`, never `Assignments1-50`).
- **After every rename**, update **all** references in code, scripts, Makefiles, CI workflows, LaTeX, notebooks, and READMEs, and verify 0 stale matches remain.

---

## 4. Path Portability Rules

- **NEVER** hardcode absolute machine-specific paths anywhere in source code, scripts, configs, notebooks (source OR saved outputs), LaTeX, or docs:
  - No macOS paths (`/Users/<name>/...`)
  - No Linux home paths (`/home/<name>/...`)
  - No Windows paths (`C:\Users\...`, `C:/Users/...`)
  - No machine hostnames (`*.local`)
- **Required replacements:**
  - In Python scripts: use `Path(__file__).resolve().parent...` or `os.path.dirname(os.path.abspath(__file__))`.
  - In shell scripts: use `PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"`.
  - In notebooks: use `os.getcwd()` or relative paths from the notebook folder.
  - In READMEs / docs / CI / LaTeX: use repo-relative paths (e.g., `clean_grad_rl/requirements.txt`, `projects/amasa_clean/configs/base.yaml`).
  - For Matplotlib cache in Makefiles/scripts: use `MPLCONFIGDIR=/tmp/mplconfig` (never commit `.mplconfig/`).
  - Use `python3` rather than hardcoded patch versions like `python3.10` or `python3.11` in docs and Makefiles.

---

## 5. Python Code Quality Rules

- **Every `.py` file must parse cleanly** with `ast.parse` / `python3 -m py_compile` (zero `SyntaxError`s).
- **No LLM / patch-dump corruption:** never leave raw `\"\"\"` escaped strings, unified-diff `+` prefixes, `*** End Patch`, `*** Begin Patch`, `</content>`, `<parameter name=...>`, or chat text inside any file.
- **No git conflict markers:** `<<<<<<<`, `=======`, `>>>>>>>`.
- **No broken find/replace artifacts:** e.g., `import gymnasium as gymnasium as gym`.
- **No empty stub `.py` files:** incomplete skeleton functions (like assignment templates) must contain a docstring/comment and `raise NotImplementedError(...)` or `pass` so the module remains syntactically valid.
- **All internal imports must resolve:** verify imports against actual module paths (e.g., in `clean_grad_rl`, `make_env` lives in `grad_rl.envs` / `grad_rl.utils`, NOT `grad_rl/__init__.py`).
- **Environment packages must match all callers:**
  - `clean_grad_rl/grad_rl/envs/__init__.py`: exposes `make_env(env_id, seed=None, **kwargs)`.
  - `projects/amasa_clean/amasa/envs/`: exposes `SuturingEnv`, `ScenarioObsWrapper`, `SCENARIO_DEFAULTS`, `make_scenario_env`, and `SuturingEnv.step()` includes `"corridor_violation"` in `info`.
- **Never fabricate experimental metrics or test results.** If runtime dependencies (`torch`, `gymnasium`, `pytest`, etc.) are unavailable in the environment, state explicitly which checks ran and which could not run.

---

## 6. Jupyter Notebook Rules (`.ipynb`)

- Every `.ipynb` file must be **valid JSON** (`json.load` succeeds). Never commit 0-byte or 1-byte placeholder `.ipynb` files.
- Source cells must contain **zero** hardcoded local paths (`/Users/...`, `/home/...`, `C:\Users\...`).
- Saved cell outputs must **not** leak personal local paths or usernames (`/Users/tahamajs`, etc.) — sanitize or clear outputs before committing.
- Prefer committing clean notebooks without stale traceback/error outputs when updating a notebook.
- Always parse and serialize `.ipynb` with Python's `json` module (never regex/sed on raw `.ipynb` text) to preserve valid JSON.

---

## 7. LaTeX & Documentation Rules

- Root `README.md` and every top-level folder `README.md` must match the **actual** directory tree, filenames, and file counts.
- Do not leave multiple overlapping quickstart/guide docs in the same assignment folder when updating documentation; consolidate into a single clear `README.md`.
- LaTeX reports must not contain hardcoded local paths, unused `\todo` macros, or stale references to deleted directories.
- Never commit LaTeX build artifacts (`*.aux`, `*.bbl`, `*.blg`, `*.fls`, `*.fdb_latexmk`, `*.lof`, `*.lot`, `*.out`, `*.toc`, `*.xdv`).
- Never leave stray XML/HTML draft dumps (`*_tmp.html`).

---

## 8. Git & Multi-Agent Workflow Rules

- **Branching:** perform broad cleanups or refactors on a dedicated branch (e.g., `chore/repo-cleanup`); never force-push or rewrite shared git history unless explicitly asked.
- **Multi-agent parallel execution:**
  - Assign **strictly disjoint directory ownership** to each subagent — zero overlapping files.
  - Perform all `git mv` / directory renames and `git rm` operations in the **coordinator** *before* launching parallel subagents so every agent sees stable paths.
  - **Only the coordinator** runs git write commands (`git add`, `git commit`, `git rm`, `git mv`, `git checkout`). Subagents must only edit files within their assigned directories.
  - After all subagents report back, the coordinator runs the full repo-wide verification checklist (Section 9) before staging and committing.
- **Clean staging:** before committing, confirm no junk files are staged (`__pycache__`, `*.pyc`, `events.out.tfevents*`, `.mplconfig/`, `*_tmp.html`, `*.aux`, `*.xdv`, `checkpoints/`).

---

## 9. Mandatory Verification Checklist

Run these checks from the repository root after any cleanup, refactor, or PR:

```bash
# 1. No tracked files violate .gitignore (target: 0)
git ls-files -i -c --exclude-standard

# 2. No stale/renamed directory or temp file references (target: 0)
rg -n 'Other_Assisments|Assignments1-50|CA_extra_versions|projects/grad_rl|projects/amasa/|README_tmp\.html|50_with_bothe_tmp\.html|DRL_S07_Q \.pdf|DRL_S9\.pdf|play \(1\)\.py' .

# 3. No hardcoded local paths outside notebooks (target: 0, except intentional citations/URLs)
rg -n --glob '!*.ipynb' '(/Users/|/home/[a-zA-Z0-9_-]+/|[A-Za-z]:\\Users\\|[A-Za-z]:/Users/|tahamajss-MacBook)' .

# 4. No LLM patch dumps, stray XML, or git conflict markers (target: 0)
rg -n '(\*\*\* End Patch|\*\*\* Begin Patch|</content>|<parameter name=|Please respond with the next message|<<<<<<< |>>>>>>> )' --glob '!*.pdf' --glob '!*.png' .

# 5. No double-import find/replace bugs (target: 0)
rg -n 'gymnasium as gymnasium|torch as torch|numpy as numpy' --glob '*.py' --glob '*.ipynb' .

# 6. No Windows-hostile colon filenames (target: 0)
git ls-files | grep -E ':'

# 7. Parse all .py files with ast.parse (target: 0 SyntaxErrors)
python3 - <<'EOF'
import ast, os
bad = []
for r, _, files in os.walk('.'):
    if '/.git' in r or r.startswith('./.git'):
        continue
    for fn in files:
        if not fn.endswith('.py'):
            continue
        p = os.path.join(r, fn)
        with open(p, encoding='utf-8', errors='ignore') as f:
            try:
                ast.parse(f.read(), p)
            except SyntaxError as e:
                bad.append((p, e.lineno, e.msg))
print(f"Syntax errors: {len(bad)}")
for item in bad:
    print(" ", item)
EOF

# 8. Validate all .ipynb files as JSON and check for leaked local paths (target: 0 errors, 0 leaks)
python3 - <<'EOF'
import json, os
bad, leaks = [], []
for r, _, files in os.walk('.'):
    if '/.git' in r or r.startswith('./.git'):
        continue
    for fn in files:
        if not fn.endswith('.ipynb'):
            continue
        p = os.path.join(r, fn)
        try:
            with open(p, encoding='utf-8', errors='ignore') as f:
                nb = json.load(f)
        except Exception as e:
            bad.append((p, str(e)))
            continue
        blob = json.dumps(nb)
        if '/Users/tahamajs' in blob or 'tahamajss-MacBook' in blob:
            leaks.append(p)
print(f"Invalid notebooks: {len(bad)}")
for item in bad: print(" ", item)
print(f"Local path leaks in notebooks: {len(leaks)}")
for item in leaks: print(" ", item)
EOF

# 9. Clean up any __pycache__ created by checks
find . -not -path './.git/*' -type d -name '__pycache__' -exec rm -rf {} +
```

---

## 10. Known Legacy Items (Requires Manual Review Before Deletion)

These items are intentionally documented rather than silently deleted because they may be referenced by external course instructions or grading scripts:

- `homeworks/HW*/Homework-*-Template.zip` (14 template archives kept alongside extracted folders).
- `Other_Assignments/berkeley-deep-RL-pytorch-solutions/hw1/cs285/{expert_data,policies/experts}/*.pkl`, `Other_Assignments/homework/hw1/experts/*.pkl`, and `Other_Assignments/homework_fall2022/hw1/cs285/{expert_data,policies/experts}/*.pkl` (CS285 reference expert datasets/policies).
- `Other_Assignments/homework/hw2/*_{Baseline,RTG,Vanilla}_*/vars.pkl` and `Other_Assignments/homework/hw3/ac_*/` (historical run artifacts outside `logs/` — review whether to keep or remove).
- `Other_Assignments/homework/hw1/` multiple overlapping guide docs (`FINAL_GUIDE.md`, `QUICK_REFERENCE.txt`, `READY_TO_RUN.md`, `RUN_ME.md`, `RUNNING_INSTRUCTIONS.md`, `START_HERE.txt`, `README.md`, `MUJOCO_SETUP.md`).
- `homeworks/HW10_Multi_Agent/` nested duplicate copies of `BootstrapDQN` and `HW10_PPO-RND` across `base_code/` and `code/Task 1 .../Homework-10/`.
- `archive/Solutions/CA13_Advanced_Model_Based_Hierarchical/CA13.ipynb` and `archive/Solutions/CA15_Model_Based_Hierarchical_RL/CA15.ipynb` (1-byte placeholder stubs referenced by `results/README.md` / `run.sh`).
- `archive/Solutions/CA06_Policy_Gradient_Modular/src/{data,losses}.py` (0-byte files).
- 25 legacy notebooks containing saved error tracebacks from earlier runs (re-run in a GPU/RL environment to regenerate clean outputs).
- `clean_grad_rl/report.tex` result tables intentionally left as empty templates until full multi-seed benchmarks are executed.
- `projects/amasa_clean/scripts/train_hierarchical.py:52` accesses `env.max_steps` directly (works on Gymnasium 0.29; use `env.unwrapped.max_steps` for Gymnasium ≥ 1.0).
- `projects/amasa_clean/scripts/common.py:48` constructs `SuturingEnv` with defaults for `nominal` without passing `cfg["env"]["safe_force"]` / `safe_corridor`.
