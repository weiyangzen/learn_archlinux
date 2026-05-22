# Research: sources/base-system/btrfs-progs/Documentation/ch-balance-intro.rst
- Purpose: Conceptual introduction to Btrfs balance, explaining why and when chunk relocation is necessary.
- Important symbols/config: Distinguishes profile conversion, reclaim/rewrite behavior, and relation to allocation/fragmentation states.
- Dependencies: Depends on understanding of chunks, block groups, and profile definitions.
- Integration role: Decision primer used before applying filter-specific operations.
- Risks: Treating balance as routine defrag equivalent can cause avoidable IO load and operational risk.
- Study notes: Balance should be goal-driven (profile change, reclaim, targeted cleanup), not default maintenance noise.

