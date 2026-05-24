# Research: sources/desktop/mutter/src/backends/meta-monitor-manager-private.h

Source group: `group-011625-c94f0c8e9dc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/backends/meta-monitor-config-store.c`

**Purpose**
Implements `MetaMonitorConfigStore`, the persistence and policy layer for monitor layouts/configs. It loads XML (`monitors.xml`) from system/user paths, validates/parses into `MetaMonitorsConfig`, merges according to policy, and saves user-writable configs back to XML.

**Important symbols/configuration**
- `MONITORS_CONFIG_XML_FORMAT_VERSION = 2`: strict root version gate.
- `MetaMonitorConfigStore` fields:
  - `configs` (`GHashTable` keyed by `MetaMonitorsConfigKey`)
  - file handles: `user_file`, `custom_read_file`, `custom_write_file`
  - policy state: `stores_policy`, `policy.enable_dbus`
  - async save coordination: `save_cancellable`
- Parser:
  - `ParserState` enum + `ConfigParser` struct drive a full XML state machine.
  - Supports tags: `configuration`, `logicalmonitor`, `monitor`, `monitorspec`, `mode`, `disabled`, `forlease`, `policy/stores/dbus`.
  - Unknown elements are tolerated in specific scopes via `STATE_UNKNOWN` tracking.
- Layout-mode handling:
  - If `<layoutmode>` absent, `detect_layout_mode_configs()` tries both PHYSICAL and LOGICAL verification.
  - If only PHYSICAL works, `attempt_layout_mode_conversion()` tries heuristics to synthesize LOGICAL and marks `should_update_file`.
- Save pipeline:
  - `generate_config_xml()` serializes non-system configs.
  - async save to user file; sync save for test custom write files.
  - `stores_policy` can block user-store writes.

**Dependencies**
- GLib/GIO: `GObject`, `GHashTable`, `GMarkup`, `GFile`, async I/O.
- Monitor config core:
  - `meta_monitors_config_new_full`, `meta_verify_monitors_config`
  - `meta_verify_monitor_spec/mode/config`
  - `meta_clone_logical_monitor_config_list`
  - monitor geometry/scale helpers (`mtk_monitor_transform_is_rotated`, `meta_get_closest_monitor_scale_factor_for_resolution`).

**Integration role**
Acts as the bridge between persistent XML config, runtime validated monitor config objects, and policy overlays from system/user config files. It is used by monitor-management flow to lookup/add/remove/reset monitor configurations and to enforce config-source policy.

**Risks / edge cases**
- `read_int()` caps at `G_MAXINT16`; large coordinates/resolutions beyond 32767 are rejected.
- Conversion heuristics (`try_convert_*`) are best-effort and can flatten complex layouts.
- Policy precedence can silently ignore later policy definitions (warn-only behavior).
- `get_property` uses `g_value_set_object(value, &config_store->monitor_manager)`; address-of pointer looks suspicious and merits verification.
- XML parsing is strict for many sub-elements; malformed or duplicated tags fail entire read.

**Study notes**
Focus on:
1. parser state transitions (`handle_start_element`, `handle_text`, `handle_end_element`);
2. migration path when layout mode is missing;
3. merge precedence in `meta_monitor_config_store_reset()` with `stores_policy` ordering.

---

## FILE: `sources/desktop/mutter/src/backends/meta-monitor-config-store.h`

**Purpose**
Public/test-facing API contract for monitor config storage and policy retrieval.

**Important symbols/configuration**
- `MetaConfigStore`: `SYSTEM`, `USER`.
- `MetaMonitorConfigPolicy`: currently only `enable_dbus`.
- `MetaMonitorConfigStore` GObject declaration + API:
  - lifecycle: `meta_monitor_config_store_new`, `reset`
  - CRUD-like operations: `lookup`, `add`, `remove`
  - test/custom IO: `set_custom(read_path, write_path, flags, error)`
  - policy/state access: `get_stores_policy`, `get_policy`, `get_config_count`, `get_monitor_manager`.

**Dependencies**
- `glib-object.h`
- `meta-monitor-config-manager.h` (brings core monitor-config types used in signatures).

**Integration role**
Defines the boundary used by backend manager/tests to manipulate persisted monitor layouts without exposing parser/serializer internals.

**Risks / edge cases**
- API exposes raw `GList *` for stores policy; caller must treat as owned by store.
- Policy struct is minimal; future expansion likely requires careful ABI handling.

