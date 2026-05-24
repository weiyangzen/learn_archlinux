# Research: sources/desktop/gtk/gdk/broadway/gdkdrawcontext-broadway.c

Source group: `group-010468-1137ea2c91b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/broadway/gdkdevice-broadway.c`
- **Purpose**: Broadway backend implementation of `GdkDevice` behavior (pointer/keyboard querying, grabs, surface hit-testing).
- **Important symbols/config**:
  - `G_DEFINE_TYPE (GdkBroadwayDevice, ..., GDK_TYPE_DEVICE)`
  - Class vfuncs: `set_surface_cursor`, `grab`, `ungrab`, `surface_at_position`
  - `gdk_broadway_device_query_state()` converts root coords to surface-local coords.
  - Grab cleanup helpers: `_gdk_broadway_surface_grab_check_unmap()`, `_gdk_broadway_surface_grab_check_destroy()`.
  - `TIME_IS_LATER` macro for timestamp wrap-safe comparison.
- **Dependencies**:
  - `GdkBroadwayDisplay` and server calls (`_gdk_broadway_server_query_mouse`, `_grab_pointer`, `_ungrab_pointer`)
  - Display grab tracking (`_gdk_display_get_last_device_grab`, `_gdk_display_end_device_grab`)
  - Surface-ID mapping via `display->id_ht`.
- **Integration role**: Bridges GDK input abstractions to Broadway server pointer state/grab protocol; used by surface device-state queries and event handling flow.
- **Risks**:
  - `set_surface_cursor()` is empty (cursor updates likely handled elsewhere; easy to misread as missing feature).
  - Keyboard grab/ungrab paths are effectively no-op/success, so behavior differs from native backends.
  - Timestamp/serial logic is subtle; regressions can create stuck grabs.
- **Study notes**: Read alongside `gdkeventsource.c` (grab notify events) and `gdksurface-broadway.c` (grab checks on hide/destroy).

---

### `sources/desktop/gtk/gdk/broadway/gdkdevice-broadway.h`
- **Purpose**: Private type declaration/API for `GdkBroadwayDevice`.
- **Important symbols/config**:
  - Type macros (`GDK_TYPE_BROADWAY_DEVICE`, casts/checks).
  - `struct _GdkBroadwayDevice` inherits `GdkDevice` with no extra fields.
  - Exposes `gdk_broadway_device_query_state()`.
- **Dependencies**: `gdkdeviceprivate.h`; consumed by Broadway surface/display code.
- **Integration role**: Defines backend device type used during display/seat creation.
- **Risks**: Minimal; API surface small and mostly internal.
- **Study notes**: Useful anchor when tracing where Broadway-specific input state is queried.

---

### `sources/desktop/gtk/gdk/broadway/gdkdisplay-broadway.c`
- **Purpose**: Core Broadway `GdkDisplay` implementation (lifecycle, device/seat setup, monitor model, server connection, flush/sync, texture upload helpers).
- **Important symbols/config**:
  - `_gdk_broadway_display_open()` builds logical/physical devices, default seat, event source, and server connection.
  - `gdk_broadway_display_class_init()` wires backend types (`toplevel_type`, `popup_type`, `cairo_context_type`) and display vfuncs.
  - Monitor/scaling: `_gdk_broadway_display_size_changed()`, `set/get_surface_scale()`, `fixed_scale`.
  - Texture cache hook: `gdk_broadway_display_ensure_texture()` stores per-texture `broadway-data`.
  - Idle flush scheduling: `gdk_broadway_display_flush_in_idle()`.
  - Deprecated keyboard visibility APIs; deprecation note: Broadway removed in GTK 5.
- **Dependencies**:
  - Broadway server API (`_gdk_broadway_server_*`, `gdk_broadway_server_upload_texture`)
  - Event source (`_gdk_broadway_event_source_new`)
  - Seat/device private APIs and monitor object.
- **Integration role**: Central backend coordinator; all Broadway surface/device/event paths depend on this display object state.
- **Risks**:
  - `id_ht` lifecycle is critical for event routing; stale mappings break input delivery.
  - Fixed scale overrides resize-driven scale changes; behavior can surprise callers.
  - Idle flush scheduling could hide timing bugs if callers assume immediate flush.
- **Study notes**: Pair with `gdkdisplay-broadway.h` for owned fields and with `gdksurface-broadway.c` for `toplevels`/scale usage.

---

### `sources/desktop/gtk/gdk/broadway/gdkdisplay-broadway.h`
- **Purpose**: Internal state layout for `GdkBroadwayDisplay`.
- **Important symbols/config**:
  - Stores: `id_ht`, `toplevels`, five device pointers, `event_source`, `keymap`, `server`, monitor/scaling fields, `idle_flush_id`.
