# Research: sources/base-system/btrfs-progs/check/main.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/btrfs-progs/check/main.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/btrfs-progs/check/main.c/chunk-e06934a66cb7-00001-of-00002_research.md` |
| 2 | 262144-293529 | `Docs/researches/chunks/sources/base-system/btrfs-progs/check/main.c/chunk-e06934a66cb7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e06934a66cb7-00001-of-00002`

# Chunk Research Report

- Source: `sources/base-system/btrfs-progs/check/main.c`
- Chunk: `chunk-e06934a66cb7-00001-of-00002`
- Byte range: `0-262144`
- Approx lines covered in extracted view: `1-10054`
- Chunk ends mid-function at `load_log_root(...)` (`read_exte...` truncated).

## Scope Summary
This chunk contains most of the core `btrfs check` logic for:
- inode/ref collection and validation within fs roots,
- repair routines for inode/link/extent inconsistencies,
- extent/backref/chunk/device/block-group cross-checking,
- tree-block validation and selective repair paths,
- checksum-tree validation,
- orchestration paths for normal and repair modes.

It does **not** include the rest of `load_log_root()` and whatever follows in chunk 2 (likely log-tree and top-level command flow finalization).

## Visible Includes and External Dependencies
Key headers included (`#include` lines 19-70) show dependencies on:
- C/POSIX: `stdio.h`, `stdlib.h`, `fcntl.h`, `getopt.h`, `errno.h`, `time.h`, `unistd.h`, `sys/stat.h`, `uuid/uuid.h`.
- Kernel-style infra in userspace: `kernel-lib/list.h`, `kernel-lib/rbtree*.h`, `kernel-lib/bitops.h`.
- Btrfs internals: `kernel-shared/ctree.h`, `disk-io.h`, `volumes.h`, `transaction.h`, `backref.h`, `tree-checker.h`, `file-item.h`, etc.
- Project common/check modules: `common/*`, `check/common.h`, `check/repair.h`, `check/mode-original.h`, `check/mode-lowmem.h`, `check/qgroup-verify.h`.

This file is heavily integrated with btrfs-progs core structures (`btrfs_root`, `extent_buffer`, `btrfs_path`, `cache_tree`, `extent_io_tree`) and repair APIs.

## Global State and Configuration in This Chunk
Defined near top:
- `struct btrfs_fs_info *gfs_info;`
- Counters/metrics: `bytes_used`, `total_csum_bytes`, `total_btree_bytes`, `total_fs_tree_bytes`, `total_extent_tree_bytes`, `btree_space_waste`, `data_bytes_allocated`, `data_bytes_referenced`.
- Global lists: `duplicate_extents`, `delete_items`.
- Behavior flags: `no_holes`, `is_free_space_tree`, `init_extent_tree`, `check_data_csum`.
- Diagnostics flags: `found_free_ino_cache`, `found_unknown_key`.
- `roots_info_cache` pointer.
- Mode enum + selection:
  - `enum btrfs_check_mode { CHECK_MODE_ORIGINAL, CHECK_MODE_LOWMEM, CHECK_MODE_UNKNOWN, CHECK_MODE_DEFAULT = CHECK_MODE_ORIGINAL }`
  - `static enum btrfs_check_mode check_mode`.

Mode gates seen repeatedly:
- `check_mode` switches original vs lowmem implementations (`do_check_fs_roots`, `do_check_chunks_and_extents`).
- `opt_check_repair` (external global) gates all mutation/repair paths.

## Core Data Structures Introduced in This Chunk
- `struct device_record` (local to this file): tracks device tree record and validation fields (`devid`, sizes, `bad_block_dev_size`).
- Uses many structs defined elsewhere and manipulated here:
  - `inode_record`, `inode_backref`, `root_record`, `root_backref`, `extent_record`, `data_backref`, `tree_backref`, `chunk_record`, `block_group_record`, `device_extent_record`, `btrfs_corrupt_block`, `unaligned_extent_rec_t`, `root_item_record`.

## Major Functionality and Control Flow

### 1) Inode/ref scan and repair inside fs roots
Primary path:
1. `check_fs_roots()` iterates tree root items and loads fs roots.
2. For each root, `check_fs_root()` sets traversal context and walks btree:
   - `walk_down_tree()` / `walk_up_tree()`
   - leaf dispatch via `process_one_leaf()`.
