# Research: sources/base-system/btrfs-progs/tests/btree-test.c

## Purpose
Low-level B-tree mutation/search stress test against a btrfs image using kernel-shared ctree APIs.

## Important symbols/config
- Fixed parameters: `run_size=300000`, `max_key=100000000`.
- Uses deterministic RNG seeds (`srand(55)`, later `srand(128)`) for repeatable insertion/search/deletion sequences.
- Core APIs: `open_ctree`, `btrfs_start_transaction`, `btrfs_insert_item`, `btrfs_search_slot`, `btrfs_del_item`, `btrfs_commit_transaction`.

## Dependencies
- Internal headers: `kerncompat.h`, `kernel-shared/ctree.h`, `disk-io.h`, `print-tree.h`, `transaction.h`.
- Writable test image argument.

## Integration role
Acts as a deep functional exerciser for tree operations and transaction behavior outside shell harnesses.

## Risks
- Contains `exit(1);` after first major phase, making later code unreachable in current form.
- Aggressive operations can destroy test image state; not suitable for shared images.
- Minimal error recovery beyond fatal abort paths.

## Study notes
- Useful as reference for direct ctree API usage patterns and transaction boundaries.
