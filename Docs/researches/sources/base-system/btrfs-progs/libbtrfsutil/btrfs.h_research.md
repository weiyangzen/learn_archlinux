# Research: sources/base-system/btrfs-progs/libbtrfsutil/btrfs.h

## Purpose
Vendored Btrfs UAPI header providing ioctl numbers, ioctl argument structs, feature flags, and protocol constants consumed by `libbtrfsutil`.

## Important symbols/config
- Core ioctl magic and size constants (`BTRFS_IOCTL_MAGIC`, path/name limits).
- Subvolume flags and argument masks (`BTRFS_SUBVOL_RDONLY`, `BTRFS_SUBVOL_QGROUP_INHERIT`, `BTRFS_SUBVOL_SPEC_BY_ID`).
- Search and inode lookup structs (`btrfs_ioctl_search_*`, `btrfs_ioctl_ino_lookup*`).
- Subvolume info/rootref structs (`btrfs_ioctl_get_subvol_info_args`, `btrfs_ioctl_get_subvol_rootref_args`).
- Sync/default-subvolume/subvolume-delete ioctls used heavily by library.
- Full ioctl table (`BTRFS_IOC_*`) including legacy/feature notes.

## Dependencies
- Includes Linux kernel headers (`linux/types.h`, `linux/ioctl.h`, `iovec` use expectations).
- Consumed by `btrfsutil_internal.h` and major implementation files (`filesystem.c`, `subvolume.c`, `qgroup.c`).

## Integration role
- ABI bridge between user-space library and kernel filesystem control plane.
- Struct layout correctness is critical: ioctl payloads must match kernel expectations exactly.

## Risks
- Drift from kernel UAPI can cause silent misbehavior or ioctl failures.
- Some fields/flags are version-gated; caller behavior must tolerate unsupported kernels.
- Packed/union structs demand cautious alignment/initialization in callers.

## Study notes
- Treat as authoritative compatibility surface, not business logic.
- When adding features, confirm ioctl/flag availability against target kernel baseline.
