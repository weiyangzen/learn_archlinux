## `sources/graphics/vulkan-headers/include/vulkan/vulkan_hash.hpp` (chunk `00001/00005`)

### Purpose
- Provides `std::hash` specializations for Vulkan-Hpp wrapper types so they can be used in hash-based containers (`std::unordered_map`, `std::unordered_set`, etc.).
- This chunk covers:
  - Generic hashing for `VULKAN_HPP_NAMESPACE::Flags<BitType>`.
  - Many handle wrappers (`Instance`, `Device`, `Buffer`, `Image`, extension handles, etc.) by casting to raw `Vk*` handles.
  - Start of a very large C++14+ block hashing Vulkan structs by combining fields.

### Important symbols / configuration
- `VULKAN_HPP_EXPORT namespace std { ... }`: exports hash specializations from generated header.
- `template <typename BitType> struct hash<VULKAN_HPP_NAMESPACE::Flags<BitType>>`: hashes underlying enum value.
- `#if 14 <= VULKAN_HPP_CPP_VERSION`: enables struct hashing only for C++14+.
- `VULKAN_HPP_HASH_COMBINE(seed, value)`: combine macro (Boost-like mix constant `0x9e3779b9`), overridable by defining macro beforehand.
- Platform/feature gates that control available specializations:
  - `VK_ENABLE_BETA_EXTENSIONS`
  - `VK_USE_PLATFORM_FUCHSIA`
  - `VK_USE_PLATFORM_ANDROID_KHR`
  - `VK_USE_PLATFORM_WIN32_KHR`
  - `VK_USE_PLATFORM_DIRECTFB_EXT`
- String/array handling patterns in hashers:
  - Null-terminated char loops (`for (char const * p = ...; *p != '\0'; ++p)`).
  - Fixed-size array loops (`VK_UUID_SIZE`, `VK_MAX_DESCRIPTION_SIZE`, etc.).

### Dependencies
- Includes `vulkan/vulkan.hpp` unless `VULKAN_HPP_CXX_MODULE` is active.
- Relies on Vulkan-Hpp wrapper types (`VULKAN_HPP_NAMESPACE::*`) and raw Vulkan C types (`Vk*`).
- Uses C++ standard hashing/types (`std::hash`, `std::size_t`, `std::underlying_type`, `std::decay`).

### Integration role
- Acts as the bridge making Vulkan-Hpp objects hashable in STL containers.
- Important for engine/tooling code that keys caches by pipeline/state/create-info structs and handle objects.
- Generated from Vulkan XML registry, so it tracks API/extension surface automatically with header updates.

### Risks / caveats
- Many struct hashers include pointer fields (`pNext`, `pData`, `pRegions`, etc.) by pointer value, not deep content; hash reflects address identity, not pointed-to payload.
- String hashing assumes non-null C-string pointers in fields where loop dereferences immediately; invalid/null values would be unsafe.
- Hash stability is process-local for pointer-containing structs (ASLR/address changes), so unsuitable for persistent/on-disk keys.
- Generated file is huge; compile-time and template instantiation cost can be noticeable.
- Since it is generated, manual edits are brittle and likely overwritten.

### Study notes
- Treat handle hashers as identity hashers over raw Vulkan handles.
- For pipeline/state dedup, confirm whether address-based hashing of pointer members matches intended equality semantics in your code.
- If deterministic cross-run hashing is needed, create project-level canonical hashers that serialize pointed-to data instead of using these default specializations.
- For later chunks, expect continuation of struct specializations across most Vulkan create/info structs and extensions.
