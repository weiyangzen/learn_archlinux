# Research: sources/desktop/gtk/gdk/macos/gdkmacostoplevelsurface-private.h

Source group: `group-010473-4955ea8da7e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/macos/gdkmacoseventsource.c`
- **Purpose:** Bridges GLib `GMainContext` and macOS `CFRunLoop`/Cocoa event delivery so GTK can process both GDK events and FD/timeouts.
- **Key symbols/config:** `poll_func`, run-loop observer callbacks (`run_loop_before_waiting`, `run_loop_after_waiting`, etc.), select-thread state machine (`SelectThreadState`), dummy `event_poll_fd.fd = -1`, `current_events` queue.
- **Dependencies:** GLib main loop internals, Cocoa `NSApp nextEventMatchingMask`, CoreFoundation run loop observers/timers/sources, pthread/pipe for async select.
- **Integration role:** Central event-loop glue for macOS backend; installed by `_gdk_macos_event_source_new()` via `g_main_context_set_poll_func(NULL, poll_func)` and CFRunLoop observer registration.
- **Risks:** Thread/race complexity around `POLLING_RESTART`; nested loops (`getting_events`) are fragile; known limitation explicitly states GLib loop cannot be re-entered from some macOS callbacks.
- **Study notes:** Track lifecycle of `run_loop_polling_async`, `acquired_loop_level`, and wakeup paths (`CFRunLoopSourceSignal`, posted app-defined NSEvent) to understand deadlock avoidance.

### `sources/desktop/gtk/gdk/macos/gdkmacosglcontext-private.h`
- **Purpose:** Internal struct/class declarations for macOS OpenGL context implementation.
- **Key symbols/config:** `_GdkMacosGLContext` holds `CGLContextObj`, IOSurface-backed render objects (`texture`, `target`, `fbo`), and `last_opaque`.
- **Dependencies:** GDK GL internals, macOS display/surface types, Epoxy OpenGL headers.
- **Integration role:** Private state shared by `gdkmacosglcontext.c` and related surface code.
- **Risks:** Deprecated CGL APIs are intentionally used (`G_GNUC_BEGIN_IGNORE_DEPRECATIONS`), implying future platform-compat pressure.
- **Study notes:** Texture/FBO ownership invariants (`texture==0` iff `fbo==0`) are enforced throughout implementation.

### `sources/desktop/gtk/gdk/macos/gdkmacosglcontext.c`
- **Purpose:** Implements macOS OpenGL draw context on top of CGL + IOSurface + CoreAnimation.
- **Key symbols/config:** `CHECK`/`CHECK_GL` error helpers, `create_pixel_format()` GL profile fallback (GL4→GL3→legacy), frame hooks (`begin_frame`, `end_frame`), IOSurface texture/FBO allocation/release.
- **Dependencies:** CGL/OpenGL, IOSurface interop (`CGLTexImageIOSurface2D`), GDK draw/GL context classes, `GdkMacosBuffer`/`GdkMacosSurface`.
- **Integration role:** Provides `GdkGLContextClass` vfuncs (`realize`, `make_current`, `get_damage`, `get_default_framebuffer`) used by rendering pipeline.
- **Risks:** OpenGL is deprecated on macOS; context switching/flush behavior can be expensive; correctness depends on explicit rebinding (`CGLSetCurrentContext`) to avoid media regressions.
- **Study notes:** Rendering writes into IOSurface-backed FBO, then `_gdk_macos_surface_swap_buffers()` publishes via CALayer transaction.

### `sources/desktop/gtk/gdk/macos/gdkmacosglcontext.h`
- **Purpose:** Public type declaration/macros for `GdkMacosGLContext`.
- **Key symbols/config:** `GDK_TYPE_MACOS_GL_CONTEXT`, cast/check macros, `gdk_macos_gl_context_get_type()`.
- **Dependencies:** Public GDK headers and macOS backend include guard policy.
- **Integration role:** Exposes type to backend consumers while hiding internals in private header.
- **Risks:** No behavior here; primary risk is API/ABI compatibility if type usage changes.
- **Study notes:** Uses standard GTK “only include through `gdkmacos.h`” guard pattern.

