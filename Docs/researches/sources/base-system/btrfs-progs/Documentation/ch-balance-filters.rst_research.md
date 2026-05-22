# Research: sources/base-system/btrfs-progs/Documentation/ch-balance-filters.rst
- Purpose: Formal reference for `btrfs balance` filter grammar and semantics.
- Important symbols/config: Filter families for `-d/-m/-s` (data/metadata/system), profile matching, usage ranges, devid, drange/vrange, convert, soft, stripes, and limit controls.
- Dependencies: Chunk tree state, profile support in kernel/progs, and sufficient temporary space during relocation.
- Integration role: Precision mechanism for scoped rebalance operations in production, migration, and remediation tasks.
- Risks: Incorrect filter predicates can move too much data or the wrong chunk classes, extending risk windows.
- Study notes: Build filter logic from smallest safe scope outward; verify command intent against expected chunk set before running.

