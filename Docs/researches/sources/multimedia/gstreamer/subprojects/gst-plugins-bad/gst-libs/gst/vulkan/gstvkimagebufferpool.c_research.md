# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkimagebufferpool.c

Source group: `group-024413-2f85cbd4e0cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/vulkan/gstvkencoder-private.h`
- **Purpose:** Private Vulkan video encoder API/contracts (object type, per-picture state, codec callbacks, session parameter unions).
- **Important symbols/config:** `GstVulkanEncoder`, `GstVulkanEncoderPicture`, `GstVulkaneEncoderCallbacks`, `GstVulkanEncoderParameters*` unions for H264/H265/AV1, RC mode type getter, start/stop/encode/session-params functions.
- **Dependencies:** `gst/vulkan/vulkan.h`, private video utils, Vulkan video encode KHR structs, GObject/GStreamer core types.
- **Integration role:** Internal bridge between generic GStreamer Vulkan infrastructure and codec-specific encode chains via callback hooks (`setup_codec_pic`, `setup_rc_pic`).
- **Risks:** Header contains naming typos (`GstVulkaneEncoderCallbacks`, `QualityPoperties`) that can propagate confusion; lots of `gpointer` private payloads reduce compile-time safety; codec unions require strict branch discipline.
- **Study notes:** Track lifecycle: `create_from_queue` -> `start` -> `create_dpb_pool`/`picture_init` -> `encode` -> `picture_clear` -> `stop`.

### `.../gstvkerror.c`
- **Purpose:** Vulkan `VkResult` to human-readable/GError translation.
- **Important symbols/config:** `vk_result_string_map`, `gst_vulkan_error_quark()`, `gst_vulkan_result_to_string()`, `gst_vulkan_error_to_g_error()`.
- **Dependencies:** GLib varargs/`g_vasprintf`, Vulkan result enums, optional video error enums behind `#if defined(...)`.
- **Integration role:** Shared error adapter used by most Vulkan wrapper code in this directory.
- **Risks:** Unknown negative `VkResult` collapses to generic `"Unknown"`/`"Unknown Error"`; map completeness depends on Vulkan headers compiled in.
- **Study notes:** Success (`result >= 0`) intentionally yields no `GError`.

### `.../gstvkerror.h`
- **Purpose:** Public error domain/API declarations for Vulkan helpers.
- **Important symbols/config:** `GST_VULKAN_ERROR` quark macro, `GstVulkanError` enum (`GST_VULKAN_FAILED`), printf-annotated `gst_vulkan_error_to_g_error`.
- **Dependencies:** `gst/gst.h`, `vulkan/vulkan.h`, Vulkan prelude macros.
- **Integration role:** Common include for all components converting Vulkan failures to GStreamer-style errors.
- **Risks:** Error enum is minimal (single custom code); most granularity comes from raw `VkResult`.
- **Study notes:** Domain/code pairing uses Vulkan result as error code.

### `.../gstvkfence.c`
- **Purpose:** Fence miniobject implementation plus reusable fence cache pool.
- **Important symbols/config:** `gst_vulkan_fence_new`, `gst_vulkan_fence_new_always_signalled`, `gst_vulkan_fence_is_signaled`, `gst_vulkan_fence_reset`; `GstVulkanFenceCache` overrides pool `alloc/acquire/release/free`.
- **Dependencies:** Vulkan `vkCreateFence/vkDestroyFence/vkGetFenceStatus/vkResetFences`, `GstVulkanHandlePool`, `GstVulkanDevice`.
- **Integration role:** Synchronization primitive used by queue submissions and deferred destruction flows.
- **Risks:** Cache ownership is subtle (dispose returns object to pool); misuse can leak or double-release if refs are mishandled.
- **Study notes:** “Always signalled” fence uses `VK_NULL_HANDLE` sentinel and simplifies non-blocking paths.

### `.../gstvkfence.h`
- **Purpose:** Fence and fence-cache type declarations + inline ref/unref helpers.
- **Important symbols/config:** `GstVulkanFence` struct fields (`device`, `cache`, `fence`), `GstVulkanFenceCache`, macro `gst_vulkan_fence_cache_acquire`.
- **Dependencies:** `gstvkhandlepool.h`, miniobject API.
- **Integration role:** Public contract for reusable Vulkan fence management across modules.
- **Risks:** Macros expose internal fields directly (`GST_VULKAN_FENCE_FENCE`), so ABI-sensitive callers can over-couple.
- **Study notes:** Cache is a `GstVulkanHandlePool` subclass, not a generic `GstBufferPool`.

### `.../gstvkformat.c`
- **Purpose:** Vulkan format metadata table + GstVideoFormat ↔ VkFormat mapping and usage capability resolution.
- **Important symbols/config:** large `formats[]` (`GstVulkanFormatInfo`), `vk_formats_map[]` (`GstVulkanFormatMap`), lookup functions, `_get_usage()`, `gst_vulkan_format_from_video_info_2`.
- **Dependencies:** Vulkan format/feature flags, GstVideoInfo/GstVideoFormat, physical-device format property queries.
- **Integration role:** Central compatibility layer used by image allocators/pools and render paths to pick valid formats/usages/planes.
- **Risks:** Manual static tables can drift from Vulkan spec/GStreamer format additions; compile-time `#if` gates change behavior by build environment; linear search in hot paths (small-ish tables, but still O(n)).
- **Study notes:** `from_video_info_2` is the key function for real allocation decisions because it checks requested usage against device-supported format features.

