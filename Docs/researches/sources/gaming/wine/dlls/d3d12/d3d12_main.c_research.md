# Research: sources/gaming/wine/dlls/d3d12/d3d12_main.c

Source group: `group-018610-38db8c8a05d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/d3d12/Makefile.in`

- **Purpose**: Defines how Wine builds the `d3d12.dll` module and its import library.
- **Important symbols/config**:
  - `MODULE = d3d12.dll`
  - `IMPORTLIB = d3d12`
  - `IMPORTS = dxgi dxguid wined3d gdi32 user32 uuid win32u`
  - `EXTRAINCL = $(VKD3D_PE_CFLAGS)` (injects VKD3D-related compile flags/includes)
  - `SOURCES = d3d12_main.c`
- **Dependencies**:
  - Build/runtime linkage to DXGI/Wine graphics stack and Win32 system DLLs.
  - VKD3D compile-time flags are required for the C source to compile against vkd3d interfaces.
- **Integration role**:
  - This is the module boundary wiring: one source file provides all exported behavior declared in `.spec`.
- **Risks**:
  - If `VKD3D_PE_CFLAGS` is misconfigured, build failures or ABI mismatches are likely.
  - Single-source implementation means most functionality concentration/risk is in `d3d12_main.c`.
- **Study notes**:
  - Verify where `VKD3D_PE_CFLAGS` is defined in the broader Wine build system.
  - Cross-check import set against actual calls in `d3d12_main.c` for minimal dependency surface.

---

### FILE: `sources/gaming/wine/dlls/d3d12/d3d12.spec`

- **Purpose**: Declares exported `d3d12.dll` entry points, calling conventions, ordinals, and stub status.
- **Important symbols/config**:
  - Named exports include:
    - `D3D12CreateDevice`
    - `D3D12GetDebugInterface`
    - Root-signature serialize/deserialize APIs
    - `D3D12EnableExperimentalFeatures`
  - Stubbed exports:
    - `GetBehaviorValue` (ordinal 100)
    - `D3D12CoreCreateLayeredDevice`
    - `D3D12CoreGetLayeredDeviceSize`
    - `D3D12CoreRegisterLayers`
- **Dependencies**:
  - Export signatures must match implementation prototypes in `d3d12_main.c` and Windows ABI expectations.
- **Integration role**:
  - Acts as ABI contract between Windows apps and Wine’s D3D12 implementation.
- **Risks**:
  - Stubbed APIs may cause app feature loss/failures in software expecting full D3D12 core-layer support.
  - Any signature mismatch here can cause hard runtime failures.
- **Study notes**:
  - Map every non-stub export to concrete implementation paths and return behaviors.
  - Track which stubs are commonly exercised by modern titles/tools.

---

### FILE: `sources/gaming/wine/dlls/d3d12/d3d12_main.c`

- **Purpose**: Main Wine D3D12 shim implementation, primarily bridging D3D12 API calls to VKD3D + Vulkan and Wine DXGI adapters.
- **Important symbols/config**:
  - Vulkan loading:
    - `load_vulkan_dll_once`, `load_vulkan`, static `HMODULE vulkan_module`
    - Loads `vulkan-1.dll`, gets `vkGetInstanceProcAddr`
  - Adapter bridging:
    - `d3d12_get_adapter` (accepts `IUnknown*`, supports `IDXCoreAdapter` and `IDXGIAdapter` paths)
    - `d3d12_get_dxgi_adapter_for_dxcore_adapter` (LUID mapping via DXGI factory)
  - Vulkan physical-device matching:
    - `d3d12_get_vk_physical_device`
    - Prefers UUID matching (`driverUUID`/`deviceUUID`) when extensions exist, falls back to PCI `vendorID/deviceID`
  - Core export implementations:
    - `D3D12CreateDevice` (builds `vkd3d_instance_create_info` + `vkd3d_device_create_info`, then `vkd3d_create_device`)
    - `D3D12GetDebugInterface` returns `DXGI_ERROR_SDK_COMPONENT_MISSING`
    - `D3D12EnableExperimentalFeatures` is stub-like, returns `E_NOINTERFACE`
    - Root-signature APIs delegate directly to vkd3d serializer/deserializer helpers.
- **Dependencies**:
  - Headers/libs: `vkd3d`, Wine Vulkan glue, DXGI/DXCore, Wine-specific `IWineDXGIAdapter`.
  - Required Vulkan extensions for full matching path:
    - `VK_KHR_get_physical_device_properties2`
    - `VK_KHR_external_memory_capabilities`
  - Required instance/device extensions configured in code:
    - Instance: `VK_KHR_surface`, `VK_KHR_win32_surface`
    - Device: `VK_KHR_swapchain`
- **Integration role**:
  - Entry layer from Win32 D3D12 API into Wine’s translation stack.
  - Couples adapter identity from DXGI to Vulkan device selection, crucial for multi-GPU correctness.
- **Risks**:
  - `load_vulkan_dll_once` notes a leak (`FIXME: should unload vulkan-1.dll`).
  - `D3D12GetDebugInterface` intentionally non-functional for SDK debug components.
  - Fallback to PCI ID matching can be ambiguous on systems with similar devices.
  - Extension-dependent logic may degrade behavior silently when Vulkan capabilities are partial.
  - `D3D12EnableExperimentalFeatures` unimplemented, may block apps probing optional capabilities.
- **Study notes**:
  - Follow call graph from `D3D12CreateDevice` into VKD3D to understand feature-level negotiation and failure mapping.
  - Inspect `IWineDXGIAdapter_get_adapter_info` structure guarantees (`driver_uuid`, `device_uuid`, `luid`) to assess matching reliability.
  - Check how Wine logs (`d3d12`, `winediag`) are consumed for user-facing diagnostics in Vulkan-missing scenarios.

