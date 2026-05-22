# Research: sources/base-system/btrfs-progs/common/units.h

## Purpose
Declares unit-mode bitfield definitions and formatting/parser APIs for size output.

## Important Symbols/Config
- Base constants: `UNITS_BYTES`, `UNITS_KBYTES`, `UNITS_MBYTES`, `UNITS_GBYTES`, `UNITS_TBYTES`.
- Mode flags shifted by `UNITS_MODE_SHIFT` (`UNITS_RAW`, `UNITS_BINARY`, `UNITS_DECIMAL`, `UNITS_NEGATIVE`).
- Macros: `UNITS_MODE_MASK`, `UNITS_DEFAULT`, `UNITS_HUMAN_*`.
- APIs: `pretty_size_mode`, `pretty_size_snprintf`, `units_set_mode`, `units_set_base`, `get_unit_mode_from_arg`.

## Dependencies
- `kerncompat.h` and `<stddef.h>` for common types.

## Integration Role
Provides the public contract for consistent human-readable/raw size display behavior across CLI commands.

## Risks
- Mixed bitfield encoding requires careful mask handling; misuse can create invalid modes.
- `UNITS_NEGATIVE` is interpretation-only and requires caller to pass signed payload in `u64` form.

## Study Notes
The header encodes both display base and style in one integer; unit tests should validate each combination used by commands.
