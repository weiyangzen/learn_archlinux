# Research: sources/gaming/wine/dlls/dxgi/dxgi_private.h

Source group: `group-018815-2e21e64fc9d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dxgi/Makefile.in`
- **Purpose:** Build definition for Wine’s `dxgi.dll` module and import library `dxgi`.
- **Important symbols/configuration:** `MODULE=dxgi.dll`, `IMPORTLIB=dxgi`, `VER_PRODUCTVERSION=6,0,6000,16386`, `EXTRAINCL=$(VKD3D_PE_CFLAGS)`.
- **Dependencies:** Links against `gdi32`, `dxguid`, `uuid`, `wined3d`, `user32`, `win32u`; includes all core DXGI implementation units (`adapter.c`, `device.c`, `factory.c`, `output.c`, `resource.c`, `swapchain.c`, etc.).
- **Integration role:** Central compilation manifest that wires classic DXGI COM layers plus D3D12/Vulkan-backed swapchain path.
- **Risks:** Build/import failures if VKD3D flags or `wined3d` ABI expectations drift.

## `sources/gaming/wine/dlls/dxgi/adapter.c`
- **Purpose:** Implements `IWineDXGIAdapter` and DXGI adapter interfaces (`IDXGIAdapter` through `IDXGIAdapter4`).
- **Important symbols/configuration:** `dxgi_adapter_vtbl`, `dxgi_adapter_get_desc()`, `dxgi_adapter_CheckInterfaceSupport()`, `dxgi_adapter_QueryVideoMemoryInfo()`, `unsafe_impl_from_IDXGIAdapter()`.
- **Dependencies:** Heavy reliance on `wined3d_adapter_*` APIs for identifiers, outputs, caps, and memory info; parent relationship to `dxgi_factory`; private data store helpers.
- **Integration role:** Adapter bridge from DXGI COM clients to Wine’s GPU/driver abstraction; output enumeration entrypoint.
- **Risks:** Multiple semi-stubs (`SetVideoMemoryReservation` returns `S_OK`, content-protection APIs `E_NOTIMPL`); descriptor fields still `FIXME` (`DedicatedSystemMemory`, preemption granularity); possible behavioral gaps for apps expecting full DXGI 1.4+ adapter semantics.
- **Study notes:** Good reference for Wine’s COM ownership/refcount patterns and safe “unwrap” helpers (`unsafe_impl_from_*`).

## `sources/gaming/wine/dlls/dxgi/device.c`
- **Purpose:** Implements `IWineDXGIDevice`/`IDXGIDevice(1/2/3)` and `IWineDXGISwapChainFactory`.
- **Important symbols/configuration:** `dxgi_device_vtbl`, `dxgi_swapchain_factory_vtbl`, `dxgi_device_init()`, `dxgi_device_CreateSurface()`, `dxgi_device_create_resource()`.
- **Dependencies:** Device layer plugin callbacks (`dxgi_device_layer.create/init/get_size`), `wined3d_device_create`, implicit swapchain creation, `IWineDXGIDeviceParent` for wrapping textures/resources.
- **Integration role:** Core bridge that instantiates layered D3D10/11 device objects, owns the underlying `wined3d_device`, and exposes swapchain creation hooks used by factory methods.
- **Risks:** Several API stubs (`QueryResourceResidency`, GPU thread priority, offer/reclaim resources, trim/event queue); `CreateSurface` failure cleanup looks suspicious (`IDXGISurface_Release(surface[i])` inside `for (j...)` likely index bug).
- **Study notes:** Key file for understanding how DXGI device + child-layer composition works in Wine.

## `sources/gaming/wine/dlls/dxgi/dxgi.spec`
- **Purpose:** Export table for public `dxgi.dll` entrypoints.
- **Important symbols/configuration:** `CreateDXGIFactory`, `CreateDXGIFactory1/2`, `DXGID3D10CreateDevice`, `DXGID3D10RegisterLayers`, `DXGIGetDebugInterface1`.
- **Dependencies:** Must match implementations in `dxgi_main.c` and calling convention/signatures expected by Windows binaries.
- **Integration role:** ABI contract boundary for loader and applications.
- **Risks:** Signature/export mismatches can cause hard runtime failures.

## `sources/gaming/wine/dlls/dxgi/dxgi_main.c`
- **Purpose:** DLL entry/teardown and top-level DXGI exported function implementations.
- **Important symbols/configuration:** global `dxgi_main` (tracks `d3d10core` module and registered device layers), `DXGID3D10RegisterLayers()`, `DXGID3D10CreateDevice()`, `register_d3d10core_layers()`.
- **Dependencies:** `d3d10core`/`D3D11CoreRegisterLayers` dynamic registration, `dxgi_factory_create`, `dxgi_device_init`, global locking via `wined3d_mutex`.
- **Integration role:** Bootstraps the D3D10/11 layer model and mediates factory/device creation from exported APIs.
- **Risks:** Assumes availability of `D3D11CoreRegisterLayers`; flags are mostly ignored (`FIXME`); `DXGIGetDebugInterface1` always reports SDK component missing.
- **Study notes:** This is the best place to trace app entry into internal layer/device construction.