- **Dependencies**: Private display/key/monitor/server headers.
- **Integration role**: Shared state contract across Broadway backend modules.
- **Risks**:
  - Many cross-file direct field accesses; refactors require broad coordination.
  - `move_resize_data` and caches are opaque pointers/tables with manual lifecycle.
- **Study notes**: This header is the quickest map of backend-wide mutable state.

---

### `sources/desktop/gtk/gdk/broadway/gdkdnd-broadway.c`
- **Purpose**: Minimal Broadway drag-and-drop context type and drag-begin entrypoint.
- **Important symbols/config**:
  - `GdkBroadwayDrag` subclass of `GdkDrag`.
  - Global `contexts` list tracks active drag contexts.
  - `_gdk_broadway_surface_drag_begin()` creates a new drag object with `device` + `content`.
- **Dependencies**: `gdkdragprivate.h`, Broadway surface type checks.
- **Integration role**: Provides backend hook for `GdkSurfaceClass::drag_begin`.
- **Risks**:
  - Very thin implementation; likely relies heavily on generic drag infrastructure.
  - Global context list is simplistic; potential maintenance hazard if extended.
- **Study notes**: Check other backends for full DnD behavior to understand what Broadway omits.

---

### `sources/desktop/gtk/gdk/broadway/gdkdrawcontext-broadway.c`
- **Purpose**: Broadway `GdkDrawContext` implementation for frame begin/end and node submission.
- **Important symbols/config**:
  - `begin_frame`: marks full-surface region dirty, allocates `nodes` and `node_textures`, forces SRGB/depth.
  - `end_frame`: sends render node data via `gdk_broadway_surface_set_nodes()` and releases local refs.
  - Factory: `gdk_broadway_draw_context_context(surface)`.
- **Dependencies**:
  - `GdkDrawContext` private API
  - Broadway surface node transport (`gdk_broadway_surface_set_nodes`)
- **Integration role**: Rendering handoff point from GDK draw pipeline to Broadway server node stream.
- **Risks**:
  - Assumes full-surface repaint each frame in this path; potential performance cost.
  - Assertions require strict begin/end pairing.
- **Study notes**: Follow into `gdksurface-broadway.c::gdk_broadway_surface_set_nodes()` for server submission.

---

### `sources/desktop/gtk/gdk/broadway/gdkdrawcontext-broadway.h`
- **Purpose**: Type declaration and per-instance storage for Broadway draw context.
- **Important symbols/config**:
  - Fields: `GPtrArray *node_textures`, `GArray *nodes`.
  - Public constructor-style helper: `gdk_broadway_draw_context_context()`.
- **Dependencies**: `gdkdrawcontextprivate.h`.
- **Integration role**: Exposes the object layout used by rendering callbacks.
- **Risks**: Mismanaging ownership of arrays would leak/UAF; current lifecycle is in `.c`.
- **Study notes**: Small but important for understanding node/texture ownership boundaries.

---

### `sources/desktop/gtk/gdk/broadway/gdkeventsource.c`
- **Purpose**: Event source and Broadway input translation layer from protocol messages to `GdkEvent`s.
- **Important symbols/config**:
  - `GdkEventSource` (`GSource` subclass with display pointer).
  - Source funcs: `prepare/check/dispatch/finalize`.
  - `_gdk_broadway_events_got_input()` big switch over Broadway event types (enter/leave/motion/button/scroll/touch/key/grab/configure/focus/etc).
  - Focus synthesis helper `handle_focus_change()`.
  - `_gdk_broadway_display_queue_events()` currently empty.
- **Dependencies**:
  - Event queue internals (`_gdk_event_queue_append`, `_gdk_windowing_got_event`, `_gdk_event_emit`)
  - Broadway display `id_ht`, core devices, moveresize hooks
  - Surface/layout hooks (`gdk_surface_request_layout`, roundtrip/configure helpers)
- **Integration role**: Core inbound input path; converts raw Broadway protocol into GDK semantics and drives grab/configure/focus state.
- **Risks**:
  - Unknown event types only log; protocol drift can silently degrade UX.
  - Empty `queue_events` may be intentional but easy regression point if polling model changes.
  - Heavy reliance on valid `id_ht` mappings.
- **Study notes**: This is the primary place to debug “input works/doesn’t work” in Broadway.

---

