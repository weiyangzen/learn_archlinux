# Research: sources/gaming/wine/dlls/winewayland.drv/pointer-constraints-unstable-v1.xml

Source group: `group-019762-ada5f3a37c44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winewayland.drv/Makefile.in`
- **Purpose:** Build definition for `winewayland.drv` (PE-side driver) plus `winewayland.so` unixlib side.
- **Important symbols/config:** `MODULE`, `UNIXLIB`, `UNIX_CFLAGS`, `UNIX_LIBS`, `IMPORTS`, `SOURCES`, `VER_FILEDESCRIPTION_STR`.
- **Dependencies:** EGL, Wayland client/EGL, xkbcommon, xkbregistry, pthread, math, `-lwin32u`; Win32 imports `user32`/`win32u`.
- **Integration role:** Declares all C units and protocol XMLs that get code-generated and linked into the Wayland backend.
- **Risks:** Tight coupling to optional Wayland protocol XMLs can create runtime feature fragmentation across compositors.
- **Study notes:** Cross-check generated protocol headers/sources from listed XMLs and how missing globals are handled at runtime.

## `sources/gaming/wine/dlls/winewayland.drv/cursor-shape-v1.xml`
- **Purpose:** Defines `wp_cursor_shape_manager_v1` / `wp_cursor_shape_device_v1` protocol for compositor-provided standard cursor shapes.
- **Important symbols/config:** `shape` enum (CSS-like cursor taxonomy), `set_shape(serial, shape)`, `invalid_shape` error, versioned entries (`dnd_ask`, `all_resize` since v2).
- **Dependencies:** Core `wl_pointer`; optional tablet tool reference (`zwp_tablet_tool_v2`).
- **Integration role:** Lets Wine map Win32 cursor resources to compositor-native shapes (used in `wayland_pointer.c`) instead of uploading bitmaps.
- **Risks:** Protocol is “testing phase”; version gating matters (v1 vs v2 shape set).
- **Study notes:** Validate shape coverage against Windows cursor IDs and fallback path to surface cursors.

## `sources/gaming/wine/dlls/winewayland.drv/display.c`
- **Purpose:** Exposes Wayland outputs as Win32 display devices/monitors/modes.
- **Important symbols/config:** `WAYLAND_UpdateDisplayDevices`, `output_info_array_arrange_physical_coords`, overlap resolution helpers, `populate_devmode`.
- **Dependencies:** `process_wayland.output_list`, `gdi_device_manager` callbacks, `NtUserGetSystemDpiForProcess`.
- **Integration role:** Converts Wayland logical output topology into stable Win32 monitor ordering and `DEVMODEW` mode lists.
- **Risks:** Overlap-resolution heuristics may misrepresent exotic multi-monitor layouts; iteration cap (`steps < num_outputs`) avoids loops but may leave unresolved overlaps.
- **Study notes:** Review behavior when outputs lack `current_mode` and how primary monitor is inferred (`x=0 && y=0` preference).

## `sources/gaming/wine/dlls/winewayland.drv/dllmain.c`
- **Purpose:** Driver DLL entrypoint and process-level thread bootstrap.
- **Important symbols/config:** `DllMain`, `wayland_read_events_thread`, `clipboard_thread`, `WAYLANDDRV_UNIX_CALL(init/read_events/init_clipboard)`.
- **Dependencies:** unixlib bridge, Win32 thread/window APIs, clipboard window proc trampoline via `NtUserClipboardWindowProc`.
- **Integration role:** Initializes Wayland backend, starts event-read thread, optionally starts clipboard manager message thread.
- **Risks:** Event thread hard-terminates process on unrecoverable Wayland read failure.
- **Study notes:** Track lifecycle/cleanup assumptions for detached threads and message-only clipboard window creation retry loop.

## `sources/gaming/wine/dlls/winewayland.drv/opengl.c`
- **Purpose:** Wayland OpenGL driver glue over EGL for Wine’s OpenGL driver ABI.
- **Important symbols/config:** `WAYLAND_OpenGLInit`, `wayland_driver_funcs`, `wayland_opengl_surface_create`, drawable/pbuffer structs and callbacks.
- **Dependencies:** `wine/opengl_driver.h`, EGL platform abstraction, `wl_egl_window`, `wayland_client_surface`.
- **Integration role:** Creates EGL window surfaces from Wine HWND client surfaces, handles swap/flush/resize sync, emulates pbuffers with dummy Wayland surfaces.
- **Risks:** Relies on `HAVE_LIBWAYLAND_EGL`; pbuffer is a compatibility shim (not true pbuffer semantics).
- **Study notes:** Inspect resize timing (`GL_FLUSH_UPDATED`) and extension assumptions (`EGL_EXT_present_opaque` optional warning path).

