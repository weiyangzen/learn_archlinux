# Research: bko-97191-btrfs-image.raw.txt

## Purpose
Summarize bug 97191: crafted image triggers structure overflows and heap corruption in btrfs-progs.

## Important Symbols / Config
- Environment: btrfs-progs `v3.19.1`.
- GDB crash lands in glibc allocator (`malloc_consolidate`/`unlink`) indicating prior heap metadata damage.
- Valgrind first fault: invalid write in `btrfs_search_slot (ctree.c:1119)`.
- Additional invalid reads in `check_block` and `memcpy` follow, ending in SIGSEGV.
- Allocation site points to block-group read/setup path (`btrfs_read_block_groups`).

## Dependencies
- Core Btrfs userspace tree traversal (`ctree.c`, `extent-tree.c`, `disk-io.c`).
- Companion image: `bko-97191-btrfs-image.raw.xz`.

## Integration Role
- Regression artifact for out-of-bounds path indexing and path-node bounds checks.
- Demonstrates why checker must not assume trusted levels/slots from on-disk structures.

## Risks
- Heap corruption and control-structure overwrite in userspace process.
- Potential exploitation surface depending on runtime hardening and execution context.

## Study Notes
- Strongly related to bug 97271 pattern (`p->nodes[level]` bounds misuse).
- Useful for validating fixes that clamp/check tree level before indexing fixed-size arrays.
