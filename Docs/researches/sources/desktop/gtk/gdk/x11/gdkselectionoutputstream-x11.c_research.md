# Research: sources/desktop/gtk/gdk/x11/gdkselectionoutputstream-x11.c

Source group: `group-010489-77895155cfda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/x11/gdkkeys-x11.c`
- **Purpose:** Implements X11 `GdkKeymap` backend behavior: keymap loading, key translation, modifier/lock state, layout names/index, bidi layout detection.
- **Important symbols/config:** `GdkX11Keymap`; `KEYMAP_USE_XKB`; `update_keymaps()` (core map path); `get_xkb()/MyEnhancedXkbTranslateKeyCode()` (XKB path); `_gdk_x11_keymap_state_changed()` and `_gdk_x11_keymap_keys_changed()` event entry points.
- **Dependencies:** Xlib/XKB (`XGetKeyboardMapping`, `XkbGetMap`, `XkbGetState`), GDK display/device internals, Pango direction APIs, GLib/GObject notifications/signals.
- **Integration role:** Bridges raw X key state/events into stable GDK key APIs (`translate_keyboard_state`, `lookup_key`, modifier state properties) and keyboard device properties (`direction`, `active-layout-index`, lock flags).
- **Risks:** Dual-path logic (XKB vs legacy) is complex and easy to desync; consumed-modifier semantics are subtle; cache invalidation via `keymap_serial` is correctness-critical; group handling capped by assumptions (`group < 4` checks).
- **Study notes:** Trace key flow via `gdk_x11_keymap_translate_keyboard_state()` and compare XKB/non-XKB branches; inspect lock state lifecycle (`ensure_lock_state` + XKB state-changed hook).

## `sources/desktop/gtk/gdk/x11/gdkkeys-x11.h`
- **Purpose:** Declares X11 keymap type/macros and a small private API surface.
- **Important symbols/config:** `GDK_TYPE_X11_KEYMAP`; `gdk_x11_keymap_get_group_for_state()`; `gdk_x11_keymap_key_is_modifier()`.
- **Dependencies:** `gdkkeysprivate.h`, GType macros, GTK compilation guards.
- **Integration role:** Header boundary for X11-specific keymap helpers used by raw-event processing code.
- **Risks:** Type aliasing (`GdkX11Keymap` -> `GdkKeymap` outside GTK build) can hide backend assumptions.
- **Study notes:** Pair with `gdkkeys-x11.c` for semantics of “group for state” and modifier-key detection.

## `sources/desktop/gtk/gdk/x11/gdkmain-x11.c`
- **Purpose:** X11 backend core utilities for error handlers, grab cleanup on unmap/destroy, event sending, region-to-`XRectangle` conversion.
- **Important symbols/config:** `_gdk_x11_surfaceing_init()` installs handlers; `_gdk_x11_error_handler_push/pop()` nesting; `_gdk_x11_display_send_xevent()` with trap+sync.
- **Dependencies:** Xlib error hooks (`XSetErrorHandler`, `XSetIOErrorHandler`), GDK seat/device grab internals, cairo regions.
- **Integration role:** Central safety layer for X protocol failures and grab consistency; utility used across backend code.
- **Risks:** Global X error handler stack discipline must be correct; `_exit(1)` on I/O error is hard-fail by design.
- **Study notes:** Follow grab lifecycle with `_gdk_display_end_device_grab` and `_gdk_display_get_last_device_grab`.

## `sources/desktop/gtk/gdk/x11/gdkmonitor-x11.c`
- **Purpose:** X11 monitor-specific methods (workarea resolution, output XID access).
- **Important symbols/config:** `gdk_x11_monitor_get_workarea()` fallback behavior; `gdk_monitor_has_fullscreen_window()`.
- **Dependencies:** X11 display/screen helpers, toplevel enumeration, monitor geometry APIs.
- **Integration role:** Adapts EWMH/GTK workarea data into per-monitor geometry used by higher-level window placement.
- **Risks:** Workarea heuristics for non-rectangular layouts and fullscreen exceptions can diverge from compositor behavior.
- **Study notes:** Compare `_GTK_WORKAREAS` path vs `_NET_WORKAREA` fallback path in screen code.

## `sources/desktop/gtk/gdk/x11/gdkmonitor-x11.h`
- **Purpose:** Defines `GdkX11Monitor` struct/class private fields.
- **Important symbols/config:** `output` XID; `add/remove` flags for monitor diffing during RandR refresh.
- **Dependencies:** `gdkmonitorprivate.h`, Xlib types.
- **Integration role:** State carrier for monitor reconciliation in `gdkscreen-x11.c`.
- **Risks:** Flag lifecycle (`add/remove`) must be reset consistently each refresh pass.
- **Study notes:** Read together with `init_randr13/init_randr15/init_no_multihead`.

