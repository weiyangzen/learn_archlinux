### CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00016-of-00060`)

**Purpose**
- This chunk is a dense slice of Vulkan Valid Usage ID (VUID) rules for copy operations, centered on `chapters/copies.html`.
- It encodes machine-readable validation constraints (VUID + human text + spec page) used by tooling/layers/docs generation, not executable logic.

**Important symbols/configuration observed**
- Core schema pattern repeated: object key (command/struct) -> `"core"` array -> `{ "vuid", "text", "page" }`.
- Major APIs/structs in this chunk:
  - `VkCopyImageInfo2`, `VkImageCopy2`
  - `vkCmdCopyBufferToImage`, `vkCmdCopyImageToBuffer` and `...2` variants
  - `VkCopyBufferToImageInfo2`, `VkCopyImageToBufferInfo2`
  - KHR address-based copy path: `vkCmdCopyMemoryToImageKHR`, `vkCmdCopyImageToMemoryKHR`, `VkCopyDeviceMemoryImageInfoKHR`, `VkDeviceMemoryImageCopyKHR`
  - Host copy path: `vkCopyMemoryToImage`, `vkCopyImageToMemory`, `VkCopyMemoryToImageInfo`, `VkCopyImageToMemoryInfo`, `VkMemoryToImageCopy`
  - Rotation extension struct: `VkCopyCommandTransformInfoQCOM`
- Recurrent rule families:
  - Image type dimensional constraints (`1D/2D/3D` offset/depth/layer coupling)
  - Block-compressed alignment (`texel block extent/size` multiples)
  - Queue capability gates (`GRAPHICS/COMPUTE/TRANSFER`, `maintenance10/11`)
  - Protected/unprotected memory constraints (`protectedNoFault`, protected flags)
  - Format feature gating (`TRANSFER_SRC/DST`, depth/stencil copy-on-compute/transfer bits)
  - Layout validity constraints (`*_TRANSFER_*_OPTIMAL`, `GENERAL`, `SHARED_PRESENT_KHR`)
  - Region non-overlap and bounds checks
  - `sType/pNext` strictness and handle validity

**Dependencies and feature gates**
- Strong coupling to extension/feature state:
  - `VK_KHR_maintenance1`, `maintenance5`, `maintenance10`, `maintenance11`
  - `VK_KHR_sampler_ycbcr_conversion`
  - `VK_EXT_depth_range_unrestricted`
  - `VK_QCOM` transform copy path via `VkCopyCommandTransformInfoQCOM`
  - Host image copy flags (`VK_HOST_IMAGE_COPY_MEMCPY_BIT`)
- Also depends on device/queue properties and image creation metadata (`VkImageCreateInfo`, format features, queue family capabilities).

**Integration role**
- This chunk appears to be authoritative validation data consumed by Vulkan ecosystem tooling (validation-layer checks, generated docs/tables, conformance-facing diagnostics keyed by VUID).
- It bridges API variants (legacy commands vs `...2` structs/calls) by mirroring equivalent constraints across interfaces.

**Risks / quality concerns in this chunk**
- High duplication across old/new APIs and KHR/core variants increases drift risk when spec rules evolve.
- A few entries look textually suspicious (possible spec/data inconsistency), e.g. conditions about `dstImage` followed by requirement text referencing `srcImage`, and some `srcSubresource` mentions in buffer/image copy contexts where `imageSubresource` is expected.
- Chunk ends mid-entry (`regionCount must be greater t...`), so this view is incomplete and should not be used for exact final wording audits without adjacent chunks.

**Study notes**
- Best way to study: group rules by invariant type (geometry bounds, alignment, memory protection, queue support, format features) rather than by command name.
- `...2` APIs mostly restate legacy constraints with struct indirection (`pCopy*Info->pRegions`), so compare one-to-one when debugging validation errors.
- For troubleshooting real VUID hits, use the VUID string as primary key and then map to feature/queue/format preconditions first; those gates explain most surprising failures.
