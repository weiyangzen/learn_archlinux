# Research: sources/gaming/dxvk-nvapi/src/shared/resource_factory.cpp

Source group: `group-017780-05c41c4f66df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/src/shared/resource_factory.cpp`

**Purpose**
- Implements `ResourceFactory` and its Vulkan loader path.
- Creates a `Vk` wrapper by pulling Vulkan entry points from an already-loaded module (typically Vulkan loader DLL).

**Important symbols / configuration**
- `ResourceFactory::CreateVulkan(const char* moduleName)`
- Win32 dynamic linking calls:
  - `GetModuleHandleA(moduleName)` (requires module already present in process)
  - `GetProcAddress(module, "vkGetInstanceProcAddr")`
  - `GetProcAddress(module, "vkGetDeviceProcAddr")`
- Macro `GET_PROC_ADDRESS(proc)` simplifies PFN casting.

**Dependencies**
- Internal: `resource_factory.h`, `util_string.h`, `util_log.h`
- Platform/API: Windows module APIs, Vulkan PFN types via included headers.

**Integration role**
- Acts as a bridge from process/module state to a usable `Vk` abstraction.
- Returns `std::unique_ptr<Vk>` for downstream NVAPI/Vulkan interop logic.

**Risks**
- No null-check after `GetProcAddress`; `Vk` may be constructed with null function pointers.
- Depends on module preload timing; if module not loaded, returns `nullptr` and logs only info-level message.
- Uses reinterpret casts extensively; correctness relies on PFN type compatibility.

**Study notes**
- This file is intentionally minimal: acquisition only, no validation beyond module presence.
- Availability validation is deferred to `Vk::IsAvailable()`.

---

### `sources/gaming/dxvk-nvapi/src/shared/resource_factory.h`

**Purpose**
- Declares factory interface for creating `Vk` resources.

**Important symbols / configuration**
- Class `dxvk::ResourceFactory`
- Virtual factory method: `virtual std::unique_ptr<Vk> CreateVulkan(const char* moduleName);`
- Virtual destructor supports polymorphic use/mocking.

**Dependencies**
- `../nvapi_private.h`
- `vk.h`

**Integration role**
- Defines extension point for resource creation strategy (real factory vs test substitute).

**Risks**
- API takes raw `const char*` module name; caller must ensure lifetime/validity.
- No explicit contract in header about expected module names or preconditions.

**Study notes**
- Design suggests testability and possible alternate loaders through subclassing.

---

### `sources/gaming/dxvk-nvapi/src/shared/vk.cpp`

**Purpose**
- Implements Vulkan function dispatch wrapper and helper queries used by NVAPI translation logic.

**Important symbols / configuration**
- Constructors:
  - `Vk()` default.
  - `Vk(Com<IDXGIVkInteropFactory>&&)`: obtains instance + `vkGetInstanceProcAddr` through DXGI interop.
  - `Vk(PFN_vkGetInstanceProcAddr, PFN_vkGetDeviceProcAddr)`: direct injection path.
- Capability checks and dispatch:
  - `IsAvailable()`
  - `GetInstanceProcAddr`, `GetDeviceProcAddr`
  - Templated `GetInstanceProcAddress<T>()`
- Query helpers:
  - `GetDeviceExtensions(...)` via `vkEnumerateDeviceExtensionProperties`
  - `GetPhysicalDeviceProperties2(...)` via `vkGetPhysicalDeviceProperties2`
- Enum translation:
  - `ToNvGpuType(VkPhysicalDeviceType)` with `static_assert` alignment vs NVAPI enums.

**Dependencies**
- Internal logging: `util_log.h`
- Vulkan PFNs/types and NVAPI types from headers.
- `IDXGIVkInteropFactory` COM interface for one constructor path.

**Integration role**
- Central Vulkan indirection layer for code that needs Vulkan data but integrates through NVAPI-facing abstractions.
- Supports two acquisition paths: DXGI interop and direct exported function pointers.

**Risks**
- Some looked-up function pointers are called without null checks:
  - `m_vkGetDeviceProcAddr` in `GetDeviceProcAddr`
  - `vkGetPhysicalDeviceProperties2` before invocation
- `GetDeviceExtensions` handles Vulkan call failures gracefully, but not invalid base pointers.
- Safety depends on callers checking `IsAvailable()` and environment supporting queried Vulkan symbols.

**Study notes**
- Compile-time enum compatibility checks reduce drift risk between Vulkan and NVAPI GPU type mappings.
- `std::set<std::string>` return normalizes extension list uniqueness/order.

---

### `sources/gaming/dxvk-nvapi/src/shared/vk.h`

**Purpose**
- Declares `Vk` abstraction for Vulkan symbol access, device capability queries, and NVAPI type mapping.

**Important symbols / configuration**
- Core methods:
  - `IsAvailable()`
  - `GetInstanceProcAddr`, `GetDeviceProcAddr`
  - `GetDeviceExtensions`
  - `GetPhysicalDeviceProperties2`
  - `static ToNvGpuType`
- Members:
  - `Com<IDXGIVkInteropFactory> m_dxgiVkInteropFactory`
  - `PFN_vkGetInstanceProcAddr m_vkGetInstanceProcAddr{}`
  - `PFN_vkGetDeviceProcAddr m_vkGetDeviceProcAddr{}`
- Private template helper for typed instance-proc lookup.

**Dependencies**
- `nvapi_private.h` (NV types)
- `interfaces/dxvk_interfaces.h` (DXGI Vulkan interop interface)
- `util/com_pointer.h` (COM smart pointer)

**Integration role**
- Shared utility class used across dxvk-nvapi components needing Vulkan runtime introspection while staying within project abstractions.

**Risks**
- Interface does not enforce precondition checks; misuse can lead to null function-pointer calls.
- Virtual methods imply subclass flexibility but also require careful lifetime/override correctness.

**Study notes**
- Header cleanly separates acquisition mechanism (constructors) from usage/query surface, enabling tests to inject PFNs directly.

