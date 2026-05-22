# Research: sources/base-system/btrfs-progs/common/defs.h

- Purpose: Tiny shared constants header.
- Important symbols/config: `BTRFS_UUID_UNPARSED_SIZE` set to `37` (36 chars + NUL).
- Dependencies: None besides include guards.
- Integration role: Avoids duplicated magic constants where UUID strings are formatted/validated.
- Risks: If UUID formatting assumptions change, dependent length checks could silently break.
- Study notes: Used in argument type detection and output formatting modules.
