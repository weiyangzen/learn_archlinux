# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/xcb/gstvkdisplay_xcb.c

Source group: `group-024421-6b8f92c3e507`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstvkdisplay_xcb.c`
- **Purpose:** Implements `GstVulkanDisplayXCB` as the XCB-backed `GstVulkanDisplay` subclass, including connection lifecycle, handle export, and GLib event-source hookup.
- **Important symbols/config:**
  - `G_DEFINE_TYPE (GstVulkanDisplayXCB, ..., GST_TYPE_VULKAN_DISPLAY)`.
  - Class vfunc override: `get_handle -> gst_vulkan_display_xcb_get_handle`.
  - Ownership flag: `foreign_display` controls whether `finalize` calls `xcb_disconnect`.
  - Constructors: `gst_vulkan_display_xcb_new()` and `gst_vulkan_display_xcb_new_with_connection()`.
  - Internal helper: `_get_screen_from_connection(connection, screen_no)`.
- **Dependencies:** GObject/GStreamer Vulkan base classes, XCB (`xcb_connect`, `xcb_disconnect`, `xcb_get_setup`...), and local `xcb_event_source_new()`.
- **Integration role:** Entry point for creating an XCB display used by Vulkan window objects; attaches an XCB `GSource` into `display->main_context` for async event pumping.
- **Risks/observations:**
  - `gst_vulkan_display_xcb_new(const gchar *name)` ignores `name` and calls `xcb_connect(NULL, ...)`; log message references `name` anyway.
  - `_get_screen_from_connection` does no bounds validation of `screen_no`.
  - `event_source` is attached here, but teardown responsibility is implicit in parent/object lifecycle.
- **Study notes:** Ownership split is the key design: internally created connection (`foreign_display=FALSE`) vs externally supplied connection (`TRUE`).

## `gstvkdisplay_xcb.h`
- **Purpose:** Public XCB display API/types for GStreamer Vulkan.
- **Important symbols/config:**
  - Type macros and `gst_vulkan_display_xcb_get_type()`.
  - Accessor macros: `GST_VULKAN_DISPLAY_XCB_CONNECTION`, `..._ROOT_WINDOW`, `..._SCREEN`.
  - Struct fields include `connection`, `root_window`, `screen`, `foreign_display`, `event_source`.
  - APIs: `gst_vulkan_display_xcb_new()`, `gst_vulkan_display_xcb_new_with_connection()`.
- **Dependencies:** `xcb/xcb.h`, `vulkan/vulkan_xcb.h`, `gst/vulkan/vulkan.h`.
- **Integration role:** Contract between display implementation and XCB-aware window/event modules.
- **Risks/observations:** Header comments say contents are private, but struct is fully visible; consumers can technically couple to internals.
- **Study notes:** `foreign_display` and `event_source` are central for understanding lifecycle and event integration behavior.

## `gstvkwindow_xcb.c`
- **Purpose:** Implements `GstVulkanWindowXCB` for creating/managing X11 windows via XCB and binding them to Vulkan surfaces.
- **Important symbols/config:**
  - Class vfuncs: `open`, `close`, `get_surface`, `handle_events`, `get_presentation_support`.
  - Private state (`GstVulkanWindowXCBPrivate`): event toggles, WM atom, XKB objects/state, preferred size placeholders.
  - Window creation: `gst_vulkan_window_xcb_create_window()` uses `xcb_create_window`, sets event mask, configures `WM_DELETE_WINDOW`.
  - Vulkan interop: dynamic lookup of `vkCreateXcbSurfaceKHR` and `vkGetPhysicalDeviceXcbPresentationSupportKHR`.
  - Input handling: `gst_vulkan_window_xcb_handle_event()` maps XCB events to `gst_vulkan_window_*` callbacks (resize/redraw/key/mouse/close).
- **Dependencies:** GStreamer Vulkan window/display/device APIs, XCB, Vulkan XCB extension, xkbcommon + xkbcommon-x11.
- **Integration role:** Per-window runtime piece connected to display-wide event source; translates native XCB events into GStreamer Vulkan window signals/actions.
- **Risks/observations:**
  - `gst_vulkan_window_xcb_new(display)` validates display type but does not assign `window->display`; assumes parent/open path handles it.
  - `init_keyboard()` failures are mostly ignored by caller; window still proceeds.
  - `priv->atom_wm_delete_window` is freed in `close` but never assigned in shown code.
  - Potential null-check gaps around XCB atom replies (`reply`/`reply2`) before dereference.
  - Event mask composition repeats some flags redundantly.
- **Study notes:** Event flow is split: global polling in `xcb_event_source.c`, per-window dispatch here; this file is where protocol events become framework events.

## `gstvkwindow_xcb.h`
- **Purpose:** Declares `GstVulkanWindowXCB` type and minimal construction APIs.
- **Important symbols/config:**
  - Type macros and `gst_vulkan_window_xcb_get_type()`.
  - Public-ish struct fields: `win_id`, `visible`, cached Vulkan function pointers.
  - APIs: `gst_vulkan_window_xcb_new()`, `gst_vulkan_window_xcb_create_window()`.
- **Dependencies:** XCB headers, `gst/vulkan/vulkan.h`, `vulkan/vulkan_xcb.h`.
- **Integration role:** Bridges callers to XCB-specific window implementation and exposes enough state for sibling modules (notably event source comparisons via `win_id`).
- **Risks/observations:** Like display header, internals are exposed, increasing ABI/consumer coupling risk.
- **Study notes:** Cached PFN fields are performance/indirection detail worth noting for extension-function usage.

## `xcb.h`
- **Purpose:** Umbrella include for Vulkan XCB support in this subtree.
- **Important symbols/config:** Only includes `gst/vulkan/vulkan.h` and `gst/vulkan/xcb/gstvkdisplay_xcb.h`.
- **Dependencies:** GStreamer Vulkan core + XCB display header.
- **Integration role:** Convenience header for consumers needing XCB display Vulkan integration types.
- **Risks/observations:** Very thin wrapper; maintenance risk is low.
- **Study notes:** No logic; only include-surface shaping.

## `xcb_event_source.c`
- **Purpose:** Implements a custom GLib `GSource` that polls XCB FD and dispatches events to the correct `GstVulkanWindowXCB`.
- **Important symbols/config:**
  - Window lookup helpers: `_compare_xcb_window`, `_find_window_from_xcb_window`, `_window_from_event`.
  - Poll/dispatch loop: `_xcb_handle_event()` with `xcb_poll_for_event`.
  - Custom source type `XCBEventSource` with `prepare/check/dispatch`.
  - Factory: `xcb_event_source_new(display_xcb)` uses `xcb_get_file_descriptor()` and `g_source_add_poll`.
- **Dependencies:** GLib main loop APIs, XCB event APIs, `GstVulkanDisplay` window registry (`gst_vulkan_display_find_window`), window event handler symbol from `gstvkwindow_xcb.c`.
- **Integration role:** Core event bridge between X server socket activity and per-window Vulkan window event handling; attached by display constructor.
- **Risks/observations:**
  - Handles only a defined subset of XCB events; unknown events are dropped (or debugged downstream).
  - Dispatch callback return (`ret`) can stop source if handler returns `FALSE`.
  - Assumes event structs map expected `window_field` for each event type macro mapping.
- **Study notes:** This is the concurrency boundary: XCB I/O is integrated into GLib context, avoiding a separate event thread.

## `xcb_event_source.h`
- **Purpose:** Declares `xcb_event_source_new()` factory.
- **Important symbols/config:** `GSource *xcb_event_source_new(GstVulkanDisplayXCB *display_xcb);`.
- **Dependencies:** `glib-object.h`; relies on `GstVulkanDisplayXCB` type visibility from includer context.
- **Integration role:** Small API seam used by display module to install XCB event processing.
- **Risks/observations:** Header does not include the `GstVulkanDisplayXCB` declaration directly, so include-order requirements are implicit.
- **Study notes:** Minimal surface; mostly for internal subtree wiring.

