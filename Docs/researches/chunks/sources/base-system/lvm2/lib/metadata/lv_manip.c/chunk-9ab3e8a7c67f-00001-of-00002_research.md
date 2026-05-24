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
