# Research: sources/gaming/dxvk-nvapi/tests/mocks/vulkan_mocks.h

Source group: `group-017784-cded6b5f5b27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk-nvapi/tests/mocks/d3d11_mocks.h`

- **Purpose**: Defines Trompeloeil mock types for D3D11 + DXVK extension interfaces used by NVAPI test code.
- **Important symbols/configuration**:
  - Composite interfaces: `ID3D11DxvkDevice` (`ID3D11Device` + `ID3D11VkExtDevice1`) and `ID3D11DxvkDeviceContext` (`ID3D11DeviceContext` + `ID3D11VkExtContext1`).
  - Concrete mocks: `D3D11DxvkDeviceMock`, `D3D11DxvkDeviceContextMock`, `D3D11BufferMock`.
  - Uses `MAKE_MOCK*` for COM lifetime/query methods and `IMPLEMENT_MOCK*` for large API surface.
  - Includes NVX/DXVK-specific entry points (`CreateCubinComputeShaderWithNameNVX`, `LaunchCubinShaderNVX`, `SetBarrierControl`, etc.), indicating tests around vendor/interop paths.
- **Dependencies**:
  - `nvapi_private.h` (likely macros, shared internal types).
  - `dxvk_interfaces.h` (DXVK extension COM interfaces).
  - Trompeloeil mocking framework.
- **Integration role**: Test seam for units that consume COM D3D11/DXVK interfaces; allows strict expectations for call sequencing and parameters without real GPU/device runtime.
- **Risks**:
  - Very broad interface surface: easy for tests to become brittle when upstream interfaces evolve.
  - Mock signatures must exactly match ABI; mistakes can silently invalidate tests or fail only on specific toolchains.
- **Study notes**:
  - Track which test files set expectations on extension methods vs core D3D11 methods.
  - Verify if `IMPLEMENT_MOCK*` comes from project-local wrappers/macros (not shown here) to understand behavior differences from raw Trompeloeil.

---

## `sources/gaming/dxvk-nvapi/tests/mocks/d3d12_mocks.h`

- **Purpose**: Provides D3D12/vkd3d-proton mock interfaces for NVAPI tests, including Vulkan interop and NVIDIA extension pathways.
- **Important symbols/configuration**:
  - Composite interfaces:
    - `ID3D12Vkd3dDevice` (`ID3D12Device5` + `ID3D12DeviceExt4` + `ID3D12DXVKInteropDevice1`)
    - `ID3D12Vkd3dGraphicsCommandList` (`ID3D12GraphicsCommandList4` + `ID3D12GraphicsCommandListExt1`)
    - `ID3D12Vkd3dCommandQueue` (`ID3D12CommandQueue` + `ID3D12CommandQueueExt`)
  - Mocks: `D3D12Vkd3dDeviceMock`, `D3D12Vkd3dGraphicsCommandListMock`, `D3D12Vkd3dCommandQueueMock`.
  - Compiler-specific handling via `#if defined(_MSC_VER)` for methods with return-by-value vs pointer-based mockable signatures (e.g., `GetResourceAllocationInfo`, `GetAdapterLuid`, `GetDesc`, `GetResourceAllocationInfo1`).
  - Extension-heavy methods: Vulkan handles/info, CUDA object APIs, cubin shader launch/create, AGS/NV shader extension support.
- **Dependencies**:
  - `nvapi_private.h`
  - `vkd3d-proton_interfaces.h`
  - Trompeloeil.
- **Integration role**: Core test scaffolding for NVAPI-over-D3D12 behavior in environments mediated by vkd3d-proton and Vulkan interop.
- **Risks**:
  - High maintenance load from huge method surface and multiple extension interfaces.
  - Conditional signatures can hide platform-specific regressions if CI coverage differs across MSVC/non-MSVC.
  - Interop methods may require careful expectation setup to avoid false positives in tests.
- **Study notes**:
  - Map which NVAPI features under test depend on `ID3D12DeviceExt4` vs `ID3D12DXVKInteropDevice1`.
  - Confirm toolchain coverage for both branches of `_MSC_VER` sections.

---

## `sources/gaming/dxvk-nvapi/tests/mocks/d3d_mocks.h`

- **Purpose**: Minimal generic COM and low-latency device mocks shared by tests not tied to a full D3D11/12 object graph.
- **Important symbols/configuration**:
  - `UnknownMock` for baseline `IUnknown`.
  - `D3DLowLatencyDeviceMock` for `ID3DLowLatencyDevice` methods (`SupportsLowLatency`, `LatencySleep`, marker/info APIs).
- **Dependencies**:
  - `nvapi_private.h`
  - Trompeloeil.
