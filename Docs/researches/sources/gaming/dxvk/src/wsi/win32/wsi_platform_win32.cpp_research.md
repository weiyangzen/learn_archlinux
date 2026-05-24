# Research: sources/gaming/dxvk/src/wsi/win32/wsi_platform_win32.cpp

Source group: `group-017835-88daefbd5ab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/wsi/win32/wsi_monitor_win32.cpp`
**Purpose**
Implements Win32 monitor/display queries for `Win32WsiDriver`: monitor enumeration, mode retrieval, desktop bounds, monitor device-path resolution, and EDID fetch from registry via SetupAPI.

**Important symbols / configuration**
- Compile gate: `#if defined(DXVK_WSI_WIN32)`.
- `MonitorEnumInfo`, `MonitorEnumProc`: shared callback state for `EnumDisplayMonitors`.
- `enumMonitors(index)` and `enumMonitors(adapterLUID[], numLUIDs, index)`: generic vs adapter-filtered monitor selection.
- `retrieveDisplayMode` + `convertMode`: Win32 `DEVMODEW` -> internal `WsiMode`.
- `getMonitorDevicePath`: maps GDI source name to target monitor device path via `QueryDisplayConfig` + `DisplayConfigGetDeviceInfo`.
- `getMonitorEdid`: enumerates `GUID_DEVINTERFACE_MONITOR`, matches device path, reads `EDID` registry value.

**Dependencies**
- Win32 display APIs: `GetMonitorInfoW`, `EnumDisplayMonitors`, `EnumDisplaySettingsW`, `GetDisplayConfigBufferSizes`, `QueryDisplayConfig`, `DisplayConfigGetDeviceInfo`.
- Setup/registry APIs: `SetupDi*`, `RegQueryValueExW`, `RegCloseKey`.
- DXVK utilities: `Logger`, `str::format`, `WsiMode`, `WsiEdidData`.

**Integration role**
Provides the monitor/EDID backend used by the Win32 WSI driver for fullscreen mode selection, output identification, and display metadata.

**Risks / caveats**
- `SetupDiGetClassDevsW` handle is not destroyed (`SetupDiDestroyDeviceInfoList` missing): potential resource leak.
- In `getMonitorDevicePath`, `if ((result = GetDisplayConfigBufferSizes(...) != ERROR_SUCCESS))` assigns boolean-like value to `result` due precedence; error code logging/flow can be wrong.
- Broad fallback to unfiltered `enumMonitors(index)` on display-config errors may select a monitor unrelated to requested adapter.
- Duplicate include of `util_string.h` indicates minor hygiene issue.

**Study notes**
- Mirrored-display dedupe uses `(adapter-index, source-id)` set before collecting GDI names.
- EDID path resolution is two-step: `HMONITOR -> GDI source name -> target device path -> SetupAPI interface -> registry EDID`.

---

### `sources/gaming/dxvk/src/wsi/win32/wsi_platform_win32.cpp`
**Purpose**
Registers and instantiates the Win32 WSI backend.

**Important symbols / configuration**
- `Win32WsiDriver::getInstanceExtensions()` returns `VK_KHR_WIN32_SURFACE_EXTENSION_NAME`.
- `createWin32WsiDriver(WsiDriver**)` allocates concrete driver.
- `WsiBootstrap Win32WSI = { "Win32", createWin32WsiDriver }`.

**Dependencies**
- Vulkan instance extension naming.
- WSI bootstrap/driver abstractions from DXVK.

**Integration role**
Acts as the backend registration point so runtime can discover and create the Win32 WSI implementation.

**Risks / caveats**
- No obvious logic risk; straightforward factory/bootstrap.

**Study notes**
- This file is the minimal “platform hook” layer; operational behavior lives in monitor/window implementation files.

---

### `sources/gaming/dxvk/src/wsi/win32/wsi_platform_win32.h`
**Purpose**
Declares `Win32WsiDriver` interface implementation for Win32 platform, monitor, window, fullscreen, and Vulkan surface operations.

**Important symbols / configuration**
- Inherits `WsiDriver`.
- State field: `uint64_t m_lastForegroundTimestamp` for occlusion heuristic.
- Declares monitor APIs (`enumMonitors`, mode queries, `getMonitorEdid`) and window APIs (size/resize/state/fullscreen/surface creation).

**Dependencies**
- `windows.h` types (`HWND`, `HMONITOR`, `RECT`, `WCHAR`, etc.).
- Shared WSI abstractions (`WsiMode`, `WsiEdidData`, `DxvkWindowState`).

**Integration role**
Contract between platform-agnostic WSI logic and Win32-specific behavior implementations in `.cpp` files.

**Risks / caveats**
- Parameter names `pWeight`/`weight` (likely intended `Height`) are naming defects that can mislead maintainers, though ABI/functionality is unaffected.

**Study notes**
- Header makes clear separation: monitor management and window/fullscreen lifecycle are both owned by this backend class.

---

### `sources/gaming/dxvk/src/wsi/win32/wsi_window_win32.cpp`
**Purpose**
Implements Win32 window/fullscreen/display-mode behavior and Vulkan Win32 surface creation.

**Important symbols / configuration**
- `getMonitorDisplayMode` / `setMonitorDisplayMode`: wraps mode query/set with equality short-circuit and retry without frequency if needed.
- `restoreDisplayModeCallback` + `restoreDisplayMode()`: restore each monitor to registry mode.
- Window state ops: `getWindowSize`, `resizeWindow`, `saveWindowState`, `restoreWindowState`.
- Fullscreen transitions: `enterFullscreenMode`, `leaveFullscreenMode`, `updateFullscreenWindow`.
- Occlusion heuristic: `isOccluded()` based on foreground-window timestamp delta (`>100ms`).
- Vulkan surface: `createSurface()` dynamically resolves `vkCreateWin32SurfaceKHR`.

**Dependencies**
- Win32 windowing/display APIs: `GetWindowRect`, `SetWindowPos`, `SetWindowLongW`, `ChangeDisplaySettingsExW`, etc.
- `D3DKMTEscape` with `D3DKMT_ESCAPE_SET_PRESENT_RECT_WINE` from `ntddvdeo` path.
- Vulkan KHR Win32 surface extension function pointer loading.

**Integration role**
Owns runtime window mode switching and fullscreen behavior that DXVK relies on for swapchain presentation semantics on Windows/Wine.

**Risks / caveats**
- `D3DKMT_ESCAPE_SET_PRESENT_RECT_WINE` is environment-specific behavior and may vary by driver/runtime support.
- `isOccluded` heuristic can misclassify non-foreground yet visible windows.
- `leaveFullscreenMode` restores styles only if current styles still match expected pattern (intentional DXGI-like behavior), so app-side style changes can prevent restoration.
- Mode switch retry strategy drops requested refresh rate, which can silently degrade requested mode fidelity.

**Study notes**
- Fullscreen flow combines Win32 style/topmost changes and a WINE-specific present-rect escape.
- Surface creation is defensive: returns `VK_ERROR_FEATURE_NOT_PRESENT` if Win32 surface proc is unavailable.

