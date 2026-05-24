# Research: sources/desktop/mutter/src/x11/window-x11.h

Source group: `group-011724-aa1d6d79393b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/x11/window-x11.c`
- **Purpose:** Main X11 window-management implementation for Mutter (`MetaWindowX11`), covering lifecycle, geometry, focus, EWMH/ICCCM protocol handling, shape/input regions, grouping, and X11 event dispatch.
- **Important symbols/configuration:** `MetaWindowX11` GObject subclass; `MetaWindowX11Private`; `TAKE_FOCUS_FALLBACK_DELAY_MS`; `_NET_WM_MOVERESIZE_*` constants; GTK edge-constraint bitmask mapping; key entry points like `meta_window_x11_new()`, `meta_window_x11_manage()/unmanage()`, `meta_window_x11_move_resize_internal()`, `meta_window_x11_client_message()`, `meta_window_x11_configure_request()`, `meta_window_x11_set_net_wm_state()`.
- **Dependencies:** Heavy use of Xlib/XInput2/XShape/XComposite + XCB RES; Mutter core modules (`MetaWindow`, workspace/stacking, compositor, frame, sync counter, X11 display/group/property helpers).
- **Integration role:** X11 backend bridge between protocol-level window state and Mutter’s internal scene/window model; class vfunc wiring in `class_init` integrates with generic `MetaWindow` operations.
- **Risks:** Very high protocol/state complexity; focus handoff uses delayed timers/signals (lifetime sensitivity); geometry path has many branchy workarounds; behavior depends on prefs/workarounds and legacy client quirks; error-trap guarded X calls can hide transient failures.
- **Study notes:** Read in flow order: `meta_window_x11_new()` -> `constructed`/`manage` -> property/event handlers -> `move_resize_internal`; then study `_NET_WM_STATE`, `_NET_WM_MOVERESIZE`, and sync-counter resize path to understand interactive resize correctness.

## `sources/desktop/mutter/src/x11/window-x11.h`
- **Purpose:** Public/internal interface for `MetaWindowX11` type and X11-specific window operations.
- **Important symbols/configuration:** `G_DECLARE_DERIVABLE_TYPE(MetaWindowX11, ...)`; class hooks `freeze_commits`, `thaw_commits`, `always_update_shape`, `process_property_notify`; API for WM state hints, sync alarms, shape/input updates, client-message/configure handlers, geometry conversion helpers.
- **Dependencies:** X11 types (`Window`, `XEvent`, `XConfigureEvent`), Mutter window/compositor/frame/sync abstractions.
- **Integration role:** Contract used by X11 window-management codepaths and subclasses (notably Xwayland-backed type instantiation in `.c`); exposes helper APIs reused across x11 modules.
- **Risks:** Mixed export scopes (`META_EXPORT`, `META_EXPORT_TEST`) imply API stability differences; callers must follow lifecycle/state assumptions (managed window, frame presence) when using helper accessors.
- **Study notes:** Map each declaration to implementation in `window-x11.c`, especially class vfunc overrides and wrappers like `meta_window_x11_freeze_commits()`.

## `sources/desktop/mutter/src/x11/xprops.c`
- **Purpose:** Central X11 property fetch/parse utilities with type validation, UTF-8 handling, and batch async retrieval via XCB.
- **Important symbols/configuration:** `GetPropertyResults`; `validate_or_free_results()`; `meta_prop_get_values()` batched pipeline; per-type decoders (`*_from_results`) for UTF-8, latin1, atoms/cardinals, WM hints, size hints, Motif hints, sync counters; `meta_prop_free_values()`.
- **Dependencies:** Xlib/Xlib-xcb interop, `xcb_get_property`, Mutter display/window lookup for contextual warnings, `mutter-Xatomtype.h` wire structs (`xPropWMHints`, `xPropSizeHints`).
- **Integration role:** Shared low-level property layer used by X11 window property loading and event-driven property refreshes; normalizes malformed client property behavior into safe/invalid outputs.
- **Risks:** Memory-ownership expectations are subtle; parsing logic must tolerate malformed client data; potential edge-case bug risk in UTF-8 list parsing when `n_items == 0` (indexing last byte path).
- **Study notes:** Focus on `meta_prop_get_values()` request/collect/decode loop; then inspect `validate_or_free_results()` for diagnostics and failure semantics.

## `sources/desktop/mutter/src/x11/xprops.h`
- **Purpose:** Header API for X11 property convenience functions and typed property result container.
- **Important symbols/configuration:** `MotifWmHints`/MWM constants; `MetaPropValueType`; `MetaPropValue` union payload layout; functions for direct single-property fetch and batched `meta_prop_get_values()/meta_prop_free_values()`.
- **Dependencies:** X11 Xutil/Sync and `MetaX11Display`.
- **Integration role:** Defines the canonical interface consumed by X11 property loaders and window code, enabling typed decoding without duplicating Xlib/XCB parsing.
- **Risks:** Header comment about ownership (“Xlib/XFree”) can be misleading versus implementation internals; misuse of `MetaPropValue` lifecycle can leak/freed-wrong if `meta_prop_free_values()` is skipped.
- **Study notes:** Treat `MetaPropValue` as tagged union with strict cleanup discipline; `required_type` may be auto-filled by `meta_prop_get_values()`, so callers should set only when overriding default type checks.

