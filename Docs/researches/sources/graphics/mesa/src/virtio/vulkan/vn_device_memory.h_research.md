# Research: sources/graphics/mesa/src/virtio/vulkan/vn_device_memory.h

Source group: `group-021817-387ac41b69e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/virtio/vulkan/vn_device.c`
- **Purpose:** Core Venus logical-device lifecycle: queue setup/teardown, extension filtering/fixing, feedback pool/pool-command setup, and Vulkan entrypoints (`vn_CreateDevice`, `vn_DestroyDevice`, `vn_GetDeviceProcAddr`).
- **Important symbols/config:**
  - `vn_queue_init` / `vn_queue_fini`: binds queues to renderer timeline rings (`ring_idx`), supports `emulate_second_queue`.
  - `vn_device_fix_create_info`: rewrites enabled device extensions (adds required transport/WSI helpers, blocks extensions handled virtually).
  - `vn_device_feedback_pool_init`, `vn_feedback_cmd_pools_init`: host-visible feedback infrastructure.
  - `dev->has_sync2`: derived from renderer API version or `KHR_synchronization2`.
  - `VN_PERF(NO_*_FEEDBACK)` gates feedback allocations.
- **Dependencies:** `vn_instance` (ring index allocator), `vn_physical_device` capabilities/version tables, `vn_feedback`, `vn_queue`, protocol calls (`vn_call_*`, `vn_async_*`, `vn_submit_*`), disk cache utility for shader-cache ID workaround.
- **Integration role:** Central bridge from app `VkDeviceCreateInfo` to renderer-facing create/destroy flow; initializes subsystems consumed by memory/image/queue/sync paths.
- **Risks:**
  - Extension rewrite logic is policy-heavy; drift vs renderer capabilities can cause subtle feature mismatch.
  - Ring index release ordering is critical; code explicitly avoids reuse before `vkDestroyDevice` emission.
  - Emulated queue path shares queue identity/state; misuse can affect isolation assumptions.
- **Study notes:** Cross-read with `vn_physical_device_get_native_extensions` and queue submission/sync code to validate why specific extensions are blocked/added.

### `sources/graphics/mesa/src/virtio/vulkan/vn_device.h`
- **Purpose:** Declares `struct vn_device` and handle casts for Venus device object.
- **Important symbols/config:**
  - `queue_families`/`queue_family_count`: unique family list used by feedback command pools.
  - `feedback_pool` + `fb_cmd_pools`: shared feedback infrastructure.
  - Requirement caches: `buffer_reqs_cache`, `image_reqs_cache`.
  - `has_sync2`, `mutex`, `chains` for capability/serialization and chain tracking.
- **Dependencies:** Includes buffer/memory/feedback/image headers; embeds `vn_instance`, `vn_physical_device`, `vn_ring` pointers.
- **Integration role:** State hub passed across most device-level modules.
- **Risks:** Lifetime ordering is important (queues, feedback pools, caches, mutex/chains) and is enforced in `vn_device.c`.
- **Study notes:** Track who mutates `chains` and `mutex` to understand thread-safety boundaries.

### `sources/graphics/mesa/src/virtio/vulkan/vn_device_memory.c`
- **Purpose:** Implements `VkDeviceMemory` allocation/import/export/map/flush/invalidate/free for Venus with renderer BO coordination.
- **Important symbols/config:**
  - Allocation modes: `vn_device_memory_alloc_simple`, `_alloc_export`, `_alloc_guest_vram`, `import_dma_buf`.
  - Sequencing fields in `vn_device_memory`: `bo_ring_seqno(_valid)`, `bo_roundtrip_seqno(_valid)`.
  - `vn_device_memory_fix_alloc_info`: rewrites pNext for renderer handle type and guest-vram behavior.
  - `vn_device_memory_emit_report`: emits `VK_EXT_device_memory_report` events.
- **Dependencies:** `vn_renderer[_util]` BO APIs, ring submit/roundtrip helpers, Android AHB path, WSI memory info init, protocol driver calls.
- **Integration role:** Critical ownership/ordering shim between Vulkan memory objects and virtgpu/renderer resources, including external-memory fd workflows.
- **Risks:**
  - Correctness depends on subtle async ordering and roundtrip waits; mistakes can cause use-after-free or stale resource visibility.
  - Mapping assumes mappable-type implies BO creatable (explicitly called out as imperfect).
  - FD ownership must be precise (`close(fd)` only on successful import path).
- **Study notes:** Follow call chains into `vn_renderer_bo_*` and ring sequencing helpers to validate synchronization guarantees end-to-end.

### `sources/graphics/mesa/src/virtio/vulkan/vn_device_memory.h`
- **Purpose:** Defines Venus device-memory object layout and exported helpers.
- **Important symbols/config:**
  - `base_bo` indicates mapped/external backing.
  - `bo_ring_seqno*` and `bo_roundtrip_seqno*` document ordering contracts in comments.
  - `map_end` supports `VK_WHOLE_SIZE` flush/invalidate range handling.
  - `dedicated_img` is WSI-specific metadata hook.
