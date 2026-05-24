# Research: sources/base-system/e2fsprogs/debugfs/ro_debug_cmds.ct

Source group: `group-001504-532bc2826505`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/e2fsprogs/debugfs/ls.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/ls.c)
- **Purpose:** Implements `ls` for debugfs directory entries, with normal, long, and parse-friendly formats.
- **Important symbols/config:** `LONG_OPT`, `PARSE_OPT`, `RAW_OPT`, `ENCRYPT_OPT`; `list_dir_struct`; `print_filename()` escape logic; `list_dir_proc()` callback for `ext2fs_dir_iterate2`.
- **Dependencies:** `debugfs_read_inode`, `ext2fs_dir_iterate2`, `open_pager/close_pager`, ext4 flags (`EXT4_ENCRYPT_FL`), dirent helpers (`ext2fs_dirent_name_len`, file-type APIs).
- **Integration role:** Front-end command handler `do_list_dir`; reflects directory state including deleted entries/checksums via iterate flags.
- **Risks:** Uses localtime formatting without null-check; `com_err(argv[1], ...)` can be odd when no arg provided; parse output uses `/` delimiters without escaping (machine parsing edge cases).
- **Study notes:** First two entries force `RAW_OPT` (likely to avoid encrypted-name masking for `.`/`..`); `-c/-d` control checksum/deleted entry inclusion.

### [sources/base-system/e2fsprogs/debugfs/lsdel.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/lsdel.c)
- **Purpose:** Scans inode table for deleted inodes likely recoverable (has free data blocks or inline data).
- **Important symbols/config:** `deleted_info`, `lsdel_struct`; `lsdel_proc()` counts total/free/bad blocks; optional `[secs]` filter.
- **Dependencies:** inode scanner (`ext2fs_open_inode_scan`, `ext2fs_get_next_inode`), block iterator (`ext2fs_block_iterate3`), block bitmap checks.
- **Integration role:** Recovery-oriented reporting command `lsdel`, outputs candidate inodes sorted by deletion time.
- **Risks:** Time filter condition is non-obvious and may not match expected “deleted within N seconds” semantics; `deleted_info_compare` uses subtraction cast risk; some alloc failures call `exit(1)` inside command path.
- **Study notes:** Keeps growing array in chunks; reports `free_blocks/num_blocks` to estimate overwrite risk.

### [sources/base-system/e2fsprogs/debugfs/ncheck.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/ncheck.c)
- **Purpose:** Given inode numbers, find and print pathnames referencing them.
- **Important symbols/config:** `inode_walk_struct`; `ncheck_proc()` directory callback; `-c` enables dirent file-type consistency check.
- **Dependencies:** inode scan + directory iteration (`ext2fs_open_inode_scan`, `ext2fs_dir_iterate`), pathname reconstruction (`ext2fs_get_pathname`), inode reads for type verification.
- **Integration role:** Cross-reference/forensics command mapping inode IDs to names.
- **Risks:** `names_left` heuristic depends on `i_links_count` and may mismatch damaged filesystems; skipped directories (`i_dtime`, zero links) can hide names in inconsistent images.
- **Study notes:** Accepts `<ino>` and plain numeric forms; aborts iteration early when all expected names found.

### [sources/base-system/e2fsprogs/debugfs/quota.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/quota.c)
- **Purpose:** Read/list quota records from quota-enabled ext filesystems.
- **Important symbols/config:** `quota_type[]`, `load_quota_ctx()`, `parse_quota_type()`, `do_list_quota()`, `do_get_quota()`.
- **Dependencies:** quota context + file operations (`quota_init_context`, `quota_file_open`, `scan_dquots`, `read_dquot`), filesystem feature checks.
- **Integration role:** Adds inspection commands for user/group/project quota state in debugfs.
- **Risks:** Repeated `parse_quota_type` opens quota inode each call (lifecycle relies on quota layer); no mutation commands here but opens with write flags when fs RW.
- **Study notes:** Quota type can be symbolic (`user/group/project`) or numeric index.

### [sources/base-system/e2fsprogs/debugfs/ro_debug_cmds.ct](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/ro_debug_cmds.ct)
- **Purpose:** Restricted command table definition for read-only debugfs mode.
- **Important symbols/config:** `command_table debug_cmds;` and `request ...;` entries mapping handler function to command names/aliases.
- **Dependencies:** `ss` command-table generator/runtime (`.ct` format consumed at build/runtime tooling).
- **Integration role:** Policy surface: exposes safe inspection commands while omitting mutators.
- **Risks:** Alias typo candidate: `do_list_quota` mapped as `lost_quota` (likely intended `list_quota`); command naming inconsistencies can affect UX/scripts.
- **Study notes:** Includes `ls`, `ncheck`, `lsdel`, quota read commands, and other diagnostics.

