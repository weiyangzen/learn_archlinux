# Research: sources/base-system/lvm2/lib/metadata/metadata-exported.h

Source group: `group-003817-b31ff50aa307`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/metadata/cache_manip.c`
- **Purpose:** Implements cache LV lifecycle and policy handling: mode/policy/metadata-format selection, chunk/meta sizing, create/remove cache layer, flush-before-detach, and cache-pool wiping.
- **Important symbols/config:** `cache_mode_num_to_str`, `cache_set_cache_mode`, `cache_set_policy`, `cache_set_metadata_format`, `cache_set_params`, `cache_vol_set_params`, `lv_cache_create`, `lv_cache_wait_for_clean`, `lv_cache_remove`; sizing constants `DM_TRANSACTION_OVERHEAD`, `DM_BYTES_PER_BLOCK`, `DM_HINT_OVERHEAD_PER_BLOCK`, `DM_MAX_HINT_WIDTH`.
- **Config dependencies:** `allocation_cache_mode_CFG` (and legacy `allocation_cache_pool_cachemode_CFG`), `allocation_cache_pool_chunk_size_CFG`, `allocation_cache_pool_max_chunks`, `allocation_cache_policy_CFG`, `allocation_cache_metadata_format_CFG`, `allocation_cache_settings` subtree.
- **Integration role:** Bridge between CLI intent/config and concrete cache segment metadata/device-mapper behavior; used when creating cache pools, attaching cache to origins, and splitting/removing cache.
- **Risks:** Many mode/segment-shape branches (`cache-pool` vs `cachevol` vs `cache`); flush loop uses polling/sleep with temporary policy switching; metadata/chunk rounding and max-chunk enforcement can surprise users; removal path is stateful and easy to regress.
- **Study notes:** Track call flow from parameter parsing into `cache_set_params`/`cache_vol_set_params`; separately trace active vs inactive `lv_cache_remove` paths.

## `sources/base-system/lvm2/lib/metadata/integrity_manip.c`
- **Purpose:** Manages dm-integrity integration, primarily for RAID images: metadata LV sizing/creation, add/remove integrity layers, extend integrity metadata after RAID growth, mismatch querying.
- **Important symbols/config:** `_lv_size_bytes_to_integrity_meta_bytes`, `_lv_create_integrity_metadata`, `lv_add_integrity_to_raid`, `lv_remove_integrity_from_raid`, `lv_extend_integrity_in_raid`, `_set_integrity_block_size`, `integrity_mode_set`, `lv_integrity_mismatches`.
- **Defaults:** `DEFAULT_TAG_SIZE`, `DEFAULT_MODE='J'`, `DEFAULT_INTERNAL_HASH="crc32c"`, `DEFAULT_BLOCK_SIZE=512`.
- **Dependencies:** LV layering helpers (`insert_layer_for_lv`, `remove_layer_from_lv`), activation/reload flows, FS probing (`fs_block_size_and_type`), device block-size probing (`dev_get_direct_block_sizes`).
- **Integration role:** Converts raid image LVs into integrity stacks (`_iorig` + `_imeta`) and keeps metadata consistent across activation and VG commits.
- **Risks:** Metadata sizing is heuristic (“trial and error”); block-size selection has fallback heuristics when FS info is unknown; failure rollback is complex and partial-state sensitive.
- **Study notes:** Focus on `integrity_recalculate` lifecycle (set on first activation, then cleared in metadata) and active vs inactive conversion behavior.

## `sources/base-system/lvm2/lib/metadata/lv.c`
- **Purpose:** Core LV utility layer for querying relationships/properties, formatting report strings, lock-holder resolution, RAID/cache/thin status interpretation, and activation helpers.
- **Important symbols:** `lv_is_locked` (recursive sub-LV check), `lv_origin_lv`, `lv_pool_lv`, `lv_metadata_size`, `lvseg_percent_with_info_and_seg_status`, `lv_attr_dup_with_info_and_seg_status`, `lv_lock_holder`, `lv_raid_healthy`.
- **Dependencies:** Device-mapper status/info APIs, segtype ops, dmeventd (conditional), lvmlockd locking, recursive LV graph traversal helpers.
- **Integration role:** Shared by reporting commands (`lvs`-style attrs/paths), validation/decision logic, and activation/locking orchestration.
- **Risks:** Attribute-string logic is dense and state-dependent; recursive graph traversal assumes sane LV graph; health/in-sync interpretation differs by active/inactive state.
- **Study notes:** Keep a mapping of attr positions (0-9) from `lv_attr_dup_with_info_and_seg_status`; this function encodes many behaviors used externally.

## `sources/base-system/lvm2/lib/metadata/lv.h`
- **Purpose:** Declares `struct logical_volume` and key LV-facing APIs used across metadata/activation/report code.
- **Important symbols:** `struct logical_volume` fields (`status`, `size`, `segments`, `segs_using_this_lv`, `profile`, `this_glv`), historical LV helper structs (`historical_logical_volume`, `generic_logical_volume`), prototypes for dependency/property/dup/activation functions.
- **Dependencies:** Pulls in `vg.h`, so it sits high in metadata type graph.
- **Integration role:** Contract header tying LV state model to helper functions implemented in `lv.c` and other metadata modules.
- **Risks:** Structural assumptions are strict (notably `lvid` must remain first for report code); broad include surface can amplify coupling.
- **Study notes:** Read alongside `metadata-exported.h` macros to understand how `status` bits map to helpers declared here.

## `sources/base-system/lvm2/lib/metadata/lv_alloc.h`
- **Purpose:** Allocation/manipulation API for LV segments/extents.
- **Important symbols:** `alloc_lv_segment`, `allocate_extents`, `lv_add_segment`, `lv_extend`, `set_lv_segment_area_pv/lv`, `release_*_lv_segment_area`, `alloc_destroy`.
- **Dependencies:** Uses exported metadata types (`metadata-exported.h`) and segment/alloc policy enums.
- **Integration role:** Common allocator interface used by create/extend/reshape/split paths across metadata modules.
- **Risks:** Large parameter-rich APIs are easy to misuse; callers must maintain many invariants (area counts, lengths, segment type compatibility).
- **Study notes:** Trace `allocate_extents` -> `lv_add_segment`/`lv_extend` lifecycles to understand ownership of `alloc_handle`.

## `sources/base-system/lvm2/lib/metadata/merge.c`
- **Purpose:** Segment merge/split operations plus comprehensive LV segment consistency checks (especially RAID-specific invariants).
- **Important symbols:** `lv_merge_segments`, `_merge` via `segtype->ops->merge_segments`, `check_lv_segments_complete_vg`, `check_lv_segments_incomplete_vg`, `lv_split_segment`, `_lv_split_segment`, RAID validators (`_check_raid_seg*`).
- **Dependencies:** `lv_alloc.h` for segment cloning/splitting helpers, segtype callbacks, VG validation.
- **Integration role:** Safety net for metadata correctness and structural normalization; supports operations that need exact segment boundaries.
- **Risks:** Validation matrix is large and brittle when new segment features are added; error reporting is truncated after `ERROR_MAX`; split math differs for striped segments.
- **Study notes:** Distinguish “complete_vg” semantic checks from “incomplete_vg” topology/reference checks; both are needed for debugging metadata corruption.

## `sources/base-system/lvm2/lib/metadata/metadata-exported.h`
- **Purpose:** Central exported metadata contract: flags, enums, core structs (`lv_segment`, `lvcreate_params`, etc.), and cross-module function prototypes.
- **Important symbols/config:** Status flag bitmasks (LV/VG/PV), helper macros (`lv_is_*`), cache/integrity/thin enums, `activation_change_t`, and prototypes for cache/integrity/raid/thin/vdo operations.
- **Dependencies:** Aggregates `id.h`, `pv.h`, `vg.h`, `lv.h`, lockd and percent headers.
- **Integration role:** Backbone header connecting command-layer operations to metadata internals; defines most shared type/flag vocabulary.
- **Risks:** Heavy macro/bitflag reuse across object types can be confusing; many internal-use flags are globally visible, increasing accidental misuse risk.
- **Study notes:** Build a local reference table for overlapping flag bits and for `lv_segment` field ownership by segment type (cache/thin/raid/integrity/vdo).

