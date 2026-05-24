## CHUNK Notes — `sources/graphics/vulkan-headers/registry/validusage.json` (chunk-d2793c86beb2-00017-of-00060)

### Purpose
This chunk is a large slice of Vulkan Valid Usage ID (VUID) metadata, mainly for copy/blit/resolve/memory-marker/tensor-copy commands and related structs. It encodes normative validation rules as structured JSON entries (`vuid`, human-readable `text`, and spec `page`).

### Important symbols/configuration in this chunk
- Entry shape: object key per command/struct (for example `vkCmdBlitImage`, `VkResolveImageInfo2`), usually with `core` array of rule objects.
- Rule fields:
  - `vuid`: stable validation identifier.
  - `text`: spec requirement.
  - `page`: spec chapter link target (mostly `chapters/copies.html`, some `chapters/drawing.html`).
- Major API groups present:
  - Host/image copy structs and commands: `VkImageToMemoryCopy`, `vkCopyImageToImage`, `VkCopyImageToImageInfo`.
  - Indirect memory copy families: `vkCmdCopyMemoryIndirectKHR/NV`, `VkCopyMemoryIndirectInfoKHR`, `VkCopyMemoryIndirectCommandKHR`, `vkCmdCopyMemoryToImageIndirectKHR/NV`, `VkCopyMemoryToImageIndirectInfoKHR`, `VkCopyMemoryToImageIndirectCommandKHR`.
  - Blit families: `vkCmdBlitImage`, `vkCmdBlitImage2`, `VkBlitImageInfo2`, `VkImageBlit`, `VkImageBlit2`, `VkBlitImageCubicWeightsInfoQCOM`.
  - Resolve families: `vkCmdResolveImage`, `vkCmdResolveImage2`, `VkResolveImageInfo2`, `VkImageResolve`, `VkImageResolve2`, `VkResolveImageModeInfoKHR`.
  - AMD marker/write commands: `VkMemoryMarkerInfoAMD`, `vkCmdWriteMarkerToMemoryAMD`, `vkCmdWriteBufferMarker2AMD`, `vkCmdWriteBufferMarkerAMD`.
  - ARM tensor copy: `vkCmdCopyTensorARM`, `VkCopyTensorInfoARM`, `VkTensorCopyARM`.
  - Drawing-state crossover at end: `VkPipelineInputAssemblyStateCreateInfo`, start of `vkCmdSetPrimitiveRestartEnable`.

### Dependencies and feature coupling
Rules heavily depend on:
- Feature bits (`maintenance8`, `maintenance10`, `synchronization2`, `indirectCopy`, `indirectMemoryCopy`, etc.).
- Extension/platform-specific types (QCOM transform/cubic weights, AMD marker APIs, ARM tensor APIs, NV/KHR indirect copy variants).
- Queue/pool capability constraints (`VK_QUEUE_*` requirements).
- Format feature bits and image/buffer usage flags.
- Layout/state correctness, sparse binding rules, alignment and non-overlap constraints.

### Integration role
This data is the validation contract layer between Vulkan spec text and tooling/runtime checks (validation layers, generator pipelines, conformance references, doc linking). The mirrored command families (`*` vs `*2`, KHR vs NV) indicate broad cross-version compatibility handling.

### Risks / watchpoints
- High duplication across related commands (`vkCmdBlitImage` vs `vkCmdBlitImage2`, `vkCmdResolveImage` vs `vkCmdResolveImage2`, KHR vs NV indirect copy) increases drift risk.
- Many rules are feature-conditional; incorrect feature gating can produce false validation errors or missed checks.
- Copy/resolve constraints are dense (aspect masks, offsets/extents, layer/mip bounds, alignment, protected memory), easy to mis-implement.
- Chunk is partial and starts/ends mid-token, so structural conclusions are local to visible entries only.

### Study notes
- Best way to study: group VUIDs by invariant class:
  1. Handle/parameter validity
  2. Feature/extension preconditions
  3. Resource creation flags/format features
  4. Layout/state/queue-scope constraints
  5. Geometry bounds/alignment/non-overlap
- Track paired APIs (`X` and `X2`) side-by-side to spot semantic deltas (often `pNext` extensibility and expanded format/aspect behavior).