## `sources/desktop/gtk/gdk/x11/gdkprivate-x11.h`
- **Purpose:** Private X11 backend umbrella header with internal APIs/macros.
- **Important symbols/config:** X11 event/filter types; keymap/screen/surface/device helpers; direct-access macro overrides (`GDK_DISPLAY_XDISPLAY`, etc.).
- **Dependencies:** Core GDK private headers, Xlib/XInput2/cairo-xlib.
- **Integration role:** Shared contract binding all X11 backend compilation units.
- **Risks:** Very broad surface increases coupling; macro overrides can change behavior subtly versus public API paths.
- **Study notes:** Use as module map: locate where each `_gdk_x11_*` symbol is implemented.

## `sources/desktop/gtk/gdk/x11/gdkproperty-x11.c`
- **Purpose:** Atom name<->XID caching and lookup helpers.
- **Important symbols/config:** `insert_atom_pair()`, `lookup_cached_xatom()`, `gdk_x11_get_xatom_by_name_for_display()`, `_gdk_x11_precache_atoms()`.
- **Dependencies:** Xlib atom APIs (`XInternAtom(s)`, `XGetAtomName`), display-local hash tables, error traps.
- **Integration role:** Reduces X round-trips and provides stable atom-name services for clipboard, WM hints, selection code.
- **Risks:** Cache coherence assumes atom identity stable per display (valid for X, but display closure/state checks matter).
- **Study notes:** Track callers heavily in screen/selection/property-heavy code paths.

## `sources/desktop/gtk/gdk/x11/gdkscreen-x11.c`
- **Purpose:** X11 screen object: RandR monitor discovery, scaling, WM hint support, workarea/desktop properties, XSettings plumbing.
- **Important symbols/config:** `init_randr15()/init_randr13()/init_no_multihead()`; `_gdk_x11_screen_size_changed()`; `gdk_x11_screen_supports_net_wm_hint()`; WM name fetch/cache.
- **Dependencies:** XRandR/Xinerama/XFixes/Xlib; monitor objects; atom/property helpers; display error traps.
- **Integration role:** Authoritative source of monitor topology and WM capability state for the X11 backend.
- **Risks:** Complex hotplug/update paths; trust-gated WM hint access; multiple potential lifetime mistakes in snippet (e.g., item unref before field access in monitor loops / `find_monitor_by_output` returning unref’d object).
- **Study notes:** Verify object-ref correctness around `g_list_model_get_item`; audit monitor add/remove/notify ordering during RandR updates.

## `sources/desktop/gtk/gdk/x11/gdkscreen-x11.h`
- **Purpose:** Declares `GdkX11Screen` structure and internal screen APIs.
- **Important symbols/config:** scale fields (`surface_scale`, `fixed_surface_scale`), WM/XSettings caches/flags, `subwindow_gcs` cache.
- **Dependencies:** Xlib, GObject, public x11 screen header.
- **Integration role:** Shared state definition consumed by screen/monitor/settings logic.
- **Risks:** Bitfield/cache flags must stay synchronized with property refetch and WM change events.
- **Study notes:** Map each field to writer functions in `gdkscreen-x11.c`.

## `sources/desktop/gtk/gdk/x11/gdkseat-xi2-private.h`
- **Purpose:** Declares XI2-specific seat type and touch logical-device accessors.
- **Important symbols/config:** `GdkX11SeatXI2` final type; `gdk_x11_seat_xi2_new_for_logical_pair`; logical touch get/set API.
- **Dependencies:** `GdkSeatDefault`.
- **Integration role:** Private extension point for X11 input backend with explicit touch device handling.
- **Risks:** Seat composition assumes coherent pointer/keyboard pairing from caller.
- **Study notes:** Read with implementation to see grab semantics for touch vs emulated pointer.

## `sources/desktop/gtk/gdk/x11/gdkseat-xi2.c`
- **Purpose:** Implements XI2 seat subclass behavior, especially logical touch device and grab/ungrab handling.
- **Important symbols/config:** `logical_touch` member; overrides `get_logical_device`, `get_devices`, `grab`, `ungrab`.
- **Dependencies:** `GdkSeatDefault` base methods, display/device grab internals, device association API.
- **Integration role:** Ensures touch can be represented in seat API while preserving existing pointer/keyboard grab behavior.
- **Risks:** Touch grab emulation relies on manual grab bookkeeping (`_gdk_display_add_device_grab` / `_gdk_display_device_grab_update`); mismatch can leave stale grabs.
- **Study notes:** Focus on why touch capability is stripped for parent grab then re-added as logical touch grab.

