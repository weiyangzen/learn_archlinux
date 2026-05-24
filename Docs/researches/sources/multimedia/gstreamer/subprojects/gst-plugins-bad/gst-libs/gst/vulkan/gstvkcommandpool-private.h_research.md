# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkcommandpool-private.h

Source group: `group-024412-ab26c9018d7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkapi.h`
- **Purpose:** central Vulkan include shim for GStreamer Vulkan headers.
- **Key symbols/config:** defines `VK_PROTOTYPES`; conditionally defines `VK_DEFINE_NON_DISPATCHABLE_HANDLE(object)` as `uint64_t` to stabilize ABI/introspection across multilib.
- **Dependencies:** pulls `gstvkconfig.h`, `vulkan-prelude.h`, forward/enum headers, then `vulkan_core.h`.
- **Integration role:** common entry point used by many Vulkan wrappers.
- **Risks:** overriding Vulkan handle typedefs must stay consistent with `GST_VULKAN_NON_DISPATCHABLE_HANDLE_FORMAT`; mismatches can break GIR/API tooling.

### `.../gstvkbarrier.h`
- **Purpose:** shared barrier metadata types for Vulkan memory/buffer/image synchronization tracking.
- **Key symbols:** `GstVulkanBarrierType`, `GstVulkanBarrierFlags`, `GstVulkanBarrierMemoryInfo` (queue, pipeline/access flags, timeline semaphore/value).
- **Dependencies:** Vulkan types from `gstvkapi.h`, queue type from `vulkan_fwd.h`.
- **Integration role:** embedded by memory objects (e.g., buffer/image memory) to carry last-known sync state.
- **Risks:** fields are generic `guint64`; callers must map correctly to Vulkan stage/access bit domains.

### `.../gstvkbuffermemory.c`
- **Purpose:** implementation of `GstVulkanBufferMemory` allocator and lifecycle.
- **Key symbols/flow:** `_vk_buffer_mem_new_alloc*()`, `_vk_buffer_mem_map_full()`, `_vk_buffer_mem_free()`, public alloc/wrap APIs, `gst_vulkan_buffer_memory_init_once()`.
- **Dependencies:** Vulkan buffer APIs (`vkCreateBuffer`, `vkBindBufferMemory`), `GstVulkanMemory`, memory-type selection helper, `GstAllocator`.
- **Integration role:** backing storage for Vulkan buffer-based GstMemory and higher-level pools/codec bitstream buffers.
- **Risks:** `mem_copy/share/is_span` unimplemented (`NULL`/`FALSE`); map path has FIXME barrier note; typo `GST_CAT_DEFUALT` suggests logging macro hygiene issue.
- **Study notes:** follow call chain alloc -> requirements -> memory type -> bind -> map/unmap; verify wrapped vs owned destruction path.

### `.../gstvkbuffermemory.h`
- **Purpose:** public struct/API declarations for Vulkan buffer memory and allocator type.
- **Key symbols:** `GstVulkanBufferMemory`, `GstVulkanBarrierBufferInfo`, allocator names/caps feature (`"memory:VulkanBuffer"`), alloc/wrap/init APIs.
- **Dependencies:** `gstvkbarrier.h`, `gst/vulkan/vulkan.h`, core GStreamer memory/allocator.
- **Integration role:** contract used by pools/elements to request Vulkan-buffer-backed memory.
- **Risks:** several cast macros reference `GST_TYPE_VULKAN_MEMORY_ALLOCATOR` instead of buffer allocator type; likely copy/paste hazard.

### `.../gstvkbufferpool.c`
- **Purpose:** `GstBufferPool` subclass allocating buffers containing `GstVulkanBufferMemory`.
- **Key symbols/config:** config keys `"usage"` and `"memory-properties"`; `gst_vulkan_buffer_pool_config_set_allocation_params()`.
- **Dependencies:** `GstVideoInfo`, caps parsing, `gst_vulkan_buffer_memory_alloc()`.
- **Integration role:** video-oriented pool for Vulkan buffer planes, optionally attaching `GstVideoMeta`.
- **Risks:** `add_videometa` flag is computed but not used as gate (meta added unconditionally for non-encoded); assumes Vulkan usage/memory-props fit all downstream usage.
- **Study notes:** inspect plane-size computation and encoded/non-encoded branch behavior.

