# Research: sources/base-system/btrfs-progs/kernel-shared/uapi/btrfs.h

## Purpose
`btrfs.h` is the userspace UAPI contract for Btrfs ioctls. It defines stable ioctl numbers (`BTRFS_IOC_*`), argument structs, flag bitmasks, and size invariants (`_static_assert`) used by tools such as `btrfs-progs` and any userspace utility talking to the kernel Btrfs driver.

## Important Symbols and Config
- Core constants: `BTRFS_IOCTL_MAGIC`, name/path size caps (`BTRFS_VOL_NAME_MAX`, `BTRFS_PATH_NAME_MAX`, `BTRFS_SUBVOL_NAME_MAX`), UUID/FSID sizes.
- Subvolume/device arg surfaces:
  - `struct btrfs_ioctl_vol_args` (legacy 4KiB)
  - `struct btrfs_ioctl_vol_args_v2` (flags + by-name/by-id + qgroup inheritance)
  - Supported flag masks: `BTRFS_VOL_ARG_V2_FLAGS_SUPPORTED`, `BTRFS_*_ARGS_MASK` families.
- Qgroup/quota surfaces:
  - `struct btrfs_qgroup_limit`, `struct btrfs_qgroup_inherit`, `btrfs_ioctl_qgroup_*` args
  - Limit flag namespace `BTRFS_QGROUP_LIMIT_*`.
- Scrub and device replace:
  - `btrfs_scrub_progress`, `btrfs_ioctl_scrub_args`
  - `btrfs_ioctl_dev_replace_*` state machine + command/result enums.
- FS/device metadata query APIs:
  - `btrfs_ioctl_dev_info_args`, `btrfs_ioctl_fs_info_args`, `btrfs_ioctl_feature_flags`.
- Balance interfaces:
  - `btrfs_balance_args` (`__packed__` to match on-disk byte order representation)
  - `btrfs_ioctl_balance_args`, progress/state flags.
- Tree search and inode/path mapping:
  - `btrfs_ioctl_search_key`, `btrfs_ioctl_search_args`, `..._v2`
  - `btrfs_ioctl_ino_lookup_args`, `..._ino_path_args`, `..._logical_ino_args`.
- Data operation APIs:
  - clone/dedupe (`btrfs_ioctl_clone_range_args`, `btrfs_ioctl_same_args`)
  - send/receive (`btrfs_ioctl_send_args`, compat 32/64 variants)
  - encoded IO (`btrfs_ioctl_encoded_io_args`, compression enums).
- Newer utility APIs:
  - subvolume sync wait (`btrfs_ioctl_subvol_wait`)
  - get checksums (`btrfs_ioctl_get_csums_args` + entry flags).
- ABI safety: many structs are fixed to 1KiB/4KiB and guarded with `_static_assert` for layout drift detection.

## Dependencies
- Includes: `<linux/types.h>`, `<linux/ioctl.h>`, `<linux/fs.h>`.
- Uses kernel-style integer and pointer annotations (`__u64`, `__s64`, `__user`).
- C++ compatibility wrappers (`extern "C"`).
- Depends on ioctl encoding macros `_IO`, `_IOR`, `_IOW`, `_IOWR` from Linux headers.

## Integration Role
- This header is the boundary between kernel Btrfs implementation and userspace tooling.
- `btrfs-progs` and other clients must mirror struct layouts exactly when issuing ioctls.
- It also bridges compatibility behavior across mixed 32/64-bit userspace-kernel combinations via dedicated compat structs and parallel ioctl definitions.

## Risks and Gotchas
- ABI fragility: modifying field order, padding, or widths can break live ioctls silently.
- Pointer-width sensitive structs (`send` family) require careful handling; wrong ioctl size/encoding can fail on compat paths.
- Several fields are “must be zero”/reserved; non-zero values may cause hard failures on strict kernels.
- Flag masks are per-ioctl, not globally interchangeable (`*_ARGS_MASK` must be respected).
- Some constants are deprecated/obsolete but retained for compatibility; reusing removed values incorrectly can create forward-compat bugs.

## Study Notes
- Read this file as protocol schema, not business logic.
- Prioritize understanding families: volume/subvolume ops, search/query ops, maintenance ops (scrub/balance/quota), send/receive, encoded I/O.
- Track fixed-size structs (1KiB/4KiB) first; they are common sources of interoperability bugs.
- Cross-reference with `btrfs_tree.h` for on-disk key/item meanings returned by `TREE_SEARCH` ioctls.
