# Research: sources/desktop/gnome-control-center/panels/display/gnome-display-panel.desktop.in

Source group: `group-010034-413ef3055924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/display/TODO`
- **Purpose:** Historical design/backlog document for GNOME display stack evolution (XRandR/X server/GTK+/control-center/WM/panel/apps), especially hotplug, EDID, monitor identity, and multi-monitor UX.
- **Important symbols/config:** Concept split of *physical vs logical monitors*; emphasis on `XRRGetScreenResources()` latency; proposed monitor database/config matching strategies; capplet↔gsd event flow sketches.
- **Dependencies:** Assumes tight coupling across X server drivers, RandR protocol behavior, GTK monitor APIs, Mutter/WM behavior, and session daemons.
- **Integration role:** Serves as architectural rationale behind current display panel behavior (snapping, monitor identification, clone/join handling, dynamic updates).
- **Risks:** Many notes are era-specific (Xorg/RandR 1.2 transition), partially obsolete, and can mislead current Wayland/Mutter work if taken as current requirements.
- **Study notes:** Treat as intent/history; verify each item against modern Mutter DisplayConfig API before implementation decisions.

### `sources/desktop/gnome-control-center/panels/display/cc-display-arrangement.c`
- **Purpose:** Implements draggable monitor arrangement widget (`GtkDrawingArea`) with geometry transforms and snapping.
- **Important symbols/config:** `CcDisplayArrangement`, `SnapData`, `find_best_snapping()`, `cc_display_arrangement_update_matrices()`, `cc_display_config_snap_outputs()`, constants `MAJOR_SNAP_DISTANCE`, `MINOR_SNAP_DISTANCE`, `MIN_OVERLAP`.
- **Dependencies:** `CcDisplayConfig`/`CcDisplayMonitor` model APIs, GTK4 event controllers/gestures, Cairo matrices, Pango/CSS rendering.
- **Integration role:** Visual editor for join-layout positioning; emits `"updated"` after drag, and mirrors selection with panel/settings.
- **Risks:** Complex snap heuristics + rotation/scale rounding can create edge-case jitter; selection/drag assumptions depend on monitor “useful” state; snap behavior changes with monitor count (`G_MAXUINT` infinite mode for <=2).
- **Study notes:** Follow drag path: press → transform to logical coords → provisional position → snap recompute → apply snapped position.

### `sources/desktop/gnome-control-center/panels/display/cc-display-arrangement.h`
- **Purpose:** Public API for arrangement widget and config-level snapping helper.
- **Important symbols/config:** `CcDisplayArrangement` type, config/selected-output getters-setters, `cc_display_config_snap_outputs()`.
- **Dependencies:** GTK + display config model.
- **Integration role:** Used by `CcDisplayPanel` to host arrangement UI and keep selection synchronized.
- **Risks:** Exposes `cc_display_config_snap_outputs()` from widget header (documented as “odd-ball”), which mixes UI and model responsibilities.
- **Study notes:** Keep this in mind if refactoring toward cleaner layering.

### `sources/desktop/gnome-control-center/panels/display/cc-display-config-manager.c`
- **Purpose:** Async manager for Mutter DisplayConfig D-Bus state fetching and change notifications.
- **Important symbols/config:** `GetCurrentState` call, `"MonitorsChanged"` subscription, cached properties `ApplyMonitorsConfigAllowed` and `NightLightSupported`, `"changed"` signal.
- **Dependencies:** `GDBusConnection`, `GDBusProxy`, session bus, interface `org.gnome.Mutter.DisplayConfig`.
- **Integration role:** Source-of-truth provider for panel and night-light page; instantiates `CcDisplayConfig` snapshots.
- **Risks:** Property values are read once from proxy cache at startup; no explicit property-change handling here for those booleans.
- **Study notes:** Main flow is `bus_gotten()` → subscribe + read properties → `get_current_state()`; failures intentionally emit `"changed"` to force UI fallback paths.

### `sources/desktop/gnome-control-center/panels/display/cc-display-config-manager.h`
- **Purpose:** Public facade for config manager lifecycle and capability queries.
- **Important symbols/config:** `cc_display_config_manager_get_current()`, `get_apply_allowed()`, `get_night_light_supported()`, constructor.
- **Dependencies:** `CcDisplayConfig`.
- **Integration role:** Consumed by display panel and night-light page as a lightweight state service.
- **Risks:** API returns nullable current config; callers must null-check.
- **Study notes:** Keep manager object alive for ongoing D-Bus subscriptions.

