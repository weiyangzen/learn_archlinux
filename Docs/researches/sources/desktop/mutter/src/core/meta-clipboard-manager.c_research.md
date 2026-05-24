# Research: sources/desktop/mutter/src/core/meta-clipboard-manager.c

Source group: `group-011643-0605aac95940`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/core/display.c`
- **Purpose:** Core `MetaDisplay` implementation for Mutter: lifecycle (create/close), focus management, window tracking, monitor/fullscreen state, ping/pong liveness, OSD signaling, queueing deferred per-window work, and X11/Xwayland bridging.
- **Important symbols/config:** `MetaDisplayPrivate`; large `display_signals[]` enum (`focus-window`, `window-created`, `in-fullscreen-changed`, etc.); properties `compositor-modifiers` and `focus-window`; `STICKY_FOCUS_UNSTICK_DISTANCE`; queue system (`META_N_QUEUE_TYPES`, `meta_display_queue_window()`).
- **Dependencies:** Heavy coupling to backend/compositor/Wayland (`MetaBackend`, `MetaCompositor`, `MetaWaylandCompositor`, tablet/touch managers), optional Xwayland/X11 paths under `HAVE_XWAYLAND`, preferences (`meta_prefs_*`), Clutter/Cogl, workspace/stack/window internals.
- **Integration role:** Central coordinator between input/event flow (`events.c`), keybindings (`keybindings.c`), window stack/workspaces, and UI feedback (OSD/pad mode/fullscreen/workarea signals) used by shell/compositor layers.
- **Risks:** High state complexity (many async callbacks, later queues, signal lifetimes); timestamp correctness/wraparound edge cases; focus race possibilities around grabs/unmanaging; dual-path behavior differences between Wayland-only vs Xwayland-enabled builds.
- **Study notes:** Trace call graph from `meta_display_new()` and `meta_display_close()` first; then follow focus path (`meta_display_set_input_focus` + sticky focus handlers); finally review deferred queues and fullscreen/workarea laters to understand rendering-time behavior.

## `sources/desktop/mutter/src/core/events.c`
- **Purpose:** Global Clutter event filter/dispatcher for `MetaDisplay`; routes events to accessibility, keybindings, tablet mappers, Wayland text input/compositor, idle-time reset, and per-window handlers.
- **Important symbols/config:** `event_callback()` sets/reset `display->current_time`; `meta_display_handle_event()` is the main pipeline; helper gates `stage_has_grab()`, `stage_has_key_focus()`, `get_window_for_event()`.
- **Dependencies:** `MetaA11yManager`, `MetaIdleManager`, `MetaCompositor`, `MetaWaylandCompositor`, `MetaTabletActionMapper`, `meta_keybindings_process_event()`, `meta_display_process_captured_input()`.
- **Integration role:** Input choke point tying backend Clutter events to display/window policy; ensures keybinding-first handling, short-circuit stops, and eventual Wayland delivery.
- **Risks:** Ordering-sensitive logic (a11y/keybindings/Wayland interleaving); subtle behavior differences when stage is grabbed or key focus is not stage; possible regressions if stop/propagate decisions change.
- **Study notes:** Read top-to-bottom as a decision tree; verify each early return condition and why it suppresses downstream handlers.

## `sources/desktop/mutter/src/core/events.h`
- **Purpose:** Small interface for event subsystem init/shutdown.
- **Important symbols/config:** `META_PRIORITY_EVENTS` (currently `G_PRIORITY_DEFAULT`), `meta_display_init_events()`, `meta_display_free_events()`.
- **Dependencies:** `meta/display.h`.
- **Integration role:** Declares hooks used by `display.c` lifecycle.
- **Risks:** Minimal; priority constant can impact responsiveness/fairness if changed.
- **Study notes:** Pair with `events.c` only; no standalone logic here.

## `sources/desktop/mutter/src/core/keybindings-private.h`
- **Purpose:** Private data model/API for keybinding manager internals.
- **Important symbols/config:** `MetaKeyHandler`, `MetaResolvedKeyCombo`, `MetaKeyBinding`, `MetaKeyPref`, `MetaKeyBindingManager`; APIs like `meta_keybindings_process_event()`, `meta_display_process_keybinding_event()`, `meta_display_keybinding_foreach()`.
- **Dependencies:** `xkbcommon`, `gio`, Clutter modifier types, public `meta/keybindings.h`.
- **Integration role:** Contract between keybinding implementation and other core modules (`display.c`, `events.c`).
- **Risks:** Internal structs are mutable and dense; easy to break invariants (`release_pending`, handler lifecycle, resolved combo validity).
- **Study notes:** Understand struct ownership/lifetime rules before modifying behavior.

## `sources/desktop/mutter/src/core/keybindings.c`
- **Purpose:** Full keybinding engine: load prefs, resolve keysyms/keycodes via xkb layouts, map events to actions/handlers, manage built-in and dynamic accelerators, and execute window/workspace/system operations.
- **Important symbols/config:** Schema constants (`org.gnome.desktop.wm.keybindings`, `org.gnome.mutter.keybindings`, `org.gnome.mutter.wayland.keybindings`); `MetaKeyBindingManager`; built-in tables (`COMMON_KEYBINDINGS`, `MUTTER_KEYBINDINGS`, `WAYLAND_KEYBINDINGS`, `NATIVE_KEYBINDINGS`); special key handling (overlay, locate pointer, `ISO_Next_Group`).
- **Dependencies:** prefs, backend keymap/layout signals, compositor mapping notifications, workspace/window APIs, optional native backend VT switching, accel parser.
- **Integration role:** Consumes key events from `events.c`, emits accelerator activation/deactivation, triggers display/window/workspace actions, and exposes runtime accelerator grab/ungrab APIs.
- **Risks:** Complex matching/indexing path (resolved combos + modifier devirtualization); layout-dependent behavior and fallback US layout logic; many handler side effects on focus/workspace/stack; race-like issues around release-triggered bindings and shortcut inhibition.
- **Study notes:** Start with pipeline `meta_keybindings_process_event()` → `process_key_event()` → `process_event()`; then inspect table rebuild/reload (`rebuild_key_binding_table`, `reload_combos`) and special-key state flags.

## `sources/desktop/mutter/src/core/meta-accel-parse.c`
- **Purpose:** Parse and stringify accelerator strings for Mutter keybinding definitions.
- **Important symbols/config:** `meta_parse_accelerator()`, `meta_parse_modifier()`, internal `accelerator_parse()`, `meta_accelerator_name()`; supports aliases (`<Ctrl>`, `<Ctl>`, `<Primary>`, `<Mod1..5>`), raw keycode form (`0xNN`), and special `Above_Tab`.
- **Dependencies:** Clutter keyval utilities, xkbcommon keysym lookup, `MetaKeyCombo` from keybindings internals.
- **Integration role:** Used by dynamic accelerator grabbing and keybinding preference decoding.
- **Risks:** Parser is permissive and token-order sensitive; unknown token skipping may hide malformed strings; `0xNN` interpretation and `XF86` fallback can create surprising matches.
- **Study notes:** Test parse round-trips with `meta_accelerator_name()` for edge combos and disabled bindings.

## `sources/desktop/mutter/src/core/meta-accel-parse.h`
- **Purpose:** Public/private header for accelerator parsing API and special pseudo-keysym constant.
- **Important symbols/config:** `META_KEY_ABOVE_TAB`, `meta_parse_accelerator()`, `meta_parse_modifier()`.
- **Dependencies:** GLib and common Mutter types.
- **Integration role:** Shared interface consumed by keybinding code.
- **Risks:** `META_KEY_ABOVE_TAB` is synthetic; misuse outside keybinding context can be confusing.
- **Study notes:** Keep this aligned with parser behavior in `.c` when extending syntax.

## `sources/desktop/mutter/src/core/meta-border.c`
- **Purpose:** Lightweight geometry helpers for border/motion constraints.
- **Important symbols/config:** `meta_line2_intersects_with()`, `meta_border_is_horizontal()`, `meta_border_is_blocking_directions()`, allow/block direction conversions.
- **Dependencies:** `math.h` and vector/line structs from `meta-border.h`.
- **Integration role:** Utility math for movement/constraint logic elsewhere in core/window placement paths.
- **Risks:** Float precision edge cases (`FLT_MIN` parallel test); collinear overlap intentionally treated as non-intersection.
- **Study notes:** Verify expected behavior for near-parallel and endpoint-touching segments in callers.

## `sources/desktop/mutter/src/core/meta-border.h`
- **Purpose:** Type and API definitions for 2D vectors/lines/borders and motion direction flags.
- **Important symbols/config:** `MetaBorderMotionDirection` bitmask; `MetaVector2`, `MetaLine2`, `MetaBorder`; inline `meta_vector2_subtract()`.
- **Dependencies:** GLib.
- **Integration role:** Shared geometry contract for border logic.
- **Risks:** Direction semantics depend on caller conventions (positive/negative axes); misuse can invert constraint behavior.
- **Study notes:** Treat bitmask meaning as authoritative when wiring movement constraints.

## `sources/desktop/mutter/src/core/meta-clipboard-manager.c`
- **Purpose:** Clipboard persistence manager: caches clipboard payload when owner changes, then re-owns clipboard from memory when original owner disappears.
- **Important symbols/config:** Size caps `MAX_TEXT_SIZE` (4MB), `MAX_IMAGE_SIZE` (200MB); ordered `supported_mimetypes[]` preference list; callbacks `owner_changed_cb()` and async `transfer_cb()`.
- **Dependencies:** `MetaSelection` API, `MetaSelectionSourceMemory`, GIO async streams/cancellable, `display` fields for saved clipboard state.
- **Integration role:** Initialized/shutdown from display lifecycle; improves clipboard robustness across app exits/crashes.
- **Risks:** Memory pressure from large image clipboard caching; mimetype preference order affects fidelity; async transfer cancellation timing must remain correct to avoid stale state.
- **Study notes:** Follow owner transition cases carefully: new external owner capture path vs owner-loss restoration path.

## `sources/desktop/mutter/src/core/meta-clipboard-manager.h`
- **Purpose:** Clipboard manager lifecycle API declaration.
- **Important symbols/config:** `meta_clipboard_manager_init()`, `meta_clipboard_manager_shutdown()`.
- **Dependencies:** `core/display-private.h`.
- **Integration role:** Hook points invoked by `MetaDisplay` startup/shutdown.
- **Risks:** Minimal; correctness depends on matching init/shutdown calls.
- **Study notes:** Use with `meta-clipboard-manager.c` to track signal connect/disconnect symmetry.