- **Integration role**: Lightweight mock layer for low-latency/NVIDIA reflex-like flows and generic COM interaction tests.
- **Risks**:
  - If `ID3DLowLatencyDevice` contract changes, tests depending on this minimal mock can silently drift.
- **Study notes**:
  - Identify where this mock is used relative to Vulkan low-latency mocks to understand cross-backend parity testing.

---

## `sources/gaming/dxvk-nvapi/tests/mocks/dxgi_mocks.h`

- **Purpose**: Mocks DXGI factory/adapter/output objects with DXVK Vulkan interop extensions for adapter/display-related NVAPI tests.
- **Important symbols/configuration**:
  - Composite mock interfaces:
    - `IDXGIDxvkFactoryMock` (`IDXGIFactory1` + `IDXGIVkInteropFactory1`)
    - `IDXGIDxvkAdapter` (`IDXGIAdapter3` + `IDXGIVkInteropAdapter`)
  - Concrete mocks: `DXGIDxvkFactoryMock`, `DXGIDxvkAdapterMock`, `DXGIOutput6Mock`.
  - Key extension methods mocked: `GetVulkanInstance`, `GetVulkanHandles`, HDR state controls, memory budget notification APIs.
- **Dependencies**:
  - `nvapi_private.h`
  - `dxvk_interfaces.h`
  - Trompeloeil.
- **Integration role**: Enables deterministic tests for GPU enumeration, display capability checks, and Vulkan handle bridging from DXGI objects.
- **Risks**:
  - Interface breadth (especially `IDXGIOutput6`) can produce fragile tests if irrelevant methods are over-constrained.
  - Potential mismatch between mocked DXGI capabilities and real driver behavior.
- **Study notes**:
  - Check how tests model multi-adapter setups and whether Vulkan-handle-return paths are validated for error cases.

---

## `sources/gaming/dxvk-nvapi/tests/mocks/nvml_mocks.h`

- **Purpose**: Mock implementation of `dxvk::Nvml` for NVML-dependent telemetry/device-info logic tests.
- **Important symbols/configuration**:
  - `NvmlMock` with `IMPLEMENT_CONST_MOCK*` methods for availability, error string, PCI info, clocks, thermals, fan, perf state, utilization, VBIOS, PCIe width, IRQ, cores, bus type, dynamic p-states.
- **Dependencies**:
  - `nvapi_private.h`
  - `nvapi/nvml.h`
  - Trompeloeil.
- **Integration role**: Isolates NVML calls so tests can exercise NVAPI logic without linking to real NVML runtime/GPU.
- **Risks**:
  - Const-method mocks require exact signature alignment; drift in `dxvk::Nvml` interface breaks tests.
  - Simulated telemetry data quality directly impacts test realism.
- **Study notes**:
  - Review tests for boundary/error NVML responses (`NVML_ERROR_*`) coverage, not just happy-path values.

---

## `sources/gaming/dxvk-nvapi/tests/mocks/vulkan_mocks.h`

- **Purpose**: Vulkan function-level mock harness for NVAPI/DXVK Vulkan integration tests, including latency and physical-device property-chain handling.
- **Important symbols/configuration**:
  - `ConfigureProps`: bundles pointers to `VkPhysicalDeviceProperties2` core + selected `pNext` extension structs.
  - Wrapper mock classes:
    - `VkDeviceMock` (semaphore + latency marker/sleep functions)
    - `VkPhysicalDeviceMock` (queue family properties)
    - `VkQueueMock` (`vkQueueNotifyOutOfBandNV`)
  - `VkMock` (`dxvk::Vk` interface mock) with helpers:
    - `ConfigureDefaultPFN`
    - `ConfigureSignalSemaphorePFN` (KHR vs core function name switch)
    - `ConfigureLL2PFN` (low-latency PFN set)
    - `ConfigureGetPhysicalDeviceProperties2` (walks `pNext`, maps recognized `sType` values)
  - Uses `reinterpret_cast` to treat Vulkan handles as pointers to mock objects in tests.
- **Dependencies**:
  - `nvapi_private.h`
  - `shared/vk.h`
  - Trompeloeil and STL (`array`, `unique_ptr`, `function`).
- **Integration role**: Central shim to emulate Vulkan loader/device proc lookups and property queries that NVAPI-facing code relies on.
- **Risks**:
  - `reinterpret_cast` handle trick is test-only and unsafe outside controlled contexts.
  - `pNext` parsing recognizes specific structs only; new extension structs are ignored unless added.
  - PFN name routing (`vkSignalSemaphore` vs `vkSignalSemaphoreKHR`) can mask portability issues if not tested both ways.
- **Study notes**:
  - Verify tests cover both null/non-null PFN branches.
  - Check whether unrecognized `pNext` chain entries are intentionally ignored and whether ordering assumptions exist.