3. Leaf item handlers populate inode/root reference caches:
   - `process_inode_item`, `process_dir_item`, `process_inode_ref`, `process_inode_extref`, `process_file_extent`, `process_xattr_item`.
4. Inode cache validation and repair in `check_inode_recs()`:
   - staged backref fix (`repair_inode_backrefs`, delete-invalid first then add-missing),
   - per-inode repairs via `try_repair_inode()` (isize/nbytes/orphan/nlink/mode/gen/etc),
   - unresolved refs and errors printed.
5. Root reference graph validation in `check_root_refs()` using `root_record`/`root_backref` state.

Notable shared-node machinery for multi-ref nodes:
- `enter_shared_node`, `leave_shared_node`, `splice_shared_node`, `find_shared_node`.
- Supports consistent inode/root-cache merging when tree blocks are shared.

### 2) Extent/chunk/device traversal and cross-check
Primary path in original mode:
1. `check_chunks_and_extents()` initializes caches (`extent_cache`, `chunk_cache`, device caches, pending/reada/nodes queues, etc).
2. Roots are gathered (`load_super_root`, `parse_tree_roots`) into normal vs dropping lists.
3. `deal_root_from_list()` drives scanning by repeatedly calling `run_next_block()`.
4. `run_next_block()`:
   - selects next work unit (`pick_next_pending`), reads tree block,
   - validates block (`check_block`),
   - if leaf: processes keys (`process_extent_item`, chunk/dev/dev_extent/bg handlers, backref insertion paths),
   - if node: enqueues children and tracks parent/backref linkage.
5. Post-walk checks:
   - `check_dev_extents`, `check_chunks`, `check_extent_refs`, `check_block_groups`, `check_devices`.

This pipeline returns `-EAGAIN` to force full rescans after certain repairs/CoW changes.

### 3) Repair primitives inside this chunk
- Inode/domain repair:
  - `repair_inode_isize`, `repair_inode_nbytes`, `repair_inode_orphan_item`, `repair_inode_nlinks`, `repair_inode_no_item`, `repair_inline_ram_bytes`, `repair_mismatch_dir_hash`, `repair_unaligned_extent_recs`, `repair_imode_original`, `repair_inode_gen_original`.
- Extent/domain repair:
  - `fixup_extent_refs`, `fixup_extent_flags`, `repair_extent_item_generation`, `delete_extent_records`, `record_extent`, `delete_duplicate_records`, `process_duplicates`, `verify_backrefs`, `repair_ref`.
- Tree/block repair:
  - `repair_btree`, `try_to_fix_bad_block`, `fix_key_order`, `fix_item_offset`, `delete_bogus_item`, `prune_corrupt_blocks`.
- Global/root resets:
  - `reinit_global_roots`, `reinit_extent_tree`, `reset_block_groups`, `reset_balance`, `btrfs_fsck_reinit_root`.

### 4) Checksum validation
- `check_csums()` iterates all csum roots.
- `check_csum_root()` validates csum key ordering, contiguous ranges, csum-item bounds, optional data verification.
- Data verify routine `check_extent_csums()` reads each mirror and compares computed checksums with stored values.
- `check_extent_exists()` confirms csum ranges correspond to extent records.

## Key APIs/Interfaces Visible in This Chunk
Public (non-static) symbols in this chunk:
- `void free_chunk_cache_tree(struct cache_tree *chunk_cache)`
- `int insert_block_group_record(struct block_group_tree *tree, struct block_group_record *bg_rec)`
- `void free_block_group_tree(struct block_group_tree *tree)`
- `int insert_device_extent_record(struct device_extent_tree *tree, struct device_extent_record *de_rec)`
- `void free_device_extent_tree(struct device_extent_tree *tree)`
- `struct chunk_record *btrfs_new_chunk_record(...)`
- `struct block_group_record *btrfs_new_block_group_record(...)`
- `struct device_extent_record *btrfs_new_device_extent_record(...)`
- `int check_chunks(...)`

Everything else in this chunk is `static` internal orchestration/helper logic.

## Risk Findings (Within This Chunk)

