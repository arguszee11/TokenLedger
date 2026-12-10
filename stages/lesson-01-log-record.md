# Lesson 1 — Describe one diary line

**Status:** ✅ done (2026-12-10)
**Goal:** give the program a "shape" for one diary line, before writing any logic.

## What I learned
- **Define the shape before the logic.** Plain JS passes loose objects (`record.inptu_tokens` → `undefined`, no warning). TS and Python let tools catch it.
- **`@dataclass`** — a decorator that writes the constructor (`__init__`), equality (`__eq__`) and printing (`__repr__`) for me.
- **`frozen=True`** — fields can't be changed after creation (like `readonly` on every field). A diary line is a fact; make facts immutable by default.
- **Type hints are NOT checked at runtime** — like TS types erased to JS. `LogRecord(model=123)` still runs. The checker is **mypy** (= `tsc`, Lesson 9). Outside data needs runtime validation → Lesson 2 (Pydantic = Zod).
- **Python syntax:** indentation instead of `{}`, `def`, explicit `self` (= `this`), `-> int` return type, `snake_case`, no `new`.
- **`datetime`** = JS `Date`. Always timezone-aware (UTC) to avoid time bugs.
- **Value equality:** two dataclasses with the same data are `==`. In JS `{a:1} === {a:1}` is `false`.
- **PEP 8** — Python's style guide: no space before `:` in `name: str`, blank line between fields and methods.
- **pytest** = Jest: `test_` functions, plain `assert`, `pytest.raises` = `toThrow`.

## JS → TS → Python
```js
// JS: no shape
const r = { model: "gpt-4o", inputTokens: 1200 };
```
```ts
// TS: shape checked by tsc
class LogRecord {
  constructor(readonly model: string, readonly inputTokens: number) {}
  totalTokens(): number { return this.inputTokens; }
}
```
```python
# Python: shape checked by mypy
@dataclass(frozen=True)
class LogRecord:
    model: str
    input_tokens: int

    def total_tokens(self) -> int:
        return self.input_tokens
```

## What I built
- `src/tokenledger/models.py` — `LogRecord` with the 8 fields from PRD §6.5 and `total_tokens()`.
- `tests/test_models.py` — 4 tests: fields readable, total tokens, value equality, cannot modify (frozen).
- Added pytest as a dev dependency: `uv add --dev pytest` (= `npm i -D jest`).

## Decisions & trade-offs
- **dataclass now, Pydantic next.** Dataclass: zero cost, no dependency, but trusts its input. Pydantic validates, costs some speed. Rule: plain classes inside, validation at the boundaries.
- **`timestamp: datetime`, not `str`.** Grouping by day later becomes `r.timestamp.date()` instead of string slicing.
- **`snake_case` field names** — Python convention, and matches the JSON keys exactly.

## How we proved it works
`uv run pytest` → `4 passed` ✅

## Mistakes I made (and fixed)
- Forgot `frozen=True` at first → added.
- Missed the `total_tokens` method → added; learned where methods go (inside the class, 4 spaces; body 8 spaces).
- Space before colon (`provider : str`) → PEP 8 says `provider: str`. Ruff will enforce this in Lesson 9.

## Next
Lesson 2 — upgrade `LogRecord` to Pydantic so bad lines are rejected with clear errors.
