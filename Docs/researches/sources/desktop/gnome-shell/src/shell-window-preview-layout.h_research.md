# Research: sources/desktop/gnome-shell/src/shell-window-preview-layout.h

Source group: `group-010303-48e2da2441b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/src/shell-secure-text-buffer.c`
- Purpose: Implements `ShellSecureTextBuffer`, a `ClutterTextBuffer` storing text in GCR secure memory for sensitive input.
- Important symbols/configuration: `ShellSecureTextBuffer` fields (`text`, `text_size`, `text_bytes`, `text_chars`), `MIN_SIZE`, overrides for `get_text/get_length/insert_text/delete_text`, `finalize`.
- Dependencies: Clutter text buffer API, GLib UTF-8 helpers, GCR secure memory (`gcr_secure_memory_realloc`, `gcr_secure_memory_strfree`).
- Integration role: Drop-in text buffer for password/secret UI paths needing reduced memory exposure.
- Risks: UTF-8 byte/char conversions are careful but complexity is high; deletions shift bytes but don’t explicitly wipe removed ranges before move (relies on secure allocator lifecycle for ultimate cleanup).
- Study notes: Check callers for use in secret-entry widgets and verify behavior at `CLUTTER_TEXT_BUFFER_MAX_SIZE` boundaries.

## `sources/desktop/gnome-shell/src/shell-secure-text-buffer.h`
- Purpose: Public type/API declaration for secure text buffer.
- Important symbols/configuration: `SHELL_TYPE_SECURE_TEXT_BUFFER`, `G_DECLARE_FINAL_TYPE`, `shell_secure_text_buffer_new()`.
- Dependencies: `clutter.h`, `clutter-pango.h`.
- Integration role: Exposes constructor for consumers without exposing internals.
- Risks: Minimal; API surface is intentionally small.
- Study notes: Track all constructor callsites to confirm secure buffer use for secret text only.

## `sources/desktop/gnome-shell/src/shell-square-bin.c`
- Purpose: `StBin` subclass that enforces square sizing by tying preferred width to preferred height.
- Important symbols/configuration: `shell_square_bin_get_preferred_width()` override.
- Dependencies: Clutter actor size negotiation.
- Integration role: Utility container for square UI elements (icons/previews/avatars).
- Risks: Only width is overridden; height behavior comes from parent class, so unusual parent constraints may produce non-obvious results.
- Study notes: Validate layout behavior under constrained width/height scenarios.

## `sources/desktop/gnome-shell/src/shell-square-bin.h`
- Purpose: Declares `ShellSquareBin` type.
- Important symbols/configuration: `SHELL_TYPE_SQUARE_BIN`, final type declaration.
- Dependencies: `st/st.h`.
- Integration role: Header-only exposure for instantiation/use in UI code.
- Risks: None in header.
- Study notes: Find usage points to understand where square behavior is relied upon.

## `sources/desktop/gnome-shell/src/shell-stack.c`
- Purpose: Z-stack container (`StWidget`) that overlays children and sizes to max child dimensions.
- Important symbols/configuration: `allocate`, preferred width/height aggregation, `navigate_focus`.
- Dependencies: Clutter actor tree APIs, St theme node sizing adjustments.
- Integration role: Core stacking primitive for layered UI where all children share container allocation.
- Risks: Focus navigation targets top visible child only; hidden/visibility transitions can affect keyboard behavior subtly.
- Study notes: Compare with `ClutterGroup` semantics when debugging overflow or focus traversal issues.

## `sources/desktop/gnome-shell/src/shell-stack.h`
- Purpose: Declares `ShellStack`.
- Important symbols/configuration: `SHELL_TYPE_STACK`, final type declaration.
- Dependencies: local `st.h`.
- Integration role: Public class handle for layered containers.
- Risks: None in header.
- Study notes: Pair with users to understand expected focus policy.

## `sources/desktop/gnome-shell/src/shell-time-change-source.c`
- Purpose: Custom `GSource` that fires when realtime clock changes relative to monotonic clock (e.g., NTP/time set).
- Important symbols/configuration: `ShellTimeChangeSource` struct (`fd`, `tag`), `arm_timerfd()`, dispatch/finalize funcs, `TFD_TIMER_CANCEL_ON_SET`.
- Dependencies: Linux `timerfd`, GLib main loop/source APIs, `g_clear_fd`.
- Integration role: Event source for components needing clock-change invalidation/resync.
- Risks: Linux-specific behavior; assumes timerfd semantics and handles `EINVAL` fallback for 32-bit kernel time support; callback must be explicitly set or source removes itself with warning.
- Study notes: Confirm callsites recreate source after dispatch if they treat it as one-shot vs continuing callback return path.