### `.../gstvkbufferpool.h`
- **Purpose:** public type/API for Vulkan buffer pool.
- **Key symbols:** `GstVulkanBufferPool`, `gst_vulkan_buffer_pool_new()`, allocation param config setter.
- **Dependencies:** video pool/meta headers + Vulkan.
- **Integration role:** construction/config interface for pipeline components needing Vulkan buffer allocations.
- **Risks:** opaque struct with device pointer means lifetime coupling to device ownership.

### `.../gstvkcommandbuffer.c`
- **Purpose:** miniobject wrapper around `VkCommandBuffer` with pool-reuse-aware dispose.
- **Key symbols:** `gst_vulkan_command_buffer_new_wrapped()`, custom dispose/free, debug init.
- **Dependencies:** command pool APIs (including private release function).
- **Integration role:** reference-counted command buffer object reused via `GstVulkanCommandPool`.
- **Risks:** dispose path depends on `cmd->pool` correctness; wrong pool pointer would corrupt reuse lifecycle.

### `.../gstvkcommandbuffer.h`
- **Purpose:** public miniobject API/macros for command buffers.
- **Key symbols:** `GstVulkanCommandBuffer` struct (`cmd`, `pool`, `level`), ref/unref helpers, lock/unlock macros delegating to pool.
- **Dependencies:** `gstvkapi.h`, `vulkan_fwd.h`, pool lock APIs.
- **Integration role:** synchronization boundary for recording operations against shared command pool.
- **Risks:** lock/unlock macros dereference `cmd->pool`; invalid for standalone wrapped buffers with no pool.

### `.../gstvkcommandpool-private.h`
- **Purpose:** private cross-file API to return command buffers to pool.
- **Key symbol:** `gst_vulkan_command_pool_release_buffer()`.
- **Dependencies:** pool/buffer types.
- **Integration role:** used by command buffer dispose logic; not public ABI.
- **Risks:** private contract must remain in sync with command buffer lifecycle assumptions.

### `.../gstvkcommandpool.c`
- **Purpose:** pool for allocating/recycling Vulkan command buffers with external synchronization helpers.
- **Key symbols:** `available` queue, `outstanding` counter, `gst_vulkan_command_pool_create()`, `release_buffer()`, lock/unlock.
- **Dependencies:** Vulkan command buffer alloc/reset, `GRecMutex`, command buffer wrapper.
- **Integration role:** central command submission primitive for operations/decoders/encoders.
- **Risks:** `gst_vulkan_command_pool_can_reset()` hardcoded `TRUE`; assumes pool supports reset bit. `vkResetCommandBuffer` result ignored. Outstanding underflow/logic relies on strict ref discipline.
- **Study notes:** verify where `pool->pool` is created and with which flags in related queue code.

### `.../gstvkcommandpool.h`
- **Purpose:** public type/API for Vulkan command pools.
- **Key symbols:** `GstVulkanCommandPool`, `gst_vulkan_command_pool_create()`, lock/unlock, queue getter.
- **Dependencies:** queue header.
- **Integration role:** exposed to higher abstractions (`GstVulkanOperation`, command recording users).
- **Risks:** struct exposes raw `VkCommandPool` handle in public header; misuse outside API is possible.

### `.../gstvkconfig.h.meson`
- **Purpose:** Meson template generating Vulkan feature/platform config header.
- **Key config macros:** `GST_VULKAN_HAVE_WINDOW_*`, `GST_VULKAN_HAVE_VIDEO_EXTENSIONS`.
- **Dependencies:** build system substitution (`#mesondefine`).
- **Integration role:** compile-time feature gating across display/window/video code.
- **Risks:** incorrect build flags silently alter available runtime behavior and API paths.

### `.../gstvkdebug-private.h`
- **Purpose:** private debug header placeholder; currently only includes.
- **Key content:** includes GStreamer + Vulkan + prelude; no private symbols yet.
- **Integration role:** keeps separation point for future internal debug helpers.
- **Risks:** none immediate; mostly scaffolding.

### `.../gstvkdebug.c`
- **Purpose:** stringification/debug helpers for Vulkan flags/enums.
- **Key symbols:** macro-generated `*_flags_to_string()`, `gst_vulkan_physical_device_type_to_string()`, `gst_vulkan_present_mode_to_string()`.
- **Dependencies:** compile-time Vulkan header version/extension macros.
- **Integration role:** improves diagnostics/log readability across Vulkan subsystem.
- **Risks:** compile-time `#if VK_HEADER_VERSION` gating may not perfectly match runtime support; unknown bits are omitted silently.
- **Study notes:** callers own returned `gchar*` from flag helpers (must free).

