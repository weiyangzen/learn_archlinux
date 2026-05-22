# Research: sources/base-system/btrfs-progs/tests/library-test.c

## Purpose
Link/API compatibility check for external-style libbtrfs includes and selected library entry points.

## Important symbols/config
- Dual include mode:
- `BTRFS_FLAT_INCLUDES` for in-tree style.
- else branch emulates external consumer include paths (`btrfs/...`).
- Exercises symbols:
- `btrfs_read_and_process_send_stream` (version-gated signature);
- `subvol_uuid_search_*`;
- `btrfs_subvolid_resolve`.
- `send_ops` callback struct populated with NULL handlers for link test purposes.

## Dependencies
- libbtrfs exported headers and symbols.

## Integration role
Ensures library headers and function signatures remain consumable by downstream programs.

## Risks
- Not meant for runtime correctness validation; mostly compile/link guard.

## Study notes
- Contains reference comment to reduced snippet from snapper usage pattern.
