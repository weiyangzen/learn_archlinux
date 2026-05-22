# Chunk Research: `sources/base-system/btrfs-progs/check/main.c` (chunk-e06934a66cb7-00002-of-00002)

## Scope
- Source file: `sources/base-system/btrfs-progs/check/main.c`
- Byte range analyzed: `262144-293529`
- This chunk covers the tail-end of log-root loading/checking logic, root-item repair support, core `btrfs check` command option parsing and the main staged check pipeline orchestration.

## Visible APIs / Functions

### `static int check_log(struct cache_tree *root_cache)`
- Walks `BTRFS_TREE_LOG_OBJECTID` root items in `gfs_info->log_root_tree`.
- For each FS-root log item (`fs_root_objectid(key.offset)`):
  - Calls `load_log_root(key.offset, &path, &tmp_root)`.
  - Calls `check_log_root(&tmp_root, root_cache)`.
  - Frees temporary root node buffer (`free_extent_buffer`).
- Returns `err` as boolean-style integer (0/1), where negative traversal/search failures are collapsed into `err = 1`.

### `static void free_roots_info_cache(void)`
- Clears and frees global `roots_info_cache` (`struct cache_tree *`).
- Removes each cache entry and frees container `struct root_item_info`.

### `static int build_roots_info_cache(void)`
- Scans extent tree (`btrfs_extent_root(gfs_info, 0)`) for extent/metadata items representing tree blocks.
- Builds per-root-id metadata cache (`roots_info_cache`) with:
  - highest observed level for root,
  - bytenr of candidate root node,
  - generation,
  - number of nodes at that level (`node_count`).
- Uses inline-ref interpretation to identify tree block refs owned by a root (`BTRFS_TREE_BLOCK_REF_KEY`).
- Returns 0 or negative errno.

### `static int maybe_repair_root_item(struct btrfs_path *path, const struct btrfs_key *root_key, const int read_only_mode)`
- Looks up cached root extent info (`roots_info_cache`) by `root_key->objectid`.
- Compares on-disk `struct btrfs_root_item` against cached `{bytenr, level, gen}`.
- Behavior:
  - Returns `0` if no change needed.
  - Returns `1` if mismatch detected (and writes fix if `!read_only_mode`).
  - Returns negative errno on hard error (`-ENOENT`, `-EINVAL`, etc.).
- Safety rule: refuses update when root-item generation is newer than discovered extent-node generation.

### `static int repair_root_items(void)`
- Dedicated pre-check repair/detection for historical wrong root-item pointers (3.17-era orphan-cleanup regression).
- Skips entirely for `EXTENT_TREE_V2` filesystems.
- Builds roots cache then iterates root tree (`BTRFS_FIRST_FREE_OBJECTID..`) over `BTRFS_ROOT_ITEM_KEY`, excluding relocation tree objectid.
- Two-phase strategy:
  - first pass can run read-only to detect items requiring update;
  - if repair mode and update needed, re-enters with transaction open to apply updates.
- Avoids unnecessary transaction churn by opening transaction only if needed per leaf segment.
- Returns number of roots repaired/outdated (`bad_roots`) or negative errno.

### `static int check_global_roots_uptodate(void)`
- Iterates `gfs_info->global_roots_tree` rb-tree.
- Verifies each global root node is uptodate and counts expected root kinds:
  - extent,
  - csum,
  - free-space (if FREE_SPACE_TREE compat_ro feature set).
- Compares counts with `gfs_info->nr_global_roots`; returns `-EIO` on mismatch.

### `static bool check_early_critical_roots(void)`
- Early gate: verifies `tree_root`, `dev_root`, `chunk_root` extent buffers are uptodate.
- Returns `true` if any critical root is corrupted/unreadable.