### `.../gstvkformat.h`
- **Purpose:** Format metadata types and conversion API declarations.
- **Important symbols/config:** `GstVulkanFormatInfo`, `GstVulkanFormatMap`, scaling/flag enums, conversion/query APIs.
- **Dependencies:** `gst/vulkan/vulkan.h`, `gst/video/video.h`.
- **Integration role:** Public schema consumed by allocators, converters, and render helpers.
- **Risks:** Bit-depth/plane/subsampling fields are low-level and easy to misuse if consumers assume packed RGB semantics.
- **Study notes:** `aspect` in `GstVulkanFormatInfo` is critical for image barrier/view correctness.

### `.../gstvkfullscreenquad.c`
- **Purpose:** Helper object that renders input Vulkan image buffer(s) to output buffer(s) via a fullscreen textured quad.
- **Important symbols/config:** pipeline creation chain (`create_*` functions), descriptor updates, default vertex/index data, blend/clear controls, draw path (`prepare`/`fill_command_buffer`/`submit`/`draw`), deferred cleanup via `trash_list` + fences.
- **Dependencies:** Vulkan graphics pipeline APIs, descriptor pool/cache, command pool/buffer, fence/trash infrastructure, image view utilities, format mapping.
- **Integration role:** Reusable rendering primitive for filters/converters/compositing in Vulkan-backed elements.
- **Risks:** Requires strict preconditions (valid shaders, buffers, video info); synchronization state is manually tracked in image barriers; fixed descriptor pool size (`max_sets=32`) is hardcoded; resource lifecycle is complex.
- **Study notes:** Pipeline and dependent objects are intentionally torn down and rebuilt when config-affecting state changes (info, shaders, blend, clear, buffers).

### `.../gstvkfullscreenquad.h`
- **Purpose:** Public API/type for fullscreen quad renderer object.
- **Important symbols/config:** object fields expose configured Vulkan handles/caches; setter APIs for info, buffers, shaders, uniforms, blending, clear; draw/submit helpers; accessors for last fence and queue.
- **Dependencies:** GStreamer object system, Vulkan wrapper types.
- **Integration role:** Entry point for elements wanting turnkey Vulkan draw submission.
- **Risks:** Struct exposes many internals (“protected” comments only), increasing coupling risk for out-of-tree users.
- **Study notes:** API supports both “single-call draw” and “manual command buffer integration” modes.

### `.../gstvkhandle.c`
- **Purpose:** Generic miniobject wrapper for non-dispatchable Vulkan handles + typed destroy helpers.
- **Important symbols/config:** `gst_vulkan_handle_new_wrapped`, internal `gst_vulkan_handle_init/free`, per-type free functions for descriptor set layout/pipeline/layout/renderpass/sampler/framebuffer/shader.
- **Dependencies:** `GstVulkanDevice`, Vulkan destroy calls, miniobject refcounting.
- **Integration role:** Uniform ownership model for Vulkan objects that need deferred lifetime control.
- **Risks:** Correct `type`/destroy-function pairing is mandatory; wrong pairing can trigger invalid Vulkan destroys.
- **Study notes:** `notify` callback is authoritative for freeing wrapped handle payload.

### `.../gstvkhandle.h`
- **Purpose:** Declarations for `GstVulkanHandle` abstraction and handle-type enum.
- **Important symbols/config:** `GstVulkanHandleType` (includes video session/session-params/sampler-ycbcr-conversion), `GstVulkanHandleTypedef`, inline ref/unref/clear helpers.
- **Dependencies:** Vulkan forward declarations, GStreamer miniobject base.
- **Integration role:** Shared thin RAII-style type used across renderer/encoder/helper modules.
- **Risks:** Enum names and comments include minor typos (“descripter”); still functional but documentation-quality issue.
- **Study notes:** Designed specifically for non-dispatchable handles with simple device-parent lifetime.

### `.../gstvkhandlepool.c`
- **Purpose:** Abstract reusable pool for opaque Vulkan-related handles.
- **Important symbols/config:** `available` vs `outstanding` arrays, default `acquire/release` behavior, subclass hooks (`alloc/acquire/release/free`), outstanding count sanity check.
- **Dependencies:** GObject/GstObject threading lock, pointer arrays.
- **Integration role:** Base class for concrete caches (e.g., fence cache).
- **Risks:** Releasing foreign handle logs warning but does not recover ownership; subclasses must implement correct `free` semantics for pooled objects.
- **Study notes:** Pool does not enforce capacity; it grows as needed and keeps freed handles for reuse.

