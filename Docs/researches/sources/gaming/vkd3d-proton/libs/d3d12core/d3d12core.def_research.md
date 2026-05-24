# Research: sources/gaming/vkd3d-proton/libs/d3d12core/d3d12core.def

Source group: `group-018324-9748ab6fe2ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/libs/d3d12core/d3d12core.def`
- **Purpose**: Windows module definition for `d3d12core.dll`; defines exported ABI surface.
- **Important exports**:
  - `D3D12GetInterface` (function entrypoint for class/interface retrieval).
  - `D3D12SDKVersion DATA PRIVATE` (exports SDK version as data symbol, not function).
- **Integration role**: Keeps export names/stability aligned with expected D3D12Core/Agility-style loading behavior.
- **Risks**:
  - Export list is minimal by design; adding/removing names is ABI-breaking.
  - `DATA PRIVATE` semantics are toolchain/linker-sensitive if build config diverges.

## `sources/gaming/vkd3d-proton/libs/d3d12core/debug.c`
- **Purpose**: Implements a singleton COM-like `ID3D12DeviceRemovedExtendedDataSettings` object (DRED settings stub).
- **Important symbols/config**:
  - `d3d12_dred_settings_instance` + `debug_singleton_lock` control singleton lifetime.
  - Vtable `d3d12_dred_settings_vtbl` implements `IUnknown` + 3 DRED setters.
  - `d3d12_dred_settings_create()` returns shared instance and `AddRef`s it.
  - All DRED setter methods are currently `FIXME_ONCE` stubs.
- **Dependencies**:
  - `vkd3d_debug.h` (logging/macros), `vkd3d_threads.h`/`pthread`, `vkd3d_malloc/free`, Windows-style COM helpers (`IsEqualGUID`, `Interlocked*`).
- **Integration role**: Used by core debug interface path (`GetDebugInterface`) to satisfy DRED interface queries without full implementation.
- **Risks**:
  - `d3d12_dred_settings_create()` does not check allocation failure before init/deref.
  - Behavior is largely stubbed, so callers expecting real DRED behavior get no functional effect.
- **Study notes**:
  - Lifetime model is singleton + refcounted; object is destroyed when refcount hits 0, then recreated on next request.

## `sources/gaming/vkd3d-proton/libs/d3d12core/debug.h`
- **Purpose**: Internal declaration for DRED settings object type and creator.
- **Important symbols**:
  - `typedef ID3D12DeviceRemovedExtendedDataSettings d3d12_dred_settings_iface;`
  - `struct d3d12_dred_settings { iface; LONG refcount; }`
  - `HRESULT d3d12_dred_settings_create(...)`
- **Dependencies**: Pulls in `vkd3d.h` for D3D12/VKD3D types.
- **Integration role**: Shared contract between `main.c` and `debug.c` for DRED object creation.
- **Risks**: Minimal header; mostly reflects that only refcount + interface are stored (no actual DRED policy state).

## `sources/gaming/vkd3d-proton/libs/d3d12core/main.c`
- **Purpose**: Main `d3d12core` implementation: module init, Vulkan loader wiring, device creation, root-signature helpers, debug/control interfaces, exported `D3D12GetInterface`, and `D3D12SDKVersion`.
- **Important symbols/configuration**:
  - **Entrypoints/exports**: `D3D12GetInterface`, `D3D12SDKVersion`.
  - **Core interface**: `IVKD3DCoreInterface` vtable (`CreateDevice`, root-signature serialize/deserialize, debug interface, experimental features, interface forwarding).
  - **Module loading**: `load_modules_once()` + `pthread_once` ensures single Vulkan loader discovery; Windows path prefers `winevulkan.dll` over `vulkan-1.dll`.
  - **Windows adapter mapping**:
    - `d3d12_get_adapter()` maps `IUnknown`/`IDXCoreAdapter`/`IDXGIAdapter`.
    - `d3d12_find_physical_device()` matches DXGI adapter to Vulkan physical device (LUID first, then PCI IDs, fallback first device).
  - **VR/OpenXR extension injection**:
    - Reads OpenVR registry strings.
    - Queries `wineopenxr.dll` extension strings.
    - `parse_extension_list()` tokenizes space-separated extension strings in-place.
  - **Debug control globals**:
    - atomic flags for test mode/out-of-spec behavior/error explosion.
    - per-VUID mute list guarded by mutex.
  - **Factory/configuration COM objects**:
    - `ID3D12DeviceFactory` + `ID3D12DeviceConfiguration1` backed by one shared struct/refcount.
- **Dependencies**:
  - VKD3D core APIs (`vkd3d_create_instance/device`, root signature helpers, atomics, debug utils).
  - Vulkan dynamic loading (`dlopen/dlsym` or Win32 `LoadLibrary/GetProcAddress`).
  - Win32-specific DXGI/DXCore/registry/OpenXR glue.
- **Integration role**:
  - Bridge layer between D3D12-style interface discovery and VKD3D Vulkan backend creation/configuration.
  - Central compatibility shim for Proton/Wine runtime details (env passthrough, VR extension discovery).
- **Risks**:
  - Multiple feature areas are stubbed (`EnableExperimentalFeatures`, parts of factory global-state methods, DRED behaviors).
  - `openxr_vulkan_extensions()` leaks allocated buffer on second call failure path.
  - `UnmuteValidationGlobal()` can underflow counter (uint32 decrement without floor), potentially leaving validation globally muted unintentionally.
  - VUID storage is fixed-size (`char vuid[8]`), so truncation/collision risk for longer IDs.
  - `parse_extension_list()` mutates source strings; callers must provide mutable buffers (currently true here).
- **Study notes**:
  - `d3d12core_GetInterface()` intentionally calls static `d3d12core_D3D12GetInterface()` to avoid recursion/stack overflow through d3d12 forwarding.
  - Static singleton-style interfaces (`d3d12core_interface_instance`, `vkd3d_debug_control_instance`) are returned directly for specific CLSID/IID pairs.

## `sources/gaming/vkd3d-proton/libs/d3d12core/meson.build`
- **Purpose**: Build recipe for `d3d12core` shared library and dependency export.
- **Important configuration**:
  - Sources: `debug.c`, `main.c`.
  - Platform split:
    - Windows: no prefix; deps `vkd3d`, `gdi32`, `dxgi`.
    - Non-Windows: prefix `libvkd3d-proton-`; deps `vkd3d`, `dl`.
  - `.def` handling:
    - `vs_module_defs: 'd3d12core.def'` always set for MSVC/VS-style linking.
    - For non-MSVC Windows, also injects `'d3d12core.def'` via `objects`.
- **Dependencies**: Uses shared include sets (`vkd3d_private_includes`, `vkd3d_public_includes`) and declares `d3d12core_dep`.
- **Integration role**: Ensures platform-correct naming/linking and export behavior for consumers in the broader VKD3D-Proton build graph.
- **Risks**:
  - Export behavior depends on toolchain path (`objects` vs `vs_module_defs`); mismatch can silently drop exports if misconfigured.