### `sources/desktop/gtk/gdk/macos/gdkmacoskeymap-private.h`
- **Purpose:** Private keymap API for macOS keyboard translation/event typing.
- **Key symbols/config:** `_gdk_macos_keymap_new`, `_gdk_macos_keymap_get_event_type`, `_gdk_macos_keymap_is_modifier`, `_gdk_macos_keymap_get_equivalent`.
- **Dependencies:** AppKit `NSEvent`, macOS display/keymap types.
- **Integration role:** Internal bridge between raw NSEvents and GDK key semantics.
- **Risks:** Event-type/modifier interpretation must stay aligned with AppKit behavior.
- **Study notes:** `get_equivalent()` is important for accelerator/menu key synthesis paths.

### `sources/desktop/gtk/gdk/macos/gdkmacoskeymap.c`
- **Purpose:** Builds and maintains macOS keyboard layout mapping into GDK keyvals and translation functions.
- **Key symbols/config:** `keyval_array` (`NUM_KEYCODES=128`, `KEYVALS_PER_KEYCODE=4`), `modifier_keys`, `function_keys`, `known_numeric_keys`, `special_ucs_table`, `gdk_macos_keymap_update()`.
- **Dependencies:** Carbon keyboard APIs (`TISCopyCurrentKeyboardLayoutInputSource`, `UCKeyTranslate`), GDK keymap/keysyms core, AppKit events.
- **Integration role:** Supplies `GdkKeymapClass` vfuncs and listens for input source changes (`AppleSelectedInputSourcesChangedNotification`) to refresh mappings.
- **Risks:** Global static `keyval_array` means shared mutable state; assumes single-char translation per key press; lock-state getters currently return `FALSE` (likely incomplete fidelity).
- **Study notes:** Dead-key handling maps to private-use Unicode range then to `GDK_KEY_dead_*`; includes JIS-specific overrides and keypad normalization.

### `sources/desktop/gtk/gdk/macos/gdkmacoskeymap.h`
- **Purpose:** Public type declaration/macros for `GdkMacosKeymap`.
- **Key symbols/config:** `GDK_TYPE_MACOS_KEYMAP`, cast/check macros, `gdk_macos_keymap_get_type()`.
- **Dependencies:** Public GDK API.
- **Integration role:** Type exposure for macOS backend keymap object.
- **Risks:** Minimal; structural header only.
- **Study notes:** Same include-guard discipline as other public macOS backend headers.

### `sources/desktop/gtk/gdk/macos/gdkmacosmonitor-private.h`
- **Purpose:** Internal monitor API: creation, reconfiguration, color space, frame callbacks, workarea clamping.
- **Key symbols/config:** `_gdk_macos_monitor_reconfigure`, `_gdk_macos_monitor_add/remove_frame_callback`, `_gdk_macos_monitor_clamp`.
- **Dependencies:** AppKit `NSScreen`, CoreGraphics display IDs/colorspace, surface/display internals.
- **Integration role:** Supplies monitor services used by surfaces and frame scheduling.
- **Risks:** Frame-callback queue correctness is critical for presentation timing.
- **Study notes:** Clamp helper is used to keep child/popup geometry inside monitor workarea.

### `sources/desktop/gtk/gdk/macos/gdkmacosmonitor.c`
- **Purpose:** Implements `GdkMonitor` for macOS and per-monitor display-link-driven frame presentation callbacks.
- **Key symbols/config:** `_gdk_macos_monitor_reconfigure`, `gdk_macos_monitor_display_link_cb`, `awaiting_frames` queue, `display_link` source, workarea conversion.
- **Dependencies:** CoreGraphics display mode APIs, AppKit screen metadata, custom `gdk_display_link_source`.
- **Integration role:** Feeds monitor geometry/scale/refresh data into GDK and drives frame completion for attached surfaces.
- **Risks:** Fallback refresh rate hardcoded to `60*1000` when unavailable; queue/link bookkeeping must stay consistent to avoid missed/unbalanced callbacks.
- **Study notes:** `has_opengl` is captured for future renderer choice but not actively used here.

### `sources/desktop/gtk/gdk/macos/gdkmacosmonitor.h`
- **Purpose:** Public monitor type declaration plus `gdk_macos_monitor_get_workarea()`.
- **Key symbols/config:** `GDK_TYPE_MACOS_MONITOR`, public workarea API.
- **Dependencies:** Public GDK monitor types.
- **Integration role:** External API entry for macOS-specific monitor workarea query.
- **Risks:** Low; API wrapper around internal monitor state.
- **Study notes:** Workarea is in application pixels, not raw device pixels.

