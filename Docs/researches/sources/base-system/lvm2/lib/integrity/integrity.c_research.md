# Research: sources/base-system/lvm2/lib/integrity/integrity.c

Source group: `group-003812-56cd87fefa90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/integrity/integrity.c`

### Purpose
Implements the LVM segment-type backend for `integrity` LVs (dm-integrity target): parsing metadata config into in-memory segment state, exporting it back to text metadata, validating kernel target availability, declaring required module, and generating the device-mapper target line during activation.

### Important Symbols / Configuration
- `_integrity_text_import(seg, sn)`
  - Core parser from text metadata node (`sn`) into `lv_segment`.
  - Required keys: `origin`, `data_sectors`, `mode`, `tag_size`, `block_size`, `internal_hash`.
  - Optional keys: `meta_dev`, `recalculate`, plus dm-integrity tunables (`journal_sectors`, `interleave_sectors`, `buffer_sectors`, `journal_watermark`, `commit_time`, `bitmap_flush_interval`, `sectors_per_bit`, `allow_discards`) with corresponding `*_set` flags.
  - Links origin LV via `set_lv_segment_area_lv(seg, 0, origin_lv, ...)`.
  - Sets status flags: `seg->lv->status |= INTEGRITY`; `meta_lv->status |= INTEGRITY_METADATA`.
- `_integrity_text_export(seg, f)`
  - Writes fields back to metadata text (`outf`), conditionally for optional values.
- `_target_present(...)` (`DEVMAPPER_SUPPORT`)
  - Runtime capability gate; checks dm target exists and enforces minimum version `1.6.0`.
  - Uses cached static probe results.
- `_integrity_add_target_line(...)` (`DEVMAPPER_SUPPORT`)
  - Builds origin/meta DM UUIDs and emits dm-integrity table entry via `dm_tree_node_add_integrity_target`.
  - Hard-fails if `integrity_data_sectors == 0`.
- `_modules_needed(...)`
  - Declares `MODULE_NAME_INTEGRITY` dependency.
- `init_integrity_segtypes(cmd, seglib)`
  - Registers segtype with name `SEG_TYPE_NAME_INTEGRITY`, flag `SEG_INTEGRITY`, and handler vtable `_integrity_ops`.

### Dependencies
- LVM metadata/config APIs: `dm_config_*`, `find_lv`, `set_lv_segment_area_lv`, `add_seg_to_segs_using_this_lv`.
- DM activation plumbing: `activation()`, `target_present_version`, `build_dm_uuid`, `dm_tree_node_add_integrity_target`.
- Memory/list utilities: `zalloc`, `dm_pool_strdup`, `str_list_add`.
- Compile-time feature gate: major functionality branches under `#ifdef DEVMAPPER_SUPPORT`.

### Integration Role
This file is the glue between:
1. Persistent VG/LV text metadata representation of integrity segments.
2. In-memory `lv_segment` model and LV status flags.
3. Activation-time kernel DM table construction.
4. Module/target compatibility checks before activation.

Without this segtype handler, integrity LVs cannot be reliably imported/exported or activated.

### Risks / Edge Cases
- `mode` copy uses `strncpy(set->mode, mode, 7)` after `strlen(mode) > 7` check; exact 7-char strings may not be NUL-terminated unless struct was zeroed (it is zeroed here via `memset`, so currently safe but subtle).
- Optional export conditions are inconsistent:
  - `bitmap_flush_interval`/`sectors_per_bit` export checks value truthiness, not `*_set`; explicit zero configured values may be lost on export.
- `data_sectors` required at import and rechecked nonzero at target-line creation; malformed metadata is caught late if zero sneaks through type-valid parse.
- Static caching in `_target_present` means target availability/version is probed once per process; dynamic runtime module changes won’t be re-evaluated.

### Study Notes
- Compare with other segtype implementations (e.g., cache/raid/thin) to confirm metadata round-trip conventions (`*_set` vs value-based export).
- Trace how `integrity_settings` maps to dm-integrity kernel target parameters in `dm_tree_node_add_integrity_target` call chain.
- Review where `INTEGRITY_METADATA` status is consumed to understand lifecycle/visibility of separate metadata LV.
- Validate whether zero-value optional tunables are semantically meaningful for dm-integrity; if yes, export logic may need normalization to `*_set` checks.

