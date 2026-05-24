# Research: sources/gaming/dxvk/src/wsi/sdl2/wsi_platform_sdl2_funcs.h

Source group: `group-017833-46d117b58c3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/wsi/sdl2/wsi_monitor_sdl2.cpp`
- **Purpose:** Implements SDL2-backed monitor enumeration and display mode queries for DXVK’s WSI abstraction (`Sdl2WsiDriver` monitor-facing methods).
- **Important symbols/configuration:** `getDefaultMonitor`, `enumMonitors` (with/without adapter LUIDs), `getDisplayName`, `getDesktopCoordinates`, `getDisplayMode`, `getCurrentDisplayMode`, `getDesktopDisplayMode`, `getMonitorEdid`; helpers `roundToNextPow2`, `convertMode`.
- **Dependencies:** SDL display APIs (`SDL_GetDisplayBounds`, `SDL_GetDisplayMode`, `SDL_GetCurrentDisplayMode`, `SDL_GetDesktopDisplayMode`, `SDL_BITSPERPIXEL`), handle conversion helpers (`toHmonitor`/`fromHmonitor`), DXVK logging/string formatting.
- **Integration role:** Bridges SDL display metadata into DXVK/Windows-like WSI types (`HMONITOR`, `RECT`, `WsiMode`) and normalizes BPP to Windows-style padded power-of-two values.
- **Risks:** No SDL error handling in `getDesktopCoordinates`; EDID explicitly unimplemented; LUID-based monitor filtering is ignored (`enumMonitors(adapterLUID...)` just defers to index).
- **Study notes:** Refresh rate is represented as rational `Hz*1000/1000`; display names are synthesized (`\\.\DISPLAYn`) rather than read from SDL/OS.

### `sources/gaming/dxvk/src/wsi/sdl2/wsi_platform_sdl2.cpp`
- **Purpose:** Constructs/destructs the SDL2 WSI platform driver, resolves SDL function pointers dynamically, and exposes required Vulkan instance extensions.
- **Important symbols/configuration:** `Sdl2WsiDriver::Sdl2WsiDriver`, `~Sdl2WsiDriver`, `getInstanceExtensions`, `createSdl2WsiDriver`, global bootstrap `Sdl2WSI`.
- **Dependencies:** Platform loader shims (`LoadLibraryA`, `GetProcAddress`, `FreeLibrary` via compat layer), `DxvkError`, `SDL_vulkan.h`, proc list include `wsi_platform_sdl2_funcs.h`.
- **Integration role:** Registers SDL2 backend into WSI bootstrap system and provides backend-specific Vulkan extension discovery.
- **Risks:** Hardcoded SDL sonames (`FIXME` notes Meson integration gap); `SDL_Vulkan_LoadLibrary(nullptr)` call has no direct return-value check before extension queries.
- **Study notes:** Proc resolution macro is shared with header list, ensuring a single source of required SDL symbols.

### `sources/gaming/dxvk/src/wsi/sdl2/wsi_platform_sdl2.h`
- **Purpose:** Declares `Sdl2WsiDriver` interface implementation for platform, monitor, window, fullscreen, and Vulkan surface operations.
- **Important symbols/configuration:** `libsdl` handle; generated SDL proc typedefs/members via `SDL_PROC`; inline `isDisplayValid`; virtual overrides covering monitor/window lifecycle and surface creation.
- **Dependencies:** `SDL.h`, base `WsiDriver` interface/types (`HMONITOR`, `HWND`, `WsiMode`, `DxvkWindowState`, `WsiEdidData`, Vulkan types).
- **Integration role:** Contract point between DXVK generic WSI layer and SDL2-specific implementation units (`wsi_monitor_sdl2.cpp`, `wsi_window_sdl2.cpp`, platform cpp).
- **Risks:** Header signatures use `pWeight/weight` naming in some methods while implementations use height terminology; this is mostly readability risk but can mislead maintainers.
- **Study notes:** `isDisplayValid` is central guard logic reused throughout monitor/window paths.

### `sources/gaming/dxvk/src/wsi/sdl2/wsi_platform_sdl2_funcs.h`
- **Purpose:** Central macro list of SDL APIs required by this backend; included with different `SDL_PROC` macro definitions to generate declarations and runtime binding code.
- **Important symbols/configuration:** Entries for display mode/query APIs, window mode/fullscreen APIs, window flags/size, Vulkan surface/extension APIs, and `SDL_GetError`.
- **Dependencies:** SDL2 ABI stability for listed symbols; macro consumer context in header/cpp.
- **Integration role:** Prevents drift between declared function pointers and constructor-time `GetProcAddress` loading.
- **Risks:** Missing symbol on target SDL build causes constructor failure and backend unavailability; list must stay synchronized with actual callsites.
- **Study notes:** Ends with `#undef SDL_PROC`, so inclusion order/macro scope is intentional and important.

### `sources/gaming/dxvk/src/wsi/sdl2/wsi_window_sdl2.cpp`
- **Purpose:** Implements SDL2-backed window operations for size, mode switching, fullscreen transitions, monitor lookup, and Vulkan surface creation.
- **Important symbols/configuration:** `getWindowSize`, `resizeWindow`, `setWindowMode`, `enterFullscreenMode`, `leaveFullscreenMode`, `restoreDisplayMode`, `getWindowMonitor`, `isWindow`, `isMinimized`, `isOccluded`, `updateFullscreenWindow`, `createSurface`; no-op stubs for `saveWindowState`/`restoreWindowState`.
- **Dependencies:** SDL window/display/fullscreen/Vulkan APIs, native handle conversion (`fromHwnd`, `fromHmonitor`, `toHmonitor`), DXVK logging.
- **Integration role:** Adapts DXVK’s Win32-like WSI expectations to SDL windowing behavior, including fullscreen policy and Vulkan surface attachment.
- **Risks:** `saveWindowState`/`restoreWindowState` are empty (state restoration behavior gap); fullscreen monitor targeting is marked TODO; `isOccluded` always false; `createSurface` maps SDL failure to `VK_ERROR_OUT_OF_HOST_MEMORY` regardless of actual cause.
- **Study notes:** `setWindowMode` uses `SDL_GetClosestDisplayMode` and currently ignores desired pixel format (`bitsPerPixel` TODO), so mode matching may be incomplete.