### `sources/desktop/gtk/gdk/macos/gdkmacospasteboard-private.h`
- **Purpose:** Private pasteboard/DnD interface and Objective-C provider item class declarations.
- **Key symbols/config:** `GdkMacosPasteboardItemDataProvider`, `GdkMacosPasteboardItem`, MIME↔UTI helpers, async read API.
- **Dependencies:** AppKit pasteboard APIs, GIO async streams/tasks, GDK clipboard/drag internals.
- **Integration role:** Core abstraction layer for clipboard and drag payload serialization/deserialization.
- **Risks:** Mixed ObjC/GLib ownership and sync/async bridging can deadlock or leak if mishandled.
- **Study notes:** Includes `localObject` property workaround for newer macOS expectations.

### `sources/desktop/gtk/gdk/macos/gdkmacospasteboard.c`
- **Purpose:** Implements MIME/UTI mapping, pasteboard read/write, and data-provider-backed deferred serialization for clipboard and drag.
- **Key symbols/config:** `_gdk_macos_pasteboard_to_ns_type`, `_from_ns_type`, `_read_async/_finish`, `GdkMacosPasteboardItemDataProvider::pasteboard:item:provideDataForType:`.
- **Dependencies:** `g_content_type_*` MIME/UTI conversion, GTask/GInputStream, AppKit pasteboard APIs, GDK clipboard/drag async write APIs.
- **Integration role:** Data transport layer between GTK content providers and macOS pasteboard/drag services.
- **Risks:** Provider callback must answer synchronously, so it spins `g_main_context_iteration()`; this can re-enter main loop and is a potential stall/reentrancy hotspot.
- **Study notes:** Handles special encodings for `text/uri-list` and `application/x-color`; supports fallback internal type `"org.gtk.internal"` for GType-based DnD.

### `sources/desktop/gtk/gdk/macos/gdkmacospopupsurface-private.h`
- **Purpose:** Private popup-surface type and parent attach/detach/reposition helpers.
- **Key symbols/config:** `_gdk_macos_popup_surface_attach_to_parent`, `_detach_from_parent`, `_reposition`.
- **Dependencies:** Base macOS surface internals.
- **Integration role:** Internal API used by popup presentation/layout lifecycle.
- **Risks:** Parenting semantics must mirror NSWindow child-window behavior.
- **Study notes:** Reposition is driven by cached `GdkPopupLayout`.

### `sources/desktop/gtk/gdk/macos/gdkmacospopupsurface.c`
- **Purpose:** Implements `GdkPopup` on macOS as borderless child-capable NSWindow surface with layout-driven positioning.
- **Key symbols/config:** `gdk_macos_popup_surface_layout`, popup interface vfuncs (`present`, anchors, position), attach/detach using `addChildWindow/removeChildWindow`.
- **Dependencies:** GDK popup/seat internals, macOS window class, monitor workarea helpers.
- **Integration role:** Backend object for menus/tooltips/popovers and autohide grab behavior.
- **Risks:** Grab timing (`show_grabbing_popup`) and parent attachment state (`attached`) can cause z-order/focus edge cases.
- **Study notes:** Uses monitor workarea + shadow extents through `gdk_surface_layout_popup_helper()` before native move/resize.

### `sources/desktop/gtk/gdk/macos/gdkmacosseat-private.h`
- **Purpose:** Private seat API, including tablet event handling and axis extraction.
- **Key symbols/config:** `_gdk_macos_seat_new`, `_gdk_macos_seat_handle_tablet_tool_event`, `_gdk_macos_seat_get_tablet_axes_from_nsevent`.
- **Dependencies:** AppKit `NSEvent`, seat/device/tool internals.
- **Integration role:** Input backend glue from macOS events to GDK seat abstractions.
- **Risks:** Tablet path needs robust tool/device tracking across proximity transitions.
- **Study notes:** Separate helpers return current logical tablet device/tool when active.

