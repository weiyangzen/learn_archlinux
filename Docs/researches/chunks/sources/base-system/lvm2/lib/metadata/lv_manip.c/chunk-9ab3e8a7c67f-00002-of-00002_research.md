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
