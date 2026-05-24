# Research: sources/base-system/lvm2/lib/metadata/lv_manip.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/lvm2/lib/metadata/lv_manip.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/lvm2/lib/metadata/lv_manip.c/chunk-9ab3e8a7c67f-00001-of-00002_research.md` |
| 2 | 262144-309162 | `Docs/researches/chunks/sources/base-system/lvm2/lib/metadata/lv_manip.c/chunk-9ab3e8a7c67f-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9ab3e8a7c67f-00001-of-00002`

## CHUNK: `sources/base-system/lvm2/lib/metadata/lv_manip.c` (bytes 0–262144)

### Purpose
This chunk is the core LV manipulation engine for LVM metadata logic. It covers:
- LV type/layout/role classification (`lv_layout_and_role` + helpers for mirror/raid/thin/cache/integrity/vdo).
- Segment/LV graph bookkeeping (segment references, sub-LV traversal, visibility, layering).
- Extent allocation planning and placement across PVs (`alloc_handle`, `_allocate`, policy logic).
- LV size mutation paths (extend/reduce/empty/remove/replace-with-error).
- Rename, remove-with-dependencies, and activation/reload workflows.
- Resize orchestration including filesystem-aware flows (`--fs` behavior, fsck/mount/unmount handling).

### Important Symbols / Configuration
- Allocation behavior flags: `A_CONTIGUOUS_TO_LVSEG`, `A_CLING_TO_LVSEG`, `A_CLING_TO_ALLOCATED`, `A_CLING_BY_TAGS`, `A_POSITIONAL_FILL`, `A_PARTITION_BY_TAGS`.
- Key structs:
  - `alloc_handle`, `alloc_parms`, `alloc_state` (allocation policy state machine).
  - `allocated_area`, `seg_pvs`, `dm_list_and_mempool`.
- LV type taxonomy:
  - `LV_TYPE_*` enum + `_lv_type_names` mapping for output roles/layout.
- Region/stripe helpers:
  - `_get_default_region_size`, `get_default_region_size`, `_round_to_stripe_boundary`, `_calc_area_multiple`.
- Config knobs read from `lvm.conf` trees:
  - mirror/raid region size,
  - allocation cling tags and maximize cling,
  - separate-PV requirements for mirror/cache/thin metadata,
  - autoextend thresholds/percents for thin/vdo/snapshot.
- Filesystem integration controls:
  - `lp->fsopt` (`checksize`, `resize`, `resize_fsadm`),
  - `lp->fsmode` (`manage`, `nochange`, `offline`),
  - `lp->nofsck`, `lp->yes`, `lp->force`.

### Dependencies (as seen in this chunk)
- Metadata/model APIs: `metadata.h`, `lv_alloc.h`, `pv_alloc.h`, `segtype.h`.
- Activation/locking: `activate.h`, `locking.h`, `lvmlockd.h`.
- Data structures/utilities: `dm_list`, mempools, string/tag list helpers, radix tree.
- Device/filesystem helpers: discard/blk ops, fs probing/scripts, command execution.
- Many external helpers are assumed from other units (e.g. `lv_update_and_reload`, `create_pool`, `raid_*`, `thin_*`, `fs_*`, `lockd_*`).

### Integration Role
This file sits at the boundary between:
- **Metadata graph changes** (LV/segment objects and relationships),
- **Allocation decisions** (where extents are placed),
- **Kernel activation state** (suspend/resume/reload),
- **User-facing command semantics** (resize/remove/rename safety and prompts).

It is effectively a central orchestrator used by high-level commands (`lvextend`, `lvreduce`, `lvresize`, `lvremove`, rename paths).

### Risks / Fragility Points
- Very high control-flow complexity; many feature-specific branches (raid/thin/cache/vdo/integrity/snapshot).
- Partial-failure windows around unlock/relock during long fs operations; code mitigates with VG mismatch rechecks, but restart/error paths are complex.
- Allocation policy behavior is subtle (cling/contiguous/tags/positional fill + retries), making regressions easy.
- Layered LV resizing/removal depends on strict assumptions (`get_only_segment_using_this_lv`, single-user expectations).
- Multiple FIXME/TODO markers indicate known technical debt and workaround logic.
- Many operations interleave metadata writes, activation transitions, and object graph mutations; ordering bugs could leave inconsistent state.

### Study Notes
- Read in this order for comprehension:
  1. `alloc_handle` + `_alloc_init` + `_allocate` + `_find_some_parallel_space`.
  2. `_lv_reduce` / `lv_extend` / `lv_resize` end-to-end flow.
  3. Layering helpers: `insert_layer_for_lv`, `remove_layer_from_lv`, `split_parent_segments_for_layer`.
  4. Removal/rename traversal: `_for_each_sub_lv`, `lv_remove_with_dependencies`, `lv_rename_update`.
