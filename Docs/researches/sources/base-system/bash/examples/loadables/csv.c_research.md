# Research: sources/base-system/bash/examples/loadables/csv.c

## Purpose
`csv` builtin parses one CSV record string into an indexed Bash array.

## Important Symbols/Config
- Default target array: `CSV` (`-a ARRAY` overrides).
- `csvsplit` implements RFC4180-like parsing for comma delimiter and doubled quote escapes.
- Recreates/flushes target array before assignment.

## Dependencies
- Requires `ARRAY_VARS`; otherwise errors out.
- Bash array APIs: `find_or_make_array_variable`, `bind_array_element`, `array_flush`.

## Integration Role
Provides lightweight structured parsing for CSV lines in shell pipelines without external tools.

## Risks
- Parsing is single-line only; no multiline quoted field support.
- Non-comma delimiters are unsupported here (handled by `dsv` instead).

## Study Notes
Pairs with `dsv.c`; this file is the strict CSV-specialized variant.
