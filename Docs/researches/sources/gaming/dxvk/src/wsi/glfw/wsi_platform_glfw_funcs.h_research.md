# Research: sources/gaming/dxvk/src/wsi/glfw/wsi_platform_glfw_funcs.h

Source group: `group-017832-d86452fa38f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/src/wsi/glfw/wsi_monitor_glfw.cpp`
- **Purpose:** Implements monitor/display-query parts of `GlfwWsiDriver` for the GLFW-backed WSI path (`#if defined(DXVK_WSI_GLFW)`).
- **Important symbols/config:** `getDefaultMonitor`, `enumMonitors`, `getDisplayName`, `getDesktopCoordinates`, `getDisplayMode`, `getCurrentDisplayMode`, `getDesktopDisplayMode`, `getMonitorEdid`; helper `roundToNextPow2`; helper `convertMode(GLFWvidmode, WsiMode*)`.
- **Dependencies:** GLFW monitor APIs (`glfwGetMonitors`, `glfwGetMonitorWorkarea`, `glfwGetVideoMode`, `glfwGetVideoModes`), handle conversion helpers (`toHmonitor`/`fromHmonitor` from native glue), DXVK logging (`Logger`), WSI mode types (`WsiMode`, `WsiRational`).
- **Integration role:** Provides Windows-like monitor/mode abstractions to higher DXVK WSI layers while sourcing data from GLFW.
- **Risks:** `getDisplayMode` dereferences `monitors[displayId]` before validating `displayId`; potential OOB if invalid handle. `getDesktopDisplayMode` is explicitly a placeholder (uses current mode). `getMonitorEdid` unimplemented (returns empty), which may affect apps relying on EDID details.
- **Study notes:** Mode conversion intentionally rounds RGB bit sum to next power-of-two to emulate Windows-style padded BPP reporting.

## `sources/gaming/dxvk/src/wsi/glfw/wsi_platform_glfw.cpp`
- **Purpose:** Initializes/tears down the GLFW WSI driver, dynamically resolves required GLFW symbols, and registers the backend bootstrap.
- **Important symbols/config:** `GlfwWsiDriver::GlfwWsiDriver`, `~GlfwWsiDriver`, `getInstanceExtensions`, `createGlfwWsiDriver`, global `WsiBootstrap GlfwWSI`.
- **Dependencies:** Dynamic loader abstraction (`LoadLibraryA`, `GetProcAddress`, `FreeLibrary`), DXVK error utilities (`DxvkError`, `str::format`), proc list from `wsi_platform_glfw_funcs.h`.
- **Integration role:** Entry point for enabling GLFW backend in DXVK WSI; exposes required Vulkan instance extensions via GLFW.
- **Risks:** Hardcoded GLFW sonames (`glfw.dll`, `libglfw.3.dylib`, `libglfw.so.3`) may fail in nonstandard packaging/layouts. Constructor aborts entire backend on any missing symbol.
- **Study notes:** Uses macro-driven proc loading for consistency; backend creation is failure-safe via exception catch in `createGlfwWsiDriver`.

## `sources/gaming/dxvk/src/wsi/glfw/wsi_platform_glfw.h`
- **Purpose:** Declares `GlfwWsiDriver` interface implementation for platform, monitor, window/fullscreen, and Vulkan surface operations.
- **Important symbols/config:** `class GlfwWsiDriver : public WsiDriver`; `HMODULE libglfw`; macro-expanded function pointers from `wsi_platform_glfw_funcs.h`; inline `isDisplayValid`.
- **Dependencies:** Vulkan loader header, GLFW headers, DXVK WSI base interface (`wsi_platform.h`), Win32-compat handle types (`HMODULE`, `HWND`, `HMONITOR`, etc.).
- **Integration role:** Contract point connecting DXVK generic WSI code to GLFW-specific behavior; method set mirrors required `WsiDriver` hooks.
- **Risks:** Several declarations imply behavior parity with native backends, but implementations are partial/no-op in corresponding `.cpp` (state save/restore, monitor mapping, EDID), so semantic gaps are expected.
- **Study notes:** `isDisplayValid` checks monitor count each call, so monitor hotplug state is read lazily rather than cached.

## `sources/gaming/dxvk/src/wsi/glfw/wsi_platform_glfw_funcs.h`
- **Purpose:** Central list of GLFW symbols required by this backend, consumed via macro expansion for typedef+member declaration and runtime loading.
- **Important symbols/config:** Proc entries for Vulkan surface creation, monitor enumeration/modes, window attrs/sizing, monitor switching, Vulkan support probing.
- **Dependencies:** Include-site macro contract (`GLFW_PROC` must be defined before include and undefined after).
- **Integration role:** Keeps symbol inventory single-sourced across declaration and loader paths, reducing drift.
- **Risks:** Missing any needed GLFW API here causes compile/runtime mismatch; ABI/name differences across GLFW versions directly impact `GetProcAddress` success.
- **Study notes:** This header is intentionally not standalone; it is a macro fragment.

## `sources/gaming/dxvk/src/wsi/glfw/wsi_window_glfw.cpp`
- **Purpose:** Implements window/fullscreen/surface methods for GLFW-backed WSI driver.
- **Important symbols/config:** `getWindowSize`, `resizeWindow`, `saveWindowState`, `restoreWindowState`, `setWindowMode`, `enterFullscreenMode`, `leaveFullscreenMode`, `restoreDisplayMode`, `getWindowMonitor`, `isWindow`, `isMinimized`, `isOccluded`, `updateFullscreenWindow`, `createSurface`.
- **Dependencies:** GLFW window APIs (`glfwGetWindowSize`, `glfwSetWindowSize`, `glfwSetWindowMonitor`, `glfwGetWindowAttrib`, `glfwGetPrimaryMonitor`, `glfwGetVideoMode`, `glfwCreateWindowSurface`), native handle conversion (`fromHwnd`, `fromHmonitor`, `toHmonitor`), Vulkan types.
- **Integration role:** Bridges DXVK window-mode transitions and Vulkan surface creation onto GLFW primitives.
- **Risks:** `setWindowMode` passes `(wantedMode.width, wantedMode.width)` to `glfwSetWindowMonitor` (height likely typo). `enterFullscreenMode` ignores `hMonitor` and uses primary monitor. `getWindowMonitor` hardcodes display `0`. `saveWindowState`/`restoreWindowState` are empty. `isOccluded` always false. These can cause multi-monitor/fullscreen behavior divergence.
- **Study notes:** Current implementation favors minimal functionality over feature parity; several TODOs mark known semantic gaps versus richer native WSI paths.

