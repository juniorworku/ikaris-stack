---
name: python-best-practices
description: Python best practices for typed, tested services and scripts. Use when reading or editing any .py file.
paths: ["**/*.py"]
disable-model-invocation: true
---

# Python best practices

Apply the [type-system-discipline](../../principles/principle-type-system-discipline.md) principle first. The project's own config (`pyproject.toml`, `ruff.toml`, `mypy` settings, `CLAUDE.md`) wins over this table.

| Rule | Summary |
|------|---------|
| Strict types | Annotate every function. Code passes `mypy --strict` (or the project's checker) with no new `# type: ignore`. An ignore names its error code and why the checker is wrong. |
| Closed variants | Model variants as a union of frozen dataclasses or `Literal` tags, not an optional-field bag. Match with `match` and end with `case _: assert_never(x)`. |
| `NewType` for meaning | Brand primitives that mean different things (`DeviceId = NewType("DeviceId", str)`). Create them only in the parse function. |
| Parse at the boundary | JSON, env vars, CLI args, WebSocket frames and DB rows go through one parse step (pydantic model, `TypedDict` plus validation, or a hand parser) into a domain type. `dict[str, Any]` stops at that parse. |
| No `Any` | External data is `object` until parsed. `cast()` only after validation, never as a parse. |
| Frozen by default | `@dataclass(frozen=True, slots=True)` for values. Mutable state lives in one owner. |
| Pure core | Business logic takes values and returns values. I/O, clocks and randomness enter as parameters, so tests pass fakes. |
| Async hygiene | Never block the event loop: no `time.sleep`, sync HTTP or sync file I/O in `async def`. Keep a reference to every task you create, and cancel it on shutdown. Use `asyncio.timeout` for every outward await. |
| Errors | Raise specific exceptions at the boundary. Catch only what you can handle. No bare `except:` and no `except Exception: pass`. |
| Real tests | `pytest`. Assert observable behavior. Fake the edges (clock, network, provider) with in-repo fakes, never the unit under test. No test may reach a real paid service. |
| Structured logs | `logging` with context fields, not `print`. Never log secrets, tokens or full request bodies. |
| Format and lint | Run the project's `ruff format` and `ruff check` (or its configured tools) before commit. Don't reformat files you didn't touch. |
| Tool calls | Run tools through the project's interpreter (`.venv/bin/python -m <tool>`), not a global one. |
