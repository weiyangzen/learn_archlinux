# Research: sources/base-system/bluez/monitor/display.h

## Purpose
Defines display primitives: color constants, formatted print macros, hexdump helpers, bitfield printing, and pager-related API declarations.

## Important Symbols / Config
- Color mode enum: `COLOR_AUTO`, `COLOR_ALWAYS`, `COLOR_NEVER`.
- ANSI color string constants (`COLOR_*`).
- Core macros:
- `print_indent`, `print_text`, `print_field`.
- Inline helpers:
- `print_bitfield()`, `print_hexdump()`, `print_hex_field()`.
- Terminal defaults: `FALLBACK_TERMINAL_WIDTH`.

## Dependencies
- `stdbool.h`, `inttypes.h`, `ctype.h`, and `use_color()` from implementation.

## Integration Role
- Ubiquitous output abstraction used by virtually all monitor protocol decoders.
- Standardizes indentation/color semantics across modules.

## Risks
- Macro-based formatting depends on caller-supplied format strings and types; misuse can produce runtime formatting issues.
- ANSI escape use assumes capable terminal unless color is disabled.

## Study Notes
- Hexdump routine prints 16-byte rows with ASCII gutter, matching packet-analysis conventions.
