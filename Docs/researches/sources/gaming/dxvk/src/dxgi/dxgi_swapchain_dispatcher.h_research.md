# Research: sources/gaming/dxvk/src/dxgi/dxgi_swapchain_dispatcher.h

Source group: `group-017809-35e5c27c028c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/dxgi/dxgi.def`
- **Purpose:** Windows module-definition file for `DXGI.DLL` exports with fixed ordinals.
- **Key symbols/config:** Exports `CreateDXGIFactory`, `CreateDXGIFactory1`, `CreateDXGIFactory2`, `DXGIDeclareAdapterRemovalSupport`, `DXGIGetDebugInterface1` with specific ordinal numbers.
- **Dependencies/integration:** Consumed by linker on Windows (`vs_module_defs` in Meson) to keep ABI/loader compatibility.
- **Risks:** Changing ordinals or removing entries can break apps importing by ordinal.
- **Study notes:** Compare with `dxgi_main.cpp` implementations and `dxgi.sym` for non-Windows export parity.

### `sources/gaming/dxvk/src/dxgi/dxgi.sym`
- **Purpose:** ELF symbol version script controlling exported symbols on non-Windows builds.
- **Key symbols/config:** Marks the same 5 DXGI entry points as `global`; all other symbols `local`.
- **Dependencies/integration:** Passed via linker arg `-Wl,--version-script` in Meson for Linux/Wine targets.
- **Risks:** Missing export causes runtime loader failures; over-exporting increases ABI surface.
- **Study notes:** Keep synchronized with `dxgi.def` and `dxgi_main.cpp`.

### `sources/gaming/dxvk/src/dxgi/dxgi_adapter.cpp`
- **Purpose:** Implements DXGI adapter COM object and Vulkan interop adapter wrapper.
- **Important symbols/config:**
  - `DxgiAdapter` (`IDXGIAdapter4` via `IDXGIDXVKAdapter`) plus `DxgiVkAdapter` (`IDXGIVkInteropAdapter`).
  - `CheckInterfaceSupport` fakes/sets UMD version (vendor-specific path for Nvidia).
  - `EnumOutputs` uses monitor enumeration filtered by adapter LUID(s), with fallback mode.
  - Video memory APIs: `QueryVideoMemoryInfo`, `SetVideoMemoryReservation`, budget change event registration thread.
  - `GetAdapterDesc()` applies `DxgiOptions` (vendor/device spoofing, memory clamping, HDR-related adapter visibility behavior).
- **Dependencies:** `DxgiFactory`, `DxvkAdapter`, `wsi_monitor`, `dxgi_options`, Vulkan heap info.
- **Integration role:** Central bridge between DXVK physical adapters and DXGI app-facing adapter semantics.
- **Risks:**
  - Behavioral divergence from Windows in memory reservation/event semantics.
  - Vendor/device spoofing can affect feature detection and game paths.
  - Event-thread lifetime/concurrency correctness depends on cookie/map synchronization.
- **Study notes:** Key file for GPU identity, monitor mapping, and memory-report compatibility hacks.

### `sources/gaming/dxvk/src/dxgi/dxgi_adapter.h`
- **Purpose:** Declares adapter classes and public/private DXGI-facing interfaces.
- **Important symbols/config:**
  - `DxgiVkAdapter` forwards COM lifetime and exposes Vulkan handles.
  - `DxgiAdapter` methods for descriptors, output enum, memory budget/reservation, event callbacks.
  - State: `m_memReservation[2]`, `m_eventMap`, `m_eventThread`, cached `m_desc`.
- **Dependencies:** `dxgi_interfaces.h`, `dxgi_output.h`, DXVK smart pointers, DXVK threading primitives.
- **Integration role:** Defines COM contract and state model used by `dxgi_factory` and `dxgi_swapchain`.
- **Risks:** Threaded event map and manual cookie/event management are error-prone if extended.
- **Study notes:** Header mirrors DXGI 1.x adapter API coverage and where stubs are intentionally left.

