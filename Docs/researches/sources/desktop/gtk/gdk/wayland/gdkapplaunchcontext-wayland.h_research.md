# Research: sources/desktop/gtk/gdk/wayland/gdkapplaunchcontext-wayland.h

Source group: `group-010475-4ef43f712fcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkapplaunchcontext-wayland.c`
- **Purpose:** Wayland `GdkAppLaunchContext` backend that produces startup activation IDs/tokens for app launch focus transfer.
- **Important symbols/config:** `gdk_wayland_app_launch_context_get_startup_notify_id()`, `peek_launcher_toplevel()`, `xdg_activation_v1` path, gtk-shell fallback (`GTK_SHELL1_NOTIFY_LAUNCH_SINCE_VERSION`).
- **Dependencies:** `GdkWaylandDisplay`, `GdkWaylandSeat`, Wayland `xdg_activation_v1`, `gtk_shell1`, GIO launch context APIs.
- **Integration role:** Wired via `GAppLaunchContextClass.get_startup_notify_id`; created by `gdk_wayland_display_get_app_launch_context()`.
- **Risks:** Blocking loop waits until token callback arrives; compositor/protocol issues could stall launch path.
- **Study notes:** Compare behavior with X11 startup notification and verify serial source (`_gdk_wayland_seat_get_last_implicit_grab_serial`) semantics.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkapplaunchcontext-wayland.h`
- **Purpose:** Declares Wayland app-launch-context factory.
- **Important symbols/config:** `gdk_wayland_display_get_app_launch_context(GdkDisplay*)`.
- **Dependencies:** Public `gdkapplaunchcontext.h`, `gdkdisplay.h`.
- **Integration role:** Called from display backend vfunc setup.
- **Risks:** Minimal; thin declaration surface.
- **Study notes:** Track API exposure level (internal vs exported in build system).

### FILE: `sources/desktop/gtk/gdk/wayland/gdkcairocontext-wayland.c`
- **Purpose:** Wayland Cairo draw context implementation with SHM buffer lifecycle and damage-region tracking.
- **Important symbols/config:** `GdkWaylandCairoContext`, surface user-data keys, `begin_frame/end_frame`, `wl_buffer_listener` release caching.
- **Dependencies:** Wayland SHM helpers, `gdksurface-wayland-private`, Cairo regions, GDK draw-context pipeline.
- **Integration role:** Provides software rendering path for Wayland surfaces (`display_class->cairo_context_type`).
- **Risks:** Buffer lifecycle is delicate (compositor-held refs + cached surface reuse); mistakes can leak or double-destroy.
- **Study notes:** Follow region propagation across `self->surfaces` and resize invalidation behavior.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkcairocontext-wayland.h`
- **Purpose:** Type definition/macros and struct layout for Wayland Cairo context.
- **Important symbols/config:** `GDK_TYPE_WAYLAND_CAIRO_CONTEXT`, struct fields `surfaces`, `cached_surface`, `paint_surface`.
- **Dependencies:** `gdkcairocontextprivate.h`, GLib type system.
- **Integration role:** Shared contract for `.c` implementation and display backend registration.
- **Risks:** Private struct fields are mutation-sensitive across backend code.
- **Study notes:** Confirm no external modules rely on field ordering.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkclipboard-wayland.c`
- **Purpose:** Wayland clipboard backend implementing offer/source ownership, async read/write over pipe FDs.
- **Important symbols/config:** `GdkWaylandClipboard`, `gdk_wayland_clipboard_claim()`, `read_async/read_finish`, `wl_data_source_listener`.
- **Dependencies:** Wayland data-device protocol, GIO unix streams, `gdkcontentformats`, seat/device helpers.
- **Integration role:** Seat-level clipboard object; bridges GDK clipboard API to Wayland selection primitives.
- **Risks:** FD/async error paths must always close and unwind correctly; race between local source and remote offer state.
- **Study notes:** Trace self-offer suppression logic in `gdk_wayland_clipboard_claim_remote()`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkclipboard-wayland.h`
- **Purpose:** Wayland clipboard type and constructor/private claim API declarations.
- **Important symbols/config:** `GDK_TYPE_WAYLAND_CLIPBOARD`, `gdk_wayland_clipboard_new()`, `gdk_wayland_clipboard_claim_remote()`.
- **Dependencies:** `gdkclipboard.h`, `wayland-client.h`.
- **Integration role:** Used by seat/data-device handling code.
- **Risks:** Private API misuse could desync offer/source lifecycle.
- **Study notes:** Map call sites that pass `wl_data_offer*`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkcursor-wayland.c`
- **Purpose:** Resolves `GdkCursor` to Wayland `wl_buffer` plus hotspot/scale metadata.
- **Important symbols/config:** static cursor texture table, `get_cursor_texture()`, `_gdk_wayland_cursor_get_buffer()` fallback recursion.
- **Dependencies:** GResource cursor assets, `gdkshm` texture-to-buffer path, `GdkWaylandDisplay` cursor theme size.
- **Integration role:** Core cursor-image provider for device cursor updates.
- **Risks:** Recursive fallback relies on non-cyclic fallback chain; resource-name mismatch yields missing cursor.
- **Study notes:** Validate hotspot defaults vs CSS cursor names and compositor expectations.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkcursor-wayland.h`
- **Purpose:** Declares internal cursor-to-buffer conversion function.
- **Important symbols/config:** `_gdk_wayland_cursor_get_buffer(...)`.
- **Dependencies:** `gdkdisplay-wayland.h`, `gdkcursor.h`.
- **Integration role:** Called by device cursor update logic.
- **Risks:** ABI drift if parameter contract changes.
- **Study notes:** Keep aligned with cursor-shape protocol fallback behavior.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdevice-wayland-private.h`
- **Purpose:** Private data model for Wayland devices/seats/pointer/touch/tablet/pad state.
- **Important symbols/config:** structs `GdkWaylandSeat`, `GdkWaylandPointerData`, `GdkWaylandTablet*`; helper prototypes (focus, selection, cursor update, grab crossing).
- **Dependencies:** Wayland protocol structs, GDK private device/key APIs, xkbcommon.
- **Integration role:** Central shared state contract across seat/device/clipboard/dnd/tablet modules.
- **Risks:** High coupling; field changes ripple widely and can break event semantics.
- **Study notes:** Build a field ownership map (which module mutates which struct members).

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdevice-wayland.c`
- **Purpose:** Implements Wayland `GdkDevice` behavior: cursor updates, grabs/ungrabs, focus/query state, touch emulation, protocol object getters.
- **Important symbols/config:** `gdk_wayland_device_update_surface_cursor()`, shape-map table, grab crossing emitters, selection setter.
- **Dependencies:** cursor backend, seat helpers, surface private API, xkb keymap access, cursor-shape protocol.
- **Integration role:** Input core; translates GDK device actions into Wayland pointer/keyboard/tablet protocol calls.
- **Risks:** Cursor path branches on protocol versions and offset semantics; subtle regressions possible with fractional scale/tablet tool state.
- **Study notes:** Duplicate `"all-scroll"` in `shape_map`; verify intentional. Review crossing emission argument order for grabs.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdevicepad-wayland.c`
- **Purpose:** Tablet-pad `GdkDevicePad` interface implementation and feedback-label support.
- **Important symbols/config:** interface vfuncs (`get_n_groups`, `get_feature_group`, etc.), `gdk_wayland_device_pad_set_feedback()`.
- **Dependencies:** tablet-v2 protocol, seat pad lookup APIs.
- **Integration role:** Exposes compositor-reported pad topology/modes into GDK pad abstraction.
- **Risks:** Index-based lookup can return `-1`/NULL; callers must handle invalid group/feature ids.
- **Study notes:** Check behavior when assertions disabled (`G_DISABLE_ASSERT`) vs enabled.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdisplay-wayland.c`
- **Purpose:** Main Wayland `GdkDisplay` implementation: connection setup, global registry binding, protocol capability management, lifecycle, display vfuncs.
- **Important symbols/config:** protocol version constants, `init_skip_protocols()`, registry handlers, `_gdk_wayland_display_open()`, async roundtrip queue.
- **Dependencies:** Broad set of Wayland protocols (xdg-shell, dmabuf, activation, cursor-shape, session mgmt, etc.), monitor/seat/surface subsystems.
- **Integration role:** Root object coordinating all Wayland backend subsystems.
- **Risks:** Global-remove path notes leak (`FIXME`); complex init ordering via postponed closures; protocol-version mismatches can degrade features.
- **Study notes:** There is a duplicated `#define XDG_OUTPUT_VERSION 3`; harmless but noisy. Audit `get_monitor_at_surface()` ref/unref pattern.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdisplay-wayland.h`
- **Purpose:** Private display struct + protocol member declarations and Wayland display-private APIs.
- **Important symbols/config:** `_GdkWaylandDisplay` fields for all bound globals, session/cursor/monitor/event-source state.
- **Dependencies:** many generated protocol headers, GDK display internals, dmabuf private types.
- **Integration role:** Shared internal contract for virtually all Wayland backend modules.
- **Risks:** Struct growth/coupling increases maintenance cost and invalid access risk.
- **Study notes:** Keep protocol-pointer lifetime aligned with dispose order in `.c`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdmabuf-wayland-private.h`
- **Purpose:** Internal types and APIs for dmabuf feedback parsing/storage.
- **Important symbols/config:** `DmabufFormat`, `DmabufTranche`, `DmabufFormats`, `DmabufFormatsInfo`, constructor/free API.
- **Dependencies:** `gdkdmabufformats` API, Wayland linux-dmabuf feedback object.
- **Integration role:** Transport layer for compositor-advertised dmabuf capabilities.
- **Risks:** Memory-mapped table lifetime and tranche ownership must stay consistent.
- **Study notes:** Confirm `dev_t` handling portability assumptions.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdmabuf-wayland.c`
- **Purpose:** Parses `zwp_linux_dmabuf_feedback_v1` events into GDK dmabuf format sets and logs capability tables.
- **Important symbols/config:** feedback listener callbacks, tranche builder logic, `dmabuf_formats_info_new/free`.
- **Dependencies:** mmap/munmap, dmabuf protocol, `GdkDmabufFormatsBuilder`.
- **Integration role:** Enables backend decisions about dmabuf usage and scanout-friendly formats.
- **Risks:** `linux_dmabuf_format_table()` calls `munmap(info->dmabuf_formats, ...)` instead of unmapping `dmabuf_format_table` (looks like a serious bug/UAF/crash risk).
- **Study notes:** Verify all callback ordering assumptions from protocol spec (main_device/tranche events/done).

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdrag-wayland.c`
- **Purpose:** Wayland drag source implementation (`GdkDrag`) including data source offers, drag surface, cursor/hotspot management.
- **Important symbols/config:** `GdkWaylandDrag`, `gdk_wayland_drag_create_data_source()`, `_gdk_wayland_surface_drag_begin()`, local DND MIME offer.
- **Dependencies:** data-device protocol, seat/device APIs, drag-surface backend, GIO async stream writes.
- **Integration role:** Source side of DND pipeline; pairs with `gdkdrop-wayland.c`.
- **Risks:** Cursor behavior diverges by protocol version (`set_drag_cursor` support); lifetime of `dnd_surface` after finalize requires care.
- **Study notes:** Track global `drags` list usage in other files for leak/debug implications.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdragsurface-wayland.c`
- **Purpose:** Specialized Wayland surface class for drag icons/previews with drag-surface interface.
- **Important symbols/config:** `gdk_wayland_drag_surface_present()`, `compute_size`, idle frame clock setup in `constructed`.
- **Dependencies:** `GdkWaylandSurface` internals, `GdkDragSurface` interface, layout/scale helpers.
- **Integration role:** Visual carrier for drag feedback surface passed to `wl_data_device_start_drag()`.
- **Risks:** Mapping/layout timing issues can cause visual glitches if size negotiation is stale.
- **Study notes:** Evaluate when `surface_geometry_dirty` toggles relative to compositor configure events.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdragsurface-wayland.h`
- **Purpose:** Declares drag-surface GType.
- **Important symbols/config:** `GDK_TYPE_WAYLAND_DRAG_SURFACE`, `gdk_wayland_drag_surface_get_type()`.
- **Dependencies:** GLib object system.
- **Integration role:** Enables construction from drag source code.
- **Risks:** Minimal declaration-only surface.
- **Study notes:** None beyond standard GType wiring.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdrop-wayland.c`
- **Purpose:** Wayland drop target implementation (`GdkDrop`) handling action negotiation, acceptance, data reads, and finish protocol.
- **Important symbols/config:** `GdkWaylandDrop`, `status/finish/read_async`, `gdk_wayland_drop_update_actions()`.
- **Dependencies:** Wayland `wl_data_offer`, GDK DND API, GIO Unix streams.
- **Integration role:** Target side of DND pipeline; interoperates with local and remote drags.
- **Risks:** Action negotiation differs by protocol version; wrong accept/finish ordering can break compositor behavior.
- **Study notes:** Local-drag fast path uses `GDK_WAYLAND_LOCAL_DND_MIME_TYPE`; verify strip/restore logic with `gdkdrop-wayland.h`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkdrop-wayland.h`
- **Purpose:** Declares Wayland drop APIs and local-DND magic MIME constant.
- **Important symbols/config:** `GDK_WAYLAND_LOCAL_DND_MIME_TYPE`, constructors/setters.
- **Dependencies:** device/drag/drop/content format headers, Wayland client header.
- **Integration role:** Shared contract for seat/dnd event handlers and drop object updates.
- **Risks:** MIME constant is protocol glue; accidental change breaks local fast path.
- **Study notes:** Ensure this MIME type is never exposed to app-facing external drops.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkeventsource.c`
- **Purpose:** Integrates Wayland event dispatch with GLib main loop via two GSources (event source + poll/read source).
- **Important symbols/config:** `gdk_wayland_display_install_gsources()`, prepare/read/cancel logic, `_gdk_wayland_display_queue_events()`.
- **Dependencies:** Wayland display read API, GDK event queue internals, GLib polling.
- **Integration role:** Core event pump for all Wayland backend runtime behavior.
- **Risks:** Read/cancel balancing is critical; errors `_exit(1)` immediately on compositor disconnect/read failure.
- **Study notes:** Understand why poll source priority is `G_MININT` (must run first post-poll).

### FILE: `sources/desktop/gtk/gdk/wayland/gdkeventsourceprivate.h`
- **Purpose:** Private declarations for Wayland event source install/uninstall and queue helpers.
- **Important symbols/config:** `_gdk_wayland_display_deliver_event`, `gdk_wayland_display_install_gsources`.
- **Dependencies:** `gdkdisplay-wayland.h`, GLib.
- **Integration role:** Internal API bridge between display, seat, and event code.
- **Risks:** Minimal; interface stability needed across backend files.
- **Study notes:** Track all callers of `_deliver_event` to follow synthetic event paths.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkfractionalscale-private.h`
- **Purpose:** Tiny utility type for fixed-point fractional scale math (factor 120).
- **Important symbols/config:** `GDK_FRACTIONAL_SCALE_FACTOR`, converters to int/double, scale/equal helpers.
- **Dependencies:** GLib/basic C.
- **Integration role:** Shared across cursor/surface sizing and protocol fractional-scale handling.
- **Risks:** Rounding behavior (`ceil` in `to_int`, midpoint rounding in `scale`) can affect pixel-perfect alignment.
- **Study notes:** Validate scale arithmetic consistency with viewport destination calculations.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkglcontext-wayland.c`
- **Purpose:** Wayland/EGL-backed `GdkGLContext` implementation with wl_egl_window lifecycle and frame commit hooks.
- **Important symbols/config:** `GdkWaylandGLContext`, `surface_attach/detach/resized`, `end_frame` buffer offset + `eglSwapInterval(0)`.
- **Dependencies:** EGL via epoxy, `wl_egl_window`, Wayland surface private APIs.
- **Integration role:** Hardware-accelerated rendering path for Wayland display backend.
- **Risks:** Offset handling + resize timing can produce visual artifacts if surface state desyncs.
- **Study notes:** Compare swap interval policy with other backends; check implicit vs explicit frame scheduling.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkglcontext-wayland.h`
- **Purpose:** Declares Wayland GL init entrypoint.
- **Important symbols/config:** `gdk_wayland_display_init_gl()`.
- **Dependencies:** `gdkglcontextprivate.h`.
- **Integration role:** Registered in display class (`display_class->init_gl`).
- **Risks:** Minimal header-only.
- **Study notes:** Confirm caller handles NULL/error when EGL init unavailable.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkkeymap-wayland.c`
- **Purpose:** Wayland `GdkKeymap` backend using xkbcommon for key translation, modifier state, layout metadata, bidi direction.
- **Important symbols/config:** `_gdk_wayland_keymap_update_from_fd()`, modifier mapping helpers, `translate_keyboard_state`, direction computation.
- **Dependencies:** xkbcommon, mmap keymap fd ingestion, GDK keymap API.
- **Integration role:** Keyboard semantics for input event translation and exposed keymap queries.
- **Risks:** Heavy iteration for direction/update paths; malformed compositor keymap handled but fallback behavior must remain safe.
- **Study notes:** Review Alt/Meta/Super mapping policy comments; ensure compatibility with GTK accelerator expectations.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkkeymap-wayland.h`
- **Purpose:** Private keymap backend API declarations.
- **Important symbols/config:** new/update/get-xkb-state/get-xkb-keymap/key-is-modifier/modifier-conversion functions.
- **Dependencies:** `gdkkeysprivate.h`, GLib.
- **Integration role:** Used by seat/device/display code.
- **Risks:** Internal API contract drift can break keyboard pipeline.
- **Study notes:** Check thread assumptions around xkb state access.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkmonitor-wayland.c`
- **Purpose:** Wayland monitor/output backend handling `wl_output` and optional `xdg_output` events; updates geometry/scale/metadata.
- **Important symbols/config:** output listeners, `apply_monitor_change()`, add/remove output functions.
- **Dependencies:** Wayland output/xdg-output protocols, `GListStore` monitor model.
- **Integration role:** Feeds display monitor list and scale/geometry data used by surfaces and rendering.
- **Risks:** In `gdk_wayland_display_get_monitor()`, object is unreffed before pointer comparison/return, which looks like a refcount bug (potential UAF).
- **Study notes:** Verify monitor lifetime/ref handling across all list-model iterations.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkmonitor-wayland.h`
- **Purpose:** Private monitor struct and display-monitor helper declarations.
- **Important symbols/config:** `_GdkWaylandMonitor` fields (`output_geometry`, `logical_geometry`, `xdg_output`), add/remove/get helpers.
- **Dependencies:** `gdkwaylandmonitor.h`, `gdkmonitorprivate.h`.
- **Integration role:** Shared internal schema for monitor module and display backend.
- **Risks:** Struct field semantics are protocol-callback dependent; misuse can desync reported geometry.
- **Study notes:** Match raw-output vs logical-geometry usage sites to avoid mixing coordinate spaces.



