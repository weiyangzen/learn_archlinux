# Research: sources/base-system/btrfs-progs/Documentation/ch-convert-intro.rst
- Purpose: Introduces filesystem conversion into Btrfs (notably ext-family conversion workflow) and rollback context.
- Important symbols/config: Conversion staging artifacts, preserved original metadata areas, and constraints around post-convert modifications/rollback viability.
- Dependencies: Source filesystem health, free space headroom, and compatible conversion tooling.
- Integration role: Migration bridge for adopting Btrfs without immediate reformat/redeploy.
- Risks: Assuming rollback remains available after aggressive post-convert operations is a common mistake.
- Study notes: Snapshot and external backup strategy should be defined before conversion, not after.

