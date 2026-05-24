# Research: sources/gaming/wine/dlls/winemac.drv/cocoa_status_item.m

Source group: `group-019747-95df7e4b713e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_status_item.m`
- **Purpose:** Implements a custom Cocoa menu bar status item view (`WineStatusItem`) and bridges macOS mouse activity on that item into Wine macdrv events.
- **Key symbols/config:**
  - `WineStatusItem : NSView` with `item`, `queue`, `trackingArea`, `image`.
  - Event posting via `macdrv_create_event()` for `STATUS_ITEM_MOUSE_BUTTON` and `STATUS_ITEM_MOUSE_MOVE`.
  - Public C bridge API: `macdrv_create_status_item`, `macdrv_destroy_status_item`, `macdrv_set_status_item_image`, `macdrv_set_status_item_tooltip`.
  - Main-thread marshaling through `OnMainThread` / `OnMainThreadAsync`.
- **Dependencies:**
  - Cocoa/AppKit (`NSStatusBar`, `NSStatusItem`, `NSTrackingArea`, `NSImage`).
  - macdrv event system (`cocoa_event.h`, `macdrv_cocoa.h`).
  - Coordinate conversion helper `cgpoint_win_from_mac`.
- **Integration role:** Provides tray/status-icon behavior used by Wine apps, with event queue handoff into the Win32-side notifier logic.
- **Risks:**
  - Manual memory management and async destruction increase lifetime/race sensitivity.
  - Uses a deliberate retain cycle (`item.view = self`) that must be broken in `removeFromStatusBar`.
  - Pending queued events for destroyed items are explicitly filtered; missing this would cause use-after-free.
- **Study notes:** Good reference for macdrv’s pattern of `CGImageRef` retain/release across async UI blocks and queue event coalescing/discard.

### FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_window.h`
- **Purpose:** Declares core Cocoa window class `WineWindow` used by macdrv to represent Win32 windows on macOS.
- **Key symbols/config:**
  - Extensive state flags: disabled, foreground policy, fullscreen, maximize/minimize/order-out transitions, drag tracking, resize tracking, IME state, transparency/shaping state.
  - Key API: `minimumLevelForActive:`, `updateFullscreen`, `postKeyEvent:`, `postBroughtForwardEvent`, `ancestorWineWindow`, `updateForCursorClipping`, `setRetinaMode:`.
  - Property `presentsVisibleContent` captures visibility semantics including child windows and empty shape.
- **Dependencies:**
  - AppKit and QuartzCore.
  - Forward reference to `WineEventQueue`.
- **Integration role:** Contract surface for the implementation in `cocoa_window.m`; central type for window lifecycle, input routing, and compositor interaction.
- **Risks:** State richness implies many ordering invariants across fullscreen/minimize/parent-child transitions.
- **Study notes:** Use this header as a map before reading `cocoa_window.m`; flags here correspond directly to complex transition branches there.

### FILE: `sources/gaming/wine/dlls/winemac.drv/cocoa_window.m`
- **Purpose:** Main macOS windowing implementation for Wine: creates/manages Cocoa windows/views, translates Cocoa events to macdrv events/queries, handles rendering paths (bitmap/OpenGL/Metal), window hierarchy, fullscreen, drag/drop, IME, and retina behavior.
- **Key symbols/config:**
  - Helper functions: `style_mask_for_features`, modifier normalization (`fix_*modifiers*`, `adjusted_modifiers_for_settings`), `stage_manager_enabled`.
  - Classes:
    - `WineDisplayLink`: per-display CVDisplayLink throttling and redraw driving.
    - `WineContentView`: layer-backed content, shape/color image composition, GL context tracking, IME (`NSTextInputClient`), backing-size storage.
    - `WineMetalView`: CAMetalLayer hosting.
    - `WineWindow`: NSPanel subclass containing most policy/translation logic.
  - Critical globals/config usage: `retina_on`, `gl_surface_mode`, option/command remap flags, cursor clipping flags, topmost/floating policies.
  - C entrypoints: many `macdrv_*` functions for create/destroy/order/frame/title/state/features/shape/alpha/focus/view tree/GL/Metal/IME helpers.