### `sources/desktop/gnome-control-center/panels/display/cc-display-config.c`
- **Purpose:** Core display domain model: parses Mutter state variant, models monitors/modes/logical monitors, validates and applies changes.
- **Important symbols/config:** Variant format macros (`CURRENT_STATE_FORMAT`, etc.), classes `CcDisplayConfig/Monitor/Mode/LogicalMonitor`, apply methods (`VERIFY/TEMPORARY/PERSISTENT`), clone-mode generation, global-scale logic, `"panel-orientation-managed"` + `"primary"` signals.
- **Dependencies:** D-Bus proxy call `ApplyMonitorsConfig`, GLib containers, GObject signals, math/scaling helpers.
- **Integration role:** Shared mutable configuration object manipulated by arrangement/settings/panel, then persisted via Mutter API.
- **Risks:** Heavy synchronous D-Bus calls (`g_dbus_proxy_call_sync`) on UI path; some APIs are placeholders (`cc_display_monitor_get_id()` returns `0`); equality/scaling behavior is subtle and can hide differences.
- **Study notes:** Read in this order: parse state (`constructed`) → monitor/logical monitor linking → UI numbering → apply parameter builders → clone/join transformations.

### `sources/desktop/gnome-control-center/panels/display/cc-display-config.h`
- **Purpose:** Public contract for display model concepts and operations.
- **Important symbols/config:** Enums for rotation/privacy/refresh-rate mode/color mode; monitor/mode/config manipulation APIs.
- **Dependencies:** GLib/GObject type system.
- **Integration role:** Primary interface consumed by panel, arrangement, settings.
- **Risks:** Broad mutable API surface means callers can create temporarily inconsistent states before apply/verify.
- **Study notes:** Header comments clearly define conceptual boundaries (config vs monitor vs mode); use that as design baseline.

### `sources/desktop/gnome-control-center/panels/display/cc-display-panel.blp`
- **Purpose:** Blueprint UI template for the Displays panel and subpages (main, night light, per-display settings).
- **Important symbols/config:** `showing-apply-titlebar` bindings, join/mirror toggle group, arrangement bin, primary-display combo row, navigation targets.
- **Dependencies:** GTK4 + Libadwaita widgets, template callbacks into `CcDisplayPanel`.
- **Integration role:** Defines structure and control bindings for runtime controller logic in `cc-display-panel.c`.
- **Risks:** Apply/cancel header duplication across subpages increases consistency maintenance burden.
- **Study notes:** Trace widget IDs here before reading template child bindings in C.

### `sources/desktop/gnome-control-center/panels/display/cc-display-panel.c`
- **Purpose:** Main controller/orchestrator for display UX: config lifecycle, mode switching (join/mirror), apply/cancel, subpage navigation, monitor labels.
- **Important symbols/config:** `config_ensure_of_type()`, `rebuild_ui()`, `reset_current_config()`, `update_apply_button()`, monitor-labeler D-Bus calls (`ShowMonitorLabels`/`HideMonitorLabels`), lid-closed handling via UPower.
- **Dependencies:** `CcDisplayConfigManager`, arrangement/settings widgets, GSettings (`org.gnome.settings-daemon.plugins.color`), UPower, GNOME Shell D-Bus proxy.
- **Integration role:** Bridges backend state to visible panel behavior and commits persisted changes.
- **Risks:** Several async sources (manager, shell proxy, lid state, window focus) can interleave; logic relies on `rebuilding_counter` to avoid feedback loops.
- **Study notes:** Key state machine is `on_screen_changed()` → reset config → rebuild UI → recompute apply bar and labels.

### `sources/desktop/gnome-control-center/panels/display/cc-display-panel.h`
- **Purpose:** Declares `CcDisplayPanel` type and exposes config-manager accessor.
- **Important symbols/config:** `cc_display_panel_get_config_manager()`.
- **Dependencies:** `CcPanel` base class.
- **Integration role:** Allows child components to query shared manager through panel instance.
- **Risks:** Narrow API; heavy behavior remains implicit in `.c`.
- **Study notes:** Minimal header; real contracts are signal/callback-based in implementation.

### `sources/desktop/gnome-control-center/panels/display/cc-display-settings.blp`
- **Purpose:** Blueprint for per-monitor settings editor rows.
- **Important symbols/config:** Enable switch, auto-rotate/orientation, resolution/refresh, VRR expander, HDR, underscanning, scale toggle group + combo fallback.
- **Dependencies:** GTK4/Adwaita row widgets and template callbacks.
- **Integration role:** UI shell bound to dynamic model lists from `cc-display-settings.c`.
- **Risks:** Many row variants increase visibility/sensitivity combinatorics.
- **Study notes:** The presence of both VRR expander and classic refresh row maps directly to monitor capability branches in C.

### `sources/desktop/gnome-control-center/panels/display/cc-display-settings.c`
- **Purpose:** Implements per-monitor settings logic, dynamic row population, and user-change propagation to model.
- **Important symbols/config:** `cc_display_settings_rebuild_ui()`, scale layout switching (`MAX_SCALE_BUTTONS`), callbacks for orientation/resolution/refresh/scale/HDR/underscan, `"updated"` signal.
- **Dependencies:** `CcDisplayConfig` model, GSettings touchscreen orientation-lock binding, GTK expressions/models (`GListStore`, `GtkStringList`).
- **Integration role:** Mutates selected monitor/config in-memory; panel listens to `"updated"` and handles snapping/apply-state recomputation.
- **Risks:** High callback density; relies on `updating` + idle rebuild guard to avoid recursive notify loops; option visibility varies by clone mode and hardware capability.
- **Study notes:** Understand three list pipelines separately: orientation strings, refresh-rate modes per selected resolution, resolution list generation (clone vs non-clone).

