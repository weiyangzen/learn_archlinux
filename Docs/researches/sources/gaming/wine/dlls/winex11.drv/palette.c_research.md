# Research: sources/gaming/wine/dlls/winex11.drv/palette.c

Source group: `group-019766-ecc3f65f8d59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/winex11.drv/mouse.c`

- **Purpose:** Bridges X11 pointer/touch/raw-input events to Win32 mouse/pointer input, handles cursor creation/caching, cursor clipping/grabs, and pointer warping semantics used by games.
- **Important symbols/config:**
  - `NB_BUTTONS` and `button_*` tables map X buttons/wheel to Win32 `MOUSEEVENTF_*` + data.
  - Xcursor dynamic loading (`X11DRV_Xcursor_Init`, `create_xcursor_cursor`, system-cursor name maps, font fallbacks).
  - XInput2 dynamic loading/init (`x11drv_xinput2_load/init/enable/disable`), `xinput2_available`, `broken_rawevents`.
  - Clipping/warp state via `clip_rect`, `clipping_cursor`, per-thread `warp_serial`, valuator accumulators.
- **Dependencies:**
  - Xlib/XInput2/Xcursor APIs, `dlopen`/`dlsym`.
  - Wine user/gdi/server calls (`NtUserSendHardwareInput`, `NtUserClipCursor`, `NtUserGetIconInfo`, server `set_cursor`, `update_window_zorder`).
  - Shared X11 driver globals (`gdi_display`, `root_window`, thread/window data helpers).
- **Integration role:** Core event-path file for winex11.drv input; feeds Win32 input queue, coordinates with window z-order/focus, and supplies X cursors used by `SetCursor` and clip windows.
- **Risks/edge cases:**
  - Behavior depends heavily on runtime extension availability; missing XInput2 disables clipping/raw paths.
  - Warping + serial filtering (`is_old_motion_event`) is timing-sensitive and can drop/duplicate motion on unusual servers.
  - Cursor conversion has many fallback paths (alpha/mask/system-theme/font cursor); visual mismatches are possible.
  - Thread/process focus checks can intentionally skip clipping, which may surprise apps expecting hard confinement.
- **Study notes:** Read in this order: event mapping (`X11DRV_Button*`/`MotionNotify`), coord conversion (`map_event_coords`), clipping (`grab_clipping_window`), then cursor creation pipeline (`create_cursor` + Xcursor/Xlib helpers).

---

## FILE: `sources/gaming/wine/dlls/winex11.drv/mwm.h`

- **Purpose:** Defines Motif WM hint/info structs, flags, and atom-name constants used to communicate window decorations/functions/modality to X11 window managers.
- **Important symbols/config:**
  - `MotifWmHints` / `MwmHints`, `MotifWmInfo` / `MwmInfo`.
  - `MWM_HINTS_*`, `MWM_FUNC_*`, `MWM_DECOR_*`, `MWM_INPUT_*`, `_XA_MOTIF_*` atom names.
- **Dependencies:** X11 `Window` type; consumed by other winex11.drv code that sets `_MOTIF_WM_HINTS`/related properties.
- **Integration role:** Compatibility header for legacy/WM-specific decoration control.
- **Risks/edge cases:** WM support is not guaranteed; hints may be ignored or interpreted differently across compositors/WMs.
- **Study notes:** Pure definitions; real behavior is in callers that set/read these properties.

---

## FILE: `sources/gaming/wine/dlls/winex11.drv/opengl.c`

- **Purpose:** Implements Wine’s X11 OpenGL backend (GLX primary, EGL alternate), including driver init, pixel format enumeration/description, context/surface/pbuffer lifecycle, swap handling, and extension exposure.
- **Important symbols/config:**
  - Init entry: `X11DRV_OpenGLInit`.
  - Backend switch: `use_egl` path (`x11drv_init_egl_platform`, `x11drv_egl_surface_create`) vs GLX path (`dlopen(SONAME_LIBGL)` + `glXGetProcAddressARB`).
  - Pixel format model: `struct glx_pixel_format`, `x11drv_init_pixel_formats`, `x11drv_describe_pixel_format`.
  - Context/surface ops: `x11drv_context_create/destroy`, `x11drv_surface_create/flush/swap`, pbuffer funcs.
  - Extension/swap policy: `x11drv_init_extensions`, `swap_control_method`, OML/MESA/NV/WINE query-renderer hooks.
- **Dependencies:**
  - X11/GLX, optional EGL integration from shared OpenGL driver interface.
  - Wine OpenGL abstractions (`opengl_driver_funcs`, `opengl_drawable`, client surface/composite plumbing).
  - Runtime symbol loading and X error trapping (`X11DRV_expect_error`, `GLXErrorHandler`).
- **Integration role:** Main WGL provider for X11 driver; exposes formats/extensions and executes rendering/present paths used by opengl32/win32u.
- **Risks/edge cases:**
  - Large vendor/extension compatibility surface; many code paths rely on inconsistent GLX reporting.
  - Format filtering by visual depth may hide technically available configs to preserve XCopyArea/composition behavior.
  - Swap interval behavior differs by extension backend; interval `0` handling is partial on SGI path.
  - Fallback/failure leads to OpenGL disablement; app compatibility hinges on robust runtime detection.
