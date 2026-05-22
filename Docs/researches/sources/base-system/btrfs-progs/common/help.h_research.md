# Research: sources/base-system/btrfs-progs/common/help.h

- Purpose: Declarations and formatting macros for CLI help/usage framework.
- Important symbols/config: getopt value constants (`GETOPT_VAL_*`), help layout constants, `OPTLINE`/`HELPINFO_*` insertion macros, `format_desc`, function prototypes for usage/help/check helpers.
- Dependencies: `limits.h`, `stdbool.h`, and command metadata types.
- Integration role: Standardized toolkit for building command help text with consistent option layout.
- Risks: Macro-driven text conventions are fragile if command usage arrays do not follow expected structure.
- Study notes: Encodes shared unit-format option help blocks to avoid per-command duplication.
