# Research: sources/base-system/lvm2/lib/metadata/snapshot_manip.c

Source group: `group-003820-aa55fe907754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/metadata/raid_manip.c`

**Purpose**
- Main RAID LV manipulation engine for LVM2: reshape, takeover conversion, image add/remove, split/merge, rebuild/replace, metadata sub-LV handling, and degraded/partial recovery paths.

**Important symbols / configuration**
- Capability gates: `_reshape_is_supported()`, `_rebuild_with_emptymeta_is_supported()` using `segtype->ops->target_present()` and `RAID_FEATURE_*`.
- Sizing constraints: `raid_ensure_min_region_size()`, `_check_region_size_constraints()`, `_check_max_raid_devices()`, `_check_max_mirror_devices()`.
- Core flows:
  - Conversion entry: `lv_raid_convert()`
  - Reshape path: `_reshape_requested()` -> `_raid_reshape()` (+ add/remove/keep-image helpers)
  - Takeover path: `_get_takeover_fn()` + many `_takeover_from_*_to_*` wrappers + `_takeover_*_wrapper`.
- Critical state flags: `LV_REBUILD`, `LV_RESHAPE`, `LV_RESHAPE_DELTA_DISKS_PLUS/MINUS`, `LV_REMOVE_AFTER_RESHAPE`, `LV_RESHAPE_DATA_OFFSET`.
- Conversion matrix linkage: `#include "takeover_matrix.h"` and `_possible_takeover_reshape_types[]`.