## `sources/gaming/wine/dlls/dxgi/dxgi_private.h`
- **Purpose:** Internal DXGI module contract: structs, enums, helpers, and inter-file prototypes.
- **Important symbols/configuration:** `dxgi_device_layer` ABI, core object structs (`dxgi_factory`, `dxgi_device`, `dxgi_adapter`, `dxgi_output`, `dxgi_resource`, `d3d11_swapchain`), conversion helpers, swapchain validation APIs.
- **Dependencies:** Windows headers + DXGI/D3D headers + Wine internals (`wined3d`, `winedxgi`).
- **Integration role:** Defines object layouts needed by `CONTAINING_RECORD` casts and vtable dispatch across translation units.
- **Risks:** Struct layout or interface-contract drift can break unsafe casts and COM interoperability.
- **Study notes:** Treat as the map of ownership graph and internal extension interfaces.

## `sources/gaming/wine/dlls/dxgi/factory.c`
- **Purpose:** Implements `IWineDXGIFactory` and DXGI factory interfaces up to `IDXGIFactory7`.
- **Important symbols/configuration:** `dxgi_factory_vtbl`, `dxgi_factory_create()`, `dxgi_factory_CreateSwapChainForHwnd()`, `dxgi_factory_EnumAdapterByLuid()`, `dxgi_factory_CheckFeatureSupport()`.
- **Dependencies:** `wined3d_create`, adapter enumeration via `wined3d_get_adapter_count`, swapchain creation via `IWineDXGISwapChainFactory` or D3D12 queue path (`d3d12_swapchain_create`).
- **Integration role:** Main orchestrator for adapter discovery and swapchain routing between D3D11-style and D3D12/Vulkan backends.
- **Risks:** Many `E_NOTIMPL` stubs (WARP, composition/corewindow, adapter-change events, occlusion/stereo registrations); GPU preference mostly ignored; `CheckFeatureSupport` supports only tearing flag.
- **Study notes:** Central branching point for which backend implementation is used.

## `sources/gaming/wine/dlls/dxgi/output.c`
- **Purpose:** Implements `IDXGIOutput` through `IDXGIOutput6`.
- **Important symbols/configuration:** `dxgi_output_vtbl`, mode conversion/sorting (`dxgi_output_get_display_mode_list`), gamma APIs, ownership APIs, `GetDesc1` semi-stub HDR fields.
- **Dependencies:** `wined3d_output_*` for mode/monitor info, gamma ramp, output ownership; private-data helpers; adapter parent.
- **Integration role:** Exposes monitor/output capabilities to swapchain and fullscreen workflows.
- **Risks:** Significant unimplemented surface/duplication/overlay/composition APIs; mode list methods marked partial stubs; EDID/HDR metadata fields mostly hardcoded.
- **Study notes:** Useful for understanding mode enumeration normalization and DXGI-to-wined3d mode translation.

## `sources/gaming/wine/dlls/dxgi/resource.c`
- **Purpose:** Implements `IDXGIResource1` and `IDXGISurface2` wrappers over `wined3d_resource`, including subresource surfaces.
- **Important symbols/configuration:** dual-interface model (`IDXGIResource1_iface`, optional `IDXGISurface2_iface`, inner `IUnknown_iface`), `dxgi_resource_init()`, `CreateSubresourceSurface()`, map/unmap and GDI DC bridge.
- **Dependencies:** `wined3d_resource_*`, `wined3d_texture_get/release_dc`, device/parent resource relationships, private-data helpers.
- **Integration role:** Resource identity and lifetime bridge between DXGI client objects and underlying Wine resource objects.
- **Risks:** Multiple stubs (`GetSharedHandle`, eviction priority, shared handle creation); `GetResource()` has suspicious failure path (`parent_resource = NULL` assigns local variable, not output target).
- **Study notes:** Good case study of COM aggregation/delegation (`outer_unknown`) and subresource object modeling.

## `sources/gaming/wine/dlls/dxgi/swapchain.c`
- **Purpose:** Implements swapchains for two paths: D3D11-style (`d3d11_swapchain`) and D3D12/Vulkan-backed (`d3d12_swapchain`).
- **Important symbols/configuration:** `dxgi_validate_swapchain_desc()`, `dxgi_get_output_from_window()`, `d3d11_swapchain_vtbl`, `d3d12_swapchain_vtbl`, `d3d12_swapchain_worker_proc`, Vulkan function table `dxgi_vk_funcs`.
- **Dependencies:** `wined3d` swapchain/state APIs; VKD3D (`vkd3d_*`) and Vulkan KHR swapchain functions loaded dynamically from `vulkan-1.dll`; Win32 threading/synchronization primitives.
- **Integration role:** Most critical presentation pipeline file; translates DXGI present/fullscreen/resize semantics into either `wined3d` or Vulkan queue operations.
- **Risks:** Large surface area with many stubs (`SetHDRMetaData`, color/rotation/source-size in parts, stats APIs); complex async worker path for D3D12 introduces synchronization/lifetime hazards; many behavior deviations are explicitly `FIXME` (ignored flags/params).
- **Study notes:** Split analysis by backend is essential:
  - D3D11 path is simpler and delegates heavily to `wined3d_swapchain`.
  - D3D12 path is an explicit frontend/backed split (stable D3D12 resources + recreatable Vulkan swapchain), with queued operations for present/resize and frame-latency semaphore management.

