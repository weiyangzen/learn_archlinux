# Research: sources/desktop/gnome-shell/js/ui/inhibitShortcutsDialog.js

Source group: `group-010240-39574ce742c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/js/ui/iconGrid.js`
- **Purpose:** Core paged icon grid system for GNOME Shell (layout, paging, item placement, drag targets, icon sizing, and icon animations).
- **Important symbols/config:** `BaseIcon`, `IconGridLayout`, `IconGrid`, `DragLocation`, `IconSize`, `defaultGridModes`, `PAGE_SWITCH_TIME`, edge leeway constants for drop targeting.
- **Dependencies:** `Clutter`, `St`, `Meta`, `Shell`, `GLib`, `GObject`; shell globals (`global.compositor`, `global.stage`); `Main.layoutManager` for monitor bounds and UI group.
- **Integration role:** Used by app grid-like UIs; handles child actor life-cycle (`destroy`, `notify::visible`, relayout), pagination, RTL behavior, animated reflow, and page scrolling.
- **Risks:** Stateful internals (`_pages`, `_items`, `_childrenMaxSize`) are easy to desync if item visibility/ownership is manipulated externally; some APIs assume `item.icon` is a `BaseIcon`; `adaptToSize()` must run before allocation or throws.
- **Study notes:** Focus on `addItem/moveItem/removeItem`, `_relocateSurplusItems/_fillItemVacancies`, and `getDropTarget()` semantics for DnD insertion decisions.

### `sources/desktop/gnome-shell/js/ui/inhibitShortcutsDialog.js`
- **Purpose:** Implements `Meta.InhibitShortcutsDialog` to ask users whether an app may inhibit global shortcuts.
- **Important symbols/config:** allowlist `APP_ALLOWLIST`, permission storage identifiers (`APP_PERMISSIONS_TABLE`, `APP_PERMISSIONS_ID`), stored values `GRANTED`/`DENIED`.
- **Dependencies:** `ModalDialog`, `Dialog.MessageDialogContent`, `PermissionStore`, `Shell.WindowTracker`, `Meta` response enum.
- **Integration role:** Called from Mutter/WM shortcut inhibition flow; optionally persists per-app decision and auto-applies on future requests.
- **Risks:** Silent fallback behavior on permission-store errors (logs + open dialog) can mask persistence issues; allowlist bypasses prompt for specific app IDs.
- **Study notes:** `vfunc_show()` has the full decision tree: allowlist -> no perm-store path -> async lookup -> emit allow/deny.

### `sources/desktop/gnome-shell/js/ui/init.js`
- **Purpose:** Shell JS bootstrap entrypoint coordinating async module resolution with Mutter main loop startup.
- **Important symbols/config:** `imports._promiseNative.setMainLoopHook`, deferred `import('./main.js')`, `global.context.run_main_loop()`.
- **Dependencies:** `GLib`, `Gio`, `formatError()` helper.
- **Integration role:** Bridges GJS promise init phase and actual shell runtime start; converts startup exceptions into `GLib.Error` and terminates context with error.
- **Risks:** If dynamic import fails early, shell exits by design; startup path is tightly coupled to global context lifecycle.
- **Study notes:** This file is mostly control-flow glue; useful for debugging boot failures and error formatting path.

### `sources/desktop/gnome-shell/js/ui/kbdA11yDialog.js`
- **Purpose:** Shows confirmation dialogs when sticky keys / slow keys toggles are triggered by keyboard shortcuts.
- **Important symbols/config:** schema `org.gnome.desktop.a11y.keyboard`, keys `stickykeys-enable` and `slowkeys-enable`, flag handling via `Meta.KeyboardA11yFlags`.
- **Dependencies:** `Gio.Settings`, `ModalDialog`, `Dialog.MessageDialogContent`, Clutter key constants.
- **Integration role:** Listens to seat signal `kbd-a11y-flags-changed`; mediates user confirmation and writes persistent settings.
- **Risks:** New dialog is instantiated per trigger; no explicit debounce if frequent flag churn occurs.
- **Study notes:** `_showKbdA11yDialog()` maps `whatChanged` to UX text and to one settings key, then writes final user choice.

### `sources/desktop/gnome-shell/js/ui/keyboard.js`
- **Purpose:** Full on-screen keyboard (OSK) subsystem: rendering key layouts, input dispatch, emoji panel, suggestions, language popup, focus/cursor tracking, gestures, and IM/IBus integration.
- **Important symbols/config:** `KeyboardManager`, `Keyboard`, `KeyboardController`, `FocusTracker`, `EmojiPager`, `EmojiSelection`, `Key`; timing constants (`KEYBOARD_ANIMATION_TIME`, long-press/delete thresholds).
- **Dependencies:** Heavy on `Clutter`, `St`, `Meta`, `IBus`, `Shell`; `Main.layoutManager`, `Main.inputMethod`; `InputSourceManager`, `IBusManager`, `SwipeTracker`, `PopupMenu`, `PageIndicators`.
- **Integration role:** Dynamically enables/disables OSK from a11y setting + touch-mode heuristics; drives input via IM commit, virtual key events, or IBus virtual-key handling depending on focus/source/modifiers.
- **Risks:** Highly stateful async/event code (timeouts, long-press, swipe, focus changes, window motion) can regress easily; mixed Wayland/X11 paths in cursor tracking and commit/delete behavior are complex; keyboard layout JSON fallback logic may silently degrade to `us`.
- **Study notes:** Key execution paths: `_syncEnabled()` in manager, `_onKeyFocusChanged()` auto-open logic, `_updateLayout()` model selection, `KeyboardController.commit()` dispatch policy, and `toggleDelete()` word-delete escalation.