**Dependencies**
- Deep coupling to metadata and activation stack: `metadata.h`, `lv_alloc.h`, `activate.h`, `locking.h`, `lvmlockd.h`, `segtype.h`.
- Relies on many LV/VG lifecycle primitives (`vg_write/commit/revert`, suspend/resume, activate/deactivate, archive, lv_update_and_reload*`).
- Uses kernel status/health queries (`lv_raid_status`, `lv_raid_dev_health`, `lv_raid_data_offset`, etc.).

**Integration role**
- Backend implementation for high-level `lvconvert`/RAID operations, including online transforms and repair workflows.
- Bridges in-memory topology edits with on-disk metadata commits and kernel table reloads.

**Risks**
- Several paths are explicitly marked fragile (`FIXME` comments): multi-step commits can be crash-unsafe/partially irreversible.
- Heavy reliance on ordering of suspend/commit/resume and flag clearing; incorrect sequencing can cause repeated rebuild/reshape on reactivation.
- Complex rename/reorder logic for sub-LVs (`rimage/rmeta`) increases risk of name-collision or inconsistent intermediate states.
- Behavior varies by kernel RAID target features; unsupported feature detection is runtime, not compile-time.
- Large function surface with many conditional branches makes regression risk high in edge cases (raid10, partial legs, integrity, clustered/shared VG).

**Study notes**
- Start from `lv_raid_convert()` and trace decision split: reshape vs takeover.
- Then study `_lv_update_reload_fns_reset_eliminate_lvs()` since it is the common “commit/reload/cleanup/reset-flags” orchestrator.
- For repair paths, follow `_lv_raid_rebuild_or_replace()` and `lv_raid_remove_missing()`.
- For layout transforms, focus on `_takeover_upconvert_wrapper()` and `_takeover_downconvert_wrapper()` before individual wrapper functions.

---

## `sources/base-system/lvm2/lib/metadata/segtype.c`

**Purpose**
- Minimal resolver utilities that map segment names/flags to registered `segment_type` objects.

**Important symbols / behavior**
- `get_segtype_from_string(cmd, str)`:
  - searches `cmd->segtypes` by exact name;
  - if missing, creates unknown type via `init_unknown_segtype()`, inserts it, logs warning.
- `get_segtype_from_flag(cmd, flag)`:
  - reverse-iterates list to prefer alias-friendly entries (comment example: `raid5` over `raid5_ls`);
  - logs internal error if no match.

**Dependencies**
- `cmd_context` segment-type registry (`cmd->segtypes` list).
- Unknown-type constructor `init_unknown_segtype()`.

**Integration role**
- Used everywhere parsing metadata and choosing segment handlers, including RAID conversion logic in `raid_manip.c`.

**Risks**
- Unknown segtype fallback allows metadata ingest to proceed with warning, potentially deferring failure to later execution paths.
- Flag-based lookup depends on list ordering for alias preference; ordering changes can alter user-visible type names.

**Study notes**
- When debugging segtype mismatch/alias issues, inspect segtype registration order and flag overlaps first.

---

## `sources/base-system/lvm2/lib/metadata/segtype.h`

**Purpose**
- Central type system contract for LVM segments: feature flags, segtype names, predicate macros, handler interface, and target capability bits.

**Important symbols / configuration**
- Bitflags for segment classes and RAID variants: `SEG_RAID0`, `SEG_RAID1`, `SEG_RAID5_*`, `SEG_RAID6_*`, `SEG_RAID10_NEAR`, etc.
- Name constants: `SEG_TYPE_NAME_*` (linear/striped/mirror/raid variants/thin/cache/vdo/integrity).
- Predicate macros at both type and segment level: `segtype_is_*` and `seg_is_*`.
- `struct segment_type` + `struct segtype_handler` function table (target naming, import/export, activation table line generation, status parsing, feature detection).
- Runtime feature bits: `RAID_FEATURE_*`, `THIN_FEATURE_*`, `CACHE_FEATURE_*`, `VDO_FEATURE_*`, `SNAPSHOT_FEATURE_FIXED_LEAK`.

**Dependencies**
- Depends on exported metadata structs and many forward-declared runtime components (`dev_manager`, activation opts, formatter, config nodes).

**Integration role**
- Shared API/ABI layer used by all segment implementations and all conversion/manipulation code.
- Encodes capability checks used by snapshot/RAID logic.

**Risks**
- Extensive macro logic can hide subtle semantic differences (e.g., alias equivalence, string-vs-flag checks).
- `segtype_is_any_raid10()` currently effectively near-only (far/offset placeholders), so assumptions about RAID10 variants are constrained.
- Adding new flags/types requires synchronized updates across macros, handlers, and conversion matrices.

**Study notes**
- Treat this as the authoritative map for “what a segtype means” before reading conversion code.

---

## `sources/base-system/lvm2/lib/metadata/snapshot_manip.c`

**Purpose**
- Classic snapshot/origin/COW lifecycle management: create/remove snapshot topology, visibility rules, merge state toggling, and origin eligibility checks.

**Important symbols / configuration**
- `SNAPSHOT_MIN_CHUNKS` and sizing helpers:
  - `_cow_max_size()`, `_cow_extra_chunks()`, `cow_max_extents()`, `cow_has_min_chunks()`.
- Topology/state helpers:
  - `lv_is_origin()`, `lv_is_cow()`, `find_cow()`, `find_snapshot()`, `origin_from_cow()`.
- Merge state management:
  - `init_snapshot_merge()`, `clear_snapshot_merge()`, `lv_is_merging_cow()`.
- Create/remove operations:
  - `vg_add_snapshot()`, `vg_remove_snapshot()`.
- Safety gate:
  - `validate_snapshot_origin()` rejects unsupported origin types (including some RAID-integrity/cached combinations).

**Dependencies**
- Uses segtype lookup for snapshot target capabilities (`SNAPSHOT_FEATURE_FIXED_LEAK`).
- Relies on metadata and activation lifecycle operations (`vg_write/commit`, suspend/resume, activate/deactivate).

**Integration role**
- Implements snapshot metadata wiring and runtime transitions used by snapshot-related commands.

**Risks**
- Active-origin removal path is sequencing-sensitive (deactivate/suspend/commit/resume); failure handling must preserve consistency.
- Visibility semantics are non-trivial (snapshot LV fiction, virtual origins, merging behavior) and can confuse callers.
- Kernel feature variance (snapshot leak fix detection) affects sizing margin behavior.

**Study notes**
- Trace `vg_add_snapshot()` + `init_snapshot_seg()` for object graph setup.
- Trace `vg_remove_snapshot()` carefully for activation-state-dependent commit/resume flow.
- Use `validate_snapshot_origin()` as the policy reference for unsupported snapshot origins.

