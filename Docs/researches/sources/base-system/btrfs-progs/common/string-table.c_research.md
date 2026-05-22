# Research: sources/base-system/btrfs-progs/common/string-table.c

- Purpose: Lightweight dynamic string table for aligned textual reporting.
- Important symbols/config: `table_create`, `table_printf/table_vprintf`, `table_dump_range`, `table_clear_range`, `table_free`; formatting controls via first-character markers (`<`, `>`, `=`, `*C`) and spacing mode.
- Dependencies: `string-table.h`, logging/util macros (`max_t`, `min_t`), libc allocation/printf.
- Integration role: Shared presentation helper for tabular command outputs.
- Risks: `table_vprintf` uses fixed 100-byte cell buffer, so long values are truncated; no per-cell dynamic growth.
- Study notes: Column widths are prescanned (up to min(nrows, max(100,to))) to produce consistent alignment.
