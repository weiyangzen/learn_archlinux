# Research: sources/graphics/mesa/src/microsoft/vulkan/dzn_dxcore.cpp

Source group: `group-021647-617657bd8f31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/microsoft/vulkan/dzn_device.c`

- **Purpose**
  - Core Dozen (`dzn`) Vulkan driver implementation for instance/device lifecycle, physical-device capability discovery, queues/sync, memory/buffer/sampler/event objects, and key Vulkan entrypoints.
- **Important symbols/configuration**
  - `DZN_API_VERSION` (Vulkan 1.2 target), `instance_extensions`, `dzn_physical_device_get_extensions()`.
  - Capability/limits population: `dzn_physical_device_cache_caps()`, `dzn_physical_device_get_features()`, `dzn_physical_device_get_properties()`.
  - Memory model wiring: `dzn_physical_device_init_memory()`, `dzn_physical_device_get_mem_type_mask_for_resource()`.
  - Device/instance creation: `dzn_instance_create()`, `dzn_physical_device_create()`, `dzn_device_create()`.
  - External memory interoperability: `dzn_GetPhysicalDeviceExternalBufferProperties()`, `dzn_device_memory_create()`, `dzn_GetMemory*Handle*KHR()`.
  - Debug/runtime toggles:
    - env `DZN_DEBUG` parsed by `dzn_debug_options`.
    - DRI options (`dzn_claim_wide_lines`, `dzn_enable_8bit_loads_stores`, `dzn_disable`, WSI extent override).
- **Dependencies**
  - Mesa Vulkan runtime (`vk_*` helpers, dispatch tables, sync types, allocators).
  - D3D12 COM interfaces (`ID3D12Device*`, queue/fence/resource APIs), DXIL validator.
  - WSI integration (`dzn_wsi_*`, `wsi_*_entrypoints`).
  - Utility subsystems: `util_dl`, disk cache/BLAKE3 UUID hashing, DRI config parsing.
- **Integration role**
  - Central bridge from Vulkan object model to D3D12 backend behavior.
  - Consumes adapter descriptors from enumeration modules (`dxcore`/`dxgi`) and exposes full Vulkan ICD surface (`vk_icdGetInstanceProcAddr`).
- **Risks / sharp edges**
  - `dzn_GetPhysicalDeviceMemoryProperties2()` checks heap flags with `VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT` instead of `VK_MEMORY_HEAP_DEVICE_LOCAL_BIT` (likely classification bug for budget mapping).
  - `dzn_queue_submit()` uses `alloca(info->command_buffer_count * ...)`; very large submits can stress stack.
  - `dzn_GetBufferDeviceAddress()` returns tagged descriptor-slot token, not GPU VA; works only with internal contract and limits portability assumptions.
  - Several stubs/partial features (`QueueBindSparse`, capture addresses always `0`, many features intentionally false).
  - External-handle paths are complex; import/export compatibility validation is strict but easy to regress.
- **Study notes**
  - Read flow in this order: instance creation → physical-device creation/caps → device creation/queues → memory allocation/bind.
  - Track feature gating by shader model (`SM 6.6+`) and D3D options structs (`options*`).
  - For debugging behavior changes, inspect both `DZN_DEBUG_*` flags and DRI option checks.

## `sources/graphics/mesa/src/microsoft/vulkan/dzn_dxcore.cpp`

- **Purpose**
  - Primary physical-device enumeration via DXCore; also queries adapter memory budget/usage.
- **Important symbols/configuration**
  - `dzn_enumerate_physical_devices_dxcore()`:
    - Dynamically loads `dxcore` and `DXCoreCreateAdapterFactory`.
    - Enumerates adapters with `DXCORE_ADAPTER_ATTRIBUTE_D3D12_GRAPHICS`.
    - Fills `dzn_physical_device_desc` and forwards to `dzn_instance_add_physical_device()`.
  - `dzn_query_memory_info()`:
    - `QueryInterface` to `IDXCoreAdapter`.
    - Reads local/nonlocal `DXCoreAdapterMemoryBudget` and aggregates into `d3d12_memory_info`.
- **Dependencies**
  - DXCore APIs/COM, Mesa dynamic loader (`util_dl_*`), logging (`mesa_loge`), `dzn_physical_device_enum.h`.
- **Integration role**
  - First enumeration backend called by `dzn_enumerate_physical_devices()` in `dzn_device.c`; DXGI is fallback.
  - Memory budget data feeds `VK_EXT_memory_budget` reporting in `dzn_GetPhysicalDeviceMemoryProperties2()`.
