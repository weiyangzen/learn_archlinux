# Research: sources/desktop/gtk/gdk/x11/gdktextlistconverter-x11.h

Source group: `group-010490-2e47929fe5b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/x11/gdksurface-x11.c`
- **Purpose:** Core X11 backend implementation of `GdkSurface` plus X11-specific `GdkToplevel`, `GdkPopup`, and `GdkDragSurface` behavior (lifecycle, geometry, frame sync, WM hints/protocols, move/resize, monitor tracking, icon/title/properties).
- **Important symbols/config:** `GdkX11Surface` type impl, `_gdk_x11_event_mask_table`, `XSERVER_TIME_IS_LATER`, frame-sync path (`update_counter`, `extended_update_counter`, `_NET_WM_FRAME_DRAWN`), WM state helpers (`gdk_wmspec_change_state`), moveresize emulation (`MoveResizeData`), X11 property writers (`_NET_WM_*`, `WM_*`, `_GTK_*`).
- **Dependencies:** Heavy use of Xlib/Xatom/Xutil/Shape (+ optional XSync/XKB/XDamage), Cairo Xlib surfaces, GDK internals (`gdkdisplay-x11`, event source, seat/device XI2, frame clock, monitor/workarea, drag/popup/toplevel private APIs).
- **Integration role:** Acts as the main bridge between generic GDK surface/toplevel APIs and X11/WM protocols (EWMH/ICCCM/Motif hints), including rendering cadence negotiation and compositor synchronization.
- **Risks:** Complex async state (`resize_count`, pending configure/counters, freeze/thaw updates) is regression-prone; many code paths rely on WM feature support and fallback behavior; scale-factor conversions are pervasive and easy to mishandle.
- **Study notes:** Pay special attention to frame lifecycle (`begin_frame`/`pre_damage`/`end_frame`), geometry computation (`compute_toplevel_size` + layout constraints), and move/resize dual-path (EWMH vs local emulation). Notable suspicious spot: `gdk_x11_surface_set_frame_sync_enabled()` ignores its parameter and always disables sync.

### `sources/desktop/gtk/gdk/x11/gdksurface-x11.h`
- **Purpose:** Private/internal declarations for the X11 surface backend.
- **Important symbols/config:** `struct _GdkX11Surface`, `struct _GdkToplevelX11`, scale/shadow/layout/frame-sync fields, counters under `#ifdef HAVE_XSYNC`, internal helpers (`_gdk_x11_surface_get_toplevel`, `_gdk_x11_surface_syncs_frames`, `_gdk_x11_surface_set_surface_scale`).
- **Dependencies:** `gdksurfaceprivate.h`, public `gdkx11surface.h`, Xlib (+ XSync conditionally).
- **Integration role:** Defines the state layout consumed by `gdksurface-x11.c` and other X11 backend internals.
- **Risks:** Bitfields and many mutable flags increase state-coupling risk; struct evolution must stay in sync with all backend users.

### `sources/desktop/gtk/gdk/x11/gdktextlistconverter-x11.c`
- **Purpose:** Implements a `GConverter` for X11 text-list encodings ⇄ UTF-8 conversion.
- **Important symbols/config:** `GdkX11TextListConverter`, encode/decode handlers, `gdk_x11_utf8_to_string_target()` normalization/sanitization, support for `"STRING"`, `"TEXT"`, `"COMPOUND_TEXT"`.
- **Dependencies:** GIO converter interface, GLib i18n/error APIs, X11 text conversion helpers from `gdkprivate-x11`.
- **Integration role:** Used by X11 selection/clipboard paths requiring legacy text property formats.
- **Risks:** Conversion requires complete input (`G_CONVERTER_INPUT_AT_END`), and unsupported/invalid encoding paths return generic errors; lossy behavior for non-Latin1 when targeting STRING/TEXT is intentional.

### `sources/desktop/gtk/gdk/x11/gdktextlistconverter-x11.h`
- **Purpose:** Public-ish type and constructor declarations for the X11 text list converter.
- **Important symbols/config:** `GDK_TYPE_X11_TEXT_LIST_CONVERTER`, `gdk_x11_text_list_converter_to_utf8_new()`, `..._from_utf8_new()`.
- **Dependencies:** `gio/gio.h`, `gdktypes.h`.
- **Integration role:** Provides reusable converter objects for stream-based text conversion in X11 backend code.
- **Risks:** API assumes caller provides correct X11 encoding name/format pair.

