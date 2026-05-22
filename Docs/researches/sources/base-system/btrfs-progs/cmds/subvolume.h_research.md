# Research: `sources/base-system/btrfs-progs/cmds/subvolume.h`

## Purpose
Minimal header that exposes the subvolume output schema symbol to other command implementations.

## Important symbols and config
- Forward declaration: `struct rowspec;`
- Exported symbol: `extern const struct rowspec btrfs_subvolume_rowspec[];`
- Include guard: `__BTRFS_SUBVOLUME_H__`.

## Dependencies
- Depends on `rowspec` type from formatting subsystem, without forcing full header inclusion here.

## Integration role
Used by files like `subvolume-list.c` to share a consistent key/field definition for structured output (notably JSON mode), reducing duplication across subvolume command implementations.

## Risks and edge cases
- Very low complexity; primary risk is ABI/API drift if `btrfs_subvolume_rowspec` definition in `subvolume.c` changes shape without corresponding consumer updates.

## Study notes
- Treat this as a linkage contract header; behavior analysis should focus on `subvolume.c` where the rowspec is defined.
