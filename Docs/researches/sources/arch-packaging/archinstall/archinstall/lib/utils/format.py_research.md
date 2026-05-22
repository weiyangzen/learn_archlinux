# Research: sources/arch-packaging/archinstall/archinstall/lib/utils/format.py

## Purpose
Implements CLI/TUI-oriented text formatting utilities for key-value blocks, fixed-width columns, and generic object tables.

## Important symbols / config
- `as_key_value_pair(entries, ignore_empty=True) -> str`
- `as_columns(entries, cols) -> str`
- `_get_values(o, class_formatter=None, filter_list=[]) -> dict[str, Any]`
- `as_table(obj, class_formatter=None, filter_list=[], capitalize=False) -> str`

Key behaviors:
- `as_key_value_pair` renders via `BaseRichTable`, title-cases keys, maps bool to `Yes/No`, joins list values with indented new lines.
- `as_columns` chunks items by requested column count and prints each column with width `30`.
- `_get_values` resolves record payload from (in order): custom formatter, `table_data()`, `json()`, `dataclasses.asdict`, or `__dict__`.
- `as_table` auto-detects column widths, supports optional field filter, optional header capitalization, right-aligns numeric-looking values, and treats `!` in key names as masking marker.

## Dependencies
- Standard library: `collections.abc.Callable`, `dataclasses`, `typing`.
- Internal imports:
  - `archinstall.lib.utils.encoding` (`unicode_ljust`, `unicode_rjust`)
  - `archinstall.tui.rich.BaseRichTable`

## Integration role
- Core formatting bridge between data objects/config structures and human-readable installer output.
- Reused by higher-level flows to keep output consistent across plain tables and rich-rendered key/value sections.

## Risks
- Mutable default arguments (`filter_list=[]`) in `_get_values` and `as_table` are a known Python footgun.
- Dynamic formatter dispatch (`class_formatter` as string/callable) can fail at runtime and is only lightly validated.
- Masking convention with `!` depends on caller-provided key naming; mismatch with real field names can produce layout issues or key lookup errors.
- Numeric detection via `str.isnumeric()` is simplistic for signed/decimal formats.

## Study notes
- This module is intentionally flexible, but stronger typing/protocols for `table_data/json` providers would reduce runtime ambiguity.
- Unicode-aware padding import is a strong choice for multilingual terminal environments.
