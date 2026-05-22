# Research: sources/base-system/btrfs-progs/common/clear-cache.h

- Purpose: Declares public free-space and inode-cache cleanup/validation entry points.
- Important symbols/config: APIs: `btrfs_clear_v1_cache`, `do_clear_free_space_cache`, `validate_free_space_cache`, `truncate_free_ino_items`, `clear_ino_cache_items`, `has_running_replace_or_balance`.
- Dependencies: Forward declarations for `btrfs_fs_info`, `btrfs_root`, `task_ctx` keep compile coupling low.
- Integration role: Used by check/repair command paths to invoke cache sanitation and validation logic implemented in `clear-cache.c`.
- Risks: Consumers must respect return semantics (`<0` internal errors, `>0` condition states in some helpers) to avoid incorrect recovery decisions.
- Study notes: Header cleanly separates operational “clear” functions from “validate” function used in check mode.
