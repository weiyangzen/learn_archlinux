# Research: sources/base-system/btrfs-progs/common/cpu-utils.h

- Purpose: Public enum/API for CPU capability discovery and feature checks.
- Important symbols/config: `enum cpu_feature` bit definitions (`SSE2`, `SSSE3`, `SSE41`, `SSE42`, `PCLMUL`, `SHA`, `AVX`, `AVX2`), globals for current/original flags, inline `cpu_has_feature`.
- Dependencies: Requires implementations in `cpu-utils.c`; portable inclusion via simple C types.
- Integration role: Standardizes feature probes for callers that select optimized algorithms.
- Risks: Enum/mask design assumes `unsigned long` storage and <= word-size bit count.
- Study notes: `CPU_FLAG_NONE` is part of enum bit sequence and doubles as zero baseline.