### `sources/desktop/gtk/gdk/x11/gdkvulkancontext-x11.c`
- **Purpose:** X11-specific Vulkan context glue.
- **Important symbols/config:** `GdkX11VulkanContext`, `create_surface` via `vkCreateXlibSurfaceKHR`, overridden `end_frame` calls `gdk_x11_surface_pre_damage()`.
- **Dependencies:** Built only with `GDK_RENDERING_VULKAN`; depends on X11 display/surface APIs and generic GDK Vulkan/draw-context classes.
- **Integration role:** Connects Vulkan swapchain surfaces to Xlib windows and integrates frame damage signaling with X11 frame-sync logic.
- **Risks:** Runtime behavior depends on Vulkan Xlib extension availability and proper X11 surface lifecycle.

### `sources/desktop/gtk/gdk/x11/gdkvulkancontext-x11.h`
- **Purpose:** Declarations for X11 Vulkan context type.
- **Important symbols/config:** `VK_USE_PLATFORM_XLIB_KHR`, `GdkX11VulkanContext` type macros.
- **Dependencies:** Enabled only under `GDK_RENDERING_VULKAN`; includes `gdkvulkancontextprivate.h`.
- **Integration role:** Type exposure for backend registration/instantiation.
- **Risks:** Compile-time feature gating can cause backend divergence across builds.

### `sources/desktop/gtk/gdk/x11/gdkx-autocleanups.h`
- **Purpose:** `g_autoptr` cleanup definitions for X11 GDK object types.
- **Important symbols/config:** `G_DEFINE_AUTOPTR_CLEANUP_FUNC(..., g_object_unref)` set; excluded from GI scanner.
- **Dependencies:** Requires inclusion via `<gdk/x11/gdkx.h>` or `GTK_COMPILATION`.
- **Integration role:** Ergonomic memory-management for C callers.
- **Risks:** None significant; straightforward macro layer.

### `sources/desktop/gtk/gdk/x11/gdkx.h`
- **Purpose:** Umbrella public X11 backend header.
- **Important symbols/config:** Sets `__GDKX_H_INSIDE__`, includes all X11 public headers, includes `gdkx-autocleanups.h`.
- **Dependencies:** GDK core + Xlib/Xutil + all listed x11 headers.
- **Integration role:** Single entrypoint for applications/libraries using GDK X11 APIs.
- **Risks:** API surface includes many deprecated entry points.

### `sources/desktop/gtk/gdk/x11/gdkx11applaunchcontext.h`
- **Purpose:** Type declaration for X11 app launch context.
- **Important symbols/config:** `GdkX11AppLaunchContext` typedef maps to `GdkAppLaunchContext` outside `GTK_COMPILATION`.
- **Dependencies:** GDK core; inclusion-restriction guard through `gdkx.h`.
- **Integration role:** Public type identity for X11-specific launch behavior.
- **Risks:** Mostly compatibility scaffolding.

### `sources/desktop/gtk/gdk/x11/gdkx11device-xi2.h`
- **Purpose:** XI2 device type declarations.
- **Important symbols/config:** `GdkX11DeviceXI2`, `GdkX11DeviceType` enum (`LOGICAL`, `PHYSICAL`, `FLOATING`).
- **Dependencies:** GDK core.
- **Integration role:** Supports XI2 input abstraction in X11 backend.
- **Risks:** Thin header; semantics live in implementation files.

### `sources/desktop/gtk/gdk/x11/gdkx11device.h`
- **Purpose:** Public X11 device helper declarations.
- **Important symbols/config:** Deprecated `gdk_x11_device_get_id()`.
- **Dependencies:** GDK core, inclusion guard via `gdkx.h`.
- **Integration role:** Legacy bridge for device ID retrieval.
- **Risks:** Deprecated API may be removed/ignored in modern paths.