## `sources/desktop/gnome-shell/src/shell-time-change-source.h`
- Purpose: API declaration for creating clock-change `GSource`.
- Important symbols/configuration: `shell_time_change_source_new(GError**)`.
- Dependencies: GLib.
- Integration role: Minimal interface for main-loop integration.
- Risks: Caller must handle NULL/error and set callback.
- Study notes: Inspect users for robust error handling on systems lacking timerfd support.

## `sources/desktop/gnome-shell/src/shell-tray-icon-private.h`
- Purpose: Internal constructor declaration for tray icon actor from `NaTrayChild`.
- Important symbols/configuration: `shell_tray_icon_new(NaTrayChild*)`.
- Dependencies: tray icon public header and `na-tray-child.h`.
- Integration role: Used by tray manager, not broad public API.
- Risks: Private header coupling to tray internals.
- Study notes: Keep include scope narrow to avoid exposing internals.

## `sources/desktop/gnome-shell/src/shell-tray-icon.c`
- Purpose: Implements `ShellTrayIcon` (`ClutterClone`) wrapping legacy tray child window as a cloned compositor actor.
- Important symbols/configuration: properties `pid/title/wm-class`, window-created tracking, `shell_tray_icon_remove_window_actor()`, size/allocation forwarding to `NA_XEMBED`.
- Dependencies: Mutter (`MetaDisplay`, `MetaWindow`), X11 lookup via `MetaX11Display`, tray APIs (`na_xembed`, `na_tray_child`), Clutter clone, shell util pick-hiding.
- Integration role: Bridges XEmbed tray child windows into shell scene graph and input pipeline.
- Risks: Lifecycle-sensitive; wrong signal cleanup could leak/crash. Code explicitly mitigates stale clone-source crash by clearing source on window actor destroy.
- Study notes: Verify Wayland/Xwayland behavior and event emulation (`shell_tray_icon_click`) across compositor changes.

## `sources/desktop/gnome-shell/src/shell-tray-icon.h`
- Purpose: Public type/API for tray icon actor metadata and synthetic click.
- Important symbols/configuration: getters for `pid/title/wm_class`, `shell_tray_icon_click()`.
- Dependencies: Clutter.
- Integration role: Lets UI/controller code inspect tray icon identity and forward activation events.
- Risks: API assumes icon backed by valid `NaTrayChild`.
- Study notes: Check where metadata is displayed or used for filtering.

## `sources/desktop/gnome-shell/src/shell-tray-manager.c`
- Purpose: Manages lifecycle of tray icons via `NaTrayManager`, emitting shell-level added/removed actor signals.
- Important symbols/configuration: `ShellTrayManager` fields (`na_manager`, `bg_color`, `icons`, `theme_widget`), signals `tray-icon-added/removed`, `manage_screen/unmanage_screen`.
- Dependencies: Clutter/St, Mutter display/X11 setup signals, `na-tray-manager`, `shell_tray_icon_new`.
- Integration role: Central orchestrator between X11 tray protocol and shell UI actor creation/styling.
- Risks: X11-dependent flow with deferred setup; icon bookkeeping via hash table must stay in sync with async `plug-added`/remove events.
- Study notes: Review transition handling on `x11-display-setup/closing` and style-color propagation through `na_tray_manager_set_colors()`.

## `sources/desktop/gnome-shell/src/shell-tray-manager.h`
- Purpose: Public API for tray manager creation and screen management.
- Important symbols/configuration: `shell_tray_manager_manage_screen()`, `unmanage_screen()`, `get_bg_color()`.
- Dependencies: Clutter and St.
- Integration role: Entry points used by shell components initializing legacy tray support.
- Risks: Requires a valid theme widget and display lifecycle coordination.
- Study notes: Confirm ownership/lifetime expectations for passed `theme_widget`.