### `sources/gaming/dxvk/src/dxgi/dxgi_enums.cpp`
- **Purpose:** Stringification for `DXGI_FORMAT` values (`operator<<`) for logging/debug.
- **Important symbols/config:** Large `switch` using `ENUM_NAME(...)` macro and `ENUM_DEFAULT`.
- **Dependencies:** `dxgi_enums.h`, enum/log helper macros.
- **Integration role:** Improves diagnostics across DXGI code paths when reporting formats.
- **Risks:** Newly added DXGI formats not listed fall to default text output.
- **Study notes:** Pure debug utility; no runtime behavior impact beyond logs.

### `sources/gaming/dxvk/src/dxgi/dxgi_enums.h`
- **Purpose:** Declares `operator<<` overload for `DXGI_FORMAT`.
- **Dependencies:** `dxgi_include.h`.
- **Integration role:** Enables consistent formatted logging in multiple translation units.
- **Risks:** Minimal.
- **Study notes:** Thin interface header.

### `sources/gaming/dxvk/src/dxgi/dxgi_factory.cpp`
- **Purpose:** Implements DXGI factory object, swapchain creation, adapter enumeration, and Vulkan interop factory.
- **Important symbols/config:**
  - Global singleton `g_dxvkInstance`.
  - `DxgiVkFactory` exposes Vulkan instance and global HDR state getter/setter.
  - `DxgiFactory` constructor detects monitor-to-adapter mapping gaps and enables monitor fallback.
  - `CreateSwapChainBase` probes `IDXGIVkSwapChainFactory` from device, creates `DxgiSurfaceFactory`, wraps in `DxgiSwapChain` then `DxgiSwapChainDispatcher`.
  - Supports many `IDXGIFactory*` interfaces; several methods are stubs (`CoreWindow`, occlusion/stereo events, shared resource LUID, adapter-changed events).
  - `CheckFeatureSupport` currently only handles `DXGI_FEATURE_PRESENT_ALLOW_TEARING` as supported.
- **Dependencies:** `dxgi_surface`, `dxgi_swapchain`, `dxgi_swapchain_dispatcher`, WSI monitor/window helpers, DXVK instance/config.
- **Integration role:** Entry point object created by exported APIs; orchestrates adapters/outputs/swapchains and HDR global state.
- **Risks:**
  - Stubbed APIs may break titles relying on full DXGI behavior.
  - `EnumAdapterByGpuPreference` assumes backend ordering (dedicated first).
  - Dummy composition swapchain path intentionally nonstandard.
- **Study notes:** Core control-plane file; start here to trace factory-to-swapchain lifecycle.

### `sources/gaming/dxvk/src/dxgi/dxgi_factory.h`
- **Purpose:** Declares `DxgiFactory` and interop wrapper `DxgiVkFactory`.
- **Important symbols/config:**
  - `DXVK_VK_GLOBAL_HDR_STATE` struct with serial/color space/metadata.
  - Accessors: `UseMonitorFallback`, `GetDXVKInstance`, `GetOptions`, `GetMonitorInfo`, `GlobalHDRState`.
  - Private `CreateSwapChainBase` encapsulates common swapchain creation flow.
- **Dependencies:** adapter/monitor/options headers, `dxvk_instance`.
- **Integration role:** Defines API surface consumed by `dxgi_main`, `dxgi_swapchain`, `dxgi_output`.
- **Risks:** Broad interface coverage means unimplemented methods must stay consistent with expected HRESULTs.
- **Study notes:** Useful map of factory capabilities and extension/private interop hooks.

### `sources/gaming/dxvk/src/dxgi/dxgi_format.cpp`
- **Purpose:** DXGI↔Vulkan format translation tables plus device-specific remapping logic.
- **Important symbols/config:**
  - Static tables `g_dxgiFormats` and `g_dxgiFamilies` (size 133) encode color/depth/raw formats, aspects, swizzles, compatibility families.
  - `DXGIVkFormatTable` copies tables and patches them based on runtime support:
    - Fallback `D24_UNORM_S8` → `D32_SFLOAT_S8` when unsupported.
    - Fallback `A8_UNORM_KHR` → `R8_UNORM` with alpha swizzle when unsupported.
  - Lookup APIs: `GetFormatInfo`, `GetPackedFormatInfo`, `GetFormatFamily`.
