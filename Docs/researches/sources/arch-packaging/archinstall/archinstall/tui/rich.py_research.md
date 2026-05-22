# Research: sources/arch-packaging/archinstall/archinstall/tui/rich.py

## Purpose
Adds a small helper wrapper around `rich.table.Table` for generating plain string output from a configured table style.

## Important symbols/config
- `BaseRichTable(RichTable)`:
  - Constructor defaults: `box.SIMPLE`, `show_header=False`, `pad_edge=False`, `show_edge=False`.
  - `stringify()`: renders the table to `StringIO` through `Console(..., highlight=False)` and returns the resulting text.

## Dependencies
- External: `rich` (`box`, `Console`, `Table`).
- Standard library: `io.StringIO`.

## Integration role
- Utility layer for non-interactive text formatting where a rich table should be captured as a string (e.g., previews, logs, summaries).
- Keeps visual configuration centralized for consistent minimal table rendering.

## Risks
- Hardcoded styling means callers needing headers/edges must subclass or override behavior.
- Console rendering output can vary subtly across `rich` versions or terminal capabilities.

## Study notes
- Module is intentionally small and stateless.
- `highlight=False` avoids color/markup noise in generated string output.