### `sources/desktop/gtk/gdk/x11/gdkx11devicemanager-xi2.h`
- **Purpose:** XI2 device manager type declarations.
- **Important symbols/config:** `GdkX11DeviceManagerXI2` type macros/get_type.
- **Dependencies:** GDK core.
- **Integration role:** Declares manager type used by X11 input stack.
- **Risks:** None notable in header-only form.

### `sources/desktop/gtk/gdk/x11/gdkx11devicemanager.h`
- **Purpose:** Legacy device manager API declarations.
- **Important symbols/config:** Deprecated `gdk_x11_device_manager_lookup()`.
- **Dependencies:** `gdkx11devicemanager-xi2.h`, Xlib headers.
- **Integration role:** Compatibility API for ID-based device lookup.
- **Risks:** Deprecated lookup patterns can clash with modern seat/device usage.

### `sources/desktop/gtk/gdk/x11/gdkx11display.h`
- **Purpose:** Public X11 display API and macros.
- **Important symbols/config:** `GDK_DISPLAY_XDISPLAY`, many deprecated getters/setters (startup id, program class, error traps, scaling, group surface, grabs).
- **Dependencies:** GDK core, `gdkx11screen.h`, Xlib/Xutil.
- **Integration role:** Main display-level bridge between GDK and raw Xlib objects.
- **Risks:** Large deprecated surface suggests maintenance/porting burden.

### `sources/desktop/gtk/gdk/x11/gdkx11dnd.h`
- **Purpose:** Type declaration for X11 drag object.
- **Important symbols/config:** `GdkX11Drag` typedef to `GdkDrag` outside internal builds.
- **Dependencies:** GDK core.
- **Integration role:** Public type access for X11 DnD backend.
- **Risks:** Minimal.

### `sources/desktop/gtk/gdk/x11/gdkx11glcontext.h`
- **Purpose:** X11 GL context type/API declarations.
- **Important symbols/config:** `GdkX11GLContext` type; deprecated functions to query GLX/EGL versions and EGL display.
- **Dependencies:** GDK core.
- **Integration role:** Exposes backend OpenGL context details where needed.
- **Risks:** Deprecated query APIs can become stale depending on rendering backend evolution.

### `sources/desktop/gtk/gdk/x11/gdkx11monitor.h`
- **Purpose:** X11 monitor type/API declarations.
- **Important symbols/config:** `gdk_x11_monitor_get_output()`, `gdk_x11_monitor_get_workarea()` (deprecated).
- **Dependencies:** `gdkmonitor.h`.
- **Integration role:** Monitor/output metadata bridge for X11-specific callers.
- **Risks:** Deprecated APIs reflect ongoing abstraction away from X11 details.

### `sources/desktop/gtk/gdk/x11/gdkx11property.h`
- **Purpose:** Atom/property utility declarations.
- **Important symbols/config:** Deprecated `gdk_x11_get_xatom_by_name_for_display()`, `...get_xatom_name...`.
- **Dependencies:** GDK + Xlib/Xutil.
- **Integration role:** Central helpers for atom interning/name lookup used across backend.
- **Risks:** Heavy internal reliance despite deprecation at public layer.

### `sources/desktop/gtk/gdk/x11/gdkx11screen.h`
- **Purpose:** X11 screen type and API declarations.
- **Important symbols/config:** Deprecated helpers for WM name/hints, desktop count/current desktop, monitor output, raw `Screen*`.
- **Dependencies:** GDK + Xlib/Xutil.
- **Integration role:** Screen-level capability and WM interaction API.
- **Risks:** Deprecated but still foundational for legacy WM integration.

### `sources/desktop/gtk/gdk/x11/gdkx11selection.h`
- **Purpose:** Legacy X11 text/selection conversion API declarations.
- **Important symbols/config:** text-list conversion, compound text conversion/free helpers (all deprecated).
- **Dependencies:** GDK + Xlib/Xutil.
- **Integration role:** Underpins clipboard/selection compatibility with X11 encodings.
- **Risks:** Legacy encoding behavior can be lossy and locale-sensitive.

### `sources/desktop/gtk/gdk/x11/gdkx11surface.h`
- **Purpose:** Public X11 surface API declarations and macros.
- **Important symbols/config:** `GDK_SURFACE_XDISPLAY`, `GDK_SURFACE_XID`, deprecated surface operations (user time, desktop move, frame sync toggle, skip hints, urgency/group).
- **Dependencies:** GDK + Xlib/Xutil.
- **Integration role:** Public gateway for X11-native window interaction.
- **Risks:** Most operational APIs here are deprecated; callers should avoid new dependencies on them.

