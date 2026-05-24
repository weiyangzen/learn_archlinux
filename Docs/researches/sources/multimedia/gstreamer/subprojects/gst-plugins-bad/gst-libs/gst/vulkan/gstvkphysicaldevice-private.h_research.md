# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkphysicaldevice-private.h

Source group: `group-024414-82f4a09968f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkinstance.c`
- **Purpose:** Implements `GstVulkanInstance` lifecycle: enumerate instance capabilities, select/extensions/layers, create `VkInstance`, expose device creation/context helpers.
- **Important symbols/config:** `requested-api-major/minor` properties, `GST_VULKAN_INSTANCE_API_VERSION` env override (debug builds), `create-device` signal, `enabled_layers/extensions`, `supported_instance_api` vs `configured_instance_api`.
- **Dependencies:** Vulkan loader (`vkEnumerate*`, `vkCreateInstance`, debug callbacks), GStreamer object/context APIs, display integration (`gst_vulkan_display_choose_type_unlocked()`), device creation (`gst_vulkan_device_new_with_index()`).
- **Integration role:** Entry point for Vulkan in GStreamer pipelines; publishes instance via `GstContext`, creates/open devices, and centralizes extension/layer policy.
- **Risks:** `gst_vulkan_instance_get_layer_info_unlocked()` appears to write implementation version into `spec_version` instead of `implementation_version`; extension/layer toggles after open only warn; behavior differs by compile-time debug/extension macros.
- **Study notes:** Good reference for API-version negotiation and debug-utils/debug-report fallback wiring.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkinstance.h`
- **Purpose:** Public API/ABI contract for `GstVulkanInstance`.
- **Important symbols/config:** `GST_VULKAN_INSTANCE_CONTEXT_TYPE_STR`, instance struct fields (`VkInstance`, physical device array/count), version/extension/layer query APIs, context query helpers.
- **Dependencies:** `gst/vulkan/vulkan.h`, `GstObject`, `GstContext`, device types.
- **Integration role:** Used by elements and higher Vulkan abstractions to discover/share instance state.
- **Risks:** Public struct exposes handles/count; consumers must respect open/init timing documented by API.
- **Study notes:** Read alongside `.c` to understand when APIs are valid (before/after `open()`).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkmemory.c`
- **Purpose:** Implements Vulkan-backed `GstMemory` allocator and mapping/unmapping behavior.
- **Important symbols/config:** `_vulkan_memory_allocator`, `_vk_mem_init/new/map_full/unmap_full/share/free`, `gst_vulkan_memory_find_memory_type_index_with_requirements()`.
- **Dependencies:** Vulkan memory calls (`vkAllocateMemory`, `vkMapMemory`, invalidate/flush ranges), `GstAllocator` vfuncs, `GMutex`.
- **Integration role:** Foundation for Vulkan buffer/image memory wrappers in the plugin stack; registered allocator name `"Vulkan"`.
- **Risks:** `_vk_mem_copy()` and `_vk_mem_is_span()` are stubs; host-invisible memory map fails by design; suballocation comment warns about aliasing/synchronization hazards.
- **Study notes:** Mapping logic correctly handles non-coherent memory via invalidate/flush; shared memory tracks `vk_offset` separately from `GstMemory` offset.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkmemory.h`
- **Purpose:** Declares `GstVulkanMemory`/allocator types and public helpers.
- **Important symbols/config:** `GST_VULKAN_MEMORY_ALLOCATOR_NAME`, memory fields (`mem_ptr`, `properties`, `vk_offset`, `mapping`), alloc/find-memory-type APIs.
- **Dependencies:** Core GStreamer memory/allocator headers plus Vulkan.
- **Integration role:** Shared type definition for other Vulkan components (image/buffer memory wrappers and allocators).
- **Risks:** Exposed struct fields allow misuse if callers bypass API invariants (map count, wrapped ownership).
- **Study notes:** Header comments explain why `vk_offset` exists (to avoid conflicts with `GstMemory` offset semantics).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkoperation.c`
- **Purpose:** Implements `GstVulkanOperation`, an operation wrapper around command buffer recording/submission, barriers, dependencies, and query pools.
- **Important symbols/config:** `has_sync2/has_timeline/has_video`, dependency frame tracking, `gst_vulkan_operation_begin/end/reset`, barrier APIs, query APIs including inline video query path.
- **Dependencies:** `GstVulkanCommandPool/Queue/Fence/TrashList`, physical-device feature helpers, Vulkan submit/barrier/query APIs (`vkQueueSubmit`, `vkQueueSubmit2KHR`, `vkCmdPipelineBarrier2KHR`, query pool calls).
- **Integration role:** Higher-level execution primitive for Vulkan-based elements (especially image transitions and timeline semaphore choreography).
- **Risks:** New dependency-frame entries in `gst_vulkan_operation_update_frame_unlocked()` use stack struct without full zero-init; possible stale fields. Sync1 path truncates 64-bit stage/access assumptions. Query results are raw binary with limited type handling.
- **Study notes:** Clear pattern for dual-path sync2 vs legacy synchronization; post-submit barrier state propagation back into `GstVulkanImageMemory` is key behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkoperation.h`
- **Purpose:** Public API for operation orchestration.
- **Important symbols/config:** `GstVulkanOperation` with shared `cmd_buf`, barrier/dependency/query function set, `GstVulkanEncodeQueryResult`.
- **Dependencies:** `gstvkqueue.h` and transitively command-pool/buffer types.
- **Integration role:** Consumer-facing contract for elements performing queue submissions with synchronization abstraction.
- **Risks:** Caller must obey lock discipline around `cmd_buf` noted in docs; many APIs assume begin/end ordering.
- **Study notes:** API is designed for extension-aware behavior without forcing caller to branch on Vulkan version.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkphysicaldevice-private.h`
- **Purpose:** Internal feature/property helpers and pNext-chain utilities.
- **Important symbols/config:** feature probe declarations, `GstVulkanFormatProperties`, `vk_link_struct()`, `vk_find_struct()`.
- **Dependencies:** Vulkan base structs for pNext traversal and extension struct discovery.
- **Integration role:** Shared private glue for physical-device capability discovery and video-format/query support.
- **Risks:** `vk_link_struct()` assumes mutable valid chain tail; misuse could corrupt pNext chains.
- **Study notes:** `vk_find_struct()` is reused for feature detection in query/operation code.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkphysicaldevice.c`
- **Purpose:** Implements physical-device enumeration, feature/property capture, extension/layer listing, and capability query helpers.
- **Important symbols/config:** private cached arrays for layers/extensions, Vulkan 1.1+ feature/property chains, extra extension feature chaining (`timeline`, `sync2`, `video_*`), queue family ops extraction.
- **Dependencies:** `GstVulkanInstance`, Vulkan physical-device APIs including `*2` variants, private helpers from `gstvkphysicaldevice-private.h`.
- **Integration role:** Capability source for device/operation setup (e.g., sync2/timeline/video checks).
- **Risks:** Same implementation-version assignment bug as instance layer-info helper. Extensive compile-time `#if` paths can diverge behavior by SDK version. Feature/property getters return `NULL` on <1.2 despite legacy fields existing.
- **Study notes:** Good map of how GStreamer normalizes feature access across core-version vs extension-based capability exposure.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkphysicaldevice.h`
- **Purpose:** Public API/structs for `GstVulkanPhysicalDevice`.
- **Important symbols/config:** `GstVulkanQueueFamilyOps` (video ops + query status support), handle/property/feature/version APIs.
- **Dependencies:** Instance and queue headers; Vulkan core structs in public instance fields.
- **Integration role:** Used by device creation and scheduling logic to choose queues/features.
- **Risks:** Public struct access requires callers to respect initialization ordering from constructor/fill path.
- **Study notes:** Version check API explicitly intersects physical-device advertised version with instance-configured API ceiling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkqueue.c`
- **Purpose:** Implements `GstVulkanQueue` object, context propagation, command-pool creation, and submission mutex.
- **Important symbols/config:** private `submit_lock`, `gst_vulkan_queue_create_command_pool()`, context set/get/query helpers, submit lock/unlock API.
- **Dependencies:** `GstVulkanDevice`, `GstVulkanCommandPool`, Vulkan queue/pool APIs.
- **Integration role:** Queue abstraction used by operations and command pools; enforces external synchronization requirement around queue submit.
- **Risks:** In command-pool creation error path, lock handling appears inconsistent (`GST_OBJECT_LOCK` called again instead of unlock), potential deadlock/lock leak.
- **Study notes:** Submit lock API is simple but central for correctness in multithreaded queue submission.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkqueue.h`
- **Purpose:** Public API/ABI for `GstVulkanQueue`.
- **Important symbols/config:** `GST_VULKAN_QUEUE_CONTEXT_TYPE_STR`, queue identity fields (`VkQueue`, family/index), command-pool factory and submit lock APIs.
- **Dependencies:** device and command-pool headers.
- **Integration role:** Common queue handle exchange surface across elements via `GstContext`.
- **Risks:** Direct struct exposure means external code can bypass helper locks unless disciplined.
- **Study notes:** Pair with `gstvkoperation.c` to trace how queue lock is used around submit paths.