- **Risks / sharp edges**
  - No `util_dl_close(dxcore)` on success/failure paths here (possible module handle leak unless intentionally process-lifetime).
  - `dzn_query_memory_info()` has no explicit fallback initialization when `QueryInterface` fails; caller can observe stale/uninitialized output if not pre-zeroed.
- **Study notes**
  - Compare with DXGI path to understand adapter descriptor parity and fallback semantics.
  - Verify ownership/release discipline around COM objects in loops (`adapter`, `list`, `factory`).

## `sources/graphics/mesa/src/microsoft/vulkan/dzn_dxgi.c`

- **Purpose**
  - Windows fallback adapter enumeration via DXGI; helper to create `IDXGIFactory4`.
- **Important symbols/configuration**
  - `dzn_enumerate_physical_devices_dxgi()` iterates `EnumAdapters1`, maps `DXGI_ADAPTER_DESC1` into `dzn_physical_device_desc`, then calls `dzn_instance_add_physical_device()`.
  - `dxgi_get_factory(bool debug)` dynamically loads `DXGI.DLL`, resolves `CreateDXGIFactory2`, optionally sets `DXGI_CREATE_FACTORY_DEBUG`.
- **Dependencies**
  - DXGI COM interfaces, Win32 loader (`LoadLibraryA`, `GetProcAddress`), Mesa logging.
- **Integration role**
  - Secondary enumeration backend if DXCore path fails.
- **Risks / sharp edges**
  - `dzn_enumerate_physical_devices_dxgi()` does not null-check `factory` from `dxgi_get_factory()` before `EnumAdapters1`, so prior failure can cascade to null dereference.
  - `dxgi_get_factory()` does not free `dxgi_mod` explicitly (likely acceptable at process lifetime but worth noting).
- **Study notes**
  - Keep DXCore/DXGI descriptor field mapping aligned to avoid mismatched device identity/memory reports.

## `sources/graphics/mesa/src/microsoft/vulkan/dzn_dxgi.h`

- **Purpose**
  - Minimal DXGI helper header.
- **Important symbols/configuration**
  - Declares `dxgi_get_factory(bool debug)`.
- **Dependencies**
  - `dxgi1_4.h` and `bool` usage from C environment.
- **Integration role**
  - Shared declaration for DXGI factory creation used by `dzn_dxgi.c` and included from device code on Windows.
- **Risks / sharp edges**
  - Very small surface; risk is mainly ABI/header drift if factory helper signature changes.
- **Study notes**
  - Treat as boundary header for Windows-only enumeration path.

## `sources/graphics/mesa/src/microsoft/vulkan/dzn_image.c`

- **Purpose**
  - Vulkan image/image-view/buffer-view implementation and Vulkan↔D3D12 format/layout/view translation.
- **Important symbols/configuration**
  - Image creation and desc synthesis: `dzn_image_create()`.
  - Format translation:
    - `dzn_image_get_dxgi_format()`
    - `dzn_image_get_placed_footprint_format()`
    - special handling for depth/stencil planes and `B4G4R4A4`.
  - Layout/state mapping:
    - `dzn_image_layout_to_state()`
    - `dzn_vk_layout_to_d3d_layout()`.
  - View descriptor builders:
    - `dzn_image_view_prepare_srv_desc()/uav/rtv/dsv`.
  - Binding/memory requirements: `dzn_BindImageMemory2()`, `dzn_GetImageMemoryRequirements2()`.
  - Buffer views: `dzn_buffer_view_create()` with bindless descriptor slots.
- **Dependencies**
  - Mesa Vulkan image/view utilities (`vk_image_*`, `vk_image_view_*`, format helpers), D3D12 resource/view descriptors, descriptor-heap helpers from device layer.
- **Integration role**
  - Critical data-path translation layer ensuring Vulkan image semantics map to valid D3D12 resources and descriptors.
  - Cooperates with device capabilities (`options12/3`, format support probes) and memory layer (placed vs committed resources).
- **Risks / sharp edges**
  - `dzn_image_align_extent()` assertion repeats `blkh` check and omits explicit `blkd` power-of-two assert (likely typo).
  - Many behavior pivots on D3D feature flags (`RelaxedFormatCastingSupported`, `CastingFullyTypedFormatSupported`); mismatches can cause subtle compatibility bugs.
  - Linear-tiling path emulates images as buffers; constraints are strict and easy to violate if future callers broaden usage.
  - Swizzle remapping logic for BGRA4/stencil/BC1-alpha is correctness-sensitive.
- **Study notes**
  - Follow object flow: `CreateImage` → `GetImageMemoryRequirements2` → `BindImageMemory2` → `CreateImageView`.
  - When debugging format issues, inspect both resource format (`image->desc.Format`) and view format/aspect remapping paths.