### `sources/desktop/gtk/gdk/macos/gdkmacosseat.c`
- **Purpose:** Implements `GdkSeat` for macOS pointer/keyboard and dynamic tablet/tool management.
- **Key symbols/config:** logical core devices setup, seat vfuncs (`grab`, `ungrab`, `get_devices`, `get_tools`), tablet cache (`GdkMacosTabletData`), axis cloning/mapping.
- **Dependencies:** GDK device and tool private APIs, AppKit tablet event fields (`deviceID`, `tabletID`, `tilt`, `pressure`, `rotation`).
- **Integration role:** Central input capability broker and tablet integration point for event translation code.
- **Risks:** `dispose` has an apparent typo clearing `logical_pointer` in keyboard branch (likely should clear `logical_keyboard`); could leave stale ref. Dynamic tablet allocation also assumes stable `deviceID`.
- **Study notes:** Proximity-in creates or finds `GdkDeviceTool`, updates stylus axis model, then mirrors physical axes to logical device.

### `sources/desktop/gtk/gdk/macos/gdkmacosseat.h`
- **Purpose:** Public type declaration/macros for `GdkMacosSeat`.
- **Key symbols/config:** `GDK_TYPE_MACOS_SEAT`, cast/check macros.
- **Dependencies:** Public GDK headers.
- **Integration role:** Exposes macOS seat type for backend/internal consumers.
- **Risks:** Low; declaration-only.
- **Study notes:** Standard GObject type wrapper.

### `sources/desktop/gtk/gdk/macos/gdkmacossurface-private.h`
- **Purpose:** Core private surface struct/API for macOS backend, including native window, buffers, monitor tracking, frame scheduling, and geometry operations.
- **Key symbols/config:** `_GdkMacosSurface` fields (`window`, `buffer/front`, `best_monitor`, frame flags, linked-list nodes), many internal operations (`_move_resize`, `_swap_buffers`, `_monitor_changed`, etc.).
- **Dependencies:** AppKit, Cairo, GDK surface internals, macOS buffer/window classes.
- **Integration role:** Foundation type used by toplevel/popup/drag surfaces and rendering contexts.
- **Risks:** Many mutable state flags and intrusive list links; invariants must be preserved across destroy/hide/reconfigure.
- **Study notes:** Exposes both coordinate conversion-sensitive APIs and frame presentation APIs.

### `sources/desktop/gtk/gdk/macos/gdkmacossurface.c`
- **Purpose:** Implements abstract macOS surface behavior: mapping/hiding, frame lifecycle, native geometry sync, monitor transitions, drag start, IOSurface buffer swapping.
- **Key symbols/config:** `_request_frame/_cancel_frame`, `_frame_presented`, `_configure`, `_move_resize`, `_monitor_changed`, `_swap_buffers`, delayed show (`show_on_next_swap`).
- **Dependencies:** GDK frame clock/events/seat/drag internals, macOS display/monitor/popup/toplevel helpers, NSWindow APIs.
- **Integration role:** Shared runtime backbone for all concrete macOS surfaces and render paths (Cairo/GL/Vulkan).
- **Risks:** High state coupling between frame clock, monitor callbacks, and buffer ownership; coordinate conversions between GDK and Cocoa are easy regression points.
- **Study notes:** Uses per-monitor display link for frame pacing and freezes updates while awaiting frame callbacks.

### `sources/desktop/gtk/gdk/macos/gdkmacossurface.h`
- **Purpose:** Public macOS surface type and native-window accessor.
- **Key symbols/config:** `gdk_macos_surface_get_native_window()` (since 4.8), type macros.
- **Dependencies:** Public GDK surface API.
- **Integration role:** Allows apps/tooling to access underlying `NSWindow*` when needed.
- **Risks:** Native-handle exposure can increase external dependency on backend details.
- **Study notes:** API docs explicitly warn contentView is implementation detail.

### `sources/desktop/gtk/gdk/macos/gdkmacostoplevelsurface-private.h`
- **Purpose:** Private toplevel-surface type definition and transient-parent attach/detach hooks.
- **Key symbols/config:** `_GdkMacosToplevelSurface` stores `GdkToplevelLayout`, last computed size cache, `decorated` flag.
- **Dependencies:** Base macOS surface private API.
- **Integration role:** Extends base surface with toplevel-specific state.
- **Risks:** Cached dimensions/layout must stay in sync with native resize lifecycle.
- **Study notes:** `decorated` governs NSWindow decoration toggling behavior.

