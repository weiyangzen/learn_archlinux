## `vulkan_hash.hpp` (chunk `fd38a363ba91-00002-of-00005`)

### Purpose
This chunk is an auto-generated block of `std::hash` specializations for many Vulkan-Hpp structs in `VULKAN_HPP_NAMESPACE`.  
It enables these structs to be used as keys in hash-based containers (directly or as part of higher-level cache keys).

### Important Symbols / Patterns
- `template <> struct hash<...>`: one specialization per Vulkan type.
- `operator()(...) const VULKAN_HPP_NOEXCEPT`: computes hash for a struct instance.
- `VULKAN_HPP_HASH_COMBINE(seed, field)`: central combine primitive used for every field.
- `sType`/`pNext` are consistently included for extensible Vulkan structs.
- Mixed strategies for sequences:
  - Some fixed arrays are hashed element-by-element (for example extension/layer/property name buffers).
  - Many pointer-backed collections hash `count` + pointer value, not pointed-to contents.

### Configuration / Compile Gates
Hash specializations are conditionally compiled behind platform/feature macros, including:
- `VK_USE_PLATFORM_WIN32_KHR`
- `VK_USE_PLATFORM_METAL_EXT`
- `VK_USE_PLATFORM_ANDROID_KHR`
- `VK_USE_PLATFORM_FUCHSIA`
- `VK_USE_PLATFORM_OHOS`
- `VK_USE_PLATFORM_SCREEN_QNX`
- `VK_USE_PLATFORM_IOS_MVK`, `VK_USE_PLATFORM_MACOS_MVK`
- `VK_ENABLE_BETA_EXTENSIONS`

So available hash overloads depend on build target and enabled Vulkan beta/platform flags.

### Dependencies
- Vulkan-Hpp type definitions (the structs themselves).
- Namespace/config macros (`VULKAN_HPP_NAMESPACE`, `VULKAN_HPP_NOEXCEPT`).
- `VULKAN_HPP_HASH_COMBINE` definition from earlier in this header set.
- Standard hashing infrastructure (`std::hash` specialization mechanism).

### Integration Role
This chunk covers broad API areas (display/surface, draw commands, external memory/semaphore/fence import-export, image/framebuffer/pipeline state, generated commands, physical-device features/properties).  
It is part of Vulkan-Hpp’s “hash support layer,” making wrapper structs hashable without user-written adapters.

### Risks / Caveats
- Pointer-heavy fields (`pNext`, `p*`, handles) are often hashed by address/value identity, not deep semantic contents.
- For C-string loops (for example display/layer/extension names), correctness assumes valid null-terminated pointers.
- Fixed-size character arrays being hashed byte-by-byte can be sensitive to trailing-byte initialization quality.
- Equality/hash semantic mismatch risk if users expect “structural equivalence” while hash uses pointer identity for nested data.

### Study Notes
- Treat this file as generated and pattern-driven; manual edits are likely overwritten.
- When debugging cache-key behavior, verify whether a type’s hash path uses deep field hashing vs pointer identity.
- For deterministic cross-run caching, avoid relying on hashes of structs containing transient pointers unless normalized first.
