# Research: sources/desktop/gtk/gdk/wayland/gdksubsurface-wayland-private.h

Source group: `group-010476-3d1d21454b15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkpopup-wayland.c`
- **Purpose:** Implements Wayland backend of `GdkPopup` on top of `xdg_popup` (and legacy `zxdg_popup_v6`), including map/present/reposition/hide lifecycle and anchor/gravity handling.
- **Important symbols/configuration:** `GdkWaylandPopup` state machine (`POPUP_STATE_*`), `layout`, pending configure fields, reposition tokens, grab seat tracking; gravity conversion helpers (`rect_anchor_to_anchor*`, `surface_anchor_to_gravity*`); `create_dynamic_positioner()` with flip/slide/resize constraint bits and protocol-version gated features (`reactive`, parent configure ack).
- **Dependencies:** Wayland xdg-shell + xdg-shell-v6 protocol objects/listeners, `GdkWaylandSurface`, `GdkWaylandDisplay`, `GdkPopupLayout`, seat serial helpers (`_gdk_wayland_seat_get_last_implicit_grab_serial`).
- **Integration role:** Bridges GTK popup API (`GdkPopupInterface`) to compositor popup protocol; coordinates with toplevel freeze/thaw and display popup tracking lists (`current_popups`, `current_grabbing_popups`).
- **Risks:** Complex async state transitions can stall if expected configure/reposition ordering is broken; fallback remap path for unsupported `xdg_popup.reposition` may cause visual churn; synchronous dispatch loop in `present_popup` can block if compositor misbehaves.
- **Study notes:** Follow flow `gdk_wayland_popup_present()` → map/reposition → configure/frame listeners → `update_popup_layout_state()` to understand final anchor values exposed by `get_surface_anchor/get_rect_anchor`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkprimary-wayland.c`
- **Purpose:** Wayland primary-selection clipboard backend (`PRIMARY` selection) as a `GdkClipboard` subclass.
- **Important symbols/configuration:** `GdkWaylandPrimary` tracks `pending` offer + builder, active `offer` + formats, and local `source`; listeners for `zwp_primary_selection_device_v1`, offer, and source; class overrides `claim`, `read_async`, `read_finish`.
- **Dependencies:** `zwp_primary_selection_*_v1` protocol, GIO unix streams (`GUnixInputStream`/`GUnixOutputStream`), `g_unix_open_pipe`, clipboard/content-format APIs.
- **Integration role:** Created per seat (`gdk_wayland_primary_new`), handles remote primary ownership changes and local offer serving, participates in GDK clipboard abstraction.
- **Risks:** Correctness depends on offer/pending ordering from compositor; fd/pipe path must close correctly on errors; local-source cancellation path must avoid stale ownership.
- **Study notes:** Track two lanes separately: remote claim (`data_offer`/`selection`) vs local claim (`claim(local=TRUE)` + `source.send` callbacks).

### FILE: `sources/desktop/gtk/gdk/wayland/gdkprimary-wayland.h`
- **Purpose:** Internal/public-facing type declaration and constructor for Wayland primary clipboard object.
- **Important symbols/configuration:** `GDK_TYPE_WAYLAND_PRIMARY`, cast/check macros, `gdk_wayland_primary_new(GdkWaylandSeat*)`.
- **Dependencies:** `gdkclipboard.h`, `gdkseat-wayland.h`, Wayland client types.
- **Integration role:** Used by seat initialization to install primary clipboard backend when primary-selection protocol exists.
- **Risks:** Minimal; mainly ABI/type contract surface.
- **Study notes:** Header is intentionally small; behavior is entirely in `.c`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkseat-wayland.c`
- **Purpose:** Core Wayland seat implementation: device capability management, pointer/keyboard/touch/tablet event translation, DnD and clipboard wiring, gesture handling, grabs, and seat lifecycle.
- **Important symbols/configuration:** `seat_listener` capability hotplug, per-protocol listeners (`wl_pointer`, `wl_keyboard`, `wl_touch`, data device, pointer gestures, tablet v2); frame batching (`pointer_info.frame`); key repeat machinery (`deliver_key_event`, `keyboard_repeat`); implicit grab serial APIs (`_gdk_wayland_seat_get_*_serial`); seat grab/ungrab logic.
- **Dependencies:** Extensive internal GDK device/event/drop/clipboard/keymap modules, Wayland core + unstable extensions (pointer gestures, tablet v2, cursor-shape, fractional-scale), xkbcommon.
- **Integration role:** Central input bridge for Wayland backend; constructed via `gdk_wayland_display_create_seat`, feeds all higher-level GDK input APIs and objects (popup grabs, primary clipboard, DnD).
- **Risks:** Very high state/lifecycle complexity; many raw protocol object lifetimes; mixed dispose/finalize cleanup includes a `FIXME` on `data_device` destruction; timing-sensitive event ordering (frame-coalesced pointer events, repeat sync callback) is bug-prone.
- **Study notes:** Best read by subsystem slices: (1) DnD/clipboard, (2) pointer+scroll frame model, (3) keyboard/xkb/repeat, (4) touch emulation, (5) tablet/pad toolchain, (6) seat grab semantics.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkseat-wayland.h`
- **Purpose:** Internal declarations for `GdkWaylandSeat` helpers and display seat create/remove entry points.
- **Important symbols/configuration:** touchpoint clearing, implicit/last grab serial helpers, global cursor setter, drag setter, display seat add/remove APIs.
- **Dependencies:** wayland seat type headers, private GDK seat/display headers.
- **Integration role:** Shared internal contract used by popup/clipboard/display code paths that need seat internals.
- **Risks:** Low; mainly declaration consistency with `.c`.
- **Study notes:** Useful as index of cross-module seat hooks.

### FILE: `sources/desktop/gtk/gdk/wayland/gdksettings-wayland.c`
- **Purpose:** Wayland display settings backend using xdg-desktop-portal Settings when available, with fallback defaults and shell capability-derived settings.
- **Important symbols/configuration:** `TranslationEntry translations[]` table mapping schema/key → GTK setting + fallback; parsing helpers (`get_antialiasing/get_hinting/get_order/get_font_rendering`); `update_xft_settings()` derives `gtk-xft-*`; portal init (`ReadAll`) and live update handler (`SettingChanged`); `gdk_wayland_display_get_setting()`.
- **Dependencies:** `GDBusProxy` portal API (`org.freedesktop.portal.Settings`), `GdkWaylandDisplay` fields (`settings_portal`, `xft_settings`, `shell_capabilities`), debug flags.
- **Integration role:** Initializes display-level settings cache and answers setting lookups for GTK consumers; emits `gdk_display_setting_changed` on updates.
- **Risks:** Static global translation table stores mutable fallback values, so behavior is effectively process-global state; type conversion paths (especially 16.16 scaling and enum mapping) are sensitive to schema value expectations.
- **Study notes:** Validate duplicated/related font entries carefully (`font-hinting`/`hinting` pairs and xft fan-out) when debugging typography differences.

### FILE: `sources/desktop/gtk/gdk/wayland/gdksettings-wayland.h`
- **Purpose:** Declares Wayland settings init/query functions.
- **Important symbols/configuration:** `gdk_wayland_display_init_settings`, `gdk_wayland_display_get_setting`.
- **Dependencies:** GLib + `gdkdisplay-wayland.h`.
- **Integration role:** Included where display startup and setting fetch paths are implemented.
- **Risks:** Minimal.
- **Study notes:** Thin API surface; semantics are in `.c`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkshm-private.h`
- **Purpose:** Private SHM utility API for creating Wayland shm-backed Cairo surfaces and extracting `wl_buffer`.
- **Important symbols/configuration:** `gdk_wayland_display_create_shm_surface`, `_gdk_wayland_shm_surface_get_wl_buffer`, `_gdk_wayland_is_shm_surface`, `_gdk_wayland_shm_texture_get_wl_buffer`.
- **Dependencies:** Cairo, Wayland display types, `GdkTexture`.
- **Integration role:** Shared low-level path for CPU-rendered pixel upload to Wayland buffers.
- **Risks:** Private header; callers must respect ownership/lifetime assumptions.
- **Study notes:** Pair with `gdkshm.c` for lifecycle semantics.

