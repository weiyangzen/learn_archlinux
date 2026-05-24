## `sources/desktop/qtbase/src/gui/vulkan/vk.xml` (chunk `ac605a14e146-00001-of-00011`)

**Purpose**
- Canonical Vulkan registry XML (normative upstream schema/content), defining API surface metadata used to generate headers, reference docs, and validation language.
- This chunk covers registry metadata plus a large portion of `<types>`: platform wiring, core macros, handles, many bitmask/enum type declarations, function pointers, and foundational structs.

**Important symbols/configuration in this chunk**
- Platform gating: `<platform name=... protect=VK_USE_PLATFORM_...>` and `VK_ENABLE_BETA_EXTENSIONS`.
- Vendor/author tags: `<tags><tag name="KHR|EXT|NV|...">...`.
- Header/version macros: `VK_MAKE_API_VERSION`, `VK_API_VERSION_*`, `VK_HEADER_VERSION` (vulkan: `308`, vulkansc: `17`), `VK_HEADER_VERSION_COMPLETE`.
- Handle model macros: `VK_DEFINE_HANDLE`, `VK_DEFINE_NON_DISPATCHABLE_HANDLE`, `VK_NULL_HANDLE`, `VK_USE_64_BIT_PTR_DEFINES`.
- API split markers: many definitions are conditional on `api="vulkan"` vs `api="vulkansc"`.
- Type-system metadata fields heavily used by generators:
- `requires`, `alias`, `bitvalues`, `parent`, `objtypeenum`, `structextends`, `optional`, `len`, `values`, `returnedonly`, `noautovalidity`, `deprecated`.
- Extensive base structs and pipeline/resource structs (`VkInstanceCreateInfo`, `VkDeviceCreateInfo`, `VkBufferCreateInfo`, `VkGraphicsPipelineCreateInfo`, `VkPhysicalDeviceLimits`, etc.), including WSI and extension structs.

**Dependencies**
- Declares dependency edges to native platform headers/types: Xlib/Xrandr, Wayland, Win32, XCB, DirectFB, Zircon, GGP, QNX Screen, NvSciSync/NvSciBuf.
- Core scalar types depend on `vk_platform.h`.
- Many structs/enums/bitmasks depend on cross-references via `requires` and aliases (KHR/EXT/NV compatibility mapping).

**Integration role**
- Acts as machine-readable source of truth for Vulkan type/ABI/API metadata that downstream tooling consumes.
- In this repo location (`qtbase/src/gui/vulkan`), it is effectively a vendored registry input for Vulkan-related integration/generation rather than handwritten runtime logic.

**Risks**
- Manual edits are high-risk: small XML metadata changes can silently alter generated headers/validation behavior.
- Platform guard mistakes (`VK_USE_PLATFORM_*`) can break cross-platform builds or surface declarations.
- Alias/`requires` inconsistencies can cause duplicate, missing, or incompatible type emission.
- `vulkan` vs `vulkansc` divergence (macros/typedef forms) introduces safety-critical mismatch risk.
- This chunk ends mid-definition (`VkImportMemorySciBufInfoNV`), so full dependency/consistency checks require later chunks.

**Study notes**
- Read this file as a schema-driven graph, not plain declarations: focus on `requires`, `alias`, `structextends`, and `len/optional/noautovalidity`.
- Track three layers separately:
- Registry metadata (`platforms`, `tags`),
- ABI/type primitives/macros,
- API object model (handles, enums/bitmasks, structs).
- For review/debug, prioritize structs with `pNext` chains and extension `structextends` links, since these drive most compatibility/validation complexity.