### `static const char * const cmd_check_usage[]`
- Help text for `btrfs check` command including:
  - start-point options (`--super`, `--backup`, `--tree-root`, `--chunk-root`),
  - operation mode (`--readonly`, `--repair`, `--force`, `--mode`),
  - repair options (`--init-csum-tree`, `--init-extent-tree`),
  - reporting/check options (`--check-data-csum`, `--qgroup-report`, `--subvol-extents`, `--progress`),
  - deprecated `--clear-space-cache` note.

### `static int cmd_check(const struct cmd_struct *cmd, int argc, char **argv)`
- Main CLI entry point for `btrfs check`.
- Parses options, opens filesystem, runs staged verification/repair pipeline, prints summary, and returns error-state int.
- Registered via `DEFINE_SIMPLE_COMMAND(check, "check")`.

## Config / Flags / Data Paths

### Runtime flags and option-derived state
- `opt_check_repair` toggled by `--repair`, also implicitly by `--init-csum-tree` and `--init-extent-tree`.
- `readonly` (`--readonly`) disallows any repair option combination.
- `force` (`--force`) allows continuing on mounted FS warning path and disables exclusive open flag.
- `check_data_csum` (`--check-data-csum`) toggles data checksum verification mode.
- `check_mode` from `--mode` via `parse_check_mode` (`original` or `lowmem` expected).
- `clear_space_cache` from deprecated `--clear-space-cache v1|v2`.

### Ctree/open flags manipulated in this chunk
- Base: `OPEN_CTREE_EXCLUSIVE | OPEN_CTREE_ALLOW_TRANSID_MISMATCH | OPEN_CTREE_SKIP_LEAF_ITEM_CHECKS`.
- Additions by options/paths:
  - `OPEN_CTREE_BACKUP_ROOT` (`-b`),
  - `OPEN_CTREE_WRITES` for repair/reinit/space-cache clear,
  - `OPEN_CTREE_NO_BLOCK_GROUPS` with `--init-extent-tree`,
  - `OPEN_CTREE_INVALIDATE_FST` for `--clear-space-cache v2`,
  - `OPEN_CTREE_PARTIAL` in repair mode,
  - remove `OPEN_CTREE_EXCLUSIVE` when `--force` used.

### Global/shared structures touched
- `gfs_info` central fs context (roots, super copy, global roots tree, recow list, quota flags, etc.).
- `g_task_ctx` for progress tracking and item counting.
- `roots_info_cache` global cache_tree used by root-item repair phase.
- `delete_items` linked list of bad items to optionally delete in repair mode.

## Control Flow Summary

### 1. Log checking support
- `check_log` scans log root items and validates each log root tree via `check_log_root`.
- Errors are accumulated as non-zero final result, with cleanup at all exits.

### 2. Root-item repair preparation and execution
- `build_roots_info_cache` gathers authoritative candidate root-node metadata from extent items.
- `maybe_repair_root_item` compares root items and optionally applies fixes.
- `repair_root_items` orchestrates scan/update cycle with optional transaction open only when needed.

### 3. Command entry (`cmd_check`)
- Parse and validate options.
- Enforce incompatibilities (`--readonly` + repair options).
- Optional safety delay warning before repair (unless `--force`).
- Mount-state check (`check_mounted`), with stricter behavior unless `--force`.
- Open filesystem via `open_ctree_fs_info` with built flags and optional alternate root bytenrs.
- In repair mode, block if replace/balance is running (`has_running_replace_or_balance`).
- Early critical-root validity gate.
- Short-circuit optional modes:
  - deprecated clear-space-cache operation,
  - qgroup-report only mode,
  - subvol extents print mode.
- Optional tree reinitialization path:
  - start transaction,
  - `reinit_extent_tree` and/or csum tree rebuild (`reinit_global_roots`, `fill_csum_tree`),
  - commit transaction.