### `.../gstvkdebug.h`
- **Purpose:** public declarations for debug conversions and extent formatting macros.
- **Key symbols:** `GST_VULKAN_EXTENT{2,3}D_*`, flag-to-string APIs.
- **Dependencies:** Vulkan headers + prelude export macros.
- **Integration role:** shared debugging utility surface for plugins/elements.
- **Risks:** flag string helpers allocate memory; misuse can leak.

### `.../gstvkdecoder-private.c`
- **Purpose:** core Vulkan Video decode session management and per-picture decode execution.
- **Key symbols/flow:** `gst_vulkan_decoder_start/stop/flush/decode`, DPB pool creation, slice appending, session parameter updates, sampler conversion.
- **Dependencies:** `GstVulkanOperation`, physical-device feature probes, Vulkan video function table, image/buffer pools.
- **Integration role:** private engine used by codec-specific Vulkan decoders (H264/H265/VP9/AV1).
- **Risks:** assumes `pic->slice_offs` non-empty in decode; several early-fail paths after operation begin depend on operation cleanup robustness; handle-destroy helper casts session-parameters handle as session type (suspicious).
- **Study notes:** track DPB modes (`dedicated_dpb`, `layered_dpb`) and barrier/layout transitions; that drives correctness.

### `.../gstvkdecoder-private.h`
- **Purpose:** private decoder API/types for internal Vulkan video decoder stack.
- **Key symbols:** `GstVulkanDecoder`, `GstVulkanDecoderPicture`, `GstVulkanDecoderParameters`, feature flag `INLINE_PARAMS`, decode lifecycle APIs.
- **Dependencies:** queue + private video utils.
- **Integration role:** boundary between codec-specific parser logic and shared Vulkan decode backend.
- **Risks:** fixed-size refs/slots arrays (36) assume supported codec maxima; future codec changes require revisiting limits.

### `.../gstvkdescriptorcache.c`
- **Purpose:** reusable descriptor-set cache built atop generic handle pool.
- **Key symbols:** cache stores layout array; overrides handle-pool acquire/alloc/release/free.
- **Dependencies:** descriptor pool creation API, handle-pool base class, descriptor set object.
- **Integration role:** amortizes descriptor set allocation overhead for repeat pipeline usage.
- **Risks:** correctness depends on descriptor set release always returning to cache before final unref.

### `.../gstvkdescriptorcache.h`
- **Purpose:** public type/API for descriptor cache object.
- **Key symbols:** `gst_vulkan_descriptor_cache_new()`, `gst_vulkan_descriptor_cache_acquire()`.
- **Dependencies:** queue/handlepool infrastructure.
- **Integration role:** consumption point for users needing pooled descriptor sets with fixed layouts.
- **Risks:** cache lifetime must not outlive underlying descriptor pool/device.

### `.../gstvkdescriptorpool.c`
- **Purpose:** wrapper around `VkDescriptorPool` and descriptor-set allocation API.
- **Key symbols:** `gst_vulkan_descriptor_pool_new_wrapped()`, `create()`, `get_max_sets()`, `get_device()`.
- **Dependencies:** Vulkan descriptor allocation, descriptor set wrapper.
- **Integration role:** base allocator used directly or via descriptor cache.
- **Risks:** `outstanding` is incremented on create but not decremented in this module; quota enforcement may drift unless decremented elsewhere (not visible here). Debug category strings are copy/paste mislabeled.
- **Study notes:** inspect full descriptor-set free path for quota accounting.

### `.../gstvkdescriptorpool.h`
- **Purpose:** public declarations for descriptor pool wrapper.
- **Key symbols:** `GstVulkanDescriptorPool` struct with `device` and raw `VkDescriptorPool`; create/get APIs.
- **Dependencies:** queue/device types.
- **Integration role:** API surface for descriptor allocation infrastructure.
- **Risks:** header typo in comment (“vulksn”) only cosmetic; raw handle exposure invites bypassing wrapper semantics.

### `.../gstvkdescriptorset.c`
- **Purpose:** miniobject wrapper for `VkDescriptorSet` with cache-aware disposal.
- **Key symbols:** `gst_vulkan_descriptor_set_new_wrapped()`, custom dispose/free.
- **Dependencies:** descriptor pool/cache, Vulkan `vkFreeDescriptorSets`.
- **Integration role:** object representing allocated descriptor set, optionally recycled by cache.
- **Risks:** assumes pool permits individual `vkFreeDescriptorSets`; if pool flags differ, free can fail/violate spec. Layout refs retained per set increase memory pressure if churn is high.

