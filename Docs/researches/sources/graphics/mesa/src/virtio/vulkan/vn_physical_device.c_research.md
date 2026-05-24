# Research: sources/graphics/mesa/src/virtio/vulkan/vn_physical_device.c

Source group: `group-021818-600b52b68724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/virtio/vulkan/vn_physical_device.c`

- **Purpose**
  - Core Venus physical-device bring-up and query path: enumerates renderer devices, filters unsupported ones, initializes advertised Vulkan features/properties/extensions, queue/memory/external-handle capabilities, caches format/image-format queries, and implements many `vkGetPhysicalDevice*` entrypoints.
- **Important symbols/config**
  - pNext/property helpers: `VN_ADD_PNEXT`, `VN_ADD_PNEXT_EXT`, `VN_SET_VK_PROPS(_EXT)`, `VN_COPY_STRUCT_GUTS`.
  - Init flow: `vn_physical_device_init_renderer_extensions` → external handle init → `vn_physical_device_init_supported_extensions` → features/properties → queue family/memory/WSI/cache.
  - Version shaping: `vn_physical_device_sanitize_properties` clamps API level by protocol support (`vk_mesa_venus_protocol_spec_version`) and sync2 availability.
  - Caching:
    - Format props sparse-array cache (`format_properties`, keyed by `(format + queried structs)` bits).
    - Image format LRU hash cache (`IMAGE_FORMAT_CACHE_MAX_ENTRIES`, BLAKE3 keys).
  - Workarounds/flags: `VN_DEBUG(NO_SECOND_QUEUE|NO_SPARSE|NO_DESC_HEAP|NO_GPL|NO_RAY_TRACING)`, `VN_PERF(NO_ASYNC_IMAGE_FORMAT)`, driver-specific tweaks (Intel alias bit path, JSL feedback alignment).
- **Dependencies**
  - Venus protocol RPC (`vn_call_*` / `vn_async_*`) over `vn_ring`.
  - Mesa util infra: hash table, sparse array, multialloc, mutex/list, BLAKE3, OS page size.
  - Android/WSI conditionals (`VK_USE_PLATFORM_ANDROID_KHR`, `VN_USE_WSI_PLATFORM`) and `vk_android_*` helpers.
- **Integration role**
  - Acts as policy layer between app-visible Vulkan contract and renderer capabilities/protocol limits.
  - Decides native vs passthrough extension exposure and spec versions.
  - Normalizes returned properties/features/memory/external behavior so higher layers see consistent semantics.
- **Risks**
  - High complexity in extension/version gating can regress advertised capability consistency.
  - Cache key coverage is selective; unsupported/unhandled pNext structs intentionally bypass cache (performance variance).
  - External sync/memory behavior is partly emulated/translated; edge-case interop may diverge from renderer-native semantics.
  - Several behavior clamps are protocol-version dependent; upgrades can silently change app-visible API.
- **Study notes**
  - Read in this order: renderer extension discovery → supported extension synthesis → feature/property query + sanitize → public `vn_GetPhysicalDevice*` entrypoints.
  - Track all places where renderer data is post-processed (especially memory, external handles, and UUID/device naming).
  - Pay attention to comments marking protocol limitations and TODOs; they explain many non-obvious policy decisions.

---

### FILE: `sources/graphics/mesa/src/virtio/vulkan/vn_physical_device.h`

- **Purpose**
  - Defines Venus physical-device state container and cache record types used by `vn_physical_device.c`.
- **Important symbols/config**
  - Caches: `vn_format_properties_entry`, `vn_image_format_properties`, `vn_image_format_properties_cache`.
  - Layered API support storage: `vn_layered_api_properties` (maintenance7 path).
  - Main struct `vn_physical_device`: renderer/internal versions, extension tables/spec versions, queue/memory/external-handle state, WSI, mutex-protected caches, descriptor-size lazy cache.
  - Helper: `vn_queue_family_can_feedback()` checks transfer-capable queue families.
- **Dependencies**
  - `vn_common.h`, `vn_descriptor.h`, `vn_wsi.h`, Mesa sparse array/list/hash primitives.
- **Integration role**
  - Shared contract for physical-device lifecycle and query handling across Venus modules.
- **Risks**
  - Struct is large and multi-domain; partial initialization/cleanup ordering bugs are easy if new fields are added.
- **Study notes**
  - Map each field to its init/fini site in `vn_physical_device.c` to understand ownership and lifetime.

---

### FILE: `sources/graphics/mesa/src/virtio/vulkan/vn_pipeline.c`

- **Purpose**
  - Implements shader module, pipeline layout/cache, and graphics/compute/ray-tracing pipeline creation/destruction, including Venus-specific graphics pipeline sanitization for GPL/dynamic-state validity.
