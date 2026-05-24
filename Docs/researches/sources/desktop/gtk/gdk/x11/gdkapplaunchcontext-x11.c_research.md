# Research: sources/desktop/gtk/gdk/x11/gdkapplaunchcontext-x11.c

Source group: `group-010487-75b54fab851e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/x11/MwmUtil.h`
- **Purpose:** Defines Motif/MWM window-manager property structs, flags, and atom names used on X11.
- **Important symbols/config:** `MotifWmHints`, `MotifWmInfo`, `PropMotifWmHints`, `PropMotifWmInfo`; `MWM_HINTS_*`, `MWM_FUNC_*`, `MWM_DECOR_*`, input-mode constants; `_XA_MOTIF_*` atom name macros.
- **Dependencies:** X11 types via `<X11/Xmd.h>` and `Window`.
- **Integration role:** Shared ABI contract for reading/writing `_MOTIF_WM_HINTS` / `_MWM_INFO` properties across GTK/X11 code.
- **Risks:** 32-bit property format vs host `long` size is historically fragile on 64-bit systems; struct/on-wire mismatch is a common bug class.
- **Study notes:** Distinguish “client-side convenience structs” vs “property payload element counts” (`PROP_*_ELEMENTS`) when auditing property I/O.

## `sources/desktop/gtk/gdk/x11/gdkapplaunchcontext-x11.c`
- **Purpose:** X11 implementation of `GAppLaunchContext` startup notification.
- **Important symbols/config:** `gdk_x11_app_launch_context_get_startup_notify_id()`, `gdk_x11_display_broadcast_startup_message()`, `STARTUP_TIMEOUT_LENGTH_SECONDS` (30s), per-screen `"appinfo-startup-data"`.
- **Dependencies:** GIO app info/files/icons, GDK X11 display/screen internals, GLib main loop timers.
- **Integration role:** Emits startup “new” messages and eventual “remove” messages, including fallback timeout cleanup if apps never complete startup.
- **Risks:** Timeout is heuristic (may end too early/late for broken apps); sync `g_file_query_info()` on launch path; static `sequence` assumes single-threaded main-loop usage.
- **Study notes:** Follow lifecycle: create startup ID -> broadcast `"new"` -> either app clears it or timeout/`launch_failed` sends `"remove"`.

## `sources/desktop/gtk/gdk/x11/gdkasync.c`
- **Purpose:** Low-level async Xlib helpers for send-event, roundtrip barriers, and child-window metadata queries.
- **Important symbols/config:** `_gdk_x11_send_client_message_async()`, `_gdk_x11_get_window_child_info()`, `_gdk_x11_roundtrip_async()`, custom `_XAsyncHandler` callbacks.
- **Dependencies:** Xlib internals (`<X11/Xlibint.h>`), GDK X11 error traps, GLib idles/timeouts.
- **Integration role:** Avoids blocking roundtrips for operations that need completion/error feedback, and batches child window probing.
- **Risks:** Relies on private Xlib internals (`dpy->async_handlers`, request serial matching); subtle ordering/lifetime bugs possible if handler dequeuing is wrong.
- **Study notes:** Read with request-sequence tracking in mind (`state->..._req`), not call order alone.

## `sources/desktop/gtk/gdk/x11/gdkasync.h`
- **Purpose:** Public-internal header for async X11 utility APIs and child info struct.
- **Important symbols/config:** `GdkChildInfoX11`, `GdkSendXEventCallback`, `GdkRoundTripCallback`, async function declarations.
- **Dependencies:** `GdkDisplay`, Xlib `Window`/`XClientMessageEvent`.
- **Integration role:** Contract between X11 backend modules and async helper implementation.
- **Risks:** Bitfield layout (`is_mapped`, `has_wm_state`, `window_class`) can be compiler/ABI sensitive across boundaries.
- **Study notes:** Treat as backend-internal API; callers must own/free returned child arrays per function contract.

## `sources/desktop/gtk/gdk/x11/gdkcairocontext-x11.c`
- **Purpose:** X11 Cairo draw-context implementation for GDK surfaces.
- **Important symbols/config:** `GdkX11CairoContext`; `begin_frame` creates offscreen image surface; `end_frame` composites to Xlib surface with clip region.
- **Dependencies:** Cairo Xlib surfaces, GDK surface/display internals, color-state helpers.
- **Integration role:** Bridges GDK frame lifecycle to Cairo rendering on X11 drawables.
- **Risks:** Extra copy path (paint surface -> window surface) can be costly for large clip extents; correctness depends on scale/offset handling.
- **Study notes:** Key pattern is “draw into image surface with device offset, then blit clipped damage to window”.

## `sources/desktop/gtk/gdk/x11/gdkcairocontext-x11.h`
- **Purpose:** Type/struct definition for X11 Cairo context subclass.
- **Important symbols/config:** `GDK_TYPE_X11_CAIRO_CONTEXT`, instance fields `window_surface` and `paint_surface`, type getter.
- **Dependencies:** GObject type macros, Cairo surface type, private Cairo context base class.
- **Integration role:** Internal class definition consumed by backend/context creation code.
- **Risks:** Holds raw `cairo_surface_t*`; lifecycle must stay aligned with frame begin/end.
- **Study notes:** Minimal header; behavior is in `.c`.

