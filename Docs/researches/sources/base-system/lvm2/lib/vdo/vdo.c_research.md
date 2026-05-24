# Research: sources/base-system/lvm2/lib/vdo/vdo.c

Source group: `group-003833-2ba973adb30d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/lib/vdo/vdo.c`

**Purpose**
- Implements LVM segment-type support for both `vdo` (virtual LV mapped on a VDO pool) and `vdo-pool` (the backing pool/data device).
- Handles metadata import/export, display output, device-mapper target construction, target capability detection, and segtype registration.

**Important symbols and configuration**
- `init_vdo_segtypes(...)`: entry point registering two segtypes:
  - `SEG_TYPE_NAME_VDO` with `_vdo_ops`
  - `SEG_TYPE_NAME_VDO_POOL` with `_vdo_pool_ops`
- Metadata parsing/serialization:
  - `_vdo_text_import` / `_vdo_text_export`: `vdo_pool`, `vdo_offset`
  - `_vdo_pool_text_import` / `_vdo_pool_text_export`: pool `data` LV plus many VDO tunables (`header_size`, `virtual_extents`, compression/dedupe flags, thread counts, cache/index/slab sizes, `write_policy`, etc.)
- Capability gating:
  - `_vdo_target_present(...)` probes kernel VDO target version and computes feature flags.
  - Features table maps minimum target versions to flags (`online_rename`, `version4`).
  - Runtime config mask from `global/vdo_disabled_features` disables detected features.
- Activation/build:
  - `_vdo_add_target_line(...)` creates linear mapping to pool with header+offset math.
  - `_vdo_pool_add_target_line(...)` creates VDO target with virtual size and params.
- Monitoring hooks (when `DMEVENTD`): register/unregister target events for pool segtype.

**Dependencies**
- LVM internals: metadata/LV lookup, segtype APIs, config tree parsing, text formatter, display helpers, logging.
- Device-mapper APIs (when `DEVMAPPER_SUPPORT`): target presence/version checks, dm-tree target builders, module list integration.
- VDO-specific helpers/types: `dm_vdo_target_params`, write-policy helpers, pool sizing/constraint checks.

**Integration role**
- This file is the glue between on-disk LVM metadata, runtime LV activation, and kernel dm-vdo target behavior.
- It ensures VDO LVs are represented as LVM segtypes with correct flags (`LV_VDO`, `LV_VDO_POOL`) and that the pool data LV is hidden.
- It centralizes VDO feature compatibility and exposes required kernel module info.

**Risks / sharp edges**
- Global static caches (`_vdo_checked`, `_vdo_present`, `_vdo_attrs`, `_feature_mask`) can make behavior stateful across calls; correctness depends on expected process model.
- Strict import requirements: missing fields in metadata fail hard (`_bad_field`), potentially brittle across format evolution.
- Unit conversion (`minimum_io_size` bytes ↔ sectors via `SECTOR_SHIFT`) is easy to misuse if callers assume raw bytes internally.
- `_vdo_check` is skipped in `critical_section()`, so some constraint validation may not run in that path.
- Existing `FIXME` notes indicate technical debt in dmeventd interaction (operations while suspended) and missing caching improvements.

**Study notes**
- Read this with `lib/activate/targets*` and VDO constraint helpers to follow the full activation path.
- Track the two-layer model: `vdo` LV maps onto `vdo-pool`, while `vdo-pool` maps onto hidden `data` LV plus VDO runtime params.
- For compatibility debugging, focus on `_vdo_target_present` and `global/vdo_disabled_features` masking logic first.