### `sources/desktop/gtk/gdk/macos/gdkmacostoplevelsurface.c`
- **Purpose:** Implements `GdkToplevel` backend: present/compute size, fullscreen/maximize/minimize/focus/move/resize, transient parenting, property handling.
- **Key symbols/config:** `_compute_size` (geometry hints + layout constraints), `_present`, style-mask updates, fullscreen monitor placement, manual move/resize hooks via `GdkMacosWindow`.
- **Dependencies:** Toplevel/frame-clock/seat internals, monitor/display helpers, NSWindow style/state APIs.
- **Integration role:** Main window-management layer for macOS backend.
- **Risks:** State sync between GDK toplevel flags and NSWindow transitions (fullscreen/zoom/live-resize) can drift; geometry updates are deferred and can race user resize.
- **Study notes:** Initial window creation sets near-transparent background (`alpha 0.00001`) to avoid costly dynamic shadow behavior.

### `sources/desktop/gtk/gdk/macos/gdkmacosutils-private.h`
- **Purpose:** Small private utility header with Objective-C pool macros, queue-link helper, and point conversion wrappers.
- **Key symbols/config:** `GDK_BEGIN_MACOS_ALLOC_POOL`/`GDK_END_MACOS_ALLOC_POOL`, `queue_contains()`, `convert_nspoint_*`.
- **Dependencies:** AppKit and GDK base types.
- **Integration role:** Shared micro-helpers used across backend implementation files.
- **Risks:** `queue_contains()` relies on intrusive-link invariants (`prev/next`), so misuse can give false positives if links are stale.
- **Study notes:** Pool macros are heavily used to scope autoreleased Cocoa objects in C functions.

### `sources/desktop/gtk/gdk/macos/gdkmacosvulkancontext-private.h`
- **Purpose:** Private Vulkan context type declaration for macOS backend (Metal surface extension path).
- **Key symbols/config:** Guarded by `#ifdef GDK_RENDERING_VULKAN`, defines `VK_USE_PLATFORM_METAL_EXT`.
- **Dependencies:** GDK Vulkan private context API.
- **Integration role:** Enables optional Vulkan renderer backend on macOS.
- **Risks:** Entire feature is compile-time optional; ABI/feature availability depends on Vulkan build config.
- **Study notes:** Targets Metal interop (`VK_EXT_metal_surface`) rather than legacy NSView/NSWindow Vulkan surfaces.

### `sources/desktop/gtk/gdk/macos/gdkmacosvulkancontext.c`
- **Purpose:** Implements macOS Vulkan draw context integration via `CAMetalLayer`.
- **Key symbols/config:** `gdk_macos_vulkan_context_create_surface()` uses `vkCreateMetalSurfaceEXT`; `surface_attach` installs `CAMetalLayer`; `surface_resized` syncs `contentsScale`.
- **Dependencies:** QuartzCore `CAMetalLayer`, GDK Vulkan core helpers/macros, macOS surface view access.
- **Integration role:** Vulkan rendering path parallel to GL/Cairo for macOS surfaces.
- **Risks:** Assumes layer is `CAMetalLayer` (assert); attach path orders window front as workaround, which may have UX/z-order side effects.
- **Study notes:** Compiled only when `GDK_RENDERING_VULKAN` is enabled.

### `sources/desktop/gtk/gdk/macos/meson.build`
- **Purpose:** Build manifest for macOS GDK backend sources, headers, frameworks, and static lib target.
- **Key symbols/config:** `gdk_macos_public_sources`, `gdk_macos_sources`, `gdk_macos_frameworks`, `libgdk_c_args += ['-xobjective-c']`, `static_library('gdk-macos', ...)`.
- **Dependencies:** Apple frameworks (`AppKit`, `Carbon`, `CoreVideo`, `CoreServices`, `Foundation`, `IOSurface`, `OpenGL`, `QuartzCore`) plus core GDK deps.
- **Integration role:** Defines compilation/linking boundary for backend and exports installed public headers.
- **Risks:** OpenGL framework remains required even with Vulkan path; Objective-C compile mode is global for this target.
- **Study notes:** `gdkmacosvulkancontext.c` is always listed but conditionally compiled internally, so source presence alone does not guarantee Vulkan support.