- Track invariants explicitly while reading:
  - `le_count`, `size`, `seg->len`, `seg->area_len`, `area_count`.
  - `segs_using_this_lv` reference counts.
  - active vs inactive requirements before destructive changes.
- This chunk ends mid-function (`_match_seg_area_to_pe_range`), so PE-range matching/layer insertion logic is incomplete in this view.

### Chunk 2: `chunk-9ab3e8a7c67f-00002-of-00002`

## File: `sources/base-system/lvm2/lib/metadata/lv_manip.c` (CHUNK `chunk-9ab3e8a7c67f-00002-of-00002`)

### Purpose in this chunk
This portion implements high-impact LV lifecycle logic: segment splitting for `pvmove`, layer insertion on matching PV ranges, LV wipe/zero workflows, activation-skip policy, feature validation, and the main LV creation pipeline (including thin/cache/snapshot/VDO/raid branches and rollback paths).

### Important symbols and configuration
- `_align_segment_boundary_to_pe_range()`: splits LV segments so boundaries align to PE ranges on a target PV.
- `_split_large_segments_for_pvmove()`: enforces `allocation/pvmove_max_segment_size_mb`; stripe-aligns split size and repeatedly calls `lv_split_segment()`.
- `insert_layer_for_segments_on_pv()`: combines the two split helpers and inserts layer segments only where `_match_seg_area_to_pe_range()` matches.
- `wipe_lv()`: signature wipe + zeroing flow; uses `allocation/zero_metadata` for metadata LVs; prefers `BLKZEROOUT` then falls back to `dev_set_bytes()`.
- `activate_and_wipe_lvlist()` / `activate_and_wipe_lv()`: temporary activation, wipe, and deactivation wrapper.
- `lv_set_activation_skip()` / `lv_activation_skip()`: governs `LV_ACTIVATION_SKIP` behavior (default auto-skip for thin snapshots if enabled).
- `_should_wipe_lv()`: central policy gate for when zero/wipe is required or skipped.
- `_vg_check_features()`: validates VG metadata capabilities (`FMT_SEGMENTS`, `FMT_TAGS`, restricted readahead, stripe size limits, max LV count).
- `_lv_create_an_lv()`: core create state machine for many segment types; handles pool/origin resolution, activation, zeroing, conversion, lockd init, metadata commit, and cleanup.
- `lv_create_single()`: optional pool-precreation wrapper, then delegates to `_lv_create_an_lv()`.

### Dependencies and external coupling
- Metadata/list infra: `dm_list_*`, `lv_segment`, `logical_volume`, `volume_group`, `pv_list`.
- Allocation/manipulation: `lv_split_segment`, `lv_extend`, `lv_reduce`, `set_lv_segment_area_lv`.
- Activation/device ops: `activate_lv`, `deactivate_lv`, `lv_active_change`, `sync_local_dev_names`, `dev_cache_get`, `label_scan_open_rw`, `dev_set_bytes`, `wipe_known_signatures`.
- Thin/cache/VDO/raid helpers: `update_thin_pool_lv`, `attach_pool_lv`, `attach_thin_pool_message`, `cache_set_params`, `lv_cache_create`, `convert_vdo_pool_lv`, `add_mirror_log`, integrity helpers.
- Locking/persistence: `lockd_*`, `vg_write`, `vg_commit`.
- Config lookup: `find_config_tree_int/bool` for operational limits and zeroing policy.

### Integration role
- Acts as orchestration glue between metadata mutation and runtime DM state.
- Ensures created LVs are valid against VG feature constraints before persisting.
- Handles delicate sequencing: lock acquisition, metadata commit, activation, wipe/format, and conversion-finalization.
- Provides explicit rollback/deactivation paths for partial failures, especially in thin/cache conversion flows.

### Risks and edge cases
- Segment splitting while iterating requires careful iterator validity assumptions.
- Size/extent arithmetic (`MiB -> extents`, stripe alignment, `uint32_t` bounds) can produce subtle truncation behavior.
- Complex error recovery (`revert_new_lv`, lockd unlock/free, partial activation) risks leaked state or manual cleanup requirements.
- Thin pool transaction-id restoration logic after failed snapshot suspend/resume is fragile and state-sensitive.
- Wipe behavior depends on activation and readonly flags; failures may leave `LV_NOSCAN` or partially initialized data paths.
- Multiple feature-specific branches in `_lv_create_an_lv()` increase regression risk when adding new segment types.

### Study notes
- Read `_match_seg_area_to_pe_range()` and `_extend_layer_lv_for_segment()` (outside this chunk) to complete the pvmove/layering mental model.
- Trace `_lv_create_an_lv()` by scenario (thin snapshot, cache conversion, VDO pool) with a sequence diagram; this function is the control-plane hub.
- Verify lockd + rollback invariants first when modifying creation flow.
- Focus tests on failure injection around `vg_write/vg_commit`, activation failures, and thin pool message handling.