### `sources/desktop/gtk/gdk/broadway/gdkeventsourceprivate.h`
- **Purpose**: Private declaration for Broadway event source constructor.
- **Important symbols/config**: `_gdk_broadway_event_source_new (GdkDisplay*)`.
- **Dependencies**: `gdkprivate-broadway.h`.
- **Integration role**: Used by display initialization to attach GSource.
- **Risks**: None beyond normal internal API coupling.
- **Study notes**: Read with `gdk_event_init()` in display implementation.

---

### `sources/desktop/gtk/gdk/broadway/gdkglobals-broadway.c`
- **Purpose**: Placeholder/global compilation unit for Broadway backend.
- **Important symbols/config**: No runtime symbols shown in excerpt.
- **Dependencies**: Includes `gdkprivate-broadway.h`.
- **Integration role**: Likely retained for historical backend parity/build structure.
- **Risks**: Dead/empty unit can confuse coverage expectations.
- **Study notes**: Low-priority file unless linked symbols appear elsewhere.

---

### `sources/desktop/gtk/gdk/broadway/gdkkeys-broadway.c`
- **Purpose**: Broadway `GdkKeymap` backend implementation (minimal translation model).
- **Important symbols/config**:
  - `GdkBroadwayKeymap` subtype and `_gdk_broadway_display_get_keymap()`.
  - Keymap vfuncs mostly stub/simple:
    - Direction neutral, bidi/caps/num/scroll lock all `FALSE`.
    - Keyval/keycode mappings are essentially identity (`hardware_keycode` as `keyval`).
    - `translate_keyboard_state` returns keycode directly.
- **Dependencies**: `gdkkeysprivate.h`, display backend state (`display->keymap`).
- **Integration role**: Satisfies keymap API contract for Broadway while delegating complex layout logic away.
- **Risks**:
  - Simplified mapping may not reflect real keyboard layout/modifier semantics.
  - Could affect shortcuts/i18n keyboard behavior.
- **Study notes**: Important when diagnosing key interpretation differences vs X11/Wayland backends.

---

### `sources/desktop/gtk/gdk/broadway/gdkmonitor-broadway.c`
- **Purpose**: Bare `GdkMonitor` subclass for Broadway.
- **Important symbols/config**: `G_DEFINE_TYPE (GdkBroadwayMonitor, ..., GDK_TYPE_MONITOR)`; empty init/class_init.
- **Dependencies**: Monitor private/public types.
- **Integration role**: Concrete monitor type instantiated by display.
- **Risks**: Behavior entirely driven by base class + external setters; little backend-specific policy here.
- **Study notes**: Real monitor attributes are set in `gdkdisplay-broadway.c`.

---

### `sources/desktop/gtk/gdk/broadway/gdkmonitor-broadway.h`
- **Purpose**: Struct declarations for Broadway monitor type.
- **Important symbols/config**: `_GdkBroadwayMonitor` and class structs inherit base monitor/class.
- **Dependencies**: `gdkmonitorprivate.h`, `gdkbroadwaymonitor.h`.
- **Integration role**: Type plumbing for monitor object creation and casting.
- **Risks**: None notable.
- **Study notes**: Minimal; most behavior is external.

---

### `sources/desktop/gtk/gdk/broadway/gdkprivate-broadway.h`
- **Purpose**: Central private backend interface header (cross-module function declarations).
- **Important symbols/config**:
  - Declares display open/queue/keymap, event intake, surface move/resize and roundtrip, grab checks, moveresize handlers, draw-node/textures, cursor hooks, drag begin.
- **Dependencies**: Pulls core Broadway surface/display/draw-context headers plus public surface type.
- **Integration role**: Backend “internal API surface” binding nearly all Broadway modules.
- **Risks**:
  - High coupling; signature changes ripple widely.
  - Mixed responsibility (display/input/render/cursor) increases maintenance complexity.
- **Study notes**: Use as an index when tracing call graphs across Broadway files.

---

### `sources/desktop/gtk/gdk/broadway/gdksurface-broadway.c`
- **Purpose**: Main Broadway `GdkSurface` backend implementation (creation, mapping, geometry/state, move/resize, frameclock sync, popup/toplevel/drag-surface interfaces, interactive move/resize emulation).
- **Important symbols/config**:
  - Base type: `GdkBroadwaySurface`; subtype interfaces:
    - `GdkBroadwayPopup` implements `GdkPopup`
    - `GdkBroadwayToplevel` implements `GdkToplevel`
    - `GdkBroadwayDragSurface` implements `GdkDragSurface`
  - Surface lifecycle:
    - `constructed`: allocates backend surface ID, inserts into `display->id_ht`, connects frame clock.
    - `destroy/finalize/hide`: cleanup grabs, nodes, mappings, server-side surface.
  - Rendering sync:
    - `on_frame_clock_after_paint()` sends roundtrip + flush, freezes updates.
    - `_gdk_broadway_roundtrip_notify()` thaws updates and marks frame timings complete.
  - Geometry/layout:
    - `compute_toplevel_size()`, geometry hints, maximize/unmaximize, popup layout helper.
    - `gdk_broadway_surface_move_resize_internal()` updates root coords and server.
  - Interactive move/resize:
    - `MoveResizeData`, `_gdk_broadway_moveresize_handle_event()`, configure lookahead/pending-event logic.
