# TokenLedger — Lesson Plan

Each lesson: 1–2 new ideas, at most one new file. You type the code. "Done when" = we've **seen it work**.
For what the product is, read `docs/PRD.md` first.

## Final folder layout (where we are heading)
```
TokenLedger/
├── CLAUDE.md                 # rules + goals for our sessions
├── README.md                 # user guide (Lesson 10)
├── pyproject.toml            # like package.json (Lesson 0)
├── pricing.toml              # model prices + budget (Lesson 3)
├── .pre-commit-config.yaml   # auto-checks (Lesson 9)
├── docs/                     # PRD, PLAN, PROGRESS
├── src/tokenledger/
│   ├── models.py             # what one diary line looks like (L1–2)
│   ├── pricing.py            # prices + cost math (L3)
│   ├── reader.py             # read diary line by line (L4)
│   ├── report.py             # add up totals, speed, budget (L5–6)
│   └── cli.py                # the `tokenledger` command (L7)
├── scripts/generate_logs.py  # fake data maker (L8)
└── tests/                    # checks that prove it works
```

---

## Lesson 0 — Setup your laptop
**Why:** before writing code, you need the tools installed — like setting up a kitchen before cooking.
**You will:**
1. ~~Install WSL2~~ — tried; failed with a Windows error (14098). Using native Windows instead.
2. Install **uv** in PowerShell, in your user folder (no admin). uv also installs Python for you.
3. Install Python 3.13 with uv.
4. Create the project with `uv init` → get `pyproject.toml`.

**Learn:** what a terminal (PowerShell), WSL, uv and `pyproject.toml` are.
**Done when:** `uv run python --version` prints 3.13.

## Lesson 1 — Python vs JS/TS: describe one diary line
**Why:** the program needs a "shape" for one diary line, like a TypeScript `interface`.
**Learn:** Python syntax compared with JS/TS, indentation, functions (`def` vs `function`), type hints (`: int` vs `: number`), `@dataclass`.
**File:** `src/tokenledger/models.py`
**Done when:** a test builds a `LogRecord` and reads its fields — `uv run pytest` green.

## Lesson 2 — Never trust input: validation
**Why:** diary files can contain mistakes (negative tokens, wrong status). We must catch them.
**Learn:** Pydantic v2 (like Zod in TS), `ValidationError`, pytest `parametrize` (run one test with many inputs).
**File:** `models.py` (upgrade dataclass → Pydantic model)
**Done when:** good line passes; 5+ bad lines each raise a clear error.

## Lesson 3 — Money done right
**Why:** `0.1 + 0.2 = 0.30000000000000004` in both JS and Python. Over millions of calls, cents get lost.
**Learn:** `Decimal` (exact numbers), reading a TOML settings file, cost formula.
**Files:** `src/tokenledger/pricing.py`, `pricing.toml`
**Done when:** test shows the float bug; cost of a known call is exactly right; unknown model gives a clear error.

## Lesson 4 — Reading huge files safely
**Why:** a diary can be gigabytes. Loading it all at once can crash the computer.
**Learn:** generators & `yield` (read one line at a time, like a JS iterator), pytest fixtures + temp files.
**File:** `src/tokenledger/reader.py`
**Done when:** test reads a small fixture file; a broken line is reported with its line number, not a crash.

## Lesson 5 — Adding up costs
**Why:** this is the core answer: cost per model, per feature, per day.
**Learn:** dictionaries (like JS objects/Map), `defaultdict`, loops.
**File:** `src/tokenledger/report.py`
**Done when:** parametrized tests on a known small dataset give exact totals.

## Lesson 6 — Speed, errors, budget
**Why:** cost isn't everything — slow or failing AI hurts users; budgets protect the company.
**Learn:** p50/p95 percentiles, error rate, budget comparison.
**File:** `report.py` (extend)
**Done when:** known speeds → known p50/p95; over budget → warning appears.

## Lesson 7 — The command you type
**Why:** turn our code into a real tool: `tokenledger report calls.jsonl`.
**Learn:** Typer (like `commander` in JS), Rich tables, `--json` flag, registering the command in `pyproject.toml`.
**File:** `src/tokenledger/cli.py`
**Done when:** command prints the table; `--json` output is valid JSON; CLI test passes.

## Lesson 8 — Fake data and speed
**Why:** prove it's fast on 100,000 lines without real company data.
**Learn:** random data, writing files, measuring time, finding slow parts.
**File:** `scripts/generate_logs.py`
**Done when:** 100k lines generated; report runs in < 2 seconds (measured).

## Lesson 9 — Quality gates
**Why:** senior engineers let robots check style and types automatically.
**Learn:** ruff (style + lint, like ESLint + Prettier), mypy --strict (like `tsc --strict`), pre-commit hooks (like husky).
**File:** `.pre-commit-config.yaml`
**Done when:** ruff and mypy are clean; badly formatted code is caught automatically.

## Lesson 10 — Ship it
**Why:** a tool nobody can install is useless.
**Learn:** writing a README, installing from GitHub with `uv tool install`.
**File:** `README.md`
**Done when:** every project "Done when" in PRD §9 is true.
