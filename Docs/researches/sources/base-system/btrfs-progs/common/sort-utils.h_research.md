# Research: sources/base-system/btrfs-progs/common/sort-utils.h

- Purpose: Type definitions and API for comparator composition and sort-key metadata.
- Important symbols/config: `struct sortdef {name,desc,comp,id}`, `struct compare` state (`comp[]`, `invert_map`, `count`), function pointer typedefs for plain and re-entrant comparators, `SORT_MAX_KEYS`.
- Dependencies: `stdbool.h` and Android compat shim for `qsort_r` availability.
- Integration role: Declarative layer enabling commands to define sortable fields and parse user sort expressions.
- Risks: Duplicate `SORTDEF_END` macro definition appears twice; harmless but noisy and can confuse maintainers.
- Study notes: Header contains a practical usage example demonstrating integration with `qsort_r`.
