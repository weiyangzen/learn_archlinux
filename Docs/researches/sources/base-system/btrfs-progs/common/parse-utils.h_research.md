# Research: sources/base-system/btrfs-progs/common/parse-utils.h

- Purpose: Declarations for shared argument parsing helpers.
- Important symbols/config: numeric, range, profile, qgroup, tree-id, checksum/compression parser prototypes plus `fls64`.
- Dependencies: `kerncompat.h` and checksum enum definitions from included types.
- Integration role: Provides common parsing API used by command option handlers.
- Risks: Header alone cannot express which functions may terminate process on invalid input; callers must know implementation semantics.
- Study notes: Function set reflects actual CLI option grammar surfaces used across commands.