- **Important symbols/config**
  - State/fix machinery:
    - `vn_graphics_pipeline_state`, `vn_graphics_pipeline_fix_desc`, `vn_graphics_pipeline_fix_tmp`.
    - Fill/merge/update helpers (`vn_graphics_pipeline_state_fill`, `vn_graphics_pipeline_state_merge`, etc.) infer which create-info fields are valid vs must be nulled.
  - Sync decision: `VN_PIPELINE_CREATE_SYNC_MASK` + `vn_get_target_ring()` choose sync call vs async submission.
  - Feedback handling: `vn_invalidate_pipeline_creation_feedback` zeroes feedback flags due to protocol pNext output limitations.
  - Lifetime management: pipeline handles carry optional `pipeline->layout` refs for push-descriptor/push-constant related object lifetime.
- **Dependencies**
  - Venus protocol driver pipeline/layout/cache/shader_module calls.
  - Device/ring TLS helpers, descriptor-set layout refs, render-pass state (for attachment-aspect derivation).
- **Integration role**
  - Critical translation/safety boundary for app pipeline create-info into renderer-safe input, especially with `VK_EXT_graphics_pipeline_library`.
- **Risks**
  - GPL validity logic is spec-sensitive and complex; spec/VU changes can invalidate assumptions.
  - Sanitization mistakes can cause host driver to read stale/invalid pointers or erase required state.
  - Async ring selection requires careful dependency ordering; current approach uses broad waits.
- **Study notes**
  - Follow one graphics create path end-to-end:
    1. allocate pipeline handles,
    2. derive per-pipeline fix descriptors,
    3. materialize fixed create infos,
    4. choose ring/sync mode,
    5. submit and destroy failed handles.
  - Compare graphics vs compute/RT paths to see where sanitization is unique.

---

### FILE: `sources/graphics/mesa/src/virtio/vulkan/vn_pipeline.h`

- **Purpose**
  - Declares Venus-side wrapper objects for shader modules, pipeline layouts, pipeline caches, and pipelines.
- **Important symbols/config**
  - `vn_pipeline_layout` holds push-descriptor layout ref, push-constant presence, refcount.
  - `vn_pipeline` tracks type and optional layout reference for lifetime extension (explicitly not guaranteed to be effective linked layout).
- **Dependencies**
  - `vn_common.h`; handle-cast macros for non-dispatchable Vulkan handles.
- **Integration role**
  - Object model backing for creation/destruction and cross-object lifetime correctness in `vn_pipeline.c`.
- **Risks**
  - Misunderstanding `vn_pipeline.layout` semantics can cause incorrect assumptions about actual linked layout compatibility.
- **Study notes**
  - Keep the warning comment in mind when debugging descriptor binding/layout issues.

---

### FILE: `sources/graphics/mesa/src/virtio/vulkan/vn_query_pool.c`

- **Purpose**
  - Implements query pool lifecycle, reset, result retrieval, and optional feedback-buffer fast path with CPU-side availability polling/copy.
- **Important symbols/config**
  - `vn_CreateQueryPool` computes `result_array_size` by query type and sets overflow behavior heuristic (`saturate_on_overflow`) for selected drivers when maintenance7 is off.
  - Dual result paths:
    - direct RPC path `vn_get_query_pool_results` (packs/unpacks availability/stride).
    - feedback path `vn_get_query_pool_feedback` using mapped `fb_buf`.
  - Wait logic: `vn_query_feedback_wait_ready` polls availability with relax/warn behavior and fallback sync query on timeout-like warn.
- **Dependencies**
  - Venus query protocol calls, feedback buffer subsystem (`vn_feedback_buffer_*`), physical-device driver-id info.
- **Integration role**
  - Bridges Vulkan query-result semantics with Venus feedback mechanism, preserving behavior across `vkGetQueryPoolResults` and command-buffer copy paths.
- **Risks**
  - Availability/stride/32-bit truncation logic is subtle; off-by-one or flag mismatches could corrupt app-visible results.
  - Busy-wait/poll fallback behavior can impact latency or produce hard abort on device-lost path.
- **Study notes**
  - Verify understanding of result layout:
    - feedback slots are always 64-bit values + 64-bit availability.
    - public API return width and availability inclusion are reconstructed from flags.

---

### FILE: `sources/graphics/mesa/src/virtio/vulkan/vn_query_pool.h`

- **Purpose**
  - Defines `vn_query_pool` object state and feedback-buffer lazy-init API.
- **Important symbols/config**
  - `vn_query_pool`: allocator copy, query count, mutex, optional `fb_buf`, computed `result_array_size`, overflow mode flag.
  - API: `vn_query_feedback_buffer_init_once`.
- **Dependencies**
  - `vn_common.h`; forward decl of `vn_feedback_buffer`.
- **Integration role**
  - Shared state contract for query pool behavior across command and host-query paths.
- **Risks**
  - Correct mutex use is required for one-time feedback buffer creation and concurrent query access.
- **Study notes**
  - Pair this header with `vn_query_pool.c` reset/read paths to understand fb buffer lifetime and data layout.