## `sources/desktop/gtk/gdk/x11/gdkselection-x11.c`
- **Purpose:** Selection/clipboard text conversion utilities between X encodings, locale strings, and UTF-8/compound text.
- **Important symbols/config:** `_gdk_x11_display_text_property_to_utf8_list()` fast-path for `STRING`/`UTF8_STRING`; `gdk_x11_display_utf8_to_compound_text()`.
- **Dependencies:** Xlib text property APIs, GLib charset conversion, atom helpers.
- **Integration role:** Encoding bridge used by X11 clipboard/selection transfer code.
- **Risks:** Invalid encoding data handling is warning-heavy and lossy; locale-dependent fallback paths can behave differently per environment.
- **Study notes:** Track conversion matrix: `STRING`(Latin-1), `UTF8_STRING`, and fallback (likely `COMPOUND_TEXT`).

## `sources/desktop/gtk/gdk/x11/gdkselectioninputstream-x11.c`
- **Purpose:** `GInputStream` implementation for receiving X11 selections asynchronously, including INCR protocol.
- **Important symbols/config:** private queue of `GBytes` chunks; `gdk_x11_selection_input_stream_xevent()` handles `SelectionNotify`/`PropertyNotify`; EOF marker is zero-length `GBytes`.
- **Dependencies:** GIO stream/task APIs, X selection/property APIs, display xevent signal, atom/property helpers.
- **Integration role:** Consumer-side stream abstraction for clipboard/selection payload retrieval.
- **Risks:** Event ordering/state-machine complexity (pending task, INCR transitions); blocking read behavior uses async queue lock/pop semantics and must avoid deadlocks.
- **Study notes:** Follow lifecycle: `new_async` -> selection request -> first notify -> optional INCR chunk loop -> complete/disconnect.

## `sources/desktop/gtk/gdk/x11/gdkselectioninputstream-x11.h`
- **Purpose:** Public/private declaration for X11 selection input stream type and async constructors.
- **Important symbols/config:** `gdk_x11_selection_input_stream_new_async/new_finish`.
- **Dependencies:** GIO, `GdkDisplay`.
- **Integration role:** API entry used by clipboard code to obtain a readable stream for selection data.
- **Risks:** Caller must handle async completion and output `type/format` metadata correctly.
- **Study notes:** Minimal surface; behavior details live in `.c`.

## `sources/desktop/gtk/gdk/x11/gdkselectionoutputstream-x11.c`
- **Purpose:** `GOutputStream` implementation for serving X11 selection requests, including INCR and MULTIPLE targets.
- **Important symbols/config:** `GdkX11PendingSelectionNotify` aggregation; `gdk_x11_selection_output_stream_perform_flush()`; `special_targets[]` (`TARGETS`, `TIMESTAMP`, `STRING`, etc.); recursive handling for `MULTIPLE`.
- **Dependencies:** GIO streams/tasks, Xlib property/event APIs, clipboard format helpers, text list converter.
- **Integration role:** Producer-side engine that writes requested target data and sends `SelectionNotify` at correct time.
- **Risks:** Concurrency/state coordination via mutex+cond+main-context invoke is delicate; INCR delete-pending reference management is easy to break; X error handling on foreign requestor windows is essential.
- **Study notes:** Examine notify counting (`n_pending`) with MULTIPLE requests; verify flush triggers vs max request size boundaries.

## `sources/desktop/gtk/gdk/x11/gdkselectionoutputstream-x11.h`
- **Purpose:** Declares output stream type and selection-stream factory for request handling.
- **Important symbols/config:** `GdkX11SelectionOutputHandler`; `gdk_x11_selection_output_streams_create()`.
- **Dependencies:** GIO, Xlib atoms/window types, content formats.
- **Integration role:** Entry point used by clipboard owner side to answer selection conversions.
- **Risks:** Handler contract (mime type to bytes) must align with target/type/format expectations.
- **Study notes:** Pair with `special_targets[]` mapping in `.c`.

## `sources/desktop/gtk/gdk/x11/gdksettings.c`
- **Purpose:** Static mapping from XSettings keys to GTK/GDK setting names plus lazy hash lookup helper.
- **Important symbols/config:** `gdk_settings_map[]`; `gdk_from_xsettings_name()`.
- **Dependencies:** GLib hash table.
- **Integration role:** Name translation layer consumed by XSettings ingestion path.
- **Risks:** Mapping drift if new settings added elsewhere but not here; special internal-only entries (`Gdk/*`) are intentionally recognized but not forwarded.
- **Study notes:** Cross-check usage in XSettings client update path to see which mapped keys are propagated vs handled internally.