## `sources/desktop/gtk/gdk/x11/gdkclipboard-x11.c`
- **Purpose:** X11 selection/clipboard backend (`GdkClipboard`) with async read/write/store.
- **Important symbols/config:** `GdkX11Clipboard` (`selection`, `xselection`, `timestamp`, `store_task`), `special_targets[]` mapping X targets↔MIME, `gdk_x11_clipboard_xevent()` event handler.
- **Dependencies:** X11 selection APIs, optional XFixes, GTask/GIO streams, GDK content formats/providers, X11 selection stream helpers.
- **Integration role:** Owns local selection, tracks remote owner changes, negotiates targets, converts text encodings, serves `SelectionRequest`, and talks to clipboard manager (`SAVE_TARGETS`).
- **Risks:** Timestamp ordering is critical (stale event handling); only one `store_task` slot implies non-reentrant store flow; protocol edge cases with remote owners/types.
- **Study notes:** Understand 3 paths separately: claim local, claim remote+fetch TARGETS, and async read fallback across candidate targets.

## `sources/desktop/gtk/gdk/x11/gdkclipboard-x11.h`
- **Purpose:** Declarations for X11 clipboard type and format-target conversion helpers.
- **Important symbols/config:** `gdk_x11_clipboard_new()`, `gdk_x11_clipboard_formats_to_targets()`, `gdk_x11_clipboard_formats_to_atoms()`.
- **Dependencies:** `GdkClipboard`, Xlib `Atom`.
- **Integration role:** Exposes backend constructor and reusable target conversion for selection code.
- **Risks:** Conversion helpers must stay consistent with `special_targets[]` semantics in `.c`.
- **Study notes:** Include-special flag affects protocol-only atoms like `TARGETS/TIMESTAMP/SAVE_TARGETS`.

## `sources/desktop/gtk/gdk/x11/gdkcursor-x11.c`
- **Purpose:** X11 cursor creation, caching, fallback mapping, and theme updates.
- **Important symbols/config:** cursor cache in `GDK_X11_DISPLAY(display)->cursors`; `_gdk_x11_display_get_xcursor_with_scale()`; CSS/traditional name map; optional Xcursor/XFixes paths.
- **Dependencies:** Xlib cursor APIs, Xcursor extension, XFixes, Cairo bitmap helper.
- **Integration role:** Converts `GdkCursor` (name/texture/fallback) into X cursor handles and keeps them in sync with theme changes.
- **Risks:** Feature-dependent behavior divergence when Xcursor/XFixes unavailable; cache invalidation/theme refresh correctness is delicate.
- **Study notes:** Resolution order is name -> texture -> generated texture-for-size -> fallback cursor chain.

## `sources/desktop/gtk/gdk/x11/gdkdevice-xi2-private.h`
- **Purpose:** Private XI2 device helpers not exposed publicly.
- **Important symbols/config:** `gdk_x11_device_xi2_query_state()`, device-type getter/setter.
- **Dependencies:** `gdkx11device-xi2.h`, `GdkDevice`, `GdkSurface`.
- **Integration role:** Shared internal interface between XI2 device and manager/event translation code.
- **Risks:** Private header coupling; API changes ripple across backend modules.
- **Study notes:** Small but central for internal layering.

## `sources/desktop/gtk/gdk/x11/gdkdevice-xi2.c`
- **Purpose:** XI2-backed `GdkDevice` implementation (state query, grabs, cursor binding, axis/scroll handling).
- **Important symbols/config:** `GdkX11DeviceXI2` fields (`device_id`, `scroll_valuators`, `last_axes`, `device_type`); `_gdk_x11_device_xi2_translate_event_mask()`; `_gdk_x11_device_xi2_translate_state()`.
- **Dependencies:** XInput2 (`XIQueryPointer`, `XIGrabDevice`, etc.), GDK grab tracking, X11 display/surface internals.
- **Integration role:** Per-device mechanics used by event translator and seat logic; supplies scroll delta interpretation and axis state caching.
- **Risks:** Untrusted-client fallbacks create temporary windows and are explicitly “not multidevice-safe”; `confine_to` is ignored (`FIXME`); scroll valuator state can desync on unusual event order.
- **Study notes:** Separate responsibilities: protocol calls (query/grab), event-mask mapping, and continuous-scroll valuator bookkeeping.

## `sources/desktop/gtk/gdk/x11/gdkdevicemanager-x11.c`
- **Purpose:** Entry point for creating X11 device manager and deprecated compatibility wrappers.
- **Important symbols/config:** `_gdk_x11_device_manager_new()`, `XIQueryVersion` probe (`2.4` target), `gdk_x11_device_manager_lookup()`, `gdk_x11_device_get_id()`.
- **Dependencies:** XInput extension probing, XI2 manager type.
- **Integration role:** Chooses XI2 backend at display init time.
- **Risks:** Hard failure via `g_error()` if XI2 unsupported.
- **Study notes:** Thin layer; real logic lives in XI2 manager/device files.

## `sources/desktop/gtk/gdk/x11/gdkdevicemanager-xi2.c`
- **Purpose:** XI2 device manager + `GdkEventTranslator` implementation for input event conversion and device topology tracking.
- **Important symbols/config:** `GdkX11DeviceManagerXI2` (`id_table`, `devices`, `opcode/major/minor`); device discovery/association (`add_device`, `relate_*`, seat helpers); event translation switch in `gdk_x11_device_manager_xi2_translate_event()`.
- **Dependencies:** XInput2 events/classes/properties, GDK seats/devices/tools/keymap/event constructors, X11 atoms/properties (including Wacom-specific ones).
- **Integration role:** Central X11 input pipeline: device lifecycle, seat composition, XI2 event subscription, and conversion into high-level `GdkEvent`s (key, pointer, scroll, touch, gestures, crossing, focus).
- **Risks:** Device classification is heuristic (names/properties) and may misclassify hardware; relies on driver-specific properties (`Wacom Serial IDs`, `Wacom Tool Type`); several protocol edge-case comments/FIXMEs indicate known limitations.
- **Study notes:** Best read in passes: (1) construction/device graph, (2) hierarchy/property change handling, (3) per-evtype translation and scaling/state rules.