- **Dependencies:** Relies on `vn_common` types and renderer BO type.
- **Integration role:** Shared ABI/state for memory ops across memory, image, and WSI paths.
- **Risks:** Mismanaging seqno flags leads to missed waits or unnecessary blocking.
- **Study notes:** Header comments are key; treat them as required invariants when auditing memory lifetime bugs.

### `sources/graphics/mesa/src/virtio/vulkan/vn_feedback.c`
- **Purpose:** Implements host-visible feedback buffers/slots and injected command-buffer feedback for fences, semaphores, events, and queries.
- **Important symbols/config:**
  - `vn_feedback_pool_*`: slot suballocator with grow-on-demand mapped coherent buffers.
  - `vn_feedback_cmd_alloc/free`, `vn_query_feedback_cmd_alloc/free`, `vn_semaphore_feedback_cmd_alloc/free`.
  - `vn_event_feedback_cmd_record`, `vn_query_feedback_cmd_record_internal`: explicit barriers + transfer ops to publish status/counters.
  - Sync1 fallback conversion (`vn_build_buffer_memory_barrier`) when sync2 unavailable.
- **Dependencies:** Command pool/buffer APIs, queue-family capability checks, query/event/semaphore object types, device queue-family list.
- **Integration role:** Shared infra enabling low-latency CPU polling semantics for sync/query objects without blocking renderer roundtrips.
- **Risks:**
  - Barrier correctness is subtle; wrong stage/access masks can produce stale host reads.
  - Pool/thread safety centered on coarse mutexes; potential contention under high sync object churn.
  - Command pool creation skips non-feedback-capable queue families; callers must handle null pool handles.
- **Study notes:** Compare injected barriers against Vulkan sync spec language (especially query copy/reset comments already embedded).

### `sources/graphics/mesa/src/virtio/vulkan/vn_feedback.h`
- **Purpose:** Public declarations/types for feedback slots, buffers, command pools, and helper inline accessors.
- **Important symbols/config:**
  - `enum vn_feedback_type` and `struct vn_feedback_slot` union (`status`/`counter`).
  - `vn_feedback_pool`, `vn_feedback_cmd_pool`, `vn_feedback_buffer`.
  - Inline helpers enforce type expectations (`vn_feedback_set_status`, `vn_feedback_set_counter`).
- **Dependencies:** `vn_common` list/mutex/Vulkan types.
- **Integration role:** Contract surface consumed by queue/sync/query/event code.
- **Risks:** Caller misuse of slot type vs union member can corrupt state; assertions catch debug builds only.
- **Study notes:** Map each feedback type to its producer/consumer path to confirm lifecycle ownership.

### `sources/graphics/mesa/src/virtio/vulkan/vn_host_copy.c`
- **Purpose:** Implements host image copy/transition entrypoints, including data-size calculation for host pointer transfers.
- **Important symbols/config:**
  - Async passthrough: `vn_TransitionImageLayout`, `vn_CopyImageToImage`, `vn_CopyMemoryToImage`.
  - Size calculators: `vn_get_memcpy_size` (layout query path) and `vn_get_copy_size` (theoretical minimum packed extent).
  - `VK_HOST_IMAGE_COPY_MEMCPY` toggles size strategy.
- **Dependencies:** Image metadata helpers (`vk_image_subresource_layer_count`, `vk_format_*`), `vn_GetImageSubresourceLayout2`, host-copy protocol calls.
- **Integration role:** Device-level implementation of host copy extension commands, balancing correctness (OOB avoidance) and transport performance (per-region direct pointer encoding).
- **Risks:**
  - Size computation must exactly match spec rules for block-compressed/depth-stencil aspects.
  - Async copy-to-image has deferred error visibility versus synchronous copy-to-memory path.
- **Study notes:** Validate against Vulkan host image copy extension language; this file encodes many spec corner cases.

### `sources/graphics/mesa/src/virtio/vulkan/vn_icd.c`
- **Purpose:** Vulkan ICD glue: forwards loader proc lookup and checks API version compatibility with negotiated loader interface.
- **Important symbols/config:**
  - `vk_icdGetInstanceProcAddr` -> `vn_GetInstanceProcAddr`.
  - `vn_icd_supports_api_version`: allows Vulkan 1.1+ only when ICD interface version >= 5.
- **Dependencies:** Loader negotiation helper `vk_get_negotiated_icd_version`, instance dispatch function.
- **Integration role:** Early compatibility gate used during instance creation.
- **Risks:** If loader negotiation assumptions change, version gate may reject/accept incorrectly.
- **Study notes:** Pair with `vk_icdNegotiateLoaderICDInterfaceVersion` implementation (elsewhere) for full handshake behavior.

### `sources/graphics/mesa/src/virtio/vulkan/vn_icd.h`
- **Purpose:** Declares exported ICD loader entrypoints and internal API-version support helper.
- **Important symbols/config:** `vk_icdNegotiateLoaderICDInterfaceVersion`, `vk_icdGetInstanceProcAddr`, `vk_icdGetPhysicalDeviceProcAddr`, `vn_icd_supports_api_version`.
- **Dependencies:** `vn_common.h` for Vulkan/public symbol macros.
- **Integration role:** Loader-facing ABI declaration point.
- **Risks:** ABI mismatch here breaks loader-driver linkage immediately.
- **Study notes:** Ensure symbol visibility/`PUBLIC` macros align with build system export lists.