- **Dependencies**:
  - Broadway server protocol methods (`_gdk_broadway_server_*`)
  - Display state (`id_ht`, `toplevels`, monitor, scale)
  - Eventsource/moveresize hooks and seat/device grabbing APIs
  - Frame clock internals and profiler hooks
- **Integration role**: Largest backend module; connects rendering, input-driven window operations, and protocol-level surface management.
- **Risks**:
  - Complex async sequencing (`resize_count`, pending events, roundtrips) can cause stuck resize or visual stalls.
  - Multiple no-op stubs (`set_title`, `set_startup_id`, `set_input_region`, minimize paths) indicate feature gaps.
  - Typo’d field name `resizible` is entrenched and easy to mishandle in refactors.
  - Manual list/ID hash maintenance must stay consistent with object lifecycle.
- **Study notes**:
  - Start with `constructed/destroy` path, then frameclock callbacks, then moveresize state machine.
  - Cross-read with `gdkeventsource.c` for how incoming events feed moveresize/configure completion.

---

### `sources/desktop/gtk/gdk/broadway/gdksurface-broadway.h`
- **Purpose**: Internal Broadway surface type definitions and per-surface backend state.
- **Important symbols/config**:
  - Declares backend surface types and GType getters for toplevel/popup/drag-surface.
  - `struct _GdkBroadwaySurface` stores server `id`, visibility/maximize/transient/modal flags, frame counter, geometry hints, node buffers, root coordinates, shadow extents, resize bookkeeping.
- **Dependencies**: `gdksurfaceprivate.h`, `gdkbroadwaysurface.h`.
- **Integration role**: Shared state model used heavily by `gdksurface-broadway.c` and related modules.
- **Risks**: Large mutable struct with many invariants; easier to introduce lifecycle bugs.
- **Study notes**: Good checklist of backend concerns per surface instance.

---

### `sources/desktop/gtk/gdk/broadway/gen-c-array.py`
- **Purpose**: Build helper converting text assets into C byte arrays.
- **Important symbols/config**:
  - CLI args: `--array-name`, `--output`, positional `input`.
  - Writes `static const char <name>[] = { ...hex bytes... };`.
  - `replace_if_changed()` avoids touching output when content unchanged (prevents unnecessary rebuilds).
- **Dependencies**: Python stdlib (`argparse`, `filecmp`, `os`, `sys`).
- **Integration role**: Used by Meson custom targets to generate embedded `clienthtml.h` and `broadwayjs.h`.
- **Risks**:
  - Encodes input as raw byte values of Python `str` chars; assumes text decoding of input file is valid.
  - No explicit trailing `0x00` terminator; consumers must know array semantics.
- **Study notes**: Useful pattern for reproducible generated headers with stable timestamps/content.

---

### `sources/desktop/gtk/gdk/broadway/meson.build`
- **Purpose**: Broadway backend build definition (library + `gtk4-broadwayd` executable + generated headers).
- **Important symbols/config**:
  - `gdk_broadway_sources` list and `gdk_broadway_public_headers`.
  - `custom_target` rules generating `clienthtml.h` / `broadwayjs.h` via `gen-c-array.py`.
  - `static_library('gdk-broadway', ...)` with `-DGTK_COMPILATION` and `G_LOG_DOMAIN="Gdk"`.
  - Builds `gtk4-broadwayd` and links platform-specific socket/shm libs (`ws2_32` on Win32 else `shmlib`).
- **Dependencies**: Meson targets/variables from broader GTK build (`gdk_deps`, `gdk_gen_headers`, `confinc`, `gdkinc`).
- **Integration role**: Declares how Broadway backend and daemon are compiled, generated assets included, and headers installed.
- **Risks**:
  - Generated asset path/tooling is build-critical; script failures break backend/daemon builds.
  - Backend is deprecated, so build maintenance may lag other backends.
- **Study notes**: Entry point for understanding what files are part of Broadway backend deliverables and install surface.