### 1) High-severity memory corruption bug in `clone_inode_rec`
- Location: `main.c:540`
- Code writes with `memcpy(&new_record, hash_record, size);`.
- `new_record` is a heap pointer; destination should be the allocated buffer (`new_record`), not the stack variable address (`&new_record`).
- Impact:
  - overwrites stack memory by `size` bytes,
  - corrupts local state / return address under sufficient size,
  - can crash or cause undefined behavior during inode cache clone/merge flows.

### 2) Potentially suspicious key-type switch in `check_type_with_root`
- Location: `main.c:6404`.
- `case BTRFS_CSUM_TREE_OBJECTID:` appears in a function switching on **key type** (`u8 key_type`).
- This constant name suggests an objectid namespace, not a key-type enum value.
- Could be intentional aliasing in btrfs constants, but in isolation this is a maintainability and correctness hazard and should be cross-validated against enum definitions.

### 3) Heavy use of `BUG_ON`/`abort` in repair paths
- Examples across chunk (`merge_inode_recs`, `add_inode_backref`, duplicate/extent repair paths).
- Behavior under unexpected metadata can terminate process abruptly rather than degrade gracefully; acceptable for fsck internals but operationally risky in automation pipelines.

### 4) Data checksum verification cost and memory pressure
- `check_extent_csums()` allocates `num_bytes` per extent range and reads all copies (`mirror=1..num_copies`).
- Can be expensive on large ranges; correctness-first design but substantial runtime/memory impact in verification mode.

### 5) Duplicate check logic repeat
- `record_unaligned_extent_rec()` repeats the same “already exists” scan twice (`lines ~8183-8190` and again `~8200-8207`).
- Not a correctness bug by itself, but suggests accidental duplication and unnecessary overhead.

## Data/State Mutation Highlights
- Extensive mutation of in-memory cache trees/lists (`cache_tree`, RB trees, linked lists) while scanning.
- In repair mode, on-disk mutations are done inside transactions:
  - item insert/delete/update,
  - extent ref rebuild,
  - block group/super accounting adjustments,
  - root and tree reinitialization.
- `-EAGAIN` is used as control signal to restart scans after repairs that invalidate current traversal assumptions.

## Cross-Chunk Unresolved References
The following are unresolved **within this chunk** and must be confirmed in chunk 2 or other files:
- `load_log_root(...)` is truncated at chunk boundary; complete behavior unknown.
- Top-level command handling (`main`, CLI option parsing, final report/exit policy) not present in this chunk.
- External globals/functions referenced but defined elsewhere:
  - `opt_check_repair`, `g_task_ctx`, lowmem paths (`check_fs_roots_lowmem`, `check_chunks_and_extents_lowmem`), and many repair helpers (`check_prealloc_extent_written`, `detect_imode`, `reset_imode`, `repair_subvol_orphan_item`, `check_repair_free_space_inode`, etc.).
- Any final qgroup/log-tree orchestration after `load_log_root` is unknown in this chunk.

## Practical Control-Flow Landmarks (for navigation)
- Root traversal and inode checks:
  - `check_fs_roots` (`~3975-4090`)
  - `check_fs_root` (`~3789-3973`)
  - `walk_down_tree` / `walk_up_tree` (`~1911-2075`)
  - `check_inode_recs` (`~3185-3358`)
- Extent/chunk/device pipeline:
  - `check_chunks_and_extents` (`~9224-9377`)
  - `run_next_block` (`~6437-6827`)
  - `process_extent_item` (`~5722-5919`)
  - `check_extent_refs` (`~8291-8522`)
  - `check_chunks` (`~8641-8715`)
  - `check_devices` (`~8836-8879`)
- Checksum path:
  - `check_csum_root` (`~6147-6266`)
  - `check_csums` (`~6268-6287`)

## Chunk Conclusion
This chunk contains the bulk of `btrfs check`’s original-mode validation and repair engine, with dense interactions between inode, extent, and chunk/device consistency layers. The most critical discovered issue in-range is a concrete stack corruption bug in `clone_inode_rec` (`memcpy(&new_record, ...)`). Final behavior for log-root loading and top-level program flow remains unresolved until chunk 2 is analyzed.

### Chunk 2: `chunk-e06934a66cb7-00002-of-00002`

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
