# Research: sources/base-system/btrfs-progs/common/path-utils.c

- Purpose: Filesystem-path and device-path helpers including block/mount tests, loop-device backing resolution, canonicalization, and path concatenation utilities.
- Important symbols/config: `path_is_block_device`, `path_is_a_mount_point`, `is_same_loop_file`, `path_canonicalize[_dm_name]`, `path_is_reg_or_block_device`, `path_is_in_dir`, `arg_copy_path`, `path_cat_out`, `path_cat3_out`, `test_issubvolname`, basename/dirname wrappers.
- Dependencies: linux loop/sysfs interfaces, mount table parsing, libc path functions.
- Integration role: Foundational path normalization and safety checks reused by scan/open/device command modules.
- Risks: Device canonicalization can fallback to raw input on resolution failure; loop resolution has privilege-dependent branches (EPERM behavior).
- Study notes: Includes explicit dm- mapper canonical rewrite (`/dev/dm-*` -> `/dev/mapper/<name>`) to improve path stability.
