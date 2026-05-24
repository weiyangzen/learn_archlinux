## CHUNK Notes — `sources/graphics/vulkan-headers/include/vulkan/vulkan_enums.hpp` (bytes 262144–524288)

### Purpose
This chunk is an auto-generated Vulkan-Hpp enum/flags mapping layer. It converts C Vulkan constants (`VK_*`) into strongly typed C++ `enum class` values and bitmask wrappers, covering core versions (1.0–1.4) plus many KHR/EXT/NV/ARM/QCOM/HUAWEI/etc. extensions.

### Important Symbols / Configuration
- Repeated pattern:
  - `enum class XxxFlagBits : VkXxxFlags { ... }`
  - `using XxxFlags = Flags<XxxFlagBits>;`
  - `template <> struct FlagTraits<XxxFlagBits> { WrappedType, isBitmask, allFlags }`
- Aliasing pattern for extension synonyms:
  - `KHR/EXT/NV` variants map to same conceptual value (e.g., `eFoo`, `eFooKHR`).
  - Type aliases like `using FooKHR = Foo;` preserve backward compatibility.
- Compile-time feature gates:
  - `#if defined(VK_ENABLE_BETA_EXTENSIONS)` for beta tokens.
  - Platform guards (`VK_USE_PLATFORM_ANDROID_KHR`, `..._WIN32_KHR`, `..._XLIB_KHR`, etc.) for OS-specific handle/surface enums.
- Non-flag enum families represented here:
  - `ImageLayout`, `QueryType`, `DynamicState`, `DescriptorType`, `DriverId`, `PresentModeKHR`, `ColorSpaceKHR`, video codec enums, etc.
- Trait specializations beyond flags:
  - `IndexTypeValue<T>` and `CppType<IndexType, ...>` map C++ index types (`uint8_t/16_t/32_t`) to Vulkan index enums and back.

### Dependencies
- Hard dependency on Vulkan C headers/constants (`Vk*` typedefs and `VK_*` macros).
- Depends on Vulkan-Hpp utility templates/macros defined elsewhere:
  - `Flags<>`, `FlagTraits<>`, `CppType<>`, `VULKAN_HPP_CONST_OR_CONSTEXPR`, deprecation macros.
- Build output depends on preprocessor environment (extensions/platform macros).

### Integration Role
- This is the central type-safe vocabulary used by Vulkan-Hpp API wrappers.
- `FlagTraits::allFlags` enables generic bitmask behavior and helper utilities.
- The aliases and duplicate enum entries smooth migration across extension promotion paths (EXT/KHR/core).

### Risks / Maintenance Concerns
- `allFlags` lists are manually generated snapshots; when new spec bits appear, stale headers can silently under-represent valid flags.
- Alias-heavy enums can confuse audits/logging (`eX`, `eXKHR`, `eXEXT` all present).
- Conditional compilation means binary/API surface differs by platform/build flags.
- Some flag sets intentionally empty (`allFlags = {}`), which is correct but easy to misread as incomplete.
- Chunk ends mid-section, so local completeness cannot be assumed for nearby enum groups.

### Study Notes
- Read this file as a schema, not business logic.
- Best mental model: “C macro universe -> typed C++ facade + compatibility aliases.”
- High-value domains in this chunk:
  - Sync/query (`AccessFlagBits`, `PipelineStageFlagBits2`, `AccessFlagBits2`)
  - Resource usage/features (`BufferUsage*`, `FormatFeatureFlagBits2`)
  - Pipeline creation/dynamic state (`PipelineCreate*`, `DynamicState`)
  - WSI/surface/swapchain enums
  - External memory/fence/semaphore handles/features
  - Video encode/decode capability and control flag families.