### `sources/desktop/gnome-shell/js/ui/layout.js`
- **Purpose:** Global shell layout/orchestration manager for monitor topology, chrome actor stacking, struts/input regions, backgrounds, hot corners, startup animation, and keyboard box placement.
- **Important symbols/config:** `LayoutManager`, `MonitorConstraint`, `HotCorner`, `PressureBarrier`, `ScreenTransition`; startup/background timing constants and hot-corner pressure thresholds.
- **Dependencies:** `Clutter`, `Meta`, `Mtk`, `Shell`, `St`, `Background`, `BackgroundMenu`, `Ripples`, `DND`, `Main`.
- **Integration role:** Central infrastructure module used by most UI components (`Main.layoutManager`); maintains `uiGroup` hierarchy, tracked chrome policies, monitor-aware geometry, and workspace struts.
- **Risks:** Many global side effects and ownership transfers (stage children reparenting, barrier lifecycle, async background cancellation); mistakes can break input regions, fullscreen behavior, or monitor-specific geometry.
- **Study notes:** Prioritize `_trackActor/_updateRegions`, `_monitorsChanged` pipeline, startup flow (`_prepareStartupAnimation` + `_startupAnimation*`), and `PressureBarrier` trigger math.

### `sources/desktop/gnome-shell/js/ui/lightbox.js`
- **Purpose:** Reusable dimming overlay (“lightbox”) to obscure a container while optionally highlighting a selected child; supports flat fade or radial vignette shader.
- **Important symbols/config:** `Lightbox`, `RadialShaderEffect`, `DEFAULT_FADE_FACTOR`, `VIGNETTE_BRIGHTNESS`, `VIGNETTE_SHARPNESS`.
- **Dependencies:** `St`, `Clutter`, `Shell.GLSLEffect`, `Cogl` snippet hooks, `Params`.
- **Integration role:** Used by modal/attention UIs needing backdrop dimming and temporary z-order manipulation of highlighted actors.
- **Risks:** Keeps a private child-order snapshot and restacks on highlight/unhighlight; concurrent external restacks can produce surprising order restoration.
- **Study notes:** `highlight()` and child add/remove tracking are the correctness-critical parts; shader path uses uniform updates via effect property animations.

### `sources/desktop/gnome-shell/js/ui/listModes.js`
- **Purpose:** Minimal utility entrypoint to print/list session modes.
- **Important symbols/config:** imports `environment.js`, calls `listModes()` from `sessionMode.js`.
- **Dependencies:** Session mode module and environment initialization side effects.
- **Integration role:** Likely CLI/introspection helper, not a runtime UI component.
- **Risks:** None significant beyond module import side effects.
- **Study notes:** Useful as a small exemplar of shell JS utility bootstrapping.

### `sources/desktop/gnome-shell/js/ui/locatePointer.js`
- **Purpose:** Implements pointer-location feedback (“find my cursor”) with ripple animation.
- **Important symbols/config:** GSettings schema/key `org.gnome.desktop.interface` / `locate-pointer`.
- **Dependencies:** `Gio.Settings`, `Ripples`, `Main.uiGroup`, `global.get_pointer()`.
- **Integration role:** Watches setting changes and lazily creates/destroys ripple actor; `show()` triggers animation at current pointer coords.
- **Risks:** Minimal; relies on proper ripple actor lifecycle when setting toggles frequently.
- **Study notes:** Straightforward pattern for settings-driven feature toggling with UI actor allocation.

### `sources/desktop/gnome-shell/js/ui/lookingGlass.js`
- **Purpose:** GNOME Shell’s in-session developer console/inspector: evaluator, object inspector, window/extension viewers, actor tree browser, debug flag toggles, and visual actor inspection.
- **Important symbols/config:** `LookingGlass`, `Inspector`, `ObjInspector`, `Notebook`, `AutoComplete`, debug flag classes, `LG_ANIMATION_TIME`, history key `looking-glass-history`.
- **Dependencies:** Very broad: `Clutter`, `Meta`, `St`, `Shell`, `Gio/GLib`, `JsParse`, `History`, extension manager APIs, `Main.pushModal/popModal`.
- **Integration role:** Developer tooling surface integrated into shell UI stack (`Main.uiGroup`) with modal grabs and keyboard-event handling; can execute arbitrary JS in shell context.
- **Risks:** Powerful evaluation surface (intentional) can mutate runtime; complex UI with many signal connections and dynamic actors; potential subtle bugs in scrolling/autocomplete/display state.
- **Study notes:** Start with `_evaluate()` execution model (`AsyncFunction` + `commandHeader`), then inspector flows (`Inspector`, `ActorTreeViewer`, `setBorderPaintTarget`), then debug flag wrappers for Clutter/Mutter/global context.