### [sources/base-system/e2fsprogs/debugfs/set_fields.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/set_fields.c)
- **Purpose:** Generic metadata editor for superblock, inode, group descriptor, and MMP fields.
- **Important symbols/config:** `field_set_info` tables (`super_fields`, `inode_fields`, `ext2_bg_fields`, `ext4_bg_fields`, `mmp_fields`); parser funcs (`parse_uint/int/string/uuid/hashalg/encoding/*_time/bmap/*_csum`); `find_field()` with prefix/array/suffix handling.
- **Dependencies:** ext2fs read/write APIs, checksum helpers, `uuid`, `e2p` string-to-hash/encoding, MMP APIs, debugfs helper wrappers.
- **Integration role:** Powers commands `set_super_value`, `set_inode`, `set_block_group`, `set_mmp_value`; central for low-level manual repair/testing.
- **Risks:** High corruption potential if misused; numeric parsers can truncate/sign-wrap on malformed ranges; global mutable state (`set_*`, `array_idx`) is non-reentrant; big-endian checksum assignment path in `parse_inode_csum` looks suspicious.
- **Study notes:** `-l` dynamically prints editable fields/types; supports special values like UUID `null/time/random` and checksum `calc`.

### [sources/base-system/e2fsprogs/debugfs/unused.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/unused.c)
- **Purpose:** Scans unallocated blocks and dumps any that are non-zero.
- **Important symbols/config:** `do_dump_unused()`; fixed buffer `EXT2_MAX_BLOCK_SIZE`; iterates from `s_first_data_block` to filesystem block count.
- **Dependencies:** block bitmap (`ext2fs_test_block_bitmap2`), raw block reads (`io_channel_read_blk64`).
- **Integration role:** Forensic/consistency helper to inspect residual data in free space.
- **Risks:** Very noisy and potentially huge output; leaks sensitive remnants; no pager integration.
- **Study notes:** Only emits blocks with at least one non-zero byte.

### [sources/base-system/e2fsprogs/debugfs/util.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/util.c)
- **Purpose:** Shared utility layer for argument validation, inode parsing, time parsing/formatting, pager handling, read/write wrappers, and hexdump.
- **Important symbols/config:** `reset_getopt`, `open_pager/close_pager`, `string_to_inode`, `common_args_process`, `parse_ulong*`, `string_to_time`, `ext2_file_type`, `read_list`, `do_byte_hexdump`.
- **Dependencies:** `ss_safe_getenv`, libc time/getopt APIs, ext2fs core I/O and inode APIs.
- **Integration role:** Core support file used by most debugfs commands; standardizes error handling and precondition checks.
- **Risks:** `open_pager` executes env-provided pager; `time_to_string`/`asctime` static-buffer behavior (not thread-safe); manual time math fallback can be subtle for edge timestamps.
- **Study notes:** `common_args_process` enforces command contracts (`CHECK_FS_*`) consistently across handlers.

### [sources/base-system/e2fsprogs/debugfs/xattrs.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/xattrs.c)
- **Purpose:** List/get/set/remove inode extended attributes, plus raw xattr structure dumps.
- **Important symbols/config:** print flags (`PRINT_XATTR_*`), `dump_inode_attributes`, command handlers (`do_list_xattr`, `do_get_xattr`, `do_set_xattr`, `do_rm_xattr`), raw decoders (`raw_inode_xattr_dump`, `block_xattr_dump`).
- **Dependencies:** ext2 xattr handle APIs (`ext2fs_xattrs_*`, `ext2fs_xattr_*`), `parse_c_string`, `do_byte_hexdump`.
- **Integration role:** User-facing xattr manipulation and diagnostics path, including integration with block dump xattr mode.
- **Risks:** `set_xattr -f` reads at most one filesystem block (possible truncation for larger input); raw/binary output can disrupt terminal; raw parser uses direct casts that assume safe alignment.
- **Study notes:** Output-mode behavior is nuanced (`-x`, `-C`, `-V`, `-r`); printable heuristic flips to hex when text is not mostly printable.

### [sources/base-system/e2fsprogs/debugfs/zap.c](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/debugfs/zap.c)
- **Purpose:** Low-level block mutation (`zap_block`) and block inspection (`block_dump`).
- **Important symbols/config:** `do_zap_block` options `-f/-b/-o/-l/-p`; `do_block_dump` option `-x` (xattr-aware decode).
- **Dependencies:** inode/block mapping (`ext2fs_bmap2`), raw block I/O (`io_channel_read_blk64`, `io_channel_write_blk64`), shared parse helpers, xattr dump helper.
- **Integration role:** Debug/forensic power tool for targeted corruption simulation or repair.
- **Risks:** Destructive writes bypass higher-level integrity workflows; option conflict check (`bit > 0 && offset > 0`) misses `bit==0` case; user-facing typo “too bug” in length error.
- **Study notes:** With `-f`, input block is logical block number within the file and is translated before read/write.

