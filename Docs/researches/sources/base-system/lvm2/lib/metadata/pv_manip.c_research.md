# Research: sources/base-system/lvm2/lib/metadata/pv_manip.c

Source group: `group-003819-9aed89e8f368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/metadata/pv.h`
- **Purpose:** Core in-memory model of an LVM Physical Volume (`struct physical_volume`) plus accessor/query API used across metadata, allocation, and display paths.
- **Important symbols/configuration:** `id`/`old_id`, `dev`, `fmt`/`fid`, transient `vg_name`/`vg_id` before parent VG exists, linked `vg` pointer, PE geometry (`pe_size`, `pe_start`, `pe_count`, `pe_alloc_count`, alignment), bootloader area (`ba_start`, `ba_size`), status flags (`is_labelled`, `wrong_vg`), and `segments`/`tags` lists.
- **Dependencies:** `lib/id/id.h`, `libdm/libdevmapper.h`, forward-declared `device`, `format_type`, `volume_group`, `label`, `lvmcache_info`.
- **Integration role:** Contract header for PV metadata consumers; many modules rely on getters like `pv_size`, `pv_free`, `pv_mda_*`, `is_missing_pv`, and string dup helpers for reporting/CLI output.
- **Risks:** Split ownership/lifecycle between `vg_name`/`vg_id` and `vg` can drift if synchronization is imperfect; bitfield/status correctness is critical for allocation safety.
- **Study notes:** Trace where `pv->segments` invariants are enforced (`check_pv_segments`) and where `pe_alloc_count`/`vg->free_count` are adjusted to understand consistency guarantees.

## `sources/base-system/lvm2/lib/metadata/pv_alloc.h`
- **Purpose:** Public interface for PV segment allocation/manipulation primitives.
- **Important symbols/configuration:** `alloc_pv_segment_whole_pv`, `assign_peg_to_lvseg`, `discard_pv_segment`, `release_pv_segment`, `check_pv_segments`, `merge_pv_segments`.
- **Dependencies:** Forward declarations for `dm_pool`, `dm_list`, `physical_volume`, `pv_segment`, `lv_segment`, `volume_group`.
- **Integration role:** Bridge between higher-level LV allocation logic and low-level PV segment bookkeeping.
- **Risks:** APIs mutate shared VG/PV accounting; callers must respect side effects (especially release/merge behavior).
- **Study notes:** Use with `pv_manip.c` implementation to understand required call ordering and consistency checks.

## `sources/base-system/lvm2/lib/metadata/pv_list.c`
- **Purpose:** Parses user PV selectors (names/tags/PE ranges) and builds filtered PV lists for allocation operations.
- **Important symbols/configuration:** `_parse_pes` supports forms like `:N`, `:N-M`, `:N+LEN`, defaults to whole PV when no range; `_add_pe_range` rejects overlaps; `_create_pv_entry` filters by `ALLOCATABLE_PV`, missing PV, and free extents.
- **Dependencies:** `lib/misc/lib.h`, `lvm-string` escaping helpers, `str_list` tag matching, device aliases, metadata lookup (`find_pv_in_vg`).
- **Integration role:** Converts CLI-like arguments into internal `pv_list` + `pe_ranges` structures consumed by map/allocation code.
- **Risks:** Parsing is strict and easy to fail on malformed separators; duplicate PV entries are merged by device pointer, so alias/name expectations must align.
- **Study notes:** Follow `create_pv_list -> create_pv_maps` path; confirm error handling semantics (`return_NULL`/`return_0`) expected by callers.

## `sources/base-system/lvm2/lib/metadata/pv_manip.c`
- **Purpose:** Implements PV segment lifecycle: create whole-PV free segment, split, assign to LV, discard on release, merge/free, resize PV, and consistency auditing.
- **Important symbols/configuration:** `_pv_split_segment`, `assign_peg_to_lvseg`, `release_pv_segment`, `_merge_free_pv_segment`, `check_pv_segments`; resize flow `_pv_resize`/`pv_resize_single`; discard gated by `devices_issue_discards_CFG` and device discard capability checks.
- **Dependencies:** Metadata core, `pv_alloc.h`, command context/prompts, locking/config/display helpers, format ops (`fmt->ops->pv_resize`), device ops (`dev_discard_*`, `dev_get_size`).
- **Integration role:** Critical state transition layer that updates both per-PV segment topology and VG aggregate counters (`free_count`, `extent_count`), then persists via `pv_write`/`vg_write`/`vg_commit`.
- **Risks:** Iterator invalidation when releasing segments is explicitly called out; counter mismatches can corrupt allocator assumptions; resizing with overridden size can risk data loss if operator confirms unsafe values.
- **Study notes:** Validate invariants before/after each mutator (`pe_alloc_count`, segment contiguity, LV back-pointers). `check_pv_segments` is the authoritative sanity check.

## `sources/base-system/lvm2/lib/metadata/pv_map.c`
- **Purpose:** Builds and maintains per-PV free-area maps (`pv_map`/`pv_area`) used by allocators to choose extents.
- **Important symbols/configuration:** `_create_maps`, `_create_all_areas_for_pv`, `_create_alloc_areas_for_pv`, `_insert_area` (size-ordered list), `consume_pv_area`, `reinsert_changed_pv_area`, `pv_maps_size`; honors `ALLOCATABLE_PV` and transient `PV_ALLOCATION_PROHIBITED`.
- **Dependencies:** `pv_map.h`, metadata types/lists/assert.
- **Integration role:** Transforms free `pv->segments` plus optional PE range constraints into allocator-ready ordered candidate areas.
- **Risks:** In-file FIXME flags potential sort inconsistency when reinserting reduced areas (`unreserved` vs `count` comparison); overlap handling is also explicitly marked FIXME.
- **Study notes:** Study how provisional reservations update `unreserved` and list ordering across one allocation pass; this impacts fairness/placement quality.

## `sources/base-system/lvm2/lib/metadata/pv_map.h`
- **Purpose:** Defines inverse mapping structures for allocation-time free-space reasoning on PVs.
- **Important symbols/configuration:** `struct pv_area` (`start`, `count`, `unreserved`), `struct pv_area_used` (per-parallel-attempt tracking), `struct pv_map` (`areas`, `pe_count`), and constructors/mutators (`create_pv_maps`, `consume_pv_area`, `reinsert_changed_pv_area`, `pv_maps_size`).
- **Dependencies:** `lib/metadata/metadata.h` for `physical_volume`, `dm_list`, and related types.
- **Integration role:** Shared contract between allocator strategies and map-building/manipulation implementation in `pv_map.c`.
- **Risks:** Correctness depends on ensuring aggregate `used` across shared `pv_area` references never exceeds `count`.
- **Study notes:** Pair with allocator code that consumes `pv_area_used` to understand parallel allocation constraints and anti-double-allocation logic.

