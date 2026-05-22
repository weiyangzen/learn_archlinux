# Research: sources/base-system/btrfs-progs/Documentation/btrfs-find-root.rst
- Purpose: Documents `btrfs-find-root`, a low-level recovery helper to locate historical/alternative tree roots from damaged metadata.
- Important symbols/config: Focus on root bytenr, generation values, and candidate root listings used to guide forensic recovery steps.
- Dependencies: Depends on raw block device access and understanding of Btrfs tree structures; typically used with other inspect/rescue tools.
- Integration role: Niche recovery utility during post-corruption triage when normal mount/check paths fail.
- Risks: Output is diagnostic, not a direct repair action, and can be misinterpreted without tree-generation context; wrong follow-up actions can worsen recoverability.
- Study notes: Treat as expert-only workflow and cross-check findings with `btrfs inspect-internal` and `btrfs restore` before any write operation.

