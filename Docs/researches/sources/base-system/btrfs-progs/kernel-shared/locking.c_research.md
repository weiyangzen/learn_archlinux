# Research: `sources/base-system/btrfs-progs/kernel-shared/locking.c`

## Purpose
Provides minimal userspace stubs for root-node lock/read-lock helpers expected by shared codepaths.

## Important Symbols / Config
- `btrfs_read_lock_root_node()`
- `btrfs_try_read_lock_root_node()`
- `btrfs_lock_root_node()`

All three simply increment `root->node->refs` and return the node.

## Dependencies
- Includes only `ctree` and `extent_io` types.

## Integration Role
- Compatibility shim for kernel-originated callsites that expect lock helpers; userspace build substitutes true locking with refcount bump.

## Risks
- No real mutual exclusion; correctness relies on userspace execution model and surrounding serialization.
- Refcount-only semantics can mask concurrency assumptions in ported kernel code.

## Study Notes
- Tiny file, but important when reasoning about why lock calls do not block in `btrfs-progs` kernel-shared layer.
