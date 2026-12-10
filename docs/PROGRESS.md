# TokenLedger — Progress

**Current lesson:** 0 — Setup (Windows, uv)
**Status:** WSL2 failed → native Windows. Next: install uv
**Last updated:** 2026-12-10

## Overall checklist (project "Done when")
- [ ] All tests pass
- [ ] ruff clean
- [ ] mypy --strict clean
- [ ] 100k lines processed in < 2 s
- [ ] README explains usage

## Lesson status
| # | Lesson | What I learn | Status |
|---|--------|--------------|--------|
| 0 | Setup | PowerShell, uv, Python 3.13 | ⏳ in progress |
| 1 | The log record | Python vs JS/TS, functions, type hints, dataclass | ⬜ |
| 2 | Validating input | Pydantic v2 | ⬜ |
| 3 | Money & prices | Decimal, settings file | ⬜ |
| 4 | Reading big files | generators, pytest fixtures | ⬜ |
| 5 | Adding up costs | dicts, per model/feature/day, parametrize | ⬜ |
| 6 | Speed & budget | p50/p95, error rate, budget warning | ⬜ |
| 7 | The command | Typer, Rich table, --json | ⬜ |
| 8 | Fake data & speed | 100k-line generator, timing | ⬜ |
| 9 | Quality gates | ruff, mypy --strict, pre-commit | ⬜ |
| 10 | Ship it | README, install from GitHub | ⬜ |

Legend: ⬜ not started · ⏳ next / in progress · ✅ done

## Test log
| Date | Lesson | Command | Result |
|------|--------|---------|--------|
| 2026-12-10 | 0 | `wsl --status` | WSL not installed |
| 2026-12-10 | 0 | `wsl --install -d Ubuntu` | ❌ Error 14098: component store corrupted (VirtualMachinePlatform) |

## Lesson log
- **2026-12-09** — Defined the project. Wrote PRD (what/why/how, where the diary comes from, glossary), CLAUDE.md (goals & teaching rules), detailed PLAN, PROGRESS. Added p50/p95 explanation. Docs ready.
- **2026-12-10** — Learned what an OS, Linux, Ubuntu and WSL2 are and why devs use them. WSL2 install failed (Windows component store corrupted) → asked IT to repair. Decided: continue on native Windows + PowerShell + uv; move to WSL2 later if fixed.
