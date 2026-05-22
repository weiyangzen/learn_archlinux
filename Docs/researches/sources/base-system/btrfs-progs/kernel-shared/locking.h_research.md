# Research: sources/base-system/btrfs-progs/kernel-shared/locking.h

## Purpose
Defines locking/lockdep-facing interfaces used by shared btrfs tree code, while `btrfs-progs` builds mostly no-op inline implementations for runtime locking behavior.

## Important symbols/config
- `enum btrfs_lock_nesting`: lockdep subclass model (`NORMAL`, `COW`, `LEFT/RIGHT`, split/new-root variants).
- `enum btrfs_lockdep_trans_states`: transaction wait-state lockdep buckets.
- Lockdep helper macros: `btrfs_might_wait_for_event`, `btrfs_lockdep_acquire/release`, state-map initializers.
- Tree lock APIs (inline stubs here): `btrfs_tree_lock*`, `btrfs_try_tree_*`, `btrfs_unlock_up_safe`.
- Root-node lock API declarations: `btrfs_read_lock_root_node`, `btrfs_try_read_lock_root_node`, `btrfs_lock_root_node`.
- `struct btrfs_drew_lock` and its inline read/write lock helpers (stubbed).

## Dependencies
- Includes `kerncompat.h`, `<stdbool.h>`.
- Forward-declares core types (`extent_buffer`, `btrfs_root`, `btrfs_path`).
- Consumed by transaction/COW paths that require lock API compatibility.

## Integration role
Acts as ABI glue so kernel-shared code compiles in userspace without full kernel locking semantics. Callers can keep kernel-like lock/unlock calls, but these mostly collapse to no-ops in this tree.

## Risks
- Semantic mismatch: code that appears lock-safe may actually rely on single-thread assumptions in `btrfs-progs`.
- Lockdep-only structure could hide ordering bugs when logic is moved back into multithreaded/kernel contexts.

## Study notes
- Read alongside `transaction.c` and COW callsites to see how lock abstractions are preserved.
- Distinguish “API shape preserved” from “runtime synchronization provided”.