- **Dependencies:** Vulkan format features via `DxvkDevice`, logging.
- **Integration role:** Fundamental for resource/view creation correctness across D3D11/DXGI abstractions.
- **Risks:**
  - Table mistakes cause subtle rendering/copy/aspect bugs.
  - Runtime remapping can differ from app assumptions about exact storage format.
- **Study notes:** High-value correctness hotspot; verify new format additions in both mapping and family tables.

### `sources/gaming/dxvk/src/dxgi/dxgi_format.h`
- **Purpose:** Declares format mapping structs/enums and `DXGIVkFormatTable`.
- **Important symbols/config:**
  - `DXGI_VK_FORMAT_MAPPING`, `DXGI_VK_FORMAT_INFO`, `DXGI_VK_FORMAT_MODE`.
  - `DXGI_VK_FORMAT_FAMILY` with dedup/max size handling.
- **Dependencies:** DXGI includes plus `dxvk_device`/`dxvk_format`.
- **Integration role:** Shared type contract for mapping logic used across DXGI and likely D3D11 components.
- **Risks:** Fixed table size `133` must track enum range assumptions.
- **Study notes:** Read with `.cpp` to understand typeless/depth/raw selection behavior.

### `sources/gaming/dxvk/src/dxgi/dxgi_include.h`
- **Purpose:** Common include umbrella for DXGI module with platform export macro and utility imports.
- **Important symbols/config:** `DLLEXPORT` macro differs for Wine/non-Windows vs Windows; includes COM/log/RC/env helpers and `<dxgi1_6.h>`.
- **Dependencies:** Multiple `util/*` and COM infrastructure headers.
- **Integration role:** Standardizes compilation environment for all DXGI files.
- **Risks:** Macro changes affect exported symbol visibility.
- **Study notes:** Base dependency hub; useful for understanding available shared utilities.

### `sources/gaming/dxvk/src/dxgi/dxgi_interfaces.h`
- **Purpose:** Defines DXVK-private COM interfaces and data structures for DXGI/Vulkan interop.
- **Important symbols/config:**
  - Private interfaces: `IDXGIVkSurfaceFactory`, `IDXGIVkSwapChain(1/2)`, `IDXGIVkSwapChainFactory`, `IDXGIDXVKAdapter`, `IDXGIDXVKDevice`, `IDXGIVkMonitorInfo`, `IDXGIVkInteropSurface/Device/Device1/Adapter/Factory/Factory1`.
  - Data structs for monitor state, HDR metadata, frame stats.
  - Non-MSVC UUID declarations via `__CRT_UUID_DECL`.
- **Dependencies:** Vulkan types (`dxvk_include.h`), WSI EDID metadata, DXGI format/include.
- **Integration role:** Internal ABI between DXGI frontend and backend presenter/device pieces.
- **Risks:** UUID/interface signature drift breaks QI-based interoperability.
- **Study notes:** Key contract file for module boundaries; changes require coordinated updates across implementations.

### `sources/gaming/dxvk/src/dxgi/dxgi_main.cpp`
- **Purpose:** Implements exported DXGI DLL entry functions and factory creation helper.
- **Important symbols/config:**
  - Global logger instance (`dxgi.log`).
  - `createDxgiFactory` catches `DxvkError` and returns `E_FAIL`.
  - Exported stubs: `DXGIDeclareAdapterRemovalSupport` (one-time `S_OK`, then `DXGI_ERROR_ALREADY_EXISTS`), `DXGIGetDebugInterface1` returns `E_NOINTERFACE`.
- **Dependencies:** `DxgiFactory`, `DLLEXPORT` macro, logging.
- **Integration role:** External ABI entrypoint bound by `.def`/`.sym`.
- **Risks:** Stubbed debug interface may affect tooling expecting DXGI debug objects.
- **Study notes:** Minimal but critical for loader/API compatibility.

