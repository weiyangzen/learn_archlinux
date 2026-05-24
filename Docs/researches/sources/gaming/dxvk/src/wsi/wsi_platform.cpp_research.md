# Research: sources/gaming/dxvk/src/wsi/wsi_platform.cpp

Source group: `group-017831-5e2cc71c5795`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/src/wsi/meson.build`
- **Purpose:** Defines the `wsi` static library build unit and its dependency wiring.
- **Important symbols/config:** `wsi_src` (platform + backend source list), `wsi_deps`, `platform == 'windows'` branch, `wsi_lib`, `wsi_dep`.
- **Dependencies:** Always `dep_displayinfo`; Windows adds `setupapi`; non-Windows adds partial compile/include deps from SDL3/SDL2/GLFW.
- **Integration role:** Produces a reusable Meson dependency (`wsi_dep`) that other DXVK targets can link against.
- **Risks:** Source list is manual; backend macro/build-option mismatch can produce compile or link errors. Non-Windows branch assumes SDL/GLFW dependency objects exist even if backend is unused.

## `sources/gaming/dxvk/src/wsi/wsi_edid.cpp`
- **Purpose:** Parses EDID blobs into `WsiDisplayMetadata` (primaries, white point, luminance, HDR capability).
- **Important symbols/config:** `parseColorimetryInfo`, `di_info_parse_edid`, CTA extension scan, `supportsST2084` predicate.
- **Dependencies:** `libdisplay-info` C API (`info.h`, `edid.h`, `cta.h`), DXVK logging (`Logger::err`) and string formatting.
- **Integration role:** Supplies monitor metadata used by WSI/HDR presentation logic.
- **Risks:** No explicit guard for empty EDID input; relies on library null checks. `supportsST2084` is strict (requires chroma + BT.2020 RGB + HDR metadata + PQ), so partially valid HDR displays may be treated as non-HDR.

## `sources/gaming/dxvk/src/wsi/wsi_edid.h`
- **Purpose:** Declares EDID data/metadata types, parser API, and normalization fallback policy.
- **Important symbols/config:** `WsiEdidData`, `WsiDisplayMetadata`, `parseColorimetryInfo`, `NormalizeDisplayMetadata(bool isHDR, ...)`.
- **Dependencies:** STL containers/types only in header; consumed by monitor/platform code.
- **Integration role:** Central contract for HDR/colorimetry data exchanged across WSI layers.
- **Risks:** `WsiDisplayMetadata` fields are uninitialized unless caller zero-initializes; normalization assumes `0.0f` means missing data (valid zero-valued input cannot be distinguished from absent input).
- **Study notes:** Fallback values mirror DXGI behavior for broken EDIDs; SDR falls back to Rec.709 primaries, HDR to P3 primaries.

## `sources/gaming/dxvk/src/wsi/wsi_monitor.h`
- **Purpose:** Declares monitor enumeration/query APIs and display mode/EDID access helpers.
- **Important symbols/config:** `WsiRational`, `WsiMode`, overloaded `enumMonitors(...)`, `getDisplayMode`/`getCurrentDisplayMode`/`getDesktopDisplayMode`, `getMonitorEdid`.
- **Dependencies:** `windows.h` (`HMONITOR`, `RECT`, `LUID`, `WCHAR`), `wsi_edid.h`.
- **Integration role:** Public monitor-facing WSI interface used by swapchain/window management and HDR metadata flow.
- **Risks:** Windows types are hard-coded in interface, reducing portability abstraction. `getMonitorClientSize` does not check `getDesktopCoordinates` return value before computing dimensions.

## `sources/gaming/dxvk/src/wsi/wsi_platform.cpp`
- **Purpose:** Implements global WSI driver bootstrap/dispatch and forwards all monitor/window/surface calls to active backend.
- **Important symbols/config:** `s_driver`, `s_refcount`, `wsiBootstrap[]`, `DXVK_WSI_DRIVER` env hint, `init()`/`quit()` lifecycle.
- **Dependencies:** Backend bootstraps (`Win32WSI`, `Sdl3WSI`, etc.), `util_env`, `util_error`, monitor/window interfaces.
- **Integration role:** Runtime router selecting concrete WSI backend, then acting as façade for callers.
- **Risks:** Global mutable state is not synchronized (thread-safety concern). API calls assume `init()` already succeeded; otherwise `s_driver` dereference would crash. Backend selection is exact string match and fails hard if misconfigured.

## `sources/gaming/dxvk/src/wsi/wsi_platform.h`
- **Purpose:** Defines abstract `WsiDriver` interface and bootstrap contract for backend implementations.
- **Important symbols/config:** `class WsiDriver` pure virtual methods; `WsiBootstrap { name, createDriver }`; conditional extern bootstraps per macro.
- **Dependencies:** `wsi_window.h` (and transitively monitor/vulkan/windows types), STL vector/string.
- **Integration role:** Core polymorphic boundary between generic WSI call sites and platform-specific implementations.
- **Risks:** Typo-like parameter names (`pWeight`, `weight`) in virtual signatures are harmless semantically but increase maintenance confusion. Interface enforces broad platform API surface, so each backend must fully implement even partially relevant calls.

## `sources/gaming/dxvk/src/wsi/wsi_window.h`
- **Purpose:** Declares window/fullscreen/surface operations and per-backend saved window state struct.
- **Important symbols/config:** `DxvkWindowState` conditional members (`win`, `sdl3`), window control APIs (`resizeWindow`, fullscreen enter/leave, occlusion/minimize checks), `createSurface`.
- **Dependencies:** `windows.h`, `wsi_monitor.h`, Vulkan loader declarations.
- **Integration role:** Public WSI window contract used by swapchain/presentation logic; implemented by chosen backend driver.
- **Risks:** Windows handle types in interface for non-Windows backends rely on compatibility typedef strategy elsewhere. Same naming issue (`pWeight`/`weight`) appears here; may cause reader error during implementation review.
- **Study notes:** State persistence differs by backend: Win32 stores style/rect; SDL3 stores fullscreen mode; SDL2/GLFW keep no extra state here.

