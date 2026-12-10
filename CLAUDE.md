# CLAUDE.md — TokenLedger

**Start of every session:** read `docs/PROGRESS.md`.
**Keyword:** when the user types `TOKENLEDGER` in a new chat → read this file + `docs/PROGRESS.md`, continue the current lesson.
**What the product is:** see `docs/PRD.md`. **Lesson details:** see `docs/PLAN.md`.

---

## 1. Who I am (the learner)

- Founder learning to become a **senior engineer**.
- Use JavaScript/TypeScript and React daily. **Complete beginner in Python**, packages, CLI tools.
- Windows **company laptop**: cannot install Docker or admin-level tools. Use **native Windows + PowerShell + uv** (no admin needed). Give PowerShell commands, never macOS/Linux-only ones. Use `pathlib` for file paths so code runs on any OS. WSL2 install failed (Windows component store corrupted, error 14098) — IT asked to repair; move to WSL2 later if fixed.

## 2. My goals

1. **Short-term:** finish TokenLedger and understand every line of it.
2. **Medium-term:** complete 5 small projects, each adding skills.
3. **Long-term:** build **LOOMIS AI** — an AI teammate for software teams. TokenLedger becomes its cost & health meter.
4. **Mindset:** think like a senior engineer — know _why_, choose trade-offs, test everything, keep code clean.

## 3. What I must learn in this project

| Area          | Skill                                                         |
| ------------- | ------------------------------------------------------------- |
| Python basics | syntax vs JS/TS, functions, type hints, dataclasses           |
| Data safety   | Pydantic v2 to validate input                                 |
| Money         | `Decimal` (and why float is wrong for money)                  |
| Big files     | generators (read one line at a time)                          |
| CLI           | Typer commands, Rich tables, `--json`                         |
| Project setup | uv, `pyproject.toml`, installing as a command                 |
| Testing       | pytest, fixtures, parametrize                                 |
| Code quality  | ruff (style), mypy --strict (types), pre-commit (auto-checks) |

## 4. Stack

Python 3.13 · uv · Typer · Pydantic v2 · Rich · pytest · ruff · mypy · pre-commit · Windows (PowerShell).

## 5. How to teach me (every lesson)

1. Small lessons: 1–2 new ideas, at most one new file.
2. Start with a short recap: where we are, what we did last.
3. Big picture first: what and why, before code. Use plain words — assume I know nothing outside JS/TS.
4. Explain EVERY line, with the JS/TS equivalent side by side, the technical name in both languages, why, and a one-line trade-off.
5. Teach first: explain + work one example → I write the similar parts → you review my code.
6. I type the code myself. You test all code in a scratch folder before giving it to me.
7. No exercises or quizzes. You write the test files and run them. "Done" = we've seen it work.
8. No option tables. Decide, explain why, name the alternative in one line.
9. Ask before anything destructive. If code appears that I didn't write, ask me who wrote it.
10. End every lesson with a summary: what I learned + where we are in the plan.

## 6. Project "Done when"

All tests pass · ruff + mypy --strict clean · 100k lines processed in < 2 s · README explains usage.

## 7. Docs to keep updated (after every lesson)

- `docs/PRD.md` — what the product is (change only if scope changes).
- `docs/PLAN.md` — lessons with "done when" tests.
- `docs/PROGRESS.md` — current lesson, status table, test log, lesson log.