### `sources/gaming/dxvk/src/dxgi/dxgi_monitor.cpp`
- **Purpose:** Implements global per-monitor state manager and color space policy helpers.
- **Important symbols/config:**
  - `DxgiMonitorInfo` stores monitor map with mutex and atomic global color space.
  - `AcquireMonitorData`/`ReleaseMonitorData` expose lock-based access pattern.
  - `PuntColorSpace` only allows changes when default starts in SDR (mirrors Windows HDR-toggle behavior constraints).
  - `GetMonitorFormatBpp` maps swapchain formats to bits-per-pixel; unknown defaults to 32 with warning.
- **Dependencies:** `DxgiOptions`, logger.
- **Integration role:** Shared monitor metadata backend used by outputs/swapchains.
- **Risks:** Manual lock/unlock API can deadlock or leak lock if misused by callers.
- **Study notes:** Important concurrency and HDR state semantics file.

### `sources/gaming/dxvk/src/dxgi/dxgi_monitor.h`
- **Purpose:** Declares monitor info COM class plus display mode conversion utilities.
- **Important symbols/config:**
  - `DxgiMonitorInfo` methods for monitor data lifecycle and color space control.
  - Inline `ConvertDisplayMode` conversions between `wsi::WsiMode` and `DXGI_MODE_DESC1`.
- **Dependencies:** `dxgi_interfaces`, `dxgi_options`, WSI monitor types.
- **Integration role:** Glue between WSI mode representations and DXGI-facing APIs.
- **Risks:** Hardcoded format in WSI→DXGI conversion (`R8G8B8A8_UNORM_SRGB`, `FIXME`) may misrepresent actual scanout format.
- **Study notes:** Conversion helpers are used heavily in output/swapchain mode logic.

### `sources/gaming/dxvk/src/dxgi/dxgi_object.h`
- **Purpose:** Template base adding DXGI private-data API support to COM objects.
- **Important symbols/config:** `DxgiObject<Base>` overrides `GetPrivateData`, `SetPrivateData`, `SetPrivateDataInterface` via `ComPrivateData`.
- **Dependencies:** COM base (`ComObject`) and `com_private_data`.
- **Integration role:** Shared inheritance layer for many DXGI classes.
- **Risks:** Centralized behavior; bugs affect all derived objects.
- **Study notes:** Small but foundational for API conformance.

### `sources/gaming/dxvk/src/dxgi/dxgi_options.cpp`
- **Purpose:** Parses runtime/config options controlling DXGI behavior and compatibility workarounds.
- **Important symbols/config:**
  - Parses custom vendor/device IDs from 4-char hex.
  - Detects XeSS modules to force-hide Intel GPU vendor.
  - `DXVK_ENABLE_NVAPI` env toggles Nvidia exposure behavior.
  - HDR auto-disable for certain UE4 DX11 scenarios (`-Win64-Shipping` heuristic + `d3d12` module check + NVAPI condition).
  - Reads options for memory limits, frame pacing, swapchain behavior, GPU hiding tristates.
- **Dependencies:** Config system, env/process/module APIs, logger.
- **Integration role:** Feeds policy decisions used in factory/adapter/swapchain/output flows.
- **Risks:**
  - Heuristic game detection may create false positives/negatives.
  - Vendor spoofing impacts app vendor-specific code paths.
- **Study notes:** Primary compatibility-tuning surface for per-title behavior.

### `sources/gaming/dxvk/src/dxgi/dxgi_options.h`
- **Purpose:** Declares `DxgiOptions` configuration struct.
- **Important symbols/config:** Fields for PCI spoofing, memory limits, GPU hide flags, HDR enable, dummy composition swapchain, frame pacing controls.
- **Dependencies:** `Config`, Vulkan include types.
- **Integration role:** Shared immutable option bundle queried by major DXGI components.
- **Risks:** None direct; semantics live in constructor implementation.
- **Study notes:** Good quick index of exposed `dxgi.*` config knobs.

