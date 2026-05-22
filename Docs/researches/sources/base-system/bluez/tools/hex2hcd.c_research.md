# Research: sources/base-system/bluez/tools/hex2hcd.c

## Purpose
Converts Broadcom `.hex` firmware (Intel HEX records) into `.hcd` command streams and can also generate a version lookup table from firmware filenames.

## Important symbols and config
- Core parser: `process_record(...)`.
  - Validates Intel HEX format/checksum.
  - Handles record types:
    - `0x00` data: emits vendor opcode payload (`0x4c 0xfc ...`) with 32-bit address.
    - `0x01` EOF: emits end marker (`0x4e 0xfc 0x04 ff ff ff ff`).
    - `0x04` extended linear address: updates `upper_addr`.
- File conversion: `convert_file(input_path, output_path)` with size/progress consistency check.
- Version table mode:
  - Parses `BCM...hex` names into `ver_data` entries (`ver_parse_file`, `ver_parse_entry`).
  - Sorted unique insertion into linked list and C table output (`ver_print_table`).
- CLI options:
  - `-o/--output`, `-T/--table`, `-v/--version`, `-h/--help`.

## Dependencies
- Standard POSIX file and directory APIs (`open`, `read`, `write`, `stat`, `fdopendir`).
- `tools/missing.h` for portability helpers.
- No controller interaction; purely offline transformation.

## Integration role
- Build/packaging-time firmware preparation tool for Broadcom Bluetooth chipsets.
- Also supports maintenance tasks by emitting version mapping code from firmware inventories.

## Risks and edge cases
- Accepts only known Intel HEX record types; others fail hard.
- Conversion assumes Broadcom vendor command framing; not generic across vendors.
- Filename parser for version mode is strict and can silently skip non-matching naming schemes.
- `line_size` is fixed (1024), so unusually long HEX lines would truncate behavior.

## Study notes
- `process_record` is the authoritative format mapping for `.hex` to `.hcd` semantics.
- Table-generation mode is effectively a separate feature path and can be reviewed independently.
