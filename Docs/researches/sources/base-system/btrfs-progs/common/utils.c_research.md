# Research: sources/base-system/btrfs-progs/common/utils.c

## Purpose
Large common utility implementation for `btrfs-progs`: filesystem/device discovery, mount parsing, profile checks, random helpers, global config handling, sysfs exclusive-operation checks, and assorted output helpers.

## Important Symbols/Config
- Filesystem/device info:
- `get_df`, `get_fs_info`, `get_fsid`, `get_fsid_fd`.
- Mount/subvolume logic:
- `find_mount_fsroot` parses `/proc/self/mountinfo` with escape decoding.
- `find_mount_root` scans `/proc/self/mounts` for longest matching mount path.
- Block-group helpers:
- `btrfs_group_type_str`, `btrfs_group_profile_str`, profile multi-detection/warnings.
- Exclusive operation coordination:
- `get_fs_exclop`, `check_running_fs_exclop`, `get_fs_exclop_name` using sysfs `exclusive_operation`.
- Global runtime config:
- global `struct btrfs_config bconf`, `btrfs_config_init`, verbosity/dry-run/param helpers.
- Misc:
- `btrfs_format_csum`, `ask_user`, digit/division helpers, memory total, PRNG wrappers (`rand_u*`, `rand_range`, `init_rand_seed`), `get_env_bool`.

## Dependencies
Heavy integration with kernel-shared Btrfs headers, ioctl interfaces, list helpers, command formatting constants, device/path/open/sysfs helper modules, and libc/POSIX APIs.

## Integration Role
Acts as one of the core shared backbones of command implementations. Many commands rely on these functions to avoid duplicating ioctl/mount/sysfs boilerplate.

## Risks
- Very broad file scope increases coupling and maintenance cost.
- Some functions exit directly (`subvol_strip_mountpoint`) instead of returning errors.
- Manual mountinfo parsing is performance-friendly but fragile if format assumptions drift.
- Exclusive-operation wait loop reopens sysfs repeatedly; behavior depends on sysfs notification semantics.
- In-place argument/string mutation (`bconf_save_param`, mount parsing) requires careful caller ownership assumptions.

## Study Notes
Refactoring opportunity: split into thematic modules (`mount-utils`, `profile-utils`, `config-utils`, `random-utils`) while preserving negative errno conventions and CLI-visible behavior.
