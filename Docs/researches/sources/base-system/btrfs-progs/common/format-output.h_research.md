# Research: sources/base-system/btrfs-progs/common/format-output.h

- Purpose: Defines output schema descriptors and formatter context API.
- Important symbols/config: `struct rowspec` key/fmt mappings, `enum json_type`, `struct format_ctx` state arrays, helper prototypes for start/end/print and group boundaries.
- Dependencies: standard bool/size headers and consumers that provide rowspec tables.
- Integration role: Contract for command modules to declare output fields once and support both text and JSON rendering.
- Risks: `rowspec` correctness is critical; bad format strings or mismatched varargs types can cause runtime faults.
- Study notes: `ROWSPEC_END` sentinel macro is required for safe iteration in `fmt_print`.