### `sources/gaming/dxvk/src/dxgi/dxgi_output.cpp`
- **Purpose:** Implements `IDXGIOutput6` behavior: mode enumeration/matching, output descriptors, gamma, frame stats, vblank wait, duplication stubs.
- **Important symbols/config:**
  - `FindClosestMatchingMode1` builds defaults from active mode, applies options (`forceRefreshRate`), filters/sorts candidate modes.
  - `GetDesc1` reports monitor geometry/name and HDR metadata/colorspace from shared monitor info.
  - `GetDisplayModeList1` filters by interlacing and BPP compatibility.
  - `WaitForVBlank` is approximate, based on computed refresh period and sleep.
  - `CacheMonitorData` initializes monitor metadata (EDID parse + normalization + frame stat seeds).
- **Dependencies:** `DxgiAdapter`, `DxgiFactory`, `DxgiSwapChain`, WSI monitor/window/EDID functions, time utilities.
- **Integration role:** Represents physical outputs to applications and shares monitor state with swapchains.
- **Risks:**
  - Several APIs are stubs (`DisplaySurfaceData`, duplication, overlay checks).
  - Timing/frame statistics are documented as potentially inaccurate.
  - Mode filtering assumptions may differ from native edge cases.
- **Study notes:** Critical for fullscreen mode selection and HDR/display metadata behavior.

### `sources/gaming/dxvk/src/dxgi/dxgi_output.h`
- **Purpose:** Declares `DxgiOutput` class and gamma helpers/constants.
- **Important symbols/config:** `DXGI_VK_GAMMA_CP_COUNT=1024`, `GammaControlPointLocation`, extensive DXGI output method declarations, private `FilterModesByDesc` and `CacheMonitorData`.
- **Dependencies:** `dxgi_monitor`, `dxgi_object`.
- **Integration role:** API contract consumed by adapter enum and swapchain output lookup.
- **Risks:** Large API surface includes many partially implemented methods.
- **Study notes:** Read with `.cpp` for behavior vs declaration parity.

### `sources/gaming/dxvk/src/dxgi/dxgi_surface.cpp`
- **Purpose:** Implements internal Vulkan surface factory (`IDXGIVkSurfaceFactory`) for swapchain creation.
- **Important symbols/config:**
  - Holds loader proc and window handle.
  - Creates dummy window when no HWND supplied (Windows-only), with one-time class registration.
  - `CreateSurface` delegates to `wsi::createSurface`.
- **Dependencies:** `wsi_window`, Win32 APIs (guarded by `_WIN32`).
- **Integration role:** Used by `DxgiFactory::CreateSwapChainBase` to instantiate backend presenter surfaces.
- **Risks:** Dummy window creation/cleanup failure paths only log; callers must tolerate null/failed surfaces.
- **Study notes:** Small adapter layer between DXGI and platform surface creation.

### `sources/gaming/dxvk/src/dxgi/dxgi_surface.h`
- **Purpose:** Declares `DxgiSurfaceFactory`.
- **Important symbols/config:** Constructor accepts Vulkan loader proc + HWND, implements `QueryInterface` and `CreateSurface`, tracks dummy-window ownership.
- **Dependencies:** COM object base, Vulkan loader types, `dxgi_interfaces`.
- **Integration role:** Internal factory interface used during swapchain backend setup.
- **Risks:** Minimal; behavior mostly in `.cpp`.
- **Study notes:** Straightforward helper class.

### `sources/gaming/dxvk/src/dxgi/dxgi_swapchain.cpp`
- **Purpose:** Implements main `IDXGISwapChain4` frontend behavior over internal presenter interface.
- **Important symbols/config:**
  - Construction wires adapter, optional presenter v1/v2 extensions, monitor info, fullscreen init, color-space init, frame-rate control options.
  - `PresentBase` handles sync interval validation, option overrides, HDR state sync, occlusion/fullscreen logic, monitor frame-stat updates.
  - Fullscreen transitions: `EnterFullscreenMode`/`LeaveFullscreenMode`/`ChangeDisplayMode`/`RestoreDisplayMode`.
  - Resize paths propagate to presenter `ChangeProperties`.
  - HDR/colorspace: `CheckColorSpaceSupport`, `SetColorSpace1`, `SetHDRMetaData`, `UpdateGlobalHDRState`, `UpdateColorSpace`.
  - Timing controls via `SetTargetFrameRate` (presenter v2), including windowed/fullscreen logic and latency-control heuristics.