### `sources/desktop/gtk/gdk/x11/gdkx11utils.h`
- **Purpose:** Small utility macros for XID↔pointer conversion.
- **Important symbols/config:** `GDK_XID_TO_POINTER`, `GDK_POINTER_TO_XID`.
- **Dependencies:** GDK + Xlib/Xutil.
- **Integration role:** Supports hash-table and generic pointer-based storage of XIDs.
- **Risks:** Assumes XID width compatible with pointer-sized conversion macros in target ABI.

### `sources/desktop/gtk/gdk/x11/gdkxftdefaults.c`
- **Purpose:** Reads Xft defaults from X resources and exposes GTK-style settings (`gtk-xft-*`).
- **Important symbols/config:** parsers (`parse_boolean`, `get_*_default`), lazy init (`init_xft_settings`), exported `_gdk_x11_screen_get_xft_setting`.
- **Dependencies:** Fontconfig constants, Xlib `XGetDefault`, X11 screen private struct fields, GDK debug flags.
- **Integration role:** Fallback/default-settings path feeding font rendering parameters (antialias, hinting, rgba, dpi).
- **Risks:** X resource parsing is permissive/legacy; settings may diverge from XSettings and modern desktop configuration sources.

### `sources/desktop/gtk/gdk/x11/gdkxid.c`
- **Purpose:** Maintains XID→`GdkSurface` mapping for an X11 display.
- **Important symbols/config:** `_gdk_x11_display_add_window`, `_gdk_x11_display_remove_window`, deprecated `gdk_x11_surface_lookup_for_display`.
- **Dependencies:** `GHashTable`, X11 IDs, `GdkX11Display` internals (`xid_ht`, `toplevels` list).
- **Integration role:** Fundamental lookup table used by event translation and backend object routing.
- **Risks:** Warns on XID collisions; lifetime/order correctness is critical to avoid stale lookups.

### `sources/desktop/gtk/gdk/x11/meson.build`
- **Purpose:** Build manifest for X11 backend sources/headers.
- **Important symbols/config:** `gdk_x11_public_sources`, full `gdk_x11_sources`, installed headers list, static library target `libgdk_x11`, X11 dependency bundle (`xrender`, `xi`, `xext`, `x11`, `xcursor`, `xdamage`, `xfixes`, `xrandr`, `xinerama`).
- **Dependencies:** Meson + backend/library dependency objects defined elsewhere.
- **Integration role:** Controls introspection source set and compile/link composition for X11 backend.
- **Risks:** Public-source list impacts introspection/API exposure; dependency toggles can subtly change feature availability.

### `sources/desktop/gtk/gdk/x11/xsettings-client.c`
- **Purpose:** XSETTINGS protocol client for reading desktop settings from the manager window and pushing changes into GDK settings.
- **Important symbols/config:** binary parser (`XSettingsBuffer`, `fetch_*`, `parse_settings`), change detection (`notify_changes`, `value_equal`), manager tracking (`check_manager_window`), filters for root/manager window events.
- **Dependencies:** Xlib property/selection APIs, GDK X11 display/screen internals, setting name translation via included `gdksettings.c`.
- **Integration role:** Primary path for runtime theme/scale/cursor/font-related desktop setting propagation in X11 sessions.
- **Risks:** Robustness depends on defensive parsing of untrusted property bytes; subtle byte-order/padding/overflow checks are critical; malformed settings can trigger warnings and fallback behavior.

### `sources/desktop/gtk/gdk/x11/xsettings-client.h`
- **Purpose:** Internal declarations for XSETTINGS client lifecycle and event filters.
- **Important symbols/config:** `_gdk_x11_xsettings_init/finish`, `_gdk_x11_settings_force_reread`, `gdk_xsettings_*_filter`.
- **Dependencies:** X11 private headers/types.
- **Integration role:** Connects screen initialization and event processing code to XSETTINGS reader implementation.
- **Risks:** Internal-only; correctness relies on proper registration/removal of filters during screen lifecycle.