### `.../gstvkhandlepool.h`
- **Purpose:** Public abstract pool type and virtual method contract.
- **Important symbols/config:** class function pointers (`alloc/acquire/release/free`), exported wrappers.
- **Dependencies:** GStreamer object base, Vulkan forward types.
- **Integration role:** Reuse framework for frequently allocated Vulkan wrappers.
- **Risks:** Generic `gpointer` handles trade flexibility for type safety.
- **Study notes:** Caller-facing API is tiny; behavior mostly in subclass implementations.

### `.../gstvkimagebufferpool.c`
- **Purpose:** `GstBufferPool` implementation allocating buffers backed by `GstVulkanImageMemory`.
- **Important symbols/config:** config helpers for usage/memory props/layout/access/decode-caps/encode-caps, `set_config`, `alloc_buffer`, `prepare_buffer`, support for video profile-dependent allocations.
- **Dependencies:** GstVideoInfo/caps negotiation, format mapping (`gst_vulkan_format_from_video_info_2`), physical device feature checks, Vulkan image creation, optional video extension utils.
- **Integration role:** Main allocator for Vulkan image frames in pipelines; aligns caps+usage with device-supported format/layout semantics.
- **Risks:** Complex branch logic for multi-plane/video usage/profile independence; wrong caps/usage combination fails negotiation; some warnings are generic.
- **Study notes:** Initial layout transition can be eagerly executed via `GstVulkanOperation` when `initial_layout` is not undefined/preinitialized.

### `.../gstvkimagebufferpool.h`
- **Purpose:** Public API and type declarations for Vulkan image buffer pool.
- **Important symbols/config:** new-pool constructor, config set/get helpers, decode/encode caps setters.
- **Dependencies:** GstVideo pool/meta APIs and Vulkan wrapper types.
- **Integration role:** External configuration surface for Vulkan image allocation behavior.
- **Risks:** Contract relies on string keys in `GstStructure` config; typo/mismatch silently falls back to defaults.
- **Study notes:** Allocation params API is the main knob for custom usage flags and layout initialization.

### `.../gstvkimagememory.c`
- **Purpose:** `GstMemory` subclass implementing Vulkan image allocation/wrapping, mapping, barrier metadata, and view tracking.
- **Important symbols/config:** alloc paths (`alloc`, `alloc_with_image_info`, `wrapped`), `gst_vulkan_image_memory_init`, semaphore creation for timeline sync (when available), view pool (`views`/`outstanding_views`), allocator singleton init.
- **Dependencies:** Vulkan image/memory APIs, GstVulkanMemory allocator, format aspect helper, GStreamer allocator interfaces.
- **Integration role:** Core memory primitive used by buffer pool and rendering/encode/decode paths.
- **Risks:** Mapping delegates to underlying Vulkan memory and can fail for non-mappable/device-local memory; copy/share/span unimplemented (`NULL`/`FALSE`); synchronization correctness depends on barrier state updates by consumers.
- **Study notes:** `create_info.pNext` is intentionally nulled after copy to avoid dangling stack pointers.

### `.../gstvkimagememory.h`
- **Purpose:** Public structs/API for Vulkan image memory and allocator type.
- **Important symbols/config:** `GstVulkanImageMemory` fields (`image`, `vk_mem`, `create_info`, `requirements`, `barrier`, view arrays), allocation/wrapping/get-dimensions/find-view APIs.
- **Dependencies:** Vulkan barrier/device/memory/view types, GstVideo.
- **Integration role:** Data model contract for all users of Vulkan image-backed `GstMemory`.
- **Risks:** Macros for allocator cast/get-class appear to reference `GST_TYPE_VULKAN_MEMORY_ALLOCATOR` instead of image allocator type, which is potentially confusing/error-prone.
- **Study notes:** View ownership protocol (`add_view` + internal release) is part of lifetime safety.

### `.../gstvkimageview.c`
- **Purpose:** Miniobject wrapper around `VkImageView` with cooperative lifetime integration to owning `GstVulkanImageMemory`.
- **Important symbols/config:** `gst_vulkan_image_view_new`, dispose/free handlers, release callback into image memory.
- **Dependencies:** Vulkan image view API, image memory view bookkeeping.
- **Integration role:** Canonical image-view object shared between producers/consumers while preserving image memory ownership accounting.
- **Risks:** Dispose path relies on external release routine; misuse can leave dangling ownership transitions.
- **Study notes:** `create_info.pNext` is cleared to avoid lifetime hazards.

### `.../gstvkimageview.h`
- **Purpose:** Public type/struct/API for `GstVulkanImageView`.
- **Important symbols/config:** struct fields (`device`, `image`, `view`, `create_info`), ref/unref helpers, constructor.
- **Dependencies:** Vulkan barrier header (for dependent type graph), miniobject utilities.
- **Integration role:** Interface for modules that need explicit image view objects (descriptor updates, framebuffer attachments).
- **Risks:** Header guard comment mismatch at end (`_GST_VULKAN_IMAGE_MEMORY_H__`) is doc inconsistency; struct field exposure can invite tight coupling.
- **Study notes:** `GstVulkanImageView` is lightweight but tightly tied to image memory lifecycle semantics.

