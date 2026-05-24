# Research: sources/base-system/lvm2/lib/thin/thin.c

Source group: `group-003831-87fbb77e54ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/thin/thin.c`

### Purpose
Implements LVM2 segment-type support for **thin pools** (`thin-pool`) and **thin volumes** (`thin`): parsing metadata text, exporting config, building device-mapper target lines for activation, reporting usage percentages, checking kernel target feature availability, and registering segment handlers.

### Important Symbols and Configuration
- Core module names:
  - `_thin_pool_module = "thin-pool"`
  - `_thin_module = "thin"`
- Segment handlers:
  - `_thin_pool_ops` and `_thin_ops` wire callbacks (`display`, `text_import/export`, `add_target_line`, `target_percent`, etc.).
- Registration entrypoint:
  - `init_thin_segtypes(...)` / `init_multiple_segtypes(...)` registers `thin-pool` and `thin` with flags like `SEG_THIN_POOL`, `SEG_THIN_VOLUME`, `SEG_CAN_ERROR_WHEN_FULL`.
- Import/export parsers:
  - Thin-pool: `_thin_pool_text_import`, `_thin_pool_text_export`
  - Thin LV: `_thin_text_import`, `_thin_text_export`
- Activation target construction:
  - Thin pool: `_thin_pool_add_target_line`
  - Thin LV: `_thin_add_target_line`
- Feature detection/masking:
  - `_thin_target_present` computes supported feature bits from DM target version and applies runtime config mask from `global/thin_disabled_features` (`global/thin_disabled_features`).
  - Global static `_feature_mask` caches config-driven disabled features.
- Config fields parsed include: `metadata`, `pool`, `transaction_id`, `chunk_size`, `discards`, `zero_new_blocks`, `crop_metadata`, per-message `create/delete`, `thin_pool`, `device_id`, `origin`, `merge`, `external_origin`.

### Dependencies
- LVM internal subsystems:
  - metadata graph and LV lookup (`find_lv`, attach_* helpers)
  - text config parser (`dm_config_*`)
  - activation/device-mapper tree builders (`dm_tree_node_add_*`)
  - display/logging/output format helpers
  - segtype registry (`lvm_register_segtype`)
- Device-mapper status/feature APIs (under `DEVMAPPER_SUPPORT`):
  - thin/thin-pool status decoding (`dm_get_status_thin*`)
  - target presence/version probing (`target_present_version`)
- Optional dmeventd monitoring hooks (`DMEVENTD`):
  - target event registration/monitor state.

### Integration Role
- Acts as the thin-provisioning adapter between:
  - persistent LVM metadata text format,
  - in-memory `lv_segment` model,
  - runtime DM activation tables/messages.
- Ensures capability-aware activation by translating kernel target version to feature flags and adjusting behavior (discards mode, non-power-of-2 chunk handling, external origin sizing rules, error-if-no-space).
- Handles transactional thin-pool messages (create/delete/set transaction ID) during activation when `send_messages` is enabled.

### Risks / Edge Cases
- Static caches (`_checked`, `_present`, `_attrs`, `_feature_mask`) are process-global; behavior depends on cache lifecycle and may be sensitive to dynamic reconfiguration timing.
- Many code paths rely on strict config validity; malformed metadata causes hard import failure.
- Thin message correctness depends on LV type assumptions (e.g., create target must be thin LV).
- Watermark autoextend logic clamps threshold minimum to 50; surprising behavior possible if lower values are configured.
- Conditional behavior by kernel feature level can silently downgrade functionality (warnings for unsupported discards/error-if-no-space).
- DMEVENTD comment notes banned operations while suspended (`FIXME`), indicating known technical debt.

### Study Notes
- Read this file alongside:
  - segment attach helpers and LV model definitions (where `attach_pool_lv`, `attach_thin_pool_message`, `first_seg(...)->device_id` semantics are defined),
  - DM target parameter builders to verify exact wire format.
- Trace activation flow:
  1. metadata import -> `lv_segment` fields/messages,
  2. target presence/features,
  3. `*_add_target_line` emission,
  4. optional message queueing and transaction-id update.
- Pay attention to thin snapshot merge behavior: merge is represented by device-id swapping logic rather than a distinct DM primitive.