- **Study notes:** Start with `X11DRV_OpenGLInit`, then pixel formats, then drawable/context funcs; treat EGL and GLX paths as parallel implementations.

---

## FILE: `sources/gaming/wine/dlls/winex11.drv/palette.c`

- **Purpose:** Implements X11 palette/color translation for Wine GDI: system palette setup, logical↔physical conversion, palette realization/unrealization, and nearest-color/system-entry handling across visual classes.
- **Important symbols/config:**
  - Global palette state: `X11DRV_PALETTE_PaletteFlags`, `COLOR_sysPal`, `X11DRV_PALETTE_PaletteToXPixel`, `X11DRV_PALETTE_XPixelToPalette`, `palette_size`, free-list/gap tracking.
  - Init flow: `X11DRV_PALETTE_Init` with private/shared/fixed/virtual visual handling.
  - Core conversions: `X11DRV_PALETTE_ToPhysical`, `X11DRV_PALETTE_ToLogical`, `X11DRV_PALETTE_GetColor`.
  - Palette object mapping via X context (`palette_context`, `palette_get_mapping`, `palette_set_mapping`), guarded by `palette_mutex`.
- **Dependencies:**
  - X colormap APIs (`XAllocColor`, `XStoreColor`, `XQueryColor`, `XAllocColorCells`).
  - Wine GDI/NtGdi palette APIs (`get_palette_entries`, `NtGdiGetNearestPaletteIndex`, DC palette objects).
  - Visual metadata (`default_visual`, masks, depth, colormap size).
- **Integration role:** Central color path for non-TrueColor and compatibility cases; used by pens/brushes/bitmaps/window surfaces needing X pixel values.
- **Risks/edge cases:**
  - Complex shared-colormap allocation heuristics can degrade under low-color pressure.
  - Multiple visual modes (fixed/virtual/private/shared) produce divergent behavior and hard-to-reproduce bugs.
  - Some paths rely on legacy assumptions (<=256 mappings, gap mechanics, static tables).
  - Concurrency correctness depends on consistent `palette_mutex` coverage.
- **Study notes:** Understand mode flags first (`FIXED`, `VIRTUAL`, `PRIVATE`), then map-building functions, then runtime conversion/realization APIs.

---

## FILE: `sources/gaming/wine/dlls/winex11.drv/pen.c`

- **Purpose:** Selects/configures pen state in X11 device context, including width conversion, dash pattern derivation (stock and user styles), and DC pen color updates.
- **Important symbols/config:**
  - `X11DRV_SelectPen` fills `physDev->pen` fields from `LOGPEN`/`EXTLOGPEN`.
  - `get_user_dashes` normalizes PS_USERSTYLE patterns (removes zeros, clamps to `MAX_DASHLEN`/255).
  - Dash templates for classic and geometric/extended pens; optional width scaling for extended non-user patterns.
  - `X11DRV_SetDCPenColor` updates cached pixel when `DC_PEN` is active.
- **Dependencies:**
  - GDI pen object introspection (`NtGdiExtGetObjectW`, `NtGdiGetDCDword`).
  - Palette conversion (`X11DRV_PALETTE_ToPhysical`).
  - X11DRV device helpers (`get_x11drv_dev`, unit conversion `X11DRV_XWStoDS`).
- **Integration role:** Feeds line rendering state for drawing primitives in X11 backend.
- **Risks/edge cases:**
  - Extended-pen parsing depends on object size correctness; malformed styles can collapse oddly.
  - Dash scaling/clamping to `char` may distort very large or high-DPI custom styles.
- **Study notes:** Follow `X11DRV_SelectPen` top-to-bottom; it is effectively the full state machine.

---

## FILE: `sources/gaming/wine/dlls/winex11.drv/vulkan.c`

- **Purpose:** Provides minimal Vulkan driver glue for X11: creates Xlib surfaces, maps Win32<->Unix extension expectations, and reports presentation support.
- **Important symbols/config:**
  - Init entry: `X11DRV_VulkanInit` (version gate + function table return).
  - Surface creation: `X11DRV_vulkan_surface_create` uses `x11drv_client_surface_create` + `vkCreateXlibSurfaceKHR`.
  - Capability bridge: `X11DRV_map_instance_extensions`, `X11DRV_map_device_extensions` map Win32 external-* extensions to fd-based Unix counterparts and vice versa.
  - Presentation check: `X11DRV_get_physical_device_presentation_support`.
- **Dependencies:**
  - Vulkan loader/driver interfaces (`wine/vulkan.h`, `wine/vulkan_driver.h`).
  - X11 display/visual globals and client-surface abstraction.
- **Integration role:** winex11.drv Vulkan backend handed to win32u Vulkan layer via `vulkan_driver_funcs`.
- **Risks/edge cases:**
  - Error mapping is coarse (`VK_ERROR_OUT_OF_HOST_MEMORY` for surface failures).
  - Relies on host Vulkan instance having required Xlib KHR entry points/extensions.
- **Study notes:** Small, table-driven file; easiest path is read init, then surface create, then extension mapping logic.

