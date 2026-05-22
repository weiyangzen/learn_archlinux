# Research: sources/base-system/btrfs-progs/common/units.c

## Purpose
Implements size formatting and command-line unit-mode parsing (raw, binary IEC, decimal SI, base overrides) used by human-readable output paths.

## Important Symbols/Config
- `pretty_size_mode(...)`: thread-local rotating buffer wrapper around `pretty_size_snprintf` (10 slots).
- `pretty_size_snprintf(...)`: core converter for fixed/base-selected/human-readable values; supports `UNITS_NEGATIVE` interpretation.
- Unit suffix tables:
- binary: `B, KiB, MiB, ...`
- decimal: `B, kB, MB, ...`
- `units_set_mode`, `units_set_base`: bitfield mutators for combined mode/base value.
- `get_unit_mode_from_arg(...)`: parses long/short CLI options, nulls consumed args, compacts `argv` and updates `argc`.

## Dependencies
- `common/units.h` constants.
- `common/messages.h` for internal error reporting/assert paths.
- libc string/stdio.

## Integration Role
Shared formatting/parser backend for commands like `filesystem df` and other size-reporting outputs.

## Risks
- `pretty_size_mode` rotating static buffer is thread-local but still limited to 10 concurrent uses in one expression.
- Uses `float` for fraction rendering; precision loss possible for very large values.
- `get_unit_mode_from_arg` mutates argv in place, which can surprise callers expecting immutable argument arrays.

## Study Notes
Prefer `pretty_size_snprintf` when caller controls destination buffer lifetime; reserve `pretty_size_mode` for simple logging.