### `.../gstvkdescriptorset.h`
- **Purpose:** public miniobject API for descriptor sets.
- **Key symbols:** struct fields (`set`, `pool`, `cache`, layouts), ref/unref helpers.
- **Dependencies:** `gstvkapi.h`, forward Vulkan types.
- **Integration role:** handle passed into pipeline/pipeline-layout binding code.
- **Risks:** mutable protected fields require strict internal discipline to avoid lifecycle bugs.

### `.../gstvkdevice.c`
- **Purpose:** logical-device manager (`VkDevice`) with extension/layer selection, queue setup, and GStreamer context interop.
- **Key symbols/flow:** optional extension table with API/dependency checks, queue-family scoring, `gst_vulkan_device_open()`, queue retrieval/iteration, context helpers, fence-cache access.
- **Dependencies:** physical-device metadata/features, Vulkan device/queue APIs, fence cache, GstContext query helpers.
- **Integration role:** foundational object for almost all Vulkan resources (queues, pools, memory, codec paths).
- **Risks:** ownership patterns are non-trivial (`gst_vulkan_device_open()` unrefs `device` after fence cache creation); `queue_i` check uses `>=` rather than strict `>` semantics; queue-selection heuristic favors multi-capability queues over explicit parallelism strategy.
- **Study notes:** map extension enabling path (`constructed`) vs manual enable/disable before `open()`; video extension gating is compile-time + runtime.

### `.../gstvkdevice.h`
- **Purpose:** public API contract for Vulkan device operations and context propagation.
- **Key symbols:** device creation/open, extension/layer toggles, queue APIs, context helpers, fence creation, queue selection.
- **Dependencies:** physical-device and queue headers.
- **Integration role:** main entry point for elements to obtain and share Vulkan logical devices.
- **Risks:** several APIs assume device already opened; misuse order can lead to null handles/asserts.

### `.../gstvkdisplay.c`
- **Purpose:** platform display abstraction with window-system selection and context integration.
- **Key symbols/flow:** display type chooser (`GST_VULKAN_WINDOW` env + supported instance extensions), event thread with dedicated `GMainLoop`, window tracking via `GWeakRef`.
- **Dependencies:** platform-specific display backends (xcb/wayland/cocoa/ios/win32/android), instance extension introspection, GstContext helpers.
- **Integration role:** bridge between Vulkan instance and window/surface creation for rendering/presentation.
- **Risks:** per-display thread lifecycle is complex (lock/cond/quit ordering); platform support is compile-time gated; fallback dummy display has limited capability.
- **Study notes:** understand `choose_type_full()` decision order and extension mapping to avoid mismatched winsys configuration.

### `.../gstvkdisplay.h`
- **Purpose:** public display/window abstraction API and type definitions.
- **Key symbols:** `GstVulkanDisplayType` bitflags, create/get-handle APIs, context query helpers, window lookup/remove helpers.
- **Dependencies:** `gstvkwindow.h`, `gstvkinstance.h`.
- **Integration role:** used by sinks/windows to negotiate display ownership in pipelines.
- **Risks:** mixed public/protected fields in struct mean ABI stability relies on not accessing internals directly.

### `.../gstvkencoder-private.c`
- **Purpose:** generic Vulkan Video encoder backend (session setup, DPB management, per-picture encode, query feedback, rate control).
- **Key symbols/flow:** `gst_vulkan_encoder_start/stop/encode`, session parameter creation, callbacks (`setup_codec_pic`, `setup_rc_pic`), DPB pool creation, session-parameter overrides retrieval.
- **Dependencies:** Vulkan video encode function table, operation/command pool, image/buffer helpers, physical-device capabilities.
- **Integration role:** private core for codec-specific Vulkan encoders (H264/H265/AV1).
- **Risks:** `_rate_control_mode_to_str()` loop uses `<= G_N_ELEMENTS` (out-of-bounds bug); slot cleanup checks `slotIndex > 0` (slot 0 leak risk); override path forcibly sets `hasOverrides=1` as driver workaround (portability risk).
- **Study notes:** focus on encode barriers/layout transitions and query feedback handling (`bytes written`, `offset`) since these drive bitstream correctness and buffer sizing.