## `sources/gaming/wine/dlls/winewayland.drv/pointer-constraints-unstable-v1.xml`
- **Purpose:** Defines pointer lock/confine protocol (`zwp_pointer_constraints_v1`).
- **Important symbols/config:** `lock_pointer`, `confine_pointer`, `lifetime` enum (`oneshot`/`persistent`), `already_constrained` error, locked/confined event lifecycle.
- **Dependencies:** `wl_pointer`, `wl_surface`, `wl_region`; companion relative-pointer protocol noted in spec text.
- **Integration role:** Enables mouse clipping/locking behavior required by games and fullscreen apps.
- **Risks:** Unstable protocol namespace/version (`z..._v1`) and compositor discretion for activation timing.
- **Study notes:** Confirm Wine’s lock/relative-motion sequencing against compositor-specific behavior.

## `sources/gaming/wine/dlls/winewayland.drv/pointer-warp-v1.xml`
- **Purpose:** Defines `wp_pointer_warp_v1` to request pointer reposition on a surface.
- **Important symbols/config:** `warp_pointer(surface, pointer, x, y, serial)` with serial/focus validity expectations.
- **Dependencies:** `wl_surface`, `wl_pointer`.
- **Integration role:** Used as preferred cursor warping path before fallback lock trick in `wayland_pointer.c`.
- **Risks:** Compositor may reject/ignore warps by policy; protocol is testing-phase.
- **Study notes:** Compare behavior when serial is stale and when requested point is out of bounds.

## `sources/gaming/wine/dlls/winewayland.drv/relative-pointer-unstable-v1.xml`
- **Purpose:** Defines relative motion events unaffected by screen-edge clipping.
- **Important symbols/config:** `zwp_relative_pointer_manager_v1`, `get_relative_pointer`, `relative_motion` with accelerated and unaccelerated deltas plus 64-bit timestamp split.
- **Dependencies:** `wl_pointer`.
- **Integration role:** Critical for locked/invisible-cursor game camera movement.
- **Risks:** Unstable protocol and event ordering is not guaranteed relative to absolute motion events.
- **Study notes:** Verify consumer code handles independent relative stream and focus changes robustly.

## `sources/gaming/wine/dlls/winewayland.drv/text-input-unstable-v3.xml`
- **Purpose:** IME/text-input protocol (`zwp_text_input_v3`, manager v3) for compositor input methods.
- **Important symbols/config:** enable/disable/commit double-buffered state model; surrounding text, content type/purpose, cursor rectangle; events `preedit_string`, `commit_string`, `delete_surrounding_text`, `done(serial)`.
- **Dependencies:** `wl_seat`, `wl_surface`.
- **Integration role:** Bridges host IME composition into Wine apps.
- **Risks:** Complex serial/state semantics; stale-serial `done` handling rules can desync client/compositor state if mishandled.
- **Study notes:** Map these protocol phases to Wine text-input implementation ordering and locale/HKL switching logic.

## `sources/gaming/wine/dlls/winewayland.drv/unixlib.h`
- **Purpose:** Declares unixlib call IDs shared between PE and Unix sides.
- **Important symbols/config:** `enum waylanddrv_unix_func` with `init`, `read_events`, `init_clipboard`, `count`.
- **Dependencies:** `wine/unixlib.h`, Wine NT headers.
- **Integration role:** Contract for `WAYLANDDRV_UNIX_CALL(...)` dispatch used in `dllmain.c`.
- **Risks:** Enum ordering is ABI-like; mismatches between caller/callee tables break runtime.
- **Study notes:** Verify implementation side exports handlers in same order/count.

## `sources/gaming/wine/dlls/winewayland.drv/viewporter.xml`
- **Purpose:** Stable `wp_viewporter` protocol for crop/scale of `wl_surface` content.
- **Important symbols/config:** `get_viewport`, `set_source`, `set_destination`, error enums (`bad_value`, `bad_size`, `out_of_buffer`, `no_surface`).
- **Dependencies:** `wl_surface`, `wl_buffer`.
- **Integration role:** Used for cursor surface scaling and potentially other surface transformations.
- **Risks:** Strict validation semantics can trigger protocol errors on bad geometry or destroyed surfaces.
- **Study notes:** Check where Wine uses viewport destination vs buffer scale fallback across compositor quirks.

## `sources/gaming/wine/dlls/winewayland.drv/vulkan.c`
- **Purpose:** Wayland Vulkan driver hooks for Wine Vulkan abstraction.
- **Important symbols/config:** `WAYLAND_VulkanInit`, `wayland_vulkan_surface_create`, extension mapping helpers.
- **Dependencies:** Vulkan Wayland surface extension (`vkCreateWaylandSurfaceKHR`, presentation support query), `wayland_client_surface`.
- **Integration role:** Creates host `VkSurfaceKHR` from Wine HWND and bridges Win32/FD external object extension naming.
- **Risks:** Extension remapping can mask unsupported host capabilities if assumptions drift.
- **Study notes:** Audit how instance/device extension maps interact with app-visible extension enumeration.

