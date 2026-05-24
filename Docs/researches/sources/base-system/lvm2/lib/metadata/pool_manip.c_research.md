# Research: sources/base-system/lvm2/lib/metadata/pool_manip.c

Source group: `group-003818-a565e0b78a5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/metadata/metadata.c`

- **Purpose:** Core VG/PV/LV metadata orchestration layer: create/read/validate/update/commit/revert volume group state, enforce access rules, and coordinate metadata areas (MDAs) across devices.
- **Important symbols/configuration:** `vg_read`, `_vg_read`, `vg_write`, `vg_commit`, `vg_revert`, `vg_validate`, `pv_create`, `add_pv_to_vg`, `vg_split_mdas`, `_vg_adjust_ignored_mdas`, `scan_text_mismatch`; config-driven behavior via `devices_*` alignment flags, `devices_allow_changes_with_duplicate_pvs_CFG`, `local_extra_system_ids_CFG`, `metadata_lvs_history_retention_time_CFG`, `default_data_alignment`.
- **Dependencies:** Heavy coupling to `lvmcache` (scan results, outdated/bad MDA tracking), format handlers (`fmt->ops` for read/write/setup), lock subsystems (`lock_vol`, `lvmlockd`, clustered/shared logic), activation, archiver/backup, device topology and block-size probes.
- **Integration role:** Central transaction boundary for metadata lifecycle: label scan -> `format_instance` -> VG object assembly -> consistency/access checks -> write/precommit/commit across MDAs -> notify/backup/cache updates.
- **Risks:** Complex partial-failure paths (MDA write/precommit/commit asymmetry), lock/access policy branching (system_id/lock_type/exported/clustered), duplicate/outdated PV metadata handling, and many “best effort” fallbacks that may hide deeper storage inconsistency.
- **Study notes:** Trace call graph around `vg_read(...READ_FOR_UPDATE...)` and `vg_write` first; then study MDA ignore balancing and outdated-PV wiping; finally review validation + historical-LV cleanup interactions for side effects before write.

## FILE: `sources/base-system/lvm2/lib/metadata/metadata.h`

- **Purpose:** Primary internal metadata API/contract definitions for VG/PV/LV operations and per-format metadata-area behavior.
- **Important symbols/configuration:** `struct metadata_area_ops`, `struct metadata_area`, `struct format_handler`, `struct format_instance_ctx`; flags like `MDA_*`, `BAD_MDA_*`, `FMT_PRECOMMIT`, `POSTORDER_FLAG`; helper macros `dm_div_up`, `dm_round_up`.
- **Dependencies:** Pulls in device cache, string utilities, exported metadata types; defines interfaces implemented by format backends and used by metadata/mirror/pool modules.
- **Integration role:** Architectural boundary between generic metadata orchestration and format-specific implementation (`vg_read/vg_write/pv_*` ops), plus shared utility declarations used across `lib/metadata`.
- **Risks:** Large interface surface with many function pointers; correctness depends on backend implementations honoring implicit contracts (e.g., consistency expectations around `vg_write` and indexed MDA management).
- **Study notes:** Read this header before any `.c` in `lib/metadata`; map each high-impact op (`vg_read`, `vg_write`, `pv_initialise`, `create_instance`, `destroy_instance`) to concrete format-text implementations.

## FILE: `sources/base-system/lvm2/lib/metadata/mirror.c`

- **Purpose:** Implements mirror LV transformations: add/remove/split/collapse mirror images, mirror log creation/conversion, pvmove-layer handling, and mirror consistency workflows.
- **Important symbols/configuration:** `lv_add_mirrors`, `lv_remove_mirrors`, `remove_mirror_images`, `_remove_mirror_images`, `_split_mirror_images`, `collapse_mirrored_lv`, `add_mirror_log`, `_init_mirror_log`; mirror log constants `MIRROR_MAGIC`, `MIRROR_DISK_VERSION`; deprecated mirrored-log gate via `global_support_mirrored_mirror_log_CFG`.
- **Dependencies:** Activation/suspend-resume path, metadata commit (`vg_write`/`vg_commit`), LV allocation/segment manipulation helpers, locking/shared VG activation semantics, device I/O for on-disk mirror log header.
- **Integration role:** Stateful bridge between logical mirror topology edits and runtime DM state, with staged metadata commits and careful cleanup of temporary/orphan layers.
- **Risks:** High operational complexity under failure (deactivation failures, partial mirrored logs, out-of-sync primary-leg constraints), plus destructive multi-step flows where interruption can leave cleanup-required orphan LVs.
- **Study notes:** Focus on `_shift_mirror_images` rationale (primary ordering safety), then follow `_remove_mirror_images` end-to-end; compare LV-by-LV mirrors vs segment-preserving mirror conversions.

## FILE: `sources/base-system/lvm2/lib/metadata/pool_manip.c`

- **Purpose:** Common thin/cache pool wiring and lifecycle helpers: attach/detach pool data/metadata/origin relationships, create pool internals, chunk-size recalculation, and metadata spare LV management.
- **Important symbols/configuration:** `attach_pool_lv`, `detach_pool_lv`, `create_pool`, `attach_pool_metadata_lv`, `attach_pool_data_lv`, `handle_pool_metadata_spare`, `update_pool_metadata_min_max`, `recalculate_pool_chunk_size_with_dev_hints`; policies via `CHUNK_SIZE_CALC_POLICY_*`, default pool-metadata-spare behavior.
- **Dependencies:** Segment type checks (`thin`, `cache`, `pool`), LV allocation/rename/remove helpers, thin message queueing (`DM_THIN_MESSAGE_*`), device topology hints (`minimum_io_size`/`optimal_io_size`), activation and metadata commits.
- **Integration role:** Canonical connector between generic LV graph and pool-specific semantics (hidden internal LVs, historical linkage on detach, metadata/device sizing constraints).
- **Risks:** Detach path complexity (origin/indirect-origin chain rewiring, message dedup/removal), naming/rename coupling for internal LVs (`_tmeta/_cmeta/_pmspare`), and failure windows after intermediate metadata commits.
- **Study notes:** Study attach/detach invariants first (status flags + segs_using_this_lv links), then pool creation sequence and spare metadata policy; verify how historical LV recording changes detach behavior.

## FILE: `sources/base-system/lvm2/lib/metadata/pv.c`

- **Purpose:** PV accessor/utilities layer and PV metadata-area state helpers used by reporting and metadata mutation paths.
- **Important symbols/configuration:** getters (`pv_size`, `pv_free`, `pv_mda_*`, `pv_attr_dup`), `is_orphan`, `is_missing_pv`, `is_used_pv`, `pv_mda_set_ignored`, `lvmcache_info_mda_free`.
- **Dependencies:** Relies on `lvmcache` as source of PV label/MDA/ext-flag truth and uses metadata-area APIs (`mda_set_ignored`, `mda_locns_match`) to synchronize cache and in-memory VG/FID views.
- **Integration role:** Read-model and small mutation helpers used by command/reporting code and by higher-level metadata flows to inspect PV status and adjust MDA ignore state safely.
- **Risks:** Some getters assume valid `pv->vg/pv->dev`; `is_used_pv` behavior depends on format feature flags and cache consistency; `pv_mda_set_ignored` has subtle non-orphan semantics and guardrails to avoid disabling all VG metadata copies.
- **Study notes:** Good entry point for understanding PV state fields; pair with `metadata.c` functions that consume these helpers (`_check_pv_ext`, `check_pv_dev_sizes`, `pv_change_metadataignore`).

