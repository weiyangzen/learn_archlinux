# Research: sources/base-system/lvm2/lib/mirror/mirrored.c

Source group: `group-003822-a210f79d4303`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/mirror/mirrored.c`

**Purpose**
Implements the LVM2 segment-type handler for classic device-mapper mirrors (`mirror` target): parsing/exporting mirror metadata, building activation table lines, querying runtime sync/health state, and optional dmeventd monitoring hooks.

**Important symbols and configuration**
- `enum { MIRR_DISABLED, MIRR_RUNNING, MIRR_COMPLETED }`: internal activation-state model, especially for `pvmove`.
- `struct mirror_state { uint32_t default_region_size; }`: cached default region size for target construction.
- Metadata import/export keys:
  - `mirror_count` (required area count)
  - `extents_moved` (sets `PVMOVE` + progress)
  - `region_size` (required when logging is used)
  - `mirror_log` (disk log LV name)
  - `mirrors` (area list)
- Core handlers in `_mirrored_ops`:
  - display: `_mirrored_display`
  - metadata I/O: `_mirrored_text_import_area_count`, `_mirrored_text_import`, `_mirrored_text_export`
  - activation/runtime (when `DEVMAPPER_SUPPORT`): `_mirrored_add_target_line`, `_mirrored_target_percent`, `_mirrored_target_present`, `_mirrored_transient_status`, `_mirrored_modules_needed`
  - monitoring (when `DMEVENTD`): `_target_registered`, `_target_monitor_events`, `_target_unmonitor_events`
- Target capability probe:
  - `_mirrored_target_present` caches mirror target presence/version.
  - `_block_on_error_available` toggled by target/driver version logic.

**Dependencies**
- LVM metadata/display/text config subsystems (`segtype.h`, text import/export, config parsing, LV lookup).
- Device-mapper activation/status interfaces (`targets.h`, `activate.h`, dm mirror status parsing, dm tree node target construction).
- Optional dmeventd registration/event APIs.
- Uses VG/LV helpers (`first_seg`, `seg_lv`, `lv_info`, `vg_mark_partial_lvs`, module listing).

**Integration role**
- Registered via `init_mirrored_segtype`/`init_segtype` as `SEG_TYPE_NAME_MIRROR` with flags `SEG_MIRROR | SEG_AREAS_MIRRORED`.
- Participates in both static metadata lifecycle (read/write VG text format) and runtime activation lifecycle (device-mapper table construction + health/progress polling).
- Supports pvmove-specific behavior by degrading some segments to linear mappings while one mirror segment is actively syncing.

**Risks and edge cases**
- Strict metadata requirements: missing `region_size` with `mirror_log` is a hard error.
- Runtime mismatch checks are strict: if kernel-reported mirror devices/log don’t match metadata major:minor, activation status handling fails.
- `seg->extents_copied` calculation divides by `sm->total_regions` without explicit zero guard (depends on dm status guarantees).
- Static cached capability flags (`_mirrored_checked`, `_mirrored_present`, `_mirror_attributes`) are process-global and not reset.
- Commented FIXME in dmeventd path: event-setting may run while suspended and perform banned operations.
- Monitoring warning path: mirror without dmeventd monitoring may not react to failures (`DM_BLOCK_ON_ERROR` not set).

**Study notes**
- Follow control flow in `_mirrored_add_target_line` first; it explains when mirror target vs linear target is emitted.
- Compare metadata keys in `_mirrored_text_import` and `_mirrored_text_export` to understand on-disk contract.
- For failure semantics, read `_mirrored_transient_status` together with `PARTIAL_LV` propagation (`vg_mark_partial_lvs`).
- Version-gating logic around `block_on_error` is historically compatibility-heavy; good candidate for refactor into shared libdevmapper capability helpers (already noted by FIXME).