## `sources/desktop/gnome-shell/src/shell-util.c`
- Purpose: Large utility module covering actor picking, locale/time helpers, UTF-8 file IO, async file touch, pixbuf creation, FD hygiene, systemd DBus helpers, X11 extension checks, and spawn wrappers.
- Important symbols/configuration: `shell_util_set_hidden_from_pick`, `shell_util_get_week_start`, `shell_util_translate_time_string`, `shell_util_touch_file_async/finish`, `shell_util_check_cloexec_fds`, `shell_util_*systemd*`, `shell_util_spawn_async_*`.
- Dependencies: GLib/GIO/GTask/GDBus, Mutter (`ShellGlobal`, `MetaDisplay`, `MetaContext`), optional systemd, optional Xwayland, POSIX spawn/fd APIs, gdk-pixbuf.
- Integration role: Cross-cutting infra used broadly by C and GJS-facing APIs (notably wrappers designed for introspection friendliness).
- Risks: Wide surface area and conditional compilation branches increase maintenance/test burden; systemd path has async cancellation/job-watch complexity.
- Study notes: Audit callsites for proper `*_finish` usage and error handling, especially systemd operations and spawn wrappers.

## `sources/desktop/gnome-shell/src/shell-util.h`
- Purpose: Public declarations for utility functions exported from `shell-util.c`.
- Important symbols/configuration: API groups for pick hiding, locale helpers, file IO, async touch, process/systemd controls, spawn wrappers.
- Dependencies: GIO, Clutter, GdkPixbuf, Mutter types.
- Integration role: Shared interface consumed across shell subsystems and potentially GObject introspection consumers.
- Risks: API breadth can encourage tight coupling to utility module.
- Study notes: Map frequently used APIs to prioritize regression tests.

## `sources/desktop/gnome-shell/src/shell-window-preview-layout.c`
- Purpose: Custom `ClutterLayoutManager` arranging cloned window actors into a scaled preview based on real window geometry union.
- Important symbols/configuration: private `windows` hash table, `bounding_box` property, `WindowInfo` signal IDs, `add/remove/get_windows`, `on_layout_changed`.
- Dependencies: Clutter layout APIs, Mutter `MetaWindow` geometry/compositor actor, MTK rectangle utilities.
- Integration role: Geometry engine for overview-like window preview containers.
- Risks: `get_windows()` docs claim insertion order, but storage uses `GHashTable` iteration (unordered); ordering guarantee is likely incorrect.
- Study notes: If deterministic ordering matters, replace hash-table iteration with explicit ordered structure.

## `sources/desktop/gnome-shell/src/shell-window-preview-layout.h`
- Purpose: Declares preview layout type and window management API.
- Important symbols/configuration: `shell_window_preview_layout_add_window/remove_window/get_windows/get_bounding_box`.
- Dependencies: Clutter, `MetaWindow`.
- Integration role: Public contract for preview container code.
- Risks: Header redundantly declares struct/private pointers despite `G_DECLARE_FINAL_TYPE`; may reflect legacy style.
- Study notes: Validate ABI expectations before simplifying declarations.

## `sources/desktop/gnome-shell/src/shell-window-preview.c`
- Purpose: `StWidget` wrapper for a window preview container actor, forwarding size allocation through theme content box.
- Important symbols/configuration: construct-only `window-container` property, preferred width/height delegation, `allocate`.
- Dependencies: St theme node sizing, Clutter actor allocation.
- Integration role: Presentation wrapper adding theming/padding behavior around preview content.
- Risks: Assumes `window_container` is set and valid; missing guard could crash if misconstructed.
- Study notes: Check object construction paths to ensure property is always provided.

## `sources/desktop/gnome-shell/src/shell-window-preview.h`
- Purpose: Declares `ShellWindowPreview` and getter for contained actor.
- Important symbols/configuration: `shell_window_preview_get_window_container()`.
- Dependencies: St.
- Integration role: Read-only access to embedded container for higher-level UI code.
- Risks: Minimal.
- Study notes: Confirm whether callers mutate returned actor directly.

