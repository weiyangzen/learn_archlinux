# Research: sources/base-system/btrfs-progs/libbtrfsutil/qgroup.c

## Purpose
Implements qgroup inheritance helper object lifecycle and mutation APIs for create/snapshot calls.

## Important symbols/config
- `btrfs_util_create_qgroup_inherit()` allocates zeroed `struct btrfs_qgroup_inherit` (opaque casted as util type).
- `btrfs_util_qgroup_inherit_add_group()` grows variable-sized object via `realloc` and appends qgroup ID.
- `btrfs_util_qgroup_inherit_get_groups()` exposes internal qgroup array and count without extra allocation.
- `flags` currently must be zero (strict argument validation).

## Dependencies
- Depends on kernel UAPI `struct btrfs_qgroup_inherit` through internal headers.
- Consumed by subvolume create/snapshot ioctls in `subvolume.c`.

## Integration role
- Provides UAPI-agnostic builder for qgroup inheritance payload passed to kernel ioctls.

## Risks
- API relies on caller keeping pointer mutable (`**inherit`) due to possible reallocation.
- Exposed groups pointer lifetime tied to inheritance object lifetime.

## Study notes
- Comment explicitly documents the opaque-type “lie” to avoid exposing UAPI struct in public header.
