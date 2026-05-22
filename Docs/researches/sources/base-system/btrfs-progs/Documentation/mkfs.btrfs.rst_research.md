# Research: sources/base-system/btrfs-progs/Documentation/mkfs.btrfs.rst

## Purpose
Comprehensive manual page for filesystem creation (`mkfs.btrfs`), covering layout options, feature flags, profiles, and known caveats.

## Important symbols/config
- Core creation options: checksum (`--csum`), data/metadata profiles (`-d/-m`), nodesize/sectorsize, label/UUID, `--rootdir`, `--subvol`, `--inode-flags`, compression.
- Feature toggles: `-O/--features` including `free-space-tree`, `block-group-tree`, `raid-stripe-tree`, `quota`, `squota`, `zoned`.
- Profile matrix documents redundancy/space utilization/min-device constraints.
- Explicit warnings: RAID56 production caution, small-FS + large-nodesize ENOSPC scenario, DUP-on-single-device caveats.

## Dependencies
- Interacts with kernel feature support, udev device scan behavior, and downstream tools (`btrfs balance`, `btrfstune`, mount options).
- References `btrfs-man5` for checksum/features semantics.

## Integration role
- Primary authoritative source for initial filesystem shape and future operability constraints.

## Risks
- Bad initial profile/feature choices can lock in painful migration paths.
- Cross-architecture/page-size mismatches from non-default sectorsize may make filesystems unmountable on target kernels.
- RAID56 and advanced features require strong version/operational discipline.

## Study notes
- Standardize approved option sets per workload class (single-node, mirrored, zoned, container image).
- Capture feature dependency chains (`block-group-tree` depends on `no-holes` + `free-space-tree`).
- Validate mkfs outputs in automation to prevent accidental defaults.