### 4. Main staged check pipeline (8 stages)
1. Log tree check (`check_log`) or skipped if absent.
2. Root items check/repair (`repair_root_items`) unless extent tree is being rebuilt.
3. Chunks/extents check (`do_check_chunks_and_extents`).
4. Free-space tree/cache validation (`validate_free_space_cache`).
5. FS roots check (`do_check_fs_roots`).
6. Csum checks (`check_csums`, optionally data verification).
7. Root refs check (`check_root_refs`), skipped in lowmem because done in fs-roots path.
8. Qgroup check/repair/report if quota enabled.

- Post-pipeline repair actions:
  - process `gfs_info->recow_ebs` list with `recow_extent_buffer`,
  - process `delete_items` list (delete only in repair mode).
- Final summary prints usage/stat counters and closes fs.

## Dependencies (Intra-file and External Symbols)

### Internal helpers referenced from this chunk
- `load_log_root`, `check_log_root`, `find_next_key`, `print_status_*` callbacks, and multiple check phases likely defined elsewhere in `main.c` or adjacent units.

### External/library dependencies
- Btrfs tree/search/transaction APIs: `btrfs_search_slot`, `btrfs_next_leaf`, `btrfs_start_transaction`, `btrfs_commit_transaction`, `open_ctree_fs_info`, `close_ctree`, etc.
- Extent buffer accessors and key/item helpers: `btrfs_item_key_to_cpu`, `btrfs_item_ptr`, `read_extent_buffer`, `write_extent_buffer`, item/flag/level/generation getters.
- Cache tree helpers: `cache_tree_init`, `lookup_cache_extent`, `insert_cache_extent`, `remove_cache_extent`, iteration helpers.
- Qgroup and maintenance APIs: `qgroup_verify_all`, `repair_qgroups`, `report_qgroups`, `free_qgroup_counts`.
- Utility/CLI: `getopt_long`, `arg_strtou64`, `usage_unknown_option`, logging macros.

## Risks / Edge Cases Observed
- `check_log` and other paths often collapse negative detailed errors into boolean `err` accumulation, reducing diagnostic granularity at top-level return.
- In `repair_root_items`, commit return value in final cleanup block (`if (trans) btrfs_commit_transaction(...)`) is ignored, potentially hiding late commit failure from final status.
- Typo in error text (`"chritical"`, `"finish/cacnel"`) is benign but indicates low polish in operator-facing diagnostics.
- `--force` explicitly permits operation even if mount-status unknown or mounted; this is high-risk by design and only partially mitigated by warnings.
- Root-item repair is intentionally skipped for `EXTENT_TREE_V2`; correctness relies on this feature gating being valid for all relevant corruption patterns.
- Safety check in `maybe_repair_root_item` rejects downgrade when root item generation is newer than discovered node generation; this prevents unsafe overwrite but can leave unresolved inconsistency requiring deeper analysis.

## Unresolved Cross-Chunk References
- Start of `load_log_root` is truncated at chunk start; only tail and its contract are visible.
- Full definitions not in this byte range:
  - `check_log_root`, `find_next_key`, `do_check_chunks_and_extents`, `validate_free_space_cache`, `do_check_fs_roots`, `check_csums`, `check_root_refs`, `recow_extent_buffer`, `delete_bad_item`, `is_super_size_valid`, `fill_csum_tree`, `reinit_extent_tree`, `reinit_global_roots`, `has_running_replace_or_balance`, `zero_log_tree`.
- Global counters/state provenance outside chunk:
  - `bytes_used`, `total_csum_bytes`, `total_btree_bytes`, `total_fs_tree_bytes`, `total_extent_tree_bytes`, `btree_space_waste`, `data_bytes_allocated`, `data_bytes_referenced`, `found_free_ino_cache`, `no_holes`, `is_free_space_tree`.
- Precise semantics of task/progress framework (`task_init/task_start/task_stop/task_deinit`) are referenced but not defined in this range.

## Notes for Merge Stage
- This chunk is the command orchestration and late-stage repair/check pipeline backbone.
- When merging with chunk 1, pay attention to:
  - global variable declarations and default initialization,
  - earlier helper implementations called by this chunk,
  - full error propagation conventions across the file.
