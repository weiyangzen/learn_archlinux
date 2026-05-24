## `sources/graphics/vulkan-headers/registry/validusage.json` (chunk `d2793c86beb2-00004-of-00060`)

- **Purpose**
  - This chunk is a dense slice of Vulkan Valid Usage rules (`VUID-*`) for synchronization and dynamic rendering.
  - It encodes machine-readable constraints as `{ vuid, text, page }` entries, mainly under `chapters/synchronization.html` and `chapters/renderpass.html`.

- **Important symbols/configuration in this chunk**
  - Major objects covered: `VkImageMemoryBarrier2`, `VkImageMemoryBarrier`, `VkHostImageLayoutTransitionInfo`, `VkTensorMemoryBarrierARM`, `VkTensorDependencyInfoARM`, `VkExternalMemoryAcquireUnmodifiedEXT`, `vkCmdBeginRendering`, `VkRenderingInfo`, plus wait/calibrated-timestamp commands.
  - Repeated rule families:
    - `srcAccessMask`/`dstAccessMask` must be compatible with `srcStageMask`/`dstStageMask`.
    - Feature/extension gates (e.g., `synchronization2`, `dynamicRendering`, `maintenance9/10`, ray tracing, video, micromap, host image copy, attachment feedback loop).
    - Queue family ownership rules (`EXTERNAL`, `FOREIGN_EXT`, `IGNORED`).
    - Layout legality (`oldLayout/newLayout`) and usage-flag compatibility.
    - Image subresource bounds/aspect correctness and depth-stencil layout coupling.
  - Schema pattern is consistent: each API/struct key has a `core` array of VUID records.

- **Dependencies**
  - Depends on Vulkan enum/feature namespace consistency (`Vk*` enums, extension tokens, feature names).
  - Semantically tied to spec anchors in `synchronization.html` and `renderpass.html`.
  - Includes extension-vendor branches (KHR/EXT/NV/QCOM/HUAWEI/ARM), so downstream consumers must support optional capability checks.

- **Integration role**
  - Acts as source-of-truth data for validation tooling/codegen (mapping runtime checks to canonical VUID messages).
  - Bridges API calls/struct fields to spec chapters for diagnostics and conformance messaging.

- **Risks**
  - High duplication and symmetry (src vs dst, `VkImageMemoryBarrier2` vs legacy `VkImageMemoryBarrier`) increases drift risk if updates are uneven.
  - Parsing risk: `text` includes HTML anchors and inline markup; consumers assuming plain text may mis-handle formatting/links.
  - Capability churn risk: many rules are feature/extension-conditional; stale capability tables can cause false positives/negatives.
  - Partial-view caveat: this chunk ends mid-entry (`VUID-VkRenderingInfo-sType-unique`), so complete constraints for `VkRenderingInfo` are not fully visible here.

- **Study notes**
  - Treat this chunk as a rule matrix:
    - First axis: API/struct.
    - Second axis: field (`srcStageMask`, `oldLayout`, `imageView`, etc.).
    - Third axis: condition (feature enabled? extension present?).
  - For comprehension, compare paired blocks:
    - `VkImageMemoryBarrier2` vs `VkImageMemoryBarrier`.
    - Device-side image barriers vs host-side transitions (`VkHostImageLayoutTransitionInfo`).
    - `vkCmdBeginRendering` command preconditions vs `VkRenderingInfo` attachment/detail constraints.
  - Pay extra attention to newer/less-common domains in this chunk: host image layout transitions, tensor barriers (ARM), dynamic rendering local read/maintenance10 flags, and calibrated timestamp `pNext` requirements.
