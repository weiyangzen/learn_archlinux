# Research: sources/desktop/mutter/src/backends/meta-monitor-manager.c

Source group: `group-011626-41f6b9c98a24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/backends/meta-monitor-manager.c`

**Purpose**
- Core monitor orchestration layer (`MetaMonitorManager`): tracks physical/virtual monitors, logical monitor layout, power/orientation/privacy/backlight state, and exposes config operations over D-Bus (`org.gnome.Mutter.DisplayConfig`).

**Important symbols / configuration**
- GObject properties: `backend`, `panel-orientation-managed`, `has-builtin-panel`, `night-light-supported`.
- Signals: `monitors-changing`, `monitors-changed`, `monitors-changed-internal`, `power-save-mode-changed`, `confirm-display-change`, `monitor-privacy-screen-changed`.
- D-Bus handlers: `handle-get-resources`, `handle-get-current-state`, `handle-apply-monitors-config`, backlight/gamma/CTM handlers.
- Config pipeline: `meta_monitor_manager_ensure_configured()` tries stored → current/previous → suggested → linear → fallback.
- Serial guards: `manager->serial` for display config requests; separate `backlight_serial`.
- Orientation transform math via `transform_matrices` + `meta_monitor_logical_to_crtc_transform()`.

**Dependencies**
- Heavy coupling to backend stack: `MetaBackend`, `MetaGpu`, `MetaOutput`, `MetaCrtc`, `MetaMonitor`, `MetaLogicalMonitor`, `MetaMonitorConfigManager/Store/Utils`, `MetaOrientationManager`, `MetaSettings`, `MetaColorManager`.
- Uses generated D-Bus interface (`meta-dbus-display-config.h`) and GLib/GObject async primitives (`g_idle_add_once`, timeout IDs).

**Integration role**
- Central bridge between hardware state and higher-level shell/settings clients.
- Applies validated monitor configs, rebuilds monitor/logical state, emits backend and D-Bus change notifications, and coordinates rollback/confirmation for persistent changes.

**Risks**
- Many async/stateful paths (hotplug, virtual monitor destroy, orientation signals, shutdown) can race if serial/state handling regresses.
- D-Bus variant parsing and index-based resource addressing are error-prone if list ordering assumptions change.
- Fallback-heavy config application can mask root failures and make behavior hard to reason about.
- Privacy/backlight/gamma operations vary by hardware support; partial failure paths are common.

**Study notes**
- Start from `meta_monitor_manager_setup()`, `meta_monitor_manager_read_current_state()`, `meta_monitor_manager_rebuild()`, `meta_monitor_manager_ensure_configured()`.
- Then trace D-Bus apply path (`meta_monitor_manager_handle_apply_monitors_config()` → config creation/verification → apply).
- Orientation and privacy flows are separate cross-cutting concerns worth mapping independently.

---

## `sources/desktop/mutter/src/backends/meta-monitor-private.h`

**Purpose**
- Private backend-facing monitor API contract: internal structs, class vfuncs, and utility entry points for monitor/mode handling.

**Important symbols / configuration**
- Identity structs: `MetaMonitorSpec` (connector/vendor/product/serial), `MetaMonitorModeSpec`.
- Mode plumbing: `MetaMonitorCrtcMode`, `MetaMonitorModeFunc`, `HANDLED_CRTC_MODE_FLAGS`.
- Scale constraints enum: `META_MONITOR_SCALES_CONSTRAINT_NO_FRAC`.
- Class vfuncs (`MetaMonitorClass`): `get_main_output`, `derive_layout`, `calculate_crtc_pos`, `get_suggested_position`, `update_outputs`.
- Public-internal APIs for mode lookup, scale calculation, transform conversion, color/privacy/backlight/lease state.

**Dependencies**
- Depends on backend types (`MetaBackend`, `MetaOutput`, `MetaCrtc`) plus public `meta-monitor.h`.
- Serves as the contract consumed by both `meta-monitor.c` and manager/config code.

**Integration role**
- Defines the extension points allowing normal vs tiled monitor implementations and backend-specific behavior while keeping manager logic generic.

**Risks**
- It is a broad, high-surface private header; API drift here can ripple widely.
- Spec identity semantics (unknown vendor/product/serial handling) are subtle and affect matching/reconfiguration stability.

**Study notes**
- Read this alongside `meta-monitor.c` to see which declarations are hot-path vs rarely used.
- Track which functions are marked `META_EXPORT_TEST` to find expected stable internal behavior.

---

## `sources/desktop/mutter/src/backends/meta-monitor.c`

**Purpose**
- Concrete implementation of monitor and monitor-mode internals:
  - `MetaMonitor` base behavior,
  - `MetaMonitorNormal` for single-output monitors,
  - `MetaMonitorTiled` for multi-tile displays,
  - `MetaMonitorMode` lifecycle and scale/mode algorithms.

**Important symbols / configuration**
- Private state:
  - `MetaMonitorPrivate`: outputs, mode list/hash, preferred/current mode, spec, logical monitor, color modes, backlight, lease flag.
  - `MetaMonitorModePrivate`: mode ID/spec + per-output CRTC mode mapping.
- Mode ID format from `generate_mode_id()`: includes resolution, interlace marker, refresh, optional `+vrr`.
- Scale constants/logic:
  - `MAX_DENOMINATOR=4`, scale range `1..4`, `MINIMUM_LOGICAL_AREA`,
  - target DPI heuristics (`UI_SCALE_MOBILE_TARGET_DPI=135`, `UI_SCALE_LARGE_TARGET_DPI=110`).
- Tiled heuristics:
  - tile-group validation (`verify_tiles_filled`),
  - tiled vs untiled mode generation,
  - preferred-mode fallback strategy.

**Dependencies**
- Uses backend/output/crtc/gpu/settings/backlight services and monitor manager callbacks (`meta_monitor_manager_find_output`, tiled added/removed hooks).
- Relies on `MetaOutputInfo` metadata (EDID, tile info, color/HDR capabilities, panel orientation transform).

**Integration role**
- Supplies core primitives consumed by `MetaMonitorManager`: identity matching, mode enumeration, current-mode tracking, scale support, physical/logical transforms, privacy/backlight/color support.
- Encapsulates hardware topology complexity (especially tiled monitors) behind uniform monitor APIs.

**Risks**
- Tiled-monitor mode synthesis is complex and heuristic-driven; unusual firmware/driver mode tables can produce edge-case misselection.
- Mode equality uses refresh-rate epsilon; borderline float differences may affect matching.
- Scale support requires exact divisibility constraints and minimum logical area; nonstandard resolutions can narrow options unexpectedly.
- Spec matching with `"unknown"` fields intentionally degrades identity confidence, potentially affecting monitor persistence behavior.

**Study notes**
- For behavior debugging: inspect `reset_*_monitor()`, `meta_monitor_*_generate_modes()`, `meta_monitor_update_current_mode()`.
- For scaling behavior: trace `meta_monitor_calculate_mode_scale()` and `meta_monitor_calculate_supported_scales()`.
- For identity/replug behavior: focus on `meta_monitor_is_same_as()` + spec clone/equals/compare helpers.

