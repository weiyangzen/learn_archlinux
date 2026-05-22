# Research: sources/base-system/btrfs-progs/common/string-table.h

- Purpose: Declares string-table data model and APIs for formatted table output/cleanup.
- Important symbols/config: `struct string_table` (cols/rows/header rows/spacing/flexible cells), spacing enum, dump/clear convenience inlines for header/body.
- Dependencies: stdarg for vararg printer signature.
- Integration role: Public contract for modules producing human-readable table views.
- Risks: API exposes mutable raw cell model; callers can violate formatting conventions if they bypass helper functions.
- Study notes: Flexible-array allocation pattern in implementation keeps table metadata and cell pointers contiguous.
