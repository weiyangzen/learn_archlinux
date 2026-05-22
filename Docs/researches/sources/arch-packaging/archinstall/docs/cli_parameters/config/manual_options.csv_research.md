# Research: sources/arch-packaging/archinstall/docs/cli_parameters/config/manual_options.csv

## Purpose
Provides the compact option table for each `device_modifications` entry used by `manual_partitioning` mode in `disk_config`.

## Important Symbols / Config Surface
- Columns: `Key`, `Value(s)`, `Description`, `Required`
- Defined keys:
1. `device` (`str`, required)
2. `partitions` (`[ {key: val} ]`, required)
3. `wipe` (`bool`, optional)

## Dependencies
- Included by `disk_config.rst` via Sphinx `csv-table` directive.
- Semantics depend on larger partition object schema shown in filesystem examples (FAT32/EXT4/BTRFS).

## Integration Role
- Serves as the minimal manual partitioning device-level contract.
- Complements, but does not fully replace, detailed per-partition fields described elsewhere.

## Risks / Caveats
- `partitions` value type is intentionally generic and underspecified here; consumers must consult broader docs or generated configs.
- `Required` capitalization is mixed (`yes`/`No`), which can be misleading if parsed mechanically.

## Study Notes
- Treat this file as a high-level schema index; use interactive-generated JSON for precise field shapes in complex storage plans.
