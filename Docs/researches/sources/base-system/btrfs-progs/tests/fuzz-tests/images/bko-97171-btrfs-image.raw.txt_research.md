# Research: bko-97171-btrfs-image.raw.txt

## Purpose
Describe bug 97171 where crafted image causes uninitialized-memory use and out-of-bounds memory effects in `btrfs check`.

## Important Symbols / Config
- Affected path centers on `btrfs_search_slot()` / `check_block` (`ctree.c`) during `count_csum_range` flow.
- Valgrind shows repeated "conditional jump depends on uninitialised value" plus eventual invalid read and SIGSEGV in `memcpy`.
- Crash context includes checker phases (`checking extents`, `checking fs roots`) and unresolved ref anomalies.
- Report says kernel generally rejects mount, while userspace checker corrupts state and dies.

## Dependencies
- btrfs-progs tree walking and node validation in `ctree.c` and `cmds-check.c`.
- Companion image: `bko-97171-btrfs-image.raw.xz`.

## Integration Role
- High-value fuzz regression for memory-initialization and bounds validation when traversing corrupted trees.
- Captures behavior across architectures (x86-64 and i686 as reported).

## Risks
- Potential memory corruption in userspace checker; possible security relevance if privilege boundaries are weak.
- Non-deterministic crash behavior due to undefined-memory reads.

## Study Notes
- Report provides dense valgrind evidence rather than single-assert failure, useful for sanitizer-based regression baselines.
- Emphasizes need for strict tree block validation before slot search/memcpy operations.
