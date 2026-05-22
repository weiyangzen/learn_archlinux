# Research: sources/base-system/bluez/tools/bcmfw.c

## Purpose
`bcmfw` is a Broadcom firmware file analyzer that parses command records and prints opcode/length details.

## Important Symbols and Config
- Parsing loop: `analyze_memory()` reads `(opcode, plen)` triplets.
- Known opcode formatting: `0xfc4c` (`Write_RAM`) and `0xfc4e` (`Launch_RAM`).
- File mapping via `mmap` in `analyze_file()`.

## Dependencies
- Standard POSIX file APIs (`open`, `fstat`, `mmap`, `munmap`).

## Integration Role
- Offline diagnostics helper for Broadcom firmware binary payload inspection.

## Risks
- Parser prints command details but has narrow semantic validation.
- `print_cmd` assumes enough payload bytes for address fields.

## Study Notes
- Handles multiple input files in one invocation.
- Treats short record tails as corruption and stops analysis.