## `sources/gaming/wine/dlls/winewayland.drv/wayland.c`
- **Purpose:** Core process-wide Wayland connection, registry binding, and global capability setup.
- **Important symbols/config:** global `process_wayland`, registry listeners, `wayland_process_init`, optional/required protocol checks.
- **Dependencies:** Wayland core globals, xdg shell/output manager, seat, pointer/keyboard/text-input/data-device submodules.
- **Integration role:** Central orchestrator that binds globals and initializes subsystem modules on seat/protocol availability.
- **Risks:** Single-seat-only support; missing required globals abort init; dynamic global add/remove paths must stay lock-safe.
- **Study notes:** Trace seat hotplug path and re-init behavior for text input/data device; review version caps chosen for each bind.

## `sources/gaming/wine/dlls/winewayland.drv/wayland_data_device.c`
- **Purpose:** Clipboard synchronization between Wine clipboard formats and Wayland data-control/data-device offers.
- **Important symbols/config:** MIME↔clipboard format table (`supported_formats`), special loop-prevention tag MIME, `WAYLAND_ClipboardWindowProc`, `clipboard_update`, `render_format`.
- **Dependencies:** `zwlr_data_control_manager_v1` preferred path, fallback `wl_data_device_manager`; Win32 clipboard APIs; Wayland offers/sources.
- **Integration role:** Imports external Wayland selections into Win32 clipboard and exports Win32 clipboard updates back to Wayland.
- **Risks:** Large/streamed data reads/writes, format normalization edge cases, race handling around selection/source replacement.
- **Study notes:** Validate loop-prevention tag behavior across multiple Wine processes and fallback path requiring valid keyboard serial/focus.

## `sources/gaming/wine/dlls/winewayland.drv/wayland_keyboard.c`
- **Purpose:** Maps Wayland/XKB keyboard events and layouts into Wine/Win32 keyboard model.
- **Important symbols/config:** layout cache/refcount struct, scan↔VK tables, `keyboard_handle_*` listeners, `WAYLAND_KbdLayerDescriptor`, HKL/IME helpers.
- **Dependencies:** libxkbcommon, rxkb layout metadata, Linux input keycodes, NtUser input/system-parameter APIs.
- **Integration role:** Builds dynamic `KBDTABLES` from compositor keymap, posts language/layout changes, sends hardware key input.
- **Risks:** Large mapping surface with many fallback heuristics; modifier sync FIXME; unknown layout fallback to neutral/custom LANGID.
- **Study notes:** Focus on AltGr handling (`send_right_control`), key release-on-leave semantics, and correctness of generated `vk_to_wchar` tables.

## `sources/gaming/wine/dlls/winewayland.drv/wayland_output.c`
- **Purpose:** Tracks Wayland outputs/modes and feeds display-device refresh triggers.
- **Important symbols/config:** pending/current output state, mode RB tree, `wayland_output_done`, `wayland_output_create/destroy`, xdg-output listeners.
- **Dependencies:** `wl_output`, optional `zxdg_output_manager_v1`, global output list/mutex, desktop-process message trigger.
- **Integration role:** Maintains authoritative output metadata consumed later by `display.c` for Win32 monitor/device enumeration.
- **Risks:** Event ordering differences across xdg-output versions (<3 vs >=3); fallback naming and default refresh assumptions.
- **Study notes:** Check when `maybe_init_display_devices()` posts updates and whether frequent mode churn causes redundant refresh work.

## `sources/gaming/wine/dlls/winewayland.drv/wayland_pointer.c`
- **Purpose:** Pointer input, cursor rendering/shape selection, clipping/locking/relative mode, and cursor warping orchestration.
- **Important symbols/config:** pointer listeners, relative pointer listener, cursor-shape mapping tables, `WAYLAND_SetCursor`, `WAYLAND_SetCursorPos`, `WAYLAND_ClipCursor`, constraint update state machine.
- **Dependencies:** Wayland pointer + optional `zwp_pointer_constraints_v1`, `zwp_relative_pointer_manager_v1`, `wp_cursor_shape_manager_v1`, `wp_pointer_warp_v1`; cursor bitmap extraction via Win32 GDI; viewporter for cursor scaling.
- **Integration role:** Translates Wayland pointer events to Win32 hardware input and enforces Windows cursor semantics under Wayland constraints.
- **Risks:** Multiple compositor-dependent fallbacks (shape vs surface cursor, warp vs force-lock); DPI/scale conversion FIXME comments indicate known coordinate-space risk.
- **Study notes:** Audit lock/confine transitions around cursor visibility and focused window changes; verify pending warp + clip reapply behavior under fullscreen games.

