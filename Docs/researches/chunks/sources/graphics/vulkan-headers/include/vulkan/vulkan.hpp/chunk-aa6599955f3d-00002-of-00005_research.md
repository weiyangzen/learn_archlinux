## `sources/graphics/vulkan-headers/include/vulkan/vulkan.hpp` (chunk `aa6599955f3d-00002-of-00005`)

### Purpose
This chunk is a generated mid-section of Vulkan-Hpp that:
- Exposes `DispatchLoaderStatic` inline forwarding methods for many Vulkan extensions (`::vk*` C APIs).
- Defines C++ resource-destruction helpers for smart-handle support (`ObjectDestroy`, `ObjectFree`, `ObjectRelease`, `PoolFree`, etc.).
- Implements Vulkan-Hpp error/result plumbing (exception classes, `make_error_code`, `resultCheck`, `ResultValue`).
- Publishes many compile-time Vulkan constants, version helpers, and extension-name/spec-version constants.

### Important symbols and configuration
- Dispatch wrappers: hundreds of `VULKAN_HPP_INLINE` methods that directly call global C symbols like `::vkCmdTraceRaysKHR`, `::vkCreateShadersEXT`, etc.
- Loader singleton: `detail::getDispatchLoaderStatic()` returns a static `DispatchLoaderStatic`.
- Smart-handle config gate: `#if !defined(VULKAN_HPP_NO_SMART_HANDLE)` controls RAII destroy/free helpers.
- Exception model gates:
  - `VULKAN_HPP_NO_EXCEPTIONS` toggles throwing vs result-return behavior.
  - `VULKAN_HPP_EXPECTED` / `VULKAN_HPP_UNEXPECTED` alter `ResultValueType` to expected-like types.
- Platform/feature gates:
  - `VK_ENABLE_BETA_EXTENSIONS`
  - `VK_USE_PLATFORM_*` (WIN32, FUCHSIA, METAL, QNX, OHOS, etc.)
- Utility/version helpers: `apiVersionMajor/Minor/Patch/Variant`, `makeApiVersion`, `makeVersion`, plus `ApiVersion10..14`, `HeaderVersionComplete`.

### Dependencies
- Hard dependency on Vulkan C headers and exported function prototypes (`::vk...` symbols).
- Includes later: `<vulkan/vulkan_enums.hpp>` and optionally `<vulkan/vulkan_to_string.hpp>`.
- Depends on standard C++ error and utility facilities (`std::error_category`, `std::system_error`, tuples, vectors, move/forward, assertions).

### Integration role
- This is a core bridge layer from Vulkan C API to Vulkan-Hpp C++ API style.
- It centralizes:
  - function dispatch,
  - lifetime/deletion strategy for handle wrappers,
  - result-to-error policy,
  - public constants/extension identifiers used across the rest of Vulkan-Hpp types.

### Risks / caveats
- Runtime feature mismatch risk: wrappers exist at compile time, but extension/function availability is still runtime-dependent.
- Behavior split risk: exception-enabled and no-exception builds produce different call/error semantics.
- Portability risk: platform-gated blocks can silently disappear across targets.
- Maintenance risk: generated huge header increases compile cost and makes debugging symbol origin harder.
- Lifetime safety risk: destroy helpers rely on valid owner/dispatch; misuse of default-constructed wrappers can hit asserts or invalid calls in non-assert builds.

### Study notes
- Read this as generated glue, not handwritten logic.
- Key patterns to memorize:
  - wrapper shape: `vkXxx(...) { return ::vkXxx(...); }`
  - result handling: `detail::resultCheck` + `throwResultException`
  - no-exception fallback: `ResultValueType<T>` / `ResultValue<T>`
  - RAII backend classes in `detail` for smart handle deleters.
- For tracing failures, map a high-level Vulkan-Hpp call to:
  1. wrapper in this file,
  2. underlying `::vk*` call,
  3. `Result` handling path (`resultCheck` / exceptions).
