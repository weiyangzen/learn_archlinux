# Research: sources/arch-packaging/archinstall/archinstall/tui/result.py

## Purpose
Provides a typed result envelope for TUI interactions, encoding user intent (`Selection`, `Skip`, `Reset`) plus either raw data or selected `MenuItem` objects.

## Important symbols/config
- `ResultType` enum: `Selection`, `Skip`, `Reset`.
- Generic dataclass `Result[ValueT]` with fields:
  - `type_`: operation status.
  - `_data`: scalar/list payload.
  - `_item`: selected `MenuItem` or list of items.
- Constructors:
  - `true()`, `false()` convenience boolean selections.
  - `reset()`, `skip()`, `selection(value)`.
- Access helpers:
  - `has_data()`, `has_value()`.
  - `item()` / `items()` strict type checks.
  - `get_value()` / `get_values()` resolve from `_item` first, then `_data`.

## Dependencies
- Imports `MenuItem` model from `archinstall.tui.menu_item`.
- Uses dataclass, enum, and typing (`Self`, `cast`).

## Integration role
- Common handoff object between screen components and caller logic.
- Normalizes diverse interaction outputs (single select, multi select, direct input, cancel/reset semantics) into one API.

## Risks
- Internal state allows both `_data` and `_item`; callers must follow intended usage to avoid ambiguous states.
- `true()` and `false()` use type ignores, signaling slight mismatch with strict generic typing.
- `get_values()` asserts `_data` is list when `_item` is absent; malformed construction can trigger assertion/runtime errors.

## Study notes
- Accessors intentionally raise `ValueError` on wrong shape to surface integration mistakes early.
- Design favors runtime validation over a stricter tagged-union type model.
