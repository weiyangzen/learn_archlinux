# Research: sources/gaming/dxvk-nvapi/tests/nvapi/extended_test_environment.cpp

Source group: `group-017785-0281c9cc424a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk-nvapi/tests/nvapi/default_test_environment.cpp`
- **Purpose:** Builds a reusable “single-adapter/single-output” mock setup for NVAPI tests and returns a fixed set of Trompeloeil expectations (`22`) that model a baseline NVIDIA-capable DXGI/Vulkan environment.
- **Important symbols/configuration:**
  - `DefaultTestEnvironment::DefaultTestEnvironment()` creates `MockFactory`, one adapter mock, one output mock.
  - `ConfigureExpectations()` wires DXGI factory enumeration (`EnumAdapters1`), adapter queries (`IDXGIAdapter3`, `IDXGIVkInteropAdapter`), output enumeration, Vulkan availability, Vulkan driver properties, and NVML unavailability.
  - Hardcoded NVIDIA vendor path: `VendorId = 0x10de`, driver ID `VK_DRIVER_ID_NVIDIA_PROPRIETARY`.
- **Dependencies:** `MockFactory`, DXGI mock interfaces, Vulkan mock (`VkMock::ConfigureGetPhysicalDeviceProperties2`), NVML mock, Trompeloeil macros (`NAMED_ALLOW_CALL`).
- **Integration role:** Provides deterministic preconditions for tests that validate initialization/adapter discovery logic when exactly one NVIDIA-like GPU is visible and NVML is absent.
- **Risks:**
  - Fixed expectation count (`22`) is brittle when call graph changes.
  - `reinterpret_cast<MockFactory*>` from `resourceFactory.get()` assumes concrete type stability.
  - `strcpy` into Vulkan device name relies on destination sizing assumptions from Vulkan struct layout.
- **Study notes:** Good reference for expected minimal API touchpoints during `NvAPI_Initialize`-style flows.

## `sources/gaming/dxvk-nvapi/tests/nvapi/default_test_environment.h`
- **Purpose:** Declares the default test harness wrapper and exposes typed accessors to created mocks.
- **Important symbols/configuration:**
  - `ConfigureExpectations()` returns `std::array<std::unique_ptr<expectation>, 22>`.
  - Accessors: `DXGIFactory()`, `D3D12Device()`, `Vk()`, `Nvml()`, `DXGIAdapter()`, `DXGIOutput()`.
  - Stores raw pointers (`mockFactory`, `adapter`, `output`) to objects owned elsewhere (`resourceFactory`/factory containers).
- **Dependencies:** `nvapi_tests_private.h`, mock headers for Vulkan/DXGI/NVML, `mock_factory.h`, Trompeloeil.
- **Integration role:** Common fixture component used by tests needing standard environment defaults without multi-adapter complexity.
- **Risks:**
  - Lifetime coupling through raw pointers; invalid if owning factory resets early.
  - Global `using namespace` in header can widen namespace pollution in includers.
- **Study notes:** Header makes fixture intent explicit; check related test files to see which paths depend on `D3D12Device()` accessor.

## `sources/gaming/dxvk-nvapi/tests/nvapi/extended_test_environment.cpp`
- **Purpose:** Provides a richer “multi-adapter/multi-output” environment for tests that need cross-adapter behavior and per-physical-device Vulkan properties.
- **Important symbols/configuration:**
  - Constructor creates two adapters and three outputs.
  - `ConfigureExpectations()` returns `39` expectations covering:
    - Factory enumeration of adapters `0`, `1`, then `DXGI_ERROR_NOT_FOUND`.
    - Adapter-specific output lists.
    - Adapter-specific Vulkan handles (`0x01`, `0x02`) and corresponding `GetPhysicalDeviceProperties2` behavior (`Device1`, `Device2`).
    - NVIDIA vendor/driver identity and NVML unavailable.
- **Dependencies:** Same mock stack as default env plus explicit per-handle Vulkan behavior.
- **Integration role:** Enables tests for selection/order/registry behavior when multiple NVIDIA-like devices and outputs are present.
- **Risks:**
  - Hardcoded fake Vulkan handles via `reinterpret_cast<VkPhysicalDevice>(0x01/0x02)` rely on pointer-like sentinel behavior.
  - Fixed expectation ordering/count increases maintenance overhead on interface evolution.
- **Study notes:** Useful for validating logic that maps DXGI adapters to Vulkan physical devices and per-device metadata.

## `sources/gaming/dxvk-nvapi/tests/nvapi/extended_test_environment.h`
- **Purpose:** Declares extended fixture API for two adapters and three outputs.
- **Important symbols/configuration:**
  - `ConfigureExpectations()` signature uses fixed-size array `39`.
  - Accessors expose factory, Vulkan, NVML, and each adapter/output mock individually.
