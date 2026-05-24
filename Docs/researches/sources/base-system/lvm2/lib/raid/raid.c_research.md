# Research: sources/base-system/lvm2/lib/raid/raid.c

Source group: `group-003827-362b1e71fd2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/lvm2/lib/raid/raid.c](/home/sansha/Github/learn_archlinux/sources/base-system/lvm2/lib/raid/raid.c)

**Purpose**
- Implements LVM RAID segment-type behavior: metadata import/export, activation target construction, runtime status parsing, feature gating, availability checks, and segtype registration for RAID variants.
- Acts as the bridge between LVM LV segment metadata and device-mapper `raid` target parameters.

**Important symbols and configuration**
- Core handlers table: `_raid_ops` (`segtype_handler`) wires display/import/export/activation/status hooks.
- RAID type registry: `_raid_types[]` maps segment names to parity count and flags (raid0/1/10/4/5/6 variants).
- Segtype creation/registration: `_init_raid_segtype`, `init_multiple_segtypes` (`init_raid_segtypes` when `RAID_INTERNAL`).
- Text metadata I/O:
  - `_raid_text_import_area_count` accepts exactly one of `device_count` or `stripe_count`.
  - `_raid_text_import` reads `region_size`, `stripe_size`, `data_copies`, `writebehind`, recovery rates, `data_offset`, and RAID leg list (`raids` or `raid0_lvs`).
  - `_raid_text_export_raid0` / `_raid_text_export_raid` serialize per RAID class.
- Activation path (`DEVMAPPER_SUPPORT`):
  - `_raid_add_target_line` builds `dm_tree_node_raid_params_v2`, sets stripes/mirrors/parity semantics, rebuild/writemostly bitmaps, reshape deltas, recovery rates, data offset, stripe size.
  - `_raid_target_present` caches kernel target version and derives feature bits (`RAID_FEATURE_*`), including special-case RAID4 version exclusion.
- Health/degradation logic:
  - `raid_is_available` and `_raid10_is_available` encode per-level fault tolerance rules.
  - `_raid_transient_status` maps dm-raid health to `PARTIAL_LV`.

**Dependencies**
- LVM internals: LV/VG metadata, segment helpers (`seg_is_*`, `seg_lv`, `set_lv_segment_area_lv`, `lvm_register_segtype`), logging, text formatter.
- Device-mapper APIs (guarded): target version/probing, raid status parsing, dm tree target insertion.
- Optional monitoring path (`DMEVENTD`): dmeventd registration and event mask control via DSO path.

**Integration role**
- Central RAID segtype implementation used during:
  - VG metadata parse/load and save/export.
  - LV activation/deactivation command flow.
  - Runtime health/progress reporting and partial LV propagation.
  - Startup segtype library initialization (registering all RAID personalities).

**Risks / edge cases**
- Parsing relies on naming convention `"_rmeta_"` to detect metadata legs during import; malformed names can misclassify.
- `data_offset` has compatibility remap (`0` read becomes `1` internally; export maps `1` back to `0`), easy to misunderstand.
- Hard-coded RAID10 assumption: only 2-way copies in `_raid10_is_available` (`copies = 2`).
- Several paths assume one segment per RaidLV (`first_seg(lv)` comments); future multi-segment behavior could break expectations.
- Target feature detection is cached statically; behavior assumes stable activation environment after first probe.
- Enforces kernel-imposed max images (`DEFAULT_RAID_MAX_IMAGES`, documented as 253-related constraint).

**Study notes**
- Follow call chain from metadata import (`_raid_text_import`) to activation (`_raid_add_target_line`) to understand field propagation.
- Compare parity/mirror/stripe mapping logic in `_raid_add_target_line` with `_raid_types[]` to verify each RAID personality translation.
- Review `raid_is_available` tolerance math alongside `segtype->parity_devs` for degraded-mode semantics.
- If auditing reshape/rebuild behavior, focus on LV status bits (`LV_REBUILD`, `LV_RESHAPE_DELTA_DISKS_*`, `LV_WRITEMOSTLY`) and bitmap packing logic.

