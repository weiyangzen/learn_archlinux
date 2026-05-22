# Research: sources/base-system/btrfs-progs/common/format-output.c

- Purpose: Unified text/JSON output formatter driven by row specifications and nested group state.
- Important symbols/config: `fmt_start/end`, `fmt_print`, group/list helpers, `rowspec` format dispatch (`%printf`, `bool`, `str`, `uuid`, `date-time`, `duration`, `size`, etc.), JSON nesting limit enforcement (`JSON_NESTING_LIMIT`).
- Dependencies: global command config (`bconf.output_format`), UUID/time/unit utilities, `messages` for fatal internal errors.
- Integration role: Common rendering backend for many CLI commands, ensuring consistent key naming and machine-readable JSON.
- Risks: Unknown keys/formats are fatal (`exit(1)`); strict nesting constraints can terminate output on programmer error.
- Study notes: String escaping is explicit and robust for control characters; null UUIDs are printed as unquoted `null` in JSON mode.
