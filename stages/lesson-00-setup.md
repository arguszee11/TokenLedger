# Lesson 0 — Setup

**Status:** ✅ done (2026-12-10)
**Goal:** install the tools before writing code — set up the kitchen before cooking.

## What I learned
- **Terminal (PowerShell):** the text window where I type commands.
- **OS / Linux / Ubuntu / WSL2:** WSL2 runs real Linux inside Windows. Useful later (servers, Docker), not needed for TokenLedger.
- **uv:** one tool that replaces `nvm` + `npm` + `npx` — installs Python, packages, and runs commands. No admin rights needed.
- **Interpreter vs virtual environment:**
  - Python itself is installed **once per user** in uv's folder (like Node via `nvm`).
  - Each project gets its own **`.venv`** folder with its own packages (like `node_modules`).
- **`pyproject.toml`** = Python's `package.json`. **`.python-version`** = `.nvmrc`. **`uv.lock`** = `package-lock.json`.

## Why per-project environments (not one system Python)
1. Different projects need different Python versions.
2. Packages would clash in one global pile (like `npm install -g` for everything).
3. Reproducible: anyone (or CI) rebuilds the exact same setup.
4. No admin rights needed — everything lives in my user folder.
5. Easy reset: delete `.venv`, run `uv sync`.

Trade-off: a bit more disk per project; uv keeps it small with a shared cache.

## What I built
- Installed uv and Python 3.13.
- Created the project with `uv init --package` → `pyproject.toml`, `.python-version`, `src/tokenledger/__init__.py`.

## Decisions & trade-offs
- **Native Windows instead of WSL2.** WSL2 install failed (error 14098, component store corrupted; IT asked to repair). Native Windows has fewer layers and needs no admin. Alternative: WSL2 — better for servers/Docker, postponed to LOOMIS AI.
- **`--package` layout (`src/tokenledger/`).** Needed so `tokenledger` can be installed as a real command in Lesson 10. Alternative: flat script layout — simpler, but not installable.

## Commands
| Command | What it does | JS equivalent |
|---|---|---|
| `irm https://astral.sh/uv/install.ps1 \| iex` | download + run uv installer | `curl … \| sh` |
| `uv python install 3.13` | install Python 3.13 | `nvm install 20` |
| `uv init --package --name tokenledger --python 3.13 .` | create the project | `npm init` |
| `uv run python --version` | run with the project's Python | `npx …` |

## How we proved it works
`uv run python --version` → `Python 3.13.x` ✅

## Mistakes / problems
- `wsl --install -d Ubuntu` → error 14098. Switched plan instead of fighting the company laptop.

## Next
Lesson 1 — describe one diary line.
