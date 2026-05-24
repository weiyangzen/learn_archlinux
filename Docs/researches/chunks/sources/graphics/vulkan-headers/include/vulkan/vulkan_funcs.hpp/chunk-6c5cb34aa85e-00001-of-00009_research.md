## `sources/graphics/vulkan-headers/include/vulkan/vulkan_funcs.hpp` (CHUNK `00001/00009`, bytes `0-262144`)

### Purpose
This chunk is the beginning of a generated C++ Vulkan-Hpp function-wrapper header. It maps core Vulkan C API commands (`vk*`) to C++ member/free functions with stronger typing, optional RAII handles, and optional “enhanced mode” return-value ergonomics.

### Important Symbols and Configuration
- `VULKAN_HPP_NAMESPACE`, `VULKAN_HPP_EXPORT`, `VULKAN_HPP_INLINE`, `VULKAN_HPP_NODISCARD`, `VULKAN_HPP_NOEXCEPT`: portability/ABI/annotation macros used on all wrappers.
- `IS_DISPATCHED(vkXxx)`: SFINAE gate so wrappers only exist when dispatch exposes that symbol.
- `Dispatch` template parameter + `d.vk...`: all calls are routed through a dispatch loader object.
- `VULKAN_HPP_ASSERT(d.getVkHeaderVersion() == VK_HEADER_VERSION)`: runtime guard for header/loader version mismatch.
- `VULKAN_HPP_DISABLE_ENHANCED_MODE`:
  - Off: richer overloads using `Optional`, `ArrayProxy`, STL containers, `ResultValueType`, and `detail::resultCheck`.
  - On: closer-to-C raw pointer/count signatures returning plain `Result`.
- `VULKAN_HPP_NO_SMART_HANDLE`: toggles `UniqueHandle<T, Dispatch>` RAII creation helpers (`create*Unique`).
- `VULKAN_HPP_DISPATCH_LOADER_DYNAMIC == 1`: adds null-function-pointer assertions before dispatch calls.

### Dependencies
- Strong dependency on Vulkan-Hpp core types and helpers (`Instance`, `Device`, `PhysicalDevice`, `CommandBuffer`, `Result`, `ArrayProxy`, `Optional`, `UniqueHandle`, `detail::*`).
- Depends on Vulkan C ABI types via casts (`Vk*` structs/handles/enums).
- Generated from Khronos Vulkan XML registry (not handwritten).

### Integration Role
- Forms a central API surface for applications using Vulkan-Hpp style calls.
- Provides both:
  - low-level pass-through wrappers (pointer/count style),
  - high-level convenience overloads (vectors, typed return objects, RAII).
- This chunk covers major Vulkan 1.0 setup and resource lifecycle paths:
  - instance/device creation/destruction,
  - physical-device enumeration/properties,
  - memory allocation/mapping,
  - queue submission/synchronization,
  - command pool/buffer allocation and recording,
  - core resource creation (buffer/image/view/shader/pipeline cache/pipeline layout begin).

### Risks and Pitfalls
- Dispatch mismatch/null dispatch pointers can fail at runtime (guarded by asserts, not hard compile-time guarantees).
- Enhanced-mode wrappers may throw or enforce result checks via `detail::resultCheck`; behavior differs from raw-mode call sites.
- Repeated two-call enumeration patterns (`count -> allocate -> fetch`) can race with changing driver state and return `eIncomplete`; loops handle this but callers should still expect variability.
- Several APIs expose both named destroyers and generic `destroy(...)`/`free(...)` aliases; misuse can reduce readability and increase accidental overload confusion.
- Lifetime correctness remains caller responsibility unless using `UniqueHandle` variants.

### Study Notes
- Pattern is highly regular: for each Vulkan command, expect raw wrapper + enhanced overload(s) + optional unique-handle helper.
- For later chunks, track:
  - extension/feature-specific command wrappers,
  - additional `detail::resultCheck` allowed-result sets,
  - any deviations from standard wrapper template (special-case ownership/deleters).

