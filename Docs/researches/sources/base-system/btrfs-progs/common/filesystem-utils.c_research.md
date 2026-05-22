# Research: sources/base-system/btrfs-progs/common/filesystem-utils.c

- Purpose: Filesystem-level helpers for rootid lookup and label get/set on mounted and unmounted filesystems.
- Important symbols/config: `lookup_path_rootid`, `get_label[_mounted|_unmounted]`, `set_label[_mounted|_unmounted]`, `check_label` length guard against `BTRFS_LABEL_SIZE`.
- Dependencies: btrfs ioctls (`BTRFS_IOC_INO_LOOKUP`, `SET/GET_FSLABEL`), ctree open/transaction APIs, mount status checks from `open-utils`.
- Integration role: Used by user-facing commands manipulating identity metadata and resolving path-to-subvolume root relationships.
- Risks: Label writes on unmounted fs require exclusive writable ctree open; misuse against mounted devices is blocked but still operationally sensitive.
- Study notes: Mounted-path vs block-device dispatch is done by `path_is_reg_or_block_device` to choose ioctl target strategy.
