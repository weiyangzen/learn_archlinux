# rescue.h Research

## Purpose
Shared rescue command API declarations and mode enum for data-checksum recovery behavior.

## Important Symbols / Config
- `enum btrfs_fix_data_checksum_mode`:
  - `BTRFS_FIX_DATA_CSUMS_READONLY`
  - `BTRFS_FIX_DATA_CSUMS_INTERACTIVE`
  - `BTRFS_FIX_DATA_CSUMS_UPDATE_CSUM_ITEM`
- Function declarations:
  - `btrfs_recover_superblocks(...)`
  - `btrfs_recover_chunk_tree(...)`
  - `btrfs_recover_fix_data_checksum(...)`

## Dependencies
- None beyond common compile context; pure declaration header.

## Integration Role
- Connects `rescue.c` command dispatch with specialized rescue implementation units.

## Risks
- Interface-level only; behavioral safety depends entirely on implementations.

## Study Notes
- Good starting point for mapping rescue module boundaries.
