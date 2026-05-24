### `sources/graphics/mesa/include/vulkan/vulkan_core.h` (chunk `00003/00006`)
**Purpose (in this chunk)**  
Declares a large mid-file block of Vulkan extension surface area: KHR/EXT constants, feature/property structs, enum/flag types, handle typedefs, function-pointer typedefs (`PFN_*`), and optional C prototypes guarded by `VK_NO_PROTOTYPES` / `VK_ONLY_EXPORTED_PROTOTYPES`.

**Important symbols / configuration**
- Extension identity macros repeat pattern:
  - `VK_<EXT> = 1`
  - `VK_<EXT>_SPEC_VERSION`
  - `VK_<EXT>_EXTENSION_NAME`
- Loader/prototype gates:
  - `#ifndef VK_NO_PROTOTYPES`
  - `#ifndef VK_ONLY_EXPORTED_PROTOTYPES`
- Heavy use of aliasing to core types (e.g., `typedef VkRenderingInfo VkRenderingInfoKHR;`) for promoted extensions.
- Major functional clusters present:
  - Display/swapchain/display-plane APIs (`VK_KHR_display*`, `VK_KHR_get_display_properties2`)
  - Video core + codec-specific encode/decode (H264/H265/AV1/VP9) and maintenance extensions
  - Dynamic rendering/synchronization/copy command families (`VK_KHR_dynamic_rendering*`, `VK_KHR_synchronization2`, `VK_KHR_copy_commands2`)
  - External memory/semaphore/fence FD interop
  - Device address command model (`VK_KHR_device_address_commands`) with new address-range command structs
  - Pipeline introspection/binaries (`VK_KHR_pipeline_executable_properties`, `VK_KHR_pipeline_binary`)
  - Maintenance 1..11 feature/property expansions
  - Debug callback legacy extension (`VK_EXT_debug_report`)
- Chunk ends mid-token at `#define VK_NV_glsl_shade`, confirming partial/truncated view.

**Dependencies**
- Relies on previously defined Vulkan base types (`VkDevice`, `VkStructureType`, `VkFlags`, etc.).
- Includes codec standard headers under `vk_video/`:
  - H264/H265/AV1/VP9 encode/decode std headers.
- Depends on extension enablement and feature structs passed through `pNext` chains at runtime.

**Integration role**
- Acts as ABI/API contract layer between app/loader/driver for extension discovery and calls.
- Supports both dynamic loading (`PFN_*`) and direct symbol use (when prototypes enabled).
- Central compatibility bridge for promoted extensions by aliasing KHR names to core equivalents.

**Risks / pitfalls**
- Compile-time vs runtime mismatch: macro presence does **not** imply device support.
- Incorrect `pNext` chaining or missing feature enablement can cause silent feature unavailability or validation errors.
- FD import/export APIs require strict ownership/lifetime handling (double-close/leak risk).
- Large alias surface can confuse whether behavior is extension-scoped vs core-promoted.
- Spec-version drift across drivers can change supported fields/flags despite identical headers.

**Study notes**
- Best read by extension family, not linearly.
- Track three layers per extension: identity macros -> data structs/enums -> callable entry points.
- For promoted extensions, cross-check core names first; KHR aliases are often compatibility veneers.
- Video sections are structurally similar across codecs; learn shared session/capability pattern once, then map codec-specific structs.