### FILE: `sources/desktop/gtk/gdk/wayland/gdkshm.c`
- **Purpose:** Implements shm-backed buffer creation and texture-to-`wl_buffer` conversion.
- **Important symbols/configuration:** `open_shared_memory()` (`memfd_create` with fallback `shm_open`), `create_shm_pool()`, `GdkWaylandCairoSurfaceData` attached via Cairo user data, cleanup in `gdk_wayland_cairo_surface_destroy`, compositor release callback `shm_buffer_release`.
- **Dependencies:** POSIX fd/mmap APIs, Wayland `wl_shm`/`wl_buffer`, Cairo image surfaces, `GdkTextureDownloader`.
- **Integration role:** Produces Wayland buffers for rendering/upload paths that use shared memory rather than GPU dmabuf.
- **Risks:** Failure path uses hard `g_error` on pool creation; allocation sizing (`height * stride`) is unchecked for overflow; ownership is callback-driven so misuse can leak or prematurely destroy surfaces.
- **Study notes:** Lifecycle is crucial: buffer listener destroys the Cairo surface when compositor releases the `wl_buffer`.

### FILE: `sources/desktop/gtk/gdk/wayland/gdksubsurface-wayland-private.h`
- **Purpose:** Private struct/API definition for Wayland `GdkSubsurface` implementation.
- **Important symbols/configuration:** `GdkWaylandSubsurface` fields for main/bg surfaces, viewports, color surface helper, texture/fourcc/premultiplied/source/dest/transform, opaque region, frame callback, idle inhibitor; APIs for frame request/callback clear, subsurface creation, idle inhibit/uninhibit.
- **Dependencies:** `gdksubsurfaceprivate.h`, Wayland client protocol, viewporter/idle-inhibit related objects, color-surface helper.
- **Integration role:** Defines state container used by subsurface implementation for composited child content and synchronization.
- **Risks:** Many raw protocol handles and parallel bg/main surface state increase lifetime/order sensitivity.
- **Study notes:** Use this header as a field map before reading subsurface implementation logic.

