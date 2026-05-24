# Research: sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d12_graphics_command_list.cpp

Source group: `group-017778-a6a520746621`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/src/nvapi/low_latency_frame_id_generator.cpp`
- **Purpose:** Maintains a bounded mapping between app-provided frame IDs and internally generated low-latency device frame IDs.
- **Key symbols/config:** `m_nextLowLatencyDeviceFrameId` (monotonic counter), `m_applicationIdToDeviceId` (forward map), `m_applicationIdList` circular buffer of size `applicationIdListSize` (=1000).
- **Dependencies:** C++ threading (`std::mutex`, `std::scoped_lock`), paired header constants/state.
- **Integration role:** Used by low-latency device wrappers to translate IDs before marker submission and translate back in timing reports.
- **Risks:** Reverse lookup validity is window-limited; old IDs return `0`. `LowLatencyDeviceFrameIdInWindow` reads shared state without locking (const function), so correctness assumes call patterns avoid concurrent mutation hazards.
- **Study notes:** Eviction is ring-buffer-based; once >1000 IDs advanced, oldest app IDs are removed from reverse map and overwritten in list.

### `sources/gaming/dxvk-nvapi/src/nvapi/low_latency_frame_id_generator.h`
- **Purpose:** Declares frame-ID translation utility with forward and reverse lookup APIs.
- **Key symbols/config:** `applicationIdListSize` hardcoded to `1000`; methods `GetLowLatencyDeviceFrameId`, `GetApplicationFrameId`, `LowLatencyDeviceFrameIdInWindow`.
- **Dependencies:** `nvapi_private.h` for common types; STL containers/locking.
- **Integration role:** Embedded in low-latency device adapters to stabilize ID translation across D3D/Vulkan paths.
- **Risks:** Fixed window size is policy baked into ABI-level behavior; changing it affects latency report matching behavior.
- **Study notes:** Class is stateful and thread-aware; all mutation paths go through guarded methods.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_adapter.cpp`
- **Purpose:** Builds per-GPU NVAPI-facing adapter metadata from DXGI, Vulkan properties/extensions, and optional NVML data.
- **Key symbols/config:** Env controls `DXVK_NVAPI_ALLOW_OTHER_DRIVERS`, `DXVK_ENABLE_NVAPI`, `DXVK_NVAPI_DRIVER_VERSION`; architecture inference in `GetArchitectureId`; memory info and driver version override handling.
- **Dependencies:** DXGI (`IDXGIAdapter3`, outputs, video memory query), DXVK interop (`IDXGIVkInteropAdapter`), Vulkan property chains, NVML optional queries.
- **Integration role:** Core adapter object consumed by registry and downstream NVAPI entry points for IDs, memory, architecture, LUID/UUID, outputs.
- **Risks:** Driver/architecture heuristics depend on extension presence and device ID thresholds; non-NVIDIA allowance may expose synthetic/default values. NVML lookup can fail by PCI mapping mismatch.
- **Study notes:** Vulkan `pNext` chaining is extension-gated and includes always-on `VkPhysicalDeviceIDProperties`; driver version fallback to `999.99` is intentional compatibility behavior.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_adapter.h`
- **Purpose:** Declares adapter abstraction and query surface for GPU identity/capability reporting.
- **Key symbols/config:** Nested `MemoryInfo`/`MemoryBudgetInfo`, constants `driverVersionEnvName`, `allowOtherDriversEnvName`, `NvidiaPciVendorId`.
- **Dependencies:** `Vk`, `Nvml`, DXGI COM wrappers, NVAPI/Vulkan types.
- **Integration role:** Shared handle type for registry, output objects, and NVAPI dispatch logic.
- **Risks:** Exposes many derived values (architecture, board ID, version) whose semantics depend on initialization path and optional subsystems.
- **Study notes:** Holds both DXGI-reported and Vulkan-reported properties to honor DXVK overrides while still exposing low-level GPU metadata.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_adapter_registry.cpp`
- **Purpose:** Owns lifecycle and discovery of NVAPI adapters/outputs and global device wrapper resets.
- **Key symbols/config:** `Initialize()` creates DXGI factory, Vulkan loader, NVML, optional interop factory; destructor resets D3D/Vulkan low-latency and device caches.
- **Dependencies:** `NvapiResourceFactory`, `NvapiAdapter`, `NvapiOutput`, multiple static device wrapper classes.
- **Integration role:** Central registry used by higher-level NVAPI calls for adapter/output enumeration and lookup by LUID/name/id/primary.
- **Risks:** Manual `new/delete` ownership for adapters/outputs; `GetFirstAdapter()` assumes non-empty list (safe only after successful init).
- **Study notes:** Enumeration intentionally follows DXVK/DXGI filtering behavior; adapters failing NVAPI eligibility are dropped.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_adapter_registry.h`
- **Purpose:** Declares adapter/output registry API and stored shared resources.
- **Key symbols/config:** Lookup methods (`FindAdapter`, `FindOutput`, `FindPrimaryOutput`), interop factory accessor.
- **Dependencies:** DXGI interop interfaces, resource factory, adapter/output classes.
- **Integration role:** Main indirection for mapping NVAPI handles to actual discovered objects.
- **Risks:** Raw-pointer vectors imply strict destructor cleanup responsibility.
- **Study notes:** `GetInteropFactory()` exposes DXGI-Vulkan interop capability for consumers needing low-level interop.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d11_device.cpp`
- **Purpose:** Wraps DXVK D3D11 extension interfaces behind NVAPI-like operations and caches wrappers per COM identity.
- **Key symbols/config:** Static map `m_nvapiDeviceMap`, feature flags (`m_supportsExtDepthBounds`, `m_supportsNvxBinaryImport`, etc.), `GetDxvkDevice` resolver.
- **Dependencies:** D3D11/DXVK extension interfaces (`ID3D11VkExtDevice[1]`, `ID3D11VkExtContext[1]`), COM querying.
- **Integration role:** Implements NVAPI D3D11 features: depth bounds, UAV overlap/barrier control, multi-draw indirect, CuBIN shader import/launch, CUDA object handle interop.
- **Risks:** Several APIs reinterpret handles/pointers (`NVDX_ObjectHandle`), requiring strict caller correctness; unsupported extensions return `E_NOTIMPL`.
- **Study notes:** Cache dedupes by underlying DXVK device/context pointers, not only by input `IUnknown*`, reducing duplicate wrapper instances.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d11_device.h`
- **Purpose:** Declares D3D11 wrapper interface for NVAPI-compat functionality.
- **Key symbols/config:** Static `GetOrCreate`/`Reset`, fatbin support query, shader/resource handle interop APIs.
- **Dependencies:** NVAPI base types and DXVK D3D11 extension interfaces.
- **Integration role:** Entry surface used by NVAPI D3D11 call handlers.
- **Risks:** Raw interface pointers (`m_dxvkDevice`, `m_dxvkContext`) assume lifetime remains valid while wrapper is cached.
- **Study notes:** Methods are capability-gated; behavior is mostly pass-through with HRESULT adaptation.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d12_command_queue.cpp`
- **Purpose:** Provides cached wrapper around `ID3D12CommandQueueExt` for out-of-band queue notifications.
- **Key symbols/config:** Static map keyed by `ID3D12CommandQueue*`; `NotifyOutOfBandCommandQueue`.
- **Dependencies:** vkd3d-proton extension interface query.
- **Integration role:** Supports NVAPI low-latency/out-of-band signaling on D3D12 queue objects.
- **Risks:** Returns `E_NOTIMPL` if extension interface unavailable; cache keyed on raw queue pointer identity.
- **Study notes:** Lightweight class with one functional API; setup cost is just QI + map insert.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d12_command_queue.h`
- **Purpose:** Declares D3D12 command queue wrapper and cache management API.
- **Key symbols/config:** Static `m_nvapiDeviceMap`, `GetOrCreate`, `NotifyOutOfBandCommandQueue`.
- **Dependencies:** `vkd3d-proton_interfaces.h`.
- **Integration role:** Simple adapter object used by NVAPI D3D12 command queue call paths.
- **Risks:** No explicit lifetime tracking beyond pointer-keyed map and global reset.
- **Study notes:** Minimal state: one extension pointer plus static cache.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d12_device.cpp`
- **Purpose:** Implements D3D12 NVAPI bridge for CuBIN operations, CUDA descriptor object queries, UAV info capture, and NV shader extension hooks.
- **Key symbols/config:** Static caches for device wrappers and `m_cubinSmemMap`; global cached probe `m_cubin64bitSupportAvailable`; feature flags (`m_supportsCubin64bit`, `m_supportsNvShaderExtn`, etc.).
- **Dependencies:** `ID3D12DeviceExt`/`Ext2`/`Ext4` from vkd3d-proton, adapter registry + resource factory for capability probing.
- **Integration role:** Core D3D12 backend for NVAPI compute interop and shader extension calls.
- **Risks:** Shared-memory tracking map must stay in sync with shader creation/destruction; fallback for missing entry logs and uses `0`. Pointer reinterpret casts for handles are pervasive.
- **Study notes:** `Cubin64bitSupportAvailable` actively creates D3D12 devices per adapter to probe capability once and memoize result.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d12_device.h`
- **Purpose:** Declares D3D12 device wrapper APIs and shared static caches.
- **Key symbols/config:** Methods for CuBIN create/destroy (v1/v2), CUDA object fetches, shader extension opcode/slot-space control.
- **Dependencies:** Adapter registry, NVAPI types, vkd3d interfaces.
- **Integration role:** Interface consumed by NVAPI D3D12 dispatch layer and graphics command list wrapper (`FindCubinSmem` dependency).
- **Risks:** Static global state introduces cross-device/shared-process coupling.
- **Study notes:** Capability gates are explicit and map closely to extension interface levels.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d12_graphics_command_list.cpp`
- **Purpose:** Wraps `ID3D12GraphicsCommandListExt` launch path for CuBIN shaders, including dynamic shared memory propagation when possible.
- **Key symbols/config:** `m_supportsExtGraphicsCommandList1`; `LaunchCubinShader` uses `NvapiD3d12Device::FindCubinSmem`.
- **Dependencies:** vkd3d graphics command list extension interfaces; D3D12 device wrapper shared-memory map.
- **Integration role:** Command submission-side companion to D3D12 device CuBIN creation APIs.
- **Risks:** If Ext1 unsupported and SMEM non-zero, logs corruption risk and falls back to legacy launch call without SMEM.
- **Study notes:** Constructor downcasts to Ext1 pointer and separately checks support via QI.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d12_graphics_command_list.h`
- **Purpose:** Declares D3D12 graphics command list wrapper and cache accessors.
- **Key symbols/config:** `GetOrCreate`, `LaunchCubinShader`, static pointer-keyed map.
- **Dependencies:** vkd3d-proton interfaces and NVAPI core types.
- **Integration role:** Used by NVAPI D3D12 launch entry points to route through vkd3d extension calls.
- **Risks:** Relies on external map/reset discipline to avoid stale pointer associations.
- **Study notes:** Class state is minimal (ext pointer + one capability flag).

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d_low_latency_device.cpp`
- **Purpose:** Provides NVAPI D3D low-latency wrapper over `ID3DLowLatencyDevice`, including marker translation and frame-ID remapping.
- **Key symbols/config:** Static cache map keyed by `IUnknown*`; `ToMarkerType` enum conversion with explicit offset correction around `PC_LATENCY_PING`; embedded `LowLatencyFrameIdGenerator`.
- **Dependencies:** D3D11/D3D12 child interfaces for parent device resolution, low-latency shared interface, Vulkan marker enum alignment assumptions.
- **Integration role:** Backend for Reflex-like low-latency APIs on D3D, bridging marker and frame-ID semantics.
- **Risks:** Unsupported/unknown marker types return empty optional; latency reports zeroed if any frame ID cannot be reverse-mapped in window.
- **Study notes:** Static asserts enforce compile-time enum correspondence with Vulkan marker constants where expected.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_d3d_low_latency_device.h`
- **Purpose:** Declares low-latency D3D wrapper API and static cache hooks.
- **Key symbols/config:** Methods `SetLatencySleepMode`, `LatencySleep`, `GetLatencyInfo`, `SetLatencyMarker`, `ToMarkerType`.
- **Dependencies:** shared low-latency interface and frame-ID generator.
- **Integration role:** Primary object used by NVAPI low-latency D3D entry points.
- **Risks:** Cached wrappers store raw `ID3DLowLatencyDevice*`; lifetime safety depends on external COM object behavior.
- **Study notes:** Tracks current low-latency mode state locally (`m_lowLatencyMode`) only on successful mode set.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_output.cpp`
- **Purpose:** Captures and exposes display output identity, primary status, and HDR/color metadata.
- **Key symbols/config:** Output ID encoding `((adapterIndex+1)<<16)+(outputIndex+1)`; `ColorData` population from `IDXGIOutput6::GetDesc1`.
- **Dependencies:** DXGI output interfaces, Win32 monitor info, logging/string utility.
- **Integration role:** Supplies NVAPI display/output enumeration data bound to an `NvapiAdapter`.
- **Risks:** Color metric conversions cast floats to `uint16_t` without clamping; assumes DXGI values fit expected NVAPI ranges.
- **Study notes:** HDR/ST2084 support is currently inferred from exact DXGI color space match.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_output.h`
- **Purpose:** Declares output abstraction and color metadata schema used by NVAPI output queries.
- **Key symbols/config:** Nested `ColorData` (BPC, primaries, white point, luminance fields with units).
- **Dependencies:** NVAPI enums/types and DXGI COM pointer wrapper.
- **Integration role:** Data container returned by registry/output lookup routines.
- **Risks:** Struct defaults zeroed unless `Initialize` runs and DXGI output6 is available.
- **Study notes:** Separates logical output identity and immutable-ish descriptive properties.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_resource_factory.cpp`
- **Purpose:** Centralized creation of DXGI, Vulkan interop, D3D12 device, and NVML resources with logging/failure handling.
- **Key symbols/config:** `CreateVulkan(dxgiFactory)` via `IDXGIVkInteropFactory`; `CreateDXGIFactory1`; `CreateD3D12Device`; `CreateNvml`.
- **Dependencies:** Windows/DXGI/D3D12 APIs, DXVK interop interfaces.
- **Integration role:** Injected factory used by registry and Vulkan low-latency static initializer.
- **Risks:** Hard dependency on DXVK-provided `dxgi.dll` capabilities for Vulkan interop path.
- **Study notes:** Factory keeps platform/resource bootstrapping logic out of adapter/registry classes.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_resource_factory.h`
- **Purpose:** Declares resource factory specialized for NVAPI module.
- **Key symbols/config:** Inherits `ResourceFactory`; overloads Vulkan creation by DXGI factory and module name.
- **Dependencies:** shared factory base, COM wrappers, `Vk`, `Nvml`.
- **Integration role:** Abstraction seam for construction and testability/mocking.
- **Risks:** Inheritance is private by default in C++ (`class NvapiResourceFactory : ResourceFactory`); works internally but may limit polymorphic use unless intentional.
- **Study notes:** Provides both generic and DXGI-interop Vulkan creation paths.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_vulkan_low_latency_device.cpp`
- **Purpose:** Implements Vulkan-side low-latency device state, including Reflex-layer detection, marker/timing APIs, and fallback behavior when extension path is absent.
- **Key symbols/config:** Static `m_vk` loader and `m_nvapiDeviceMap`; fallback loading order `"vulkan-1.dll"` then `"winevulkan.dll"`; timeline semaphore creation; function pointer acquisition for `VK_NV_low_latency2`.
- **Dependencies:** Vulkan function pointers, resource factory loader, NVAPI Vulkan marker enums.
- **Integration role:** Vulkan backend for NVAPI low-latency calls; manages per-`VkDevice` objects and synchronization semaphore used by latency sleep/fallback signaling.
- **Risks:** Uses swapchain hack (`reinterpret_cast<VkSwapchainKHR>(device)`) to satisfy winevulkan assumptions; relies on extension/layer behavior outside strict spec intent. Missing layer returns success for some operations to “fake reflex,” which may mask unsupported environments.
- **Study notes:** `m_layerPresent` gates real marker/timing behavior; without layer, only semaphore signaling path is used to keep apps functional.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvapi_vulkan_low_latency_device.h`
- **Purpose:** Declares Vulkan low-latency device API and static lifecycle functions.
- **Key symbols/config:** `Initialize/GetOrCreate/Get/Destroy/Reset`, marker translation helper, PFN members for required Vulkan calls.
- **Dependencies:** `nvapi_private.h`, resource factory, Vulkan types.
- **Integration role:** Singleton-like per-process manager for per-device low-latency wrappers.
- **Risks:** Static global map/loader implies cross-call shared mutable state; caller must ensure `Destroy`/`Reset` alignment with Vulkan device lifetime.
- **Study notes:** Constructor captures all required function pointers once and computes `m_layerPresent` capability mode.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvml.cpp`
- **Purpose:** Dynamic NVML loader/wrapper that initializes at runtime, exposes optional telemetry APIs, and converts NVML enums to NVAPI equivalents.
- **Key symbols/config:** Runtime DLL load (`nvml.dll`), function pointer table via `GetProcAddress`, mandatory init set (`nvmlInit_v2`, `nvmlShutdown`, `nvmlErrorString`, `DeviceGetHandleByPciBusId_v2`), per-function fallback to `NVML_ERROR_FUNCTION_NOT_FOUND`.
- **Dependencies:** Windows loader API, NVML C API, logging/string utilities.
- **Integration role:** Optional capability provider used by adapter and likely GPU telemetry NVAPI paths.
- **Risks:** Partial-function availability handled gracefully but may degrade feature coverage silently to callers unless checked. Constructor tears down module on init failure, making availability binary.
- **Study notes:** Enum conversion helpers are explicit and conservative; some controller enum mappings intentionally omitted/commented.

### `sources/gaming/dxvk-nvapi/src/nvapi/nvml.h`
- **Purpose:** Declares NVML wrapper interface, dynamic PFN storage, and enum conversion helpers.
- **Key symbols/config:** Virtual query methods for memory/PCI/thermal/utilization/VBIOS/etc.; `DECLARE_PFN` macro for members.
- **Dependencies:** `nvapi_private.h` (NVML and NVAPI type exposure).
- **Integration role:** Encapsulates optional NVML dependency behind stable class API for the rest of module.
- **Risks:** `ErrorString` and other methods assume initialization success when called; consumers should check `IsAvailable()` first.
- **Study notes:** Virtual methods allow mocking/substitution in tests or alternate runtime implementations.

