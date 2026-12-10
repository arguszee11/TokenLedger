# Lesson 2 — Never trust input

**Status:** ⏳ next
**Goal:** Diary files can contain mistakes (negative tokens, wrong status). Catch them instead of producing a wrong bill.

## What I will learn
- Pydantic v2 — runtime validation (Python's Zod).
- `ValidationError` — a clear message for each bad field.
- `Literal["ok", "error"]` — like a TS union type `"ok" | "error"`.
- pytest `parametrize` — run one test with many inputs (like Jest `test.each`).

## What I will build
Upgrade `LogRecord` in `models.py` from dataclass to a Pydantic model.

## Done when
A good line passes; 5+ bad lines each raise a clear error.

---
_Fill in after the lesson:_

## What I learned

## What I built

## Decisions & trade-offs

## JS → TS → Python

## Commands

## How we proved it works

## Mistakes I made

## Next