- **Dependencies:**
  - Cocoa/AppKit, CoreVideo, QuartzCore, Metal, CoreGraphics.
  - macdrv bridge headers (`macdrv_cocoa.h`, `cocoa_app.h`, `cocoa_event.h`, `cocoa_opengl.h`).
  - Dynamic symbol lookup for `CGWindowListCreateImageFromArray`.
- **Integration role:** Core bridge layer between Wine server/user32 side and native macOS window server/UI toolkit.
- **Risks:**
  - Heavy async main-thread dispatch with manual retain/release.
  - Private API use (`_setPreventsActivation:`, `_displayChanged`) may break with OS changes.
  - Complex event coalescing/discard logic can regress focus/minimize/fullscreen ordering.
  - Stage Manager and fullscreen special-casing can diverge across macOS versions.
- **Study notes:** Read in slices: creation/state transitions, event overrides, delegate callbacks, then C wrappers. Parent/child latent relationship logic is critical for z-order correctness.

### FILE: `sources/gaming/wine/dlls/winemac.drv/display.c`
- **Purpose:** Handles monitor/display mode enumeration, selection, change requests, gamma ramps, and propagation of display-change notifications.
- **Key symbols/config:**
  - `display_mode_descriptor` persists original mode identity (size, pixel encoding, refresh, flags) in Wine registry volatile keys.
  - Mode filtering/selection pipeline:
    - `copy_display_modes()` with duplicate low-res mode inclusion + dedupe preference logic.
    - `mode_is_preferred()` and `mode_compare()` ranking.
    - `find_best_display_mode()` for `ChangeDisplaySettings`.
  - Retina interactions via `retina_enabled` and `check_retina_status()`.
  - Exported driver ops: `macdrv_ChangeDisplaySettings`, `macdrv_GetDeviceGammaRamp`, `macdrv_SetDeviceGammaRamp`, `macdrv_UpdateDisplayDevices`, `macdrv_displays_changed`.
- **Dependencies:**
  - CoreGraphics display APIs.
  - Wine registry/Nt APIs, user/gdi structs (`DEVMODEW`, monitor/adapter/gpu structs).
- **Integration role:** Supplies mode lists/current modes to GDI device manager and applies mode switches for Win32 display APIs.
- **Risks:**
  - Non-primary adapter changes and detaching are explicitly unsupported.
  - Mode matching depends on refresh/flag/pixel-encoding heuristics; edge displays may fail strict match.
  - Registry snapshot assumptions drive retina/original-mode behavior.
- **Study notes:** The original-mode registry snapshot is key to understanding why some retina/native modes are exposed or preferred.

### FILE: `sources/gaming/wine/dlls/winemac.drv/dllmain.c`
- **Purpose:** DLL entry and process initialization for macdrv; registers callbacks for app icon extraction and app quit negotiation.
- **Key symbols/config:**
  - `process_attach()` performs `__wine_init_unix_call()`, loads localized menu strings, calls `MACDRV_CALL(init, ...)`.
  - Quit flow:
    - `macdrv_app_quit_request` enumerates process windows and dispatches `WM_QUERYENDSESSION` then `WM_ENDSESSION` asynchronously via `SendMessageCallbackW`.
    - `quit_callback` aggregates responses and calls `quit_reply`.
  - Icon flow:
    - `macdrv_app_icon` parses RT_GROUP_ICON/RT_ICON resources into callback payload entries.
- **Dependencies:**
  - Win32 USER/resource APIs, Unixlib bridge (`MACDRV_CALL`), callback dispatch to mac side.
- **Integration role:** Bootstraps macdrv runtime and mediates Cocoa quit requests with Win32 session-end semantics.
- **Risks:**
  - Async window enumeration/messaging races with window destruction are handled but still delicate.
  - Reliance on resource correctness; malformed icon groups are partially tolerated.
- **Study notes:** Useful reference for Wine-to-Unix callback plumbing and robust WM_QUERYENDSESSION sequencing.

