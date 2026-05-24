# Research: sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_sampler_ycbcr_conversion.h

Source group: `group-021808-1e6e1f7141c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_query_pool.h`
- **Purpose:** Generated Venus wire helpers for query-pool commands: create/destroy/get-results/reset.
- **Important symbols/config:** `vn_sizeof_*`, `vn_encode_*`, `vn_decode_*`, `vn_submit_*`, `vn_call_*`, `vn_async_*`; command tags like `VK_COMMAND_TYPE_vkGetQueryPoolResults_EXT`; `VK_COMMAND_GENERATE_REPLY_BIT_EXT` controls reply allocation/decoding.
- **Dependencies:** `vn_ring.h` (submission/reply path), `vn_protocol_driver_structs.h` (primitive/struct serializers), Vulkan handle/types.
- **Integration role:** Marshals Vulkan API args into Venus command stream, allocates command buffer (stack or heap), optionally waits/decodes replies for sync calls.
- **Risks:** `pAllocator` is unsupported (`assert(false)` if non-NULL); most `pNext` chains are unsupported and encoded as null; pointer/count consistency is trusted; malloc failure makes async submit a no-op and sync path returns OOM only when waiting for reply.
- **Study notes:** `vkGetQueryPoolResults` uses out-buffer array-size signaling (`vn_encode_array_size`, `vn_peek_array_size`) rather than sending raw pointer data in request.

### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_queue.h`
- **Purpose:** Generated protocol layer for queue submission/wait/bind-sparse APIs, including legacy `VkSubmitInfo` and sync2-style `VkSubmitInfo2`.
- **Important symbols/config:** Recursive `*_pnext` walkers for `VkSubmitInfo`, `VkBindSparseInfo`; supported chain structs include device-group, protected submit, timeline semaphore, bind-sparse device-group; commands: `vkQueueSubmit`, `vkQueueWaitIdle`, `vkQueueBindSparse`, `vkQueueSubmit2`.
- **Dependencies:** Same Venus core (`vn_ring.h`, struct codecs), Vulkan synchronization and sparse-binding structs.
- **Integration role:** Central serialization path for queue work submission from guest driver to renderer process.
- **Risks:** Unknown/unsupported `pNext` entries are skipped; serializer does not cross-check semantic validity of counts/masks; large submit trees can trigger heap allocation per command; allocator callbacks unsupported where present.
- **Study notes:** This file is a key compatibility bridge between Vulkan 1.0 submit flow and synchronization2 submit flow on the wire format.

### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_render_pass.h`
- **Purpose:** Generated serializers/commands for render-pass creation/destruction and render-area granularity queries, covering both `RenderPassCreateInfo` and `RenderPassCreateInfo2`.
- **Important symbols/config:** Deep struct coverage (`VkAttachmentDescription*`, `VkSubpass*`, `VkSubpassDependency*`, multiview/aspect/stencil-layout/resolve/fragmentshadingrate helpers); extension-gated `pNext` handling via `vn_cs_renderer_protocol_has_extension(...)` for some chain entries.
- **Dependencies:** Venus ring/codec infrastructure plus many Vulkan render-pass-era structs; relies on extension capability checks from renderer protocol layer.
- **Integration role:** Encodes complex render-pass graphs into transport-safe command payloads and decodes object handles / granularity outputs.
- **Risks:** Unsupported `pNext` entries are silently dropped; optional extension structs only serialized when protocol advertises support; allocator callbacks unsupported; pointer+count invariants are caller-trusted.
- **Study notes:** Compare `CreateRenderPass` vs `CreateRenderPass2` paths when debugging feature gaps; `*_partial` encoders for output structs show “placeholder out arg in request, full value in reply” pattern.

### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_sampler.h`
- **Purpose:** Wire helpers for `vkCreateSampler` and `vkDestroySampler`.
- **Important symbols/config:** Standard Venus command lifecycle helpers (`sizeof/encode/decode/submit/call/async`) with command tags `VK_COMMAND_TYPE_vkCreateSampler_EXT` and `...Destroy...`.
- **Dependencies:** `vn_ring.h`, `vn_protocol_driver_structs.h`, `VkSamplerCreateInfo` codec from shared struct header.
- **Integration role:** Thin object-lifecycle transport shim for sampler handles.
- **Risks:** `pAllocator` unsupported; only create has sync return path; async destroy has no reply/ack.
- **Study notes:** Minimal header; good reference for the canonical generated pattern without complex `pNext` recursion.

### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_sampler_ycbcr_conversion.h`
- **Purpose:** Serialization and command transport for sampler YCbCr conversion object lifecycle.
- **Important symbols/config:** Local struct chain handler for `VkSamplerYcbcrConversionCreateInfo` (currently no supported extra `pNext`); command tags for create/destroy conversion.
- **Dependencies:** Shared Venus ring/codec headers and Vulkan YCbCr enums/structs.
- **Integration role:** Enables remote creation/destruction of YCbCr conversion state used by sampler/image-view workflows.
- **Risks:** Non-NULL allocator asserts; unsupported extra `pNext` dropped; caller must provide coherent format/model/range fields.
- **Study notes:** Useful to trace format-conversion feature transport separate from plain sampler creation.

### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_semaphore.h`
- **Purpose:** Generated wire layer for semaphore lifecycle and timeline-style ops (`get counter`, `wait`, `signal`) plus Mesa resource import/wait commands.
- **Important symbols/config:** Chain support for `VkSemaphoreCreateInfo` includes export + semaphore-type structs; command coverage includes `vkWaitSemaphores`, `vkSignalSemaphore`, `vkGetSemaphoreCounterValue`; Mesa-specific `vkWaitSemaphoreResourceMESA` / `vkImportSemaphoreResourceMESA`; header explicitly excludes FD import/export commands.
- **Dependencies:** Venus ring/codec, Vulkan sync structs, Mesa extension struct `VkImportSemaphoreResourceInfoMESA`.
- **Integration role:** Core synchronization transport layer between guest Vulkan API and host renderer.
- **Risks:** Missing FD-based semaphore commands in this protocol slice; unknown `pNext` ignored; allocator callbacks unsupported; out-pointer handling relies on pointer-presence marker agreement.
- **Study notes:** Important file for debugging timeline semaphore behavior and Mesa resource-sharing paths over Venus.

### `sources/graphics/mesa/src/virtio/venus-protocol/vn_protocol_driver_shader_module.h`
- **Purpose:** Generated helpers for shader module create/destroy commands.
- **Important symbols/config:** Standard command pipeline around `VK_COMMAND_TYPE_vkCreateShaderModule_EXT` and destroy counterpart; create reply decodes `VkResult` + optional handle.
- **Dependencies:** Venus ring/struct codecs, `VkShaderModuleCreateInfo` serializer from shared structs.
- **Integration role:** Transports SPIR-V module creation requests and lifecycle operations to renderer side.
- **Risks:** Allocator callbacks unsupported; large shader create payloads may force heap path; async create/destroy provide no immediate error result.
- **Study notes:** Another minimal-pattern file; useful baseline when comparing with more complex generated headers that include recursive chain logic.

