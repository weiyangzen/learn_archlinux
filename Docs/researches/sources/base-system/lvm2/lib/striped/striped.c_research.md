# Research: sources/base-system/lvm2/lib/striped/striped.c

Source group: `group-003830-916e62b4141d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/striped/striped.c`

**Purpose**
Implements LVM segment-type behavior for both `striped` and `linear` LVs through one shared handler table. It covers metadata import/export, display, merge compatibility, and (when enabled) device-mapper target construction/presence checks.

**Important symbols / configuration**
- `_striped_ops`: central `segtype_handler` vtable wiring all behaviors.
- `init_striped_segtype()` / `init_linear_segtype()`: both call `_init_segtype()` with different names/target flags.
- `_striped_name()`: reports `linear` when `area_count == 1`, otherwise segment type name.
- `_striped_text_import_area_count()`: reads `stripe_count` from text metadata.
- `_striped_text_import()`: reads `stripe_size` (only for multi-stripe), reads `stripes` list, divides `seg->area_len` by `area_count`, then imports areas.
- `_striped_text_export()`: writes `stripe_count`, optional `stripe_size`, then area list.
- `_striped_merge_segments()` + `_striped_segments_compatible()`: merge adjacent compatible segments; requires same stripe geometry, contiguous PV extents per stripe, and identical tags.
- `#ifdef DEVMAPPER_SUPPORT`:
  - `_striped_add_target_line()`: emits linear target for 1 area, striped target otherwise, then appends area mapping lines.
  - `_striped_target_present()`: cached check for both `linear` and `striped` dm targets.
  - `_striped_target_status_compatible()`: currently accepts `linear` status type.

**Dependencies**
- LVM core metadata/segment APIs (`segtype.h`, `metadata.h`, `pv_alloc.h`).
- Text metadata parser/exporter (`text_import.h`, `text_export.h`, `config.h`).
- Display/logging (`display.h`, `lib.h`).
- Activation/device-mapper plumbing (`targets.h`, `activate.h`) under `DEVMAPPER_SUPPORT`.
- Tag comparison via `str_list_lists_equal`.

**Integration role**
This file is the segment-type plugin logic that lets the rest of LVM treat striped/linear segments uniformly via handler callbacks. It bridges:
- on-disk text metadata ↔ in-memory `lv_segment`,
- in-memory segment layout ↔ dm target table lines,
- segment lifecycle operations (display, merge, destroy).

**Risks / edge cases**
- `_striped_text_import()` mutates `seg->area_len /= seg->area_count`; correctness depends on upstream initialization and divisibility assumptions.
- Merge logic is intentionally strict (`FIXME` notes potential relaxation), so valid merge opportunities may be missed.
- `_striped_target_present()` uses static cached state; if runtime target availability changes, cache won’t refresh.
- `_striped_target_status_compatible()` only matching `linear` may be surprising in striped context (likely tied to status parsing expectations elsewhere).

**Study notes**
- Track how `area_len`, `len`, and stripe geometry are initialized before import to confirm unit invariants.
- Follow callers of `merge_segments` to see when strict compatibility impacts VG metadata compaction.
- Compare with other segtypes (e.g., mirror/raid) to understand why status compatibility is linear-only here.