### FILE: `sources/gaming/wine/dlls/winemac.drv/event.c`
- **Purpose:** Central event dispatcher from macdrv queue to Win32-facing handlers; also handles IME text update events and drag/drop query processing.
- **Key symbols/config:**
  - `dbgstr_event()` event-name mapping for all `NUM_EVENT_TYPES`.
  - `get_event_mask()` maps Win32 `QS_*` message mask to macdrv event mask.
  - `macdrv_handle_event()` switch dispatches to subsystem handlers (`mouse`, `keyboard`, `window`, `display`, etc.).
  - Query path: `macdrv_query_event()` handles `QUERY_*` types (drag/drop, pasteboard, resize/min-max).
  - IME globals: `ime_composition_rect`, `ime_composition_rect_mutex`; functions `macdrv_SetIMECompositionRect`, `macdrv_NotifyIMEStatus`.
  - Event pump API: `macdrv_ProcessEvents`.
- **Dependencies:**
  - macdrv queue APIs, NtUser message calls, OLE drag/drop constants.
  - POSIX `poll()` for queue FD readiness.
- **Integration role:** Runtime glue between Cocoa-generated events/queries and Wine USER/IME/drag-drop logic.
- **Risks:**
  - Nested event suppression rules are subtle; changing them can cause reentrancy bugs.
  - Query timeout/ordering behavior must remain consistent with UI thread expectations.
- **Study notes:** Start here to understand end-to-end path from Cocoa event creation to Win32 handler execution.

### FILE: `sources/gaming/wine/dlls/winemac.drv/gdi.c`
- **Purpose:** Registers macdrv as Wine user/GDI driver and implements foundational DC/device-cap behavior.
- **Key symbols/config:**
  - Device metrics cache: `desktop_rect`, `horz_size`, `vert_size`, `device_data_valid`, guarded by `device_data_mutex`.
  - Retina state global: `retina_on`.
  - `macdrv_funcs` vtable wiring for broad driver surface (windowing, input, clipboard, display, OpenGL/Vulkan, IME).
  - DC lifecycle: `macdrv_CreateDC`, `macdrv_CreateCompatibleDC`, `macdrv_DeleteDC`.
  - Capability path: `macdrv_GetDeviceCaps` (doubles `HORZRES`/`VERTRES` when retina-on).
- **Dependencies:**
  - CoreGraphics for display geometry and physical size.
  - Numerous macdrv subsystem entrypoints used in function table.
- **Integration role:** Main registration point consumed by USER/GDI (`init_user_driver`), and shared metrics provider for display-dependent behavior.
- **Risks:**
  - Global cached metrics must be invalidated correctly (`macdrv_reset_device_metrics`) after mode/display changes.
  - `retina_on` affects caps and coordinate assumptions across subsystems.
- **Study notes:** `macdrv_funcs` is the quickest inventory of macdrv features and cross-file entrypoints.

### FILE: `sources/gaming/wine/dlls/winemac.drv/image.c`
- **Purpose:** Converts Windows icon/cursor resources into CoreGraphics images; builds app icon image arrays for Cocoa side.
- **Key symbols/config:**
  - `create_cgimage_from_icon_bitmaps`: renders icon frame into temporary DIBs, detects alpha, builds `CGImage`, synthesizes mask if needed.
  - `create_cgimage_from_icon`: infers icon size (if needed), allocates color/mask DIB sections, delegates conversion.
  - `create_app_icon_images`: invokes dispatch callback (`app_icon_callback`), converts returned icon handles to `CGImage`s, destroys temporary `HICON`s.
- **Dependencies:**
  - Win32 GDI/USER drawing APIs (`NtUserDrawIconEx`, DIB creation).
  - CoreGraphics/CF image/data/provider APIs.
  - Unix callback dispatch (`KeUserDispatchCallback`).
- **Integration role:** Supplies Cocoa/macdrv with native image representations for app/dock icon handling and potentially cursor/icon rendering paths.
- **Risks:**
  - Multiple allocation/handle lifetimes across Win32 and CoreFoundation objects.
  - Alpha-vs-mask fallback logic can affect visual correctness for legacy icon formats.
- **Study notes:** Good example of bridging Win32 raster semantics into CGImage with explicit pixel-format handling.