**Study notes**
Use this header to map external call sites; most behavior is implemented in `meta-monitor-config-store.c`.

---

## FILE: `sources/desktop/mutter/src/backends/meta-monitor-config-utils.c`

**Purpose**
Utility helpers for deep-copying monitor config structures and validating logical monitor topology/layout constraints.

**Important symbols/configuration**
- Copy helpers:
  - `meta_clone_logical_monitor_config_list`
  - `meta_monitors_config_copy`
- Validation:
  - `meta_verify_logical_monitor_config_list(logical_monitor_configs, layout_mode, monitor_manager, error)`
  - Enforces:
    - non-empty config
    - per-logical-monitor validity via `meta_verify_logical_monitor_config`
    - optional global-scale uniformity (capability-gated)
    - no overlap
    - exactly one primary
    - adjacency/connectedness
    - origin anchored at `(0,0)` (no offset)

**Dependencies**
- Private backend/monitor headers and geometry helpers.
- Uses `mtk_rectangle_is_adjacent_to` and region overlap helper from `boxes-private`.

**Integration role**
Provides shared correctness checks used by config parsing/conversion and likely by higher-level config application paths.

**Risks / edge cases**
- Connectedness check can be computationally heavy (`is_connected_to_all` per node with recursive traversal), though monitor counts are typically small.
- `meta_monitor_config_copy()` does not copy `rgb_range` and `color_mode` fields (only underscanning/max_bpc path); potential data-loss bug when cloning.
- Recursion depth in neighbor traversal is bounded by monitor count but still recursive.

**Study notes**
Cross-read with store conversion code: conversion functions depend on this validator to accept/reject transformed layouts.

---

## FILE: `sources/desktop/mutter/src/backends/meta-monitor-config-utils.h`

**Purpose**
Header for clone/validation helpers around logical and full monitor configs.

**Important symbols/configuration**
- `meta_clone_logical_monitor_config_list`
- `meta_monitors_config_copy` (`META_EXPORT_TEST`)
- `meta_verify_logical_monitor_config_list`

**Dependencies**
- `glib.h`
- `meta-monitor-manager-private.h` for core types/capabilities used in validation signatures.

**Integration role**
Shared utility interface consumed by backend components needing safe config duplication and topology validation.

**Risks / edge cases**
- Exposes private-manager-dependent API; ties callers to backend-private type layer.

**Study notes**
Minimal surface; semantics are defined in `.c` and enforced downstream by config store/manager logic.

---

## FILE: `sources/desktop/mutter/src/backends/meta-monitor-manager-private.h`

**Purpose**
Private internal definition of `MetaMonitorManager`: capabilities, enums, class vfuncs, state fields, and internal helper APIs for monitor discovery/configuration/application.

**Important symbols/configuration**
- Capabilities:
  - `META_MONITOR_MANAGER_CAPABILITY_LAYOUT_MODE`
  - `META_MONITOR_MANAGER_CAPABILITY_GLOBAL_SCALE_REQUIRED`
- Key enums:
  - `MetaMonitorsConfigMethod` (`VERIFY`, `TEMPORARY`, `PERSISTENT`)
  - `MetaLogicalMonitorLayoutMode` (`LOGICAL`, `PHYSICAL`)
- Core structs:
  - `_MetaMonitorManager` runtime state (serial/layout/screen size/monitor lists/config manager)
  - `_MetaMonitorManagerClass` vfunc contract (`apply_monitors_config`, scaling, capabilities, defaults, virtual monitor creation, etc.)
  - assignment structs for CRTCs/outputs.
- Internal APIs include rebuild/reload/reconfigure/apply, querying monitors, layout/scaling computations, and virtual monitor support.

**Dependencies**
Broad backend stack: Cogl, Graphene, MTK, display config/shared backend headers, Meta core/display types.

**Integration role**
Central orchestrator that consumes validated configs (from store/config manager) and applies them to hardware/backend-specific implementations.

**Risks / edge cases**
- Large private surface area increases coupling across backend modules.
- Capability-driven behavior (e.g., global-scale-required) means config validation/application paths must stay consistent with backend-reported capabilities.

**Study notes**
For this work item, key tie-in is `meta_monitor_manager_get_capabilities()` and layout-mode semantics consumed by config parsing/conversion/validation logic.