### `sources/graphics/mesa/src/virtio/vulkan/vn_image.c`
- **Purpose:** Implements image/image-view/sampler/ycbcr creation/destruction plus image memory requirement caching and WSI/AHB-specialized behavior.
- **Important symbols/config:**
  - Image reqs cache (`IMAGE_REQS_CACHE_MAX_ENTRIES`, BLAKE3 keying, LRU, skip on unsupported pNext).
  - Deferred image paths for AHB/swapchain on Android; `deferred`/`deferred_initialized`.
  - `vn_image_fix_create_info`: normalizes external handle types to renderer expectations.
  - `vn_BindImageMemory2`: special handling for WSI memory when `memory == VK_NULL_HANDLE`.
  - Aspect remap for deferred AHB tiling modifier queries (`vn_image_get_aspect`).
- **Dependencies:** Android + WSI helpers, physical-device renderer-handle config, device memory, protocol driver calls, vk_format helpers.
- **Integration role:** High-traffic object path tying together external memory, WSI, requirements querying, and async host renderer calls.
- **Risks:**
  - Cache key intentionally excludes unsupported pNext by skipping cache; wrong inclusion/exclusion could return invalid reqs.
  - Deferred image lifecycle must avoid destroying uninitialized renderer objects.
  - External handle rewrite policy must stay aligned with renderer accepted handle types.
- **Study notes:** Audit alongside `vn_wsi_*` and Android import paths to understand all image creation branches.

### `sources/graphics/mesa/src/virtio/vulkan/vn_image.h`
- **Purpose:** Declares Venus image-related object structs, reqs cache structs, and APIs.
- **Important symbols/config:**
  - `VN_PRESENT_SRC_INTERNAL_LAYOUT` currently `VK_IMAGE_LAYOUT_GENERAL` (debuggable ownership-transfer behavior switch).
  - `vn_image_memory_requirements` and cache entry/table structs.
  - `struct vn_image` deferred flags and WSI sidecar fields.
- **Dependencies:** `vn_common` plus types used by image/memory/WSI code.
- **Integration role:** Shared layout contract for image module and consumers.
- **Risks:** Changing internal present layout macro affects synchronization/ownership semantics broadly.
- **Study notes:** Cache debug counters are useful when profiling async image create effectiveness.

### `sources/graphics/mesa/src/virtio/vulkan/vn_instance.c`
- **Purpose:** Implements instance lifecycle: extension exposure, renderer connection/version negotiation, ring/shmem setup, driconf parsing, and dispatch entrypoints.
- **Important symbols/config:**
  - `vn_instance_supported_extensions`: locally-advertised instance/WSI extensions.
  - Renderer compatibility checks: wire format, vk.xml version bounds, extension spec version clamping.
  - Ring init (`vn_instance_init_ring`) with watchdog and TLS ring list.
  - Stub-instance fallback: on renderer init failure with `VK_ERROR_INITIALIZATION_FAILED`, returns success with limited instance.
  - DRI options influence implicit fencing and WSI multi-plane modifier behavior.
- **Dependencies:** ICD version helper, renderer/ring modules, transport/protocol info init, dri config system, physical-device discovery.
- **Integration role:** Global bootstrap and capability policy center for the Venus driver.
- **Risks:**
  - Stub-instance behavior can surprise consumers if later operations assume fully initialized renderer.
  - Version negotiation logic is multi-layered (app API, renderer API, vk.xml caps); errors can be hard to diagnose.
  - Shared-memory pool sizing is fixed constants; may impact workloads with unusual command/reply patterns.
- **Study notes:** Follow initialization failure paths carefully; they diverge intentionally from standard hard-fail behavior.

### `sources/graphics/mesa/src/virtio/vulkan/vn_instance.h`
- **Purpose:** Defines `struct vn_instance`, API version policy macros, and inline helpers for shmem and ring-index allocation.
- **Important symbols/config:**
  - `VN_MIN_RENDERER_VERSION` and conditional `VN_MAX_API_VERSION` based on Android API constraints.
  - `ring_idx_used_mask` with `vn_instance_acquire_ring_idx`/`release_ring_idx` (`ring 0` reserved for CPU timeline).
  - Stored renderer API/version split (`renderer_api_version` vs `renderer_version`).
- **Dependencies:** `vn_renderer_util` and common Vulkan/threading types.
- **Integration role:** Cross-module shared state for renderer transport, ring scheduling, physical-device cache, and feature flags.
- **Risks:**
  - Ring index allocator assumes `max_timeline_count` and 64-bit mask semantics; large limits or misuse could break allocation logic.
  - Assertions enforce invariants (e.g., never allocate ring 0) but release builds rely on caller correctness.
- **Study notes:** Ring index handling is fundamental to queue binding in `vn_device.c`; review both together for concurrency/resource-limit analysis.

