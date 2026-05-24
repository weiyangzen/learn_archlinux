# Research: sources/gaming/dxvk/src/wsi/sdl3/wsi_platform_sdl3_funcs.h

Source group: `group-017834-9d813a272254`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/dxvk/src/wsi/sdl3/wsi_monitor_sdl3.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/wsi/sdl3/wsi_monitor_sdl3.cpp)
- Purpose: Implements SDL3-backed monitor enumeration and display-mode queries for `Sdl3WsiDriver`.
- Important symbols/config: `getDefaultMonitor`, `enumMonitors` (index and LUID overloads), `getDisplayName`, `getDesktopCoordinates`, `getDisplayMode`, `getCurrentDisplayMode`, `getDesktopDisplayMode`, `getMonitorEdid`; compiled only under `DXVK_WSI_SDL3`.
- Dependencies: SDL3 display APIs via dynamically loaded proc table (`SDL_GetDisplays`, `SDL_GetDisplayBounds`, mode APIs), handle converters from `native_sdl3.h` (`toHmonitor`/`fromHmonitor`), logging (`Logger`, `str::format`).
- Integration role: Fulfills the monitor-facing virtual methods of `WsiDriver` so higher WSI layers can treat SDL windows like monitor-backed Win32 abstractions.
- Risks: `enumMonitors(adapterLUID...)` ignores adapter filtering; `getDesktopCoordinates` does not check `SDL_GetDisplayBounds` success; `getDisplayName` copies into fixed `WCHAR[32]` without explicit bound clamp; EDID is explicitly unimplemented.
- Study notes: Monitor identity here is SDL-display-ID-centric, with Win32-like names synthesized as `"\\\\.\\DISPLAY<id>"`.

### [sources/gaming/dxvk/src/wsi/sdl3/wsi_platform_sdl3.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/wsi/sdl3/wsi_platform_sdl3.cpp)
- Purpose: Initializes/tears down SDL3 platform backend, resolves SDL entry points dynamically, and registers the SDL3 WSI bootstrap.
- Important symbols/config: `Sdl3WsiDriver` ctor/dtor, `getInstanceExtensions`, `createSdl3WsiDriver`, global `WsiBootstrap Sdl3WSI`; OS-specific SDL soname selection (`SDL3.dll`, `libSDL3.0.dylib`, `libSDL3.so.0`).
- Dependencies: Win32-compatible dynamic loader wrappers (`LoadLibraryA`, `GetProcAddress`, `FreeLibrary`), `DxvkError`, SDL Vulkan helpers (`SDL_Vulkan_LoadLibrary`, `SDL_Vulkan_GetInstanceExtensions`), proc list include file.
- Integration role: Entry point that makes SDL3 a selectable WSI backend and exposes required Vulkan instance extensions upstream.
- Risks: Constructor throws after `SDL_InitSubSystem` failure without explicit `FreeLibrary` cleanup in that path; repeated `getInstanceExtensions` calls repeatedly invoke `SDL_Vulkan_LoadLibrary`; behavior depends on SDL internal lifetime semantics.
- Study notes: The macro-included proc table is a hard ABI contract with SDL3 function signatures.

### [sources/gaming/dxvk/src/wsi/sdl3/wsi_platform_sdl3.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/wsi/sdl3/wsi_platform_sdl3.h)
- Purpose: Declares SDL3 `WsiDriver` implementation and embeds function-pointer table + display-mode conversion helper.
- Important symbols/config: `class Sdl3WsiDriver : WsiDriver`, `HMODULE libsdl`, macro-generated `pfn_*` entries from `wsi_platform_sdl3_funcs.h`, static `convertMode`.
- Dependencies: SDL3 headers, base `wsi_platform.h`, bit helper `bit::lzcnt`, Win32-compatible handle typedef ecosystem.
- Integration role: Contract surface for monitor, window, fullscreen, and Vulkan-surface operations used by the broader DXVK WSI stack.
- Risks: `convertMode` assumes sane pixel-format bit depth; `bitsPerPixel` rounding logic is subtle and easy to regress; parameter naming typo (`pWeight`/`weight`) may confuse readers.
- Study notes: `convertMode` normalizes refresh rate from either rational SDL fields or float fallback, then defaults to `60/1` if absent.

### [sources/gaming/dxvk/src/wsi/sdl3/wsi_platform_sdl3_funcs.h](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/wsi/sdl3/wsi_platform_sdl3_funcs.h)
- Purpose: Single macro list of SDL APIs used by this backend, shared for declaration and dynamic binding.
- Important symbols/config: `SDL_PROC(...)` entries for display/window/fullscreen/Vulkan/init/free calls, followed by `#undef SDL_PROC`.
- Dependencies: Inclusion context defines `SDL_PROC` differently (typedef/member declaration in header; `GetProcAddress` loading in cpp).
- Integration role: Centralizes function surface area and keeps declaration/loading lists consistent.
- Risks: Signature drift against SDL3 ABI/version changes can cause runtime load failures or subtle crashes; missing APIs here silently block new feature use.
- Study notes: This pattern intentionally avoids direct link-time dependency on SDL symbols beyond the base shared library load.

### [sources/gaming/dxvk/src/wsi/sdl3/wsi_window_sdl3.cpp](/home/sansha/Github/learn_archlinux/sources/gaming/dxvk/src/wsi/sdl3/wsi_window_sdl3.cpp)
- Purpose: Implements SDL3-backed window operations, fullscreen transitions, and Vulkan surface creation.
- Important symbols/config: `getWindowSize`, `resizeWindow`, `setWindowMode`, `enterFullscreenMode`, `leaveFullscreenMode`, `restoreDisplayMode`, `getWindowMonitor`, `isWindow`, `isMinimized`, `isOccluded`, `updateFullscreenWindow`, `createSurface`.
- Dependencies: SDL window/fullscreen/Vulkan APIs, native handle converters (`fromHwnd`, `fromHmonitor`, `toHmonitor`), logger utilities.
- Integration role: Provides runtime window-state behavior expected by DXVK swapchain/presenter logic while abstracting SDL-native handles behind Win32-like types.
- Risks: `saveWindowState`/`restoreWindowState` are empty stubs; `isOccluded` hardcoded `false`; no explicit null-window guard before many SDL calls; `createSurface` maps any SDL failure to `VK_ERROR_OUT_OF_HOST_MEMORY` (lossy error mapping).
- Study notes: Fullscreen path uses `SDL_GetClosestFullscreenDisplayMode` only when mode switching is requested, otherwise keeps current mode and just toggles fullscreen state.