- **Dependencies:** factory/output/monitor, presenter interfaces, WSI window/monitor, D3D12 interface probe.
- **Integration role:** Core runtime object applications use for presentation; coordinates WSI, presenter backend, monitor state, and DXGI semantics.
- **Risks:**
  - Many edge-case/state transitions (fullscreen/occlusion/mode changes) are complex.
  - Some methods are stubs (`CoreWindow`, rotation/background, etc.).
  - Frame stats and vblank estimates are approximate.
- **Study notes:** Highest behavior complexity in DXGI frontend; priority target for regression analysis.

### `sources/gaming/dxvk/src/dxgi/dxgi_swapchain.h`
- **Purpose:** Declares swapchain class state and API methods.
- **Important symbols/config:**
  - Dual-lock model: `m_lockWindow` (recursive) and `m_lockBuffer`.
  - Tracks descriptors, presenter interfaces, monitor linkage, fullscreen state, frame-rate/HDR state, D3D12 detection.
  - Private helpers for monitor data access and mode/color management.
- **Dependencies:** interfaces, monitor/object bases, WSI helpers, time utilities.
- **Integration role:** Defines internal state machine backing most DXGI presentation semantics.
- **Risks:** Shared mutable state and multiple locks require disciplined lock ordering.
- **Study notes:** Useful blueprint before reading implementation control flow.

### `sources/gaming/dxvk/src/dxgi/dxgi_swapchain_dispatcher.h`
- **Purpose:** Wrapper/dispatcher around real `IDXGISwapChain4` to harden against use-after-free and preserve expected memory layout quirks.
- **Important symbols/config:**
  - Forwards almost all methods to `m_dispatch`.
  - Custom `Release`: when underlying refcount reaches zero, nulls `m_dispatch` then deletes wrapper.
  - Keeps raw `m_device` pointer intentionally unrefcounted for compatibility with mod engines expecting pointer layout.
- **Dependencies:** `dxgi_swapchain.h`, logging helpers/macros.
- **Integration role:** Returned by factory instead of raw swapchain object.
- **Risks:**
  - Raw pointer compatibility hack (`m_device`) is non-owning.
  - Post-release behavior is defensive but still depends on callers not racing stale pointers.
- **Study notes:** Important for understanding lifetime behavior seen by hostile/buggy applications.

### `sources/gaming/dxvk/src/dxgi/meson.build`
- **Purpose:** Build script for DXGI shared library target.
- **Important symbols/config:**
  - Source list, resource compilation (`version.rc`).
  - Non-Windows link version script (`dxgi.sym`), Windows module defs via `vs_module_defs`.
  - Builds `dxgi_dll`, exports `dxgi_dep`, generates pkg-config metadata on non-Windows.
- **Dependencies:** `dxvk_dep`, include dirs, `dxvk_so_version`.
- **Integration role:** Encodes platform-specific export/link behavior matching `.def`/`.sym`.
- **Risks:** Misconfigured symbol export/link args can cause runtime loading/API visibility failures.
- **Study notes:** Check here when ABI/export discrepancies appear across platforms.

### `sources/gaming/dxvk/src/dxgi/version.rc`
- **Purpose:** Windows version resource metadata for `dxgi.dll`.
- **Important symbols/config:** File/product version `10.0.17763.1`, description strings, company/product fields.
- **Dependencies:** Resource compiler (`wrc_generator` in Meson).
- **Integration role:** Embeds Windows-visible DLL metadata; helps compatibility/inspection tools.
- **Risks:** Mostly cosmetic/metadata, but mismatched naming/version can confuse app diagnostics.
- **Study notes:** Mirrors Windows DXGI-style versioning expectations rather than functional behavior.

