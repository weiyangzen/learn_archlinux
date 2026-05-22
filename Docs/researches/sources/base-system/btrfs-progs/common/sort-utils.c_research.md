# Research: sources/base-system/btrfs-progs/common/sort-utils.c

- Purpose: Multi-key comparator composition framework for qsort-style sorting with optional descending flags.
- Important symbols/config: `compare_init`, `compare_add_sort_key`, `compare_add_sort_id`, `compare_cmp_multi`, key parser `compare_parse_key_to_id`, lookup helpers (`compare_key_id`, `compare_id_name`, `compare_has_id`), setup helper `compare_setup_sort`.
- Dependencies: definitions in `sort-utils.h`, case-insensitive string helpers, error reporting.
- Integration role: Lets command code expose user-selectable sort keys while reusing one comparator engine.
- Risks: Current `compare_add_sort_key/id` returns 0 even when key not found (falls through), which can hide invalid configuration unless separately validated.
- Study notes: `invert_map` bitmask tracks per-key descending order and is applied only after non-zero comparator result.
