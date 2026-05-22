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