- **Dependencies:** Same includes as default header; relies on `MockFactory` allocation ownership model.
- **Integration role:** Test-facing contract for scenarios requiring multi-GPU topology in unit tests.
- **Risks:**
  - Same raw-pointer lifetime coupling and header-level namespace pollution concerns as default header.
- **Study notes:** The explicit adapter/output accessor split hints tests likely assert adapter-index-specific behavior.

## `sources/gaming/dxvk-nvapi/tests/nvapi/mock_factory.cpp`
- **Purpose:** Implements a concrete `NvapiResourceFactory` test double that hands out mocks and tracks created adapter/output mocks for cleanup expectations.
- **Important symbols/configuration:**
  - Constructor eagerly allocates core mocks: DXGI factory, D3D12 device, Vulkan, NVML.
  - Factory overrides return mocks; `CreateVulkan`/`CreateNvml` transfer ownership via `std::move`.
  - `GetVkMock()`/`GetNvmlMock()` guard with `REQUIRE(...)` because objects are moved after initialization.
  - `CreateDXGIDxvkAdapterMock()` and `CreateDXGIOutput6Mock()` append to vectors and return raw pointers.
  - `ConfigureRelease()` builds `Release()` expectations for all tracked COM-like mocks.
- **Dependencies:** Trompeloeil expectations, Catch-style `REQUIRE`, DXVK COM wrappers/types, mock classes.
- **Integration role:** Central object bridging production resource-factory interface to test-controlled behavior and deterministic teardown semantics.
- **Risks:**
  - Accessors invalid after move if called too late; enforced only at runtime via `REQUIRE`.
  - Raw pointer returns depend on stable storage within vectors of `unique_ptr` (safe for pointee, but lifecycle still factory-bound).
- **Study notes:** Key file for understanding how tests inject mocks into NVAPI initialization without modifying production constructors.

## `sources/gaming/dxvk-nvapi/tests/nvapi/mock_factory.h`
- **Purpose:** Declares test factory class implementing `dxvk::NvapiResourceFactory`.
- **Important symbols/configuration:**
  - Override points: `CreateDXGIFactory1`, `CreateD3D12Device`, `CreateVulkan` (2 overloads), `CreateNvml`.
  - Mock accessors and helper creators for adapters/outputs.
  - `ConfigureRelease()` API to generate teardown expectations.
  - Internal ownership via `unique_ptr` fields and vectors.
- **Dependencies:** Production factory interface (`nvapi_resource_factory.h`) plus all relevant mock headers.
- **Integration role:** Contract used by fixtures/listeners through global/shared `resourceFactory` path.
- **Risks:**
  - Interface drift risk if production `NvapiResourceFactory` changes method signatures or semantics.
- **Study notes:** This is the main seam enabling unit tests to control external system interfaces (DXGI, Vulkan, NVML, D3D12).

## `sources/gaming/dxvk-nvapi/tests/nvapi/section_listener.h`
- **Purpose:** Catch2 section lifecycle hook that resets environment/global state between test sections.
- **Important symbols/configuration:**
  - `sectionStarting`: sets NVAPI-related env vars (`DXVK_ENABLE_NVAPI`, `DXVK_NVAPI_ALLOW_OTHER_DRIVERS`, `DXVK_NVAPI_DRIVER_VERSION`, `DXVK_NVAPI_FAKE_VKREFLEX`) to empty and forces `DXVK_NVAPI_D3D12_NV_SHADER_EXTN=1`.
  - `sectionEnded`: resets multiple singleton-like NVAPI wrapper classes (`NvapiD3d11Device`, `NvapiD3d12Device`, command list/queue, low-latency devices), then configures release expectations via `MockFactory::ConfigureRelease()`, resets global registry/count/factory.
- **Dependencies:** Catch event listener API, Win32 `SetEnvironmentVariableA`, global test-state symbols (`resourceFactory`, `nvapiAdapterRegistry`, `initializationCount`), mock factory.
- **Integration role:** Enforces test isolation and predictable global state across sections, especially important for static caches and COM-like lifetime handling.
- **Risks:**
  - Heavy reliance on global mutable state; ordering mistakes can cause cross-test contamination.
  - `reinterpret_cast` to `MockFactory*` assumes all tests set compatible `resourceFactory`.
  - Environment-variable side effects can interact with parallel test execution if not process-isolated.
- **Study notes:** Critical for debugging flaky tests; this file defines the cleanup/reset contract that tests implicitly depend on.