### `sources/desktop/gnome-control-center/panels/display/cc-display-settings.h`
- **Purpose:** Public API for settings widget state injection and layout adaptation.
- **Important symbols/config:** config/selected-output setters, accelerometer flag, `set_multimonitor()`, `refresh_layout()`.
- **Dependencies:** `CcDisplayConfig`, Libadwaita.
- **Integration role:** Panel drives this widget as current selection and topology changes.
- **Risks:** API assumes caller maintains coherent config/selection lifecycle.
- **Study notes:** Use setters, not direct widget manipulation, to preserve rebuild semantics.

### `sources/desktop/gnome-control-center/panels/display/cc-night-light-page.blp`
- **Purpose:** Blueprint for Night Light subpage, including unsupported state, scheduling controls, and temperature slider.
- **Important symbols/config:** `Adw.ViewStack` pages, manual/automatic schedule controls, AM/PM stacks, `InfoBar` for “disabled until tomorrow.”
- **Dependencies:** GTK/Adwaita widgets and callback hooks.
- **Integration role:** Provides full settings UI consumed by `cc-night-light-page.c`.
- **Risks:** Time-entry UX is complex (12h/24h + AM/PM stacks), prone to edge-case handling issues.
- **Study notes:** Mapping between adjustments and schedule GSettings keys is central.

### `sources/desktop/gnome-control-center/panels/display/cc-night-light-page.c`
- **Purpose:** Night Light controller: capability detection, GSettings binding, D-Bus color daemon interaction, schedule/time formatting.
- **Important symbols/config:** schemas `org.gnome.settings-daemon.plugins.color`, `org.gnome.system.location`, `org.gnome.desktop.interface`; proxies for `org.gnome.SettingsDaemon.Color`; periodic refresh timer.
- **Dependencies:** `CcDisplayConfigManager` (for support flag), gsd-color D-Bus API, clock/location/display GSettings.
- **Integration role:** Subpage under display panel; handles Night Light independently of monitor arrangement.
- **Risks:** Mixed async/stateful logic (DBus property cache + timer + settings signals); 12h/24h conversion correctness is delicate.
- **Study notes:** Start at `dialog_update_state()`; it is the central render function for current support + schedule mode + values.

### `sources/desktop/gnome-control-center/panels/display/cc-night-light-page.h`
- **Purpose:** Declares Night Light page widget type and constructor.
- **Important symbols/config:** `CcNightLightPage`, `cc_night_light_page_new()`.
- **Dependencies:** Libadwaita.
- **Integration role:** Embedded by display panel template.
- **Risks:** None beyond standard widget lifecycle.
- **Study notes:** All functional behavior lives in `.c`.

### `sources/desktop/gnome-control-center/panels/display/display.gresource.xml`
- **Purpose:** Registers compiled UI resources for display panel.
- **Important symbols/config:** Resource prefix `/org/gnome/control-center/display`; includes three `.ui` files.
- **Dependencies:** GLib resource compiler pipeline.
- **Integration role:** Enables `gtk_widget_class_set_template_from_resource()` calls in C files.
- **Risks:** Missing/renamed UI file breaks template loading at runtime.
- **Study notes:** Keep this synchronized with blueprint compilation outputs.

### `sources/desktop/gnome-control-center/panels/display/gnome-display-panel.desktop.in`
- **Purpose:** Desktop entry metadata for launching display settings panel.
- **Important symbols/config:** `Exec=gnome-control-center display`, icon, categories, searchable keywords.
- **Dependencies:** i18n merge step in Meson, desktop environment menu/indexing.
- **Integration role:** Discovery/launch integration point for control-center module.
- **Risks:** Keyword/localization drift can reduce searchability; `OnlyShowIn` scope limits environments.
- **Study notes:** Update keywords/comment when adding major user-facing features.

### `sources/desktop/gnome-control-center/panels/display/meson.build`
- **Purpose:** Build recipe for display panel sources, blueprints, resources, desktop file, and dependencies.
- **Important symbols/config:** blueprint batch-compile target, `gnome.compile_resources`, static library `display_panel_lib`, deps (`colord`, `libm`, `upower-glib`), `DATADIR` cflag.
- **Dependencies:** Meson, blueprint compiler, GLib resource tooling, panel-wide shared vars (`cappletname`, `common_deps`).
- **Integration role:** Connects source/UI/resource assets into control-center panel build and install outputs.
- **Risks:** Build breaks if blueprint/resource outputs drift from source lists; dependency contract is strict.
- **Study notes:** Any new UI source or C file must be added in `ui_sources`/`sources` and, if templated, resource XML.