## `sources/desktop/gnome-shell/src/shell-window-tracker.c`
- Purpose: Maintains `MetaWindow -> ShellApp` mapping and focused app state using multiple heuristics and signals.
- Important symbols/configuration: `window_to_app` hash table, `focus-app` property, signals `startup-sequence-changed/tracked-windows-changed`, heuristics in `get_app_for_window()`.
- Dependencies: Mutter window/startup APIs, shell app system (`ShellApp`, `ShellAppSystem`), optional Xwayland group APIs.
- Integration role: Core app-window attribution layer used for dash/task switching/focus semantics.
- Risks: Heuristic complexity can misattribute edge cases (sandbox/chrome shortcuts/transients); repeated scans (`get_app_from_pid`) may be costly with many apps/windows.
- Study notes: High-value target for integration tests around WM_CLASS/startup-id/sandboxed IDs and focus-window transitions.

## `sources/desktop/gnome-shell/src/shell-window-tracker.h`
- Purpose: Public API for obtaining tracker, app mappings, focus app, and startup sequences.
- Important symbols/configuration: `shell_window_tracker_get_default`, `get_window_app`, `get_app_from_pid`, `get_focus_app`, `get_startup_sequences`.
- Dependencies: GLib, Mutter window/startup types, shell app headers.
- Integration role: Interface for modules needing app identity from windows.
- Risks: Consumers may assume strong attribution guarantees that are heuristic in practice.
- Study notes: Document heuristic nature for callers making policy decisions.

## `sources/desktop/gnome-shell/src/shell-wm-private.h`
- Purpose: Private bridge API used by plugin side to forward WM/compositor events into `ShellWM`.
- Important symbols/configuration: internal `_shell_wm_*` effect/menu/keybinding/dialog forwarding functions.
- Dependencies: `ShellWM`, Mutter actor/window/menu/dialog types, MTK rectangles.
- Integration role: Internal seam between Mutter `MetaPlugin` callbacks and shell signal system.
- Risks: Private contract drift between plugin and shell code can break event flow.
- Study notes: Track alongside `gnome-shell-plugin` side implementations.

## `sources/desktop/gnome-shell/src/shell-wm.c`
- Purpose: Implements `ShellWM` as a signal-emitting façade around `MetaPlugin` lifecycle/effect hooks.
- Important symbols/configuration: signal table (`minimize`, `map`, `size-change`, `show-window-menu`, `filter-keybinding`, dialog creation signals), completion APIs (`shell_wm_completed_*`), constructor `shell_wm_new`.
- Dependencies: GObject signals, Mutter plugin/window types.
- Integration role: Decouples compositor event stream from JS/C handlers that implement animations/UX and then call completion back to Mutter.
- Risks: If signal handlers fail to call completion methods, compositor operations can stall; correctness depends on external handlers.
- Study notes: Follow signal subscribers to verify all effect paths eventually call corresponding `meta_plugin_*_completed`.

## `sources/desktop/gnome-shell/src/shell-wm.h`
- Purpose: Public `ShellWM` API declaration for creation and completion callbacks.
- Important symbols/configuration: `shell_wm_new`, `shell_wm_completed_*`, `shell_wm_complete_display_change`.
- Dependencies: GLib object system, `meta-plugin.h`.
- Integration role: Contract for plugin/controller code driving WM transitions.
- Risks: Caller must respect completion protocol timing.
- Study notes: Map completion calls to emitted signals for each animation/effect.

## `sources/desktop/gnome-shell/src/shell-workspace-background.c`
- Purpose: `StWidget` subclass handling workspace background geometry/animation relative to monitor work area.
- Important symbols/configuration: properties `monitor-index` (construct-only) and `state-adjustment-value`, `BACKGROUND_MARGIN`, `on_workareas_changed`, custom `allocate`.
- Dependencies: Shell global/display/workspace manager, Mutter monitor/work area geometry, St theme context scale factor, Clutter box interpolation.
- Integration role: Positions/scales background during workspace state transitions and accounts for panel/struts via work area offsets.
- Risks: Assumes expected child hierarchy (`first_child` then its `first_child`); missing/changed structure could break allocation.
- Study notes: Validate multi-monitor and fractional scaling behavior, especially around `state_adjustment_value` interpolation.

## `sources/desktop/gnome-shell/src/shell-workspace-background.h`
- Purpose: Declares workspace background type and state/monitor accessors.
- Important symbols/configuration: getters and setter for `state_adjustment_value`.
- Dependencies: St.
- Integration role: Exposes control surface for workspace transition logic.
- Risks: None in header.
- Study notes: Check who drives `state_adjustment_value` and expected animation curve/range.

