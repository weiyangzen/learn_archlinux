# Research: sources/base-system/bash/lib/intl/flexmember.h
- Purpose: Safe size/alignment macros for structs with flexible array members.
- Important symbols/config: `FLEXALIGNOF(type)`, `FLEXSIZEOF(type, member, n)`.
- Dependencies: `<stddef.h>` and compiler C11 `_Alignof` availability.
- Integration role: Utility for overflow/alignment-safe allocations in gnulib-style code.
- Risks: Macro misuse (non-byte `n`, wrong member) can still produce incorrect sizes.
- Study notes: Explains why `sizeof + n` and `offsetof + n` are insufficient on pre-C11/platform edge cases.
