# Research: sources/multimedia/gstreamer/girs/GstVulkan-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstVulkan-1.0.gir`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVulkan-1.0.gir/chunk-333d1b0d87a9-00001-of-00002_research.md` |
| 2 | 262144-515128 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstVulkan-1.0.gir/chunk-333d1b0d87a9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-333d1b0d87a9-00001-of-00002`

## `sources/multimedia/gstreamer/girs/GstVulkan-1.0.gir` (chunk 1/2)

### Purpose
This is an auto-generated GObject Introspection repository for `GstVulkan` (`libgstvulkan-1.0.so.0`, package `gstreamer-vulkan-1.0`).  
It defines the binding surface between GStreamer Vulkan C APIs and language bindings, not implementation logic.

### Important symbols and configuration
- Namespace and deps:
  - Includes `Gst-1.0`, `GstBase-1.0`, `GstVideo-1.0`, `Vulkan-1.0`
  - C include `gst/vulkan/vulkan.h`
- Capability/memory feature constants:
  - `CAPS_FEATURE_MEMORY_VULKAN_BUFFER`, `CAPS_FEATURE_MEMORY_VULKAN_IMAGE`
  - Allocator names (`VULKAN_*_ALLOCATOR_NAME`)
- Context-type constants used in element context negotiation:
  - `gst.vulkan.instance`, `gst.vulkan.device`, `gst.vulkan.display`, `gst.vulkan.queue`
- Core resource/object families exposed:
  - Device/display/window path: `VulkanInstance` (referenced), `VulkanDevice`, `VulkanDisplay`
  - Queue/command path: `VulkanQueue`, `VulkanCommandPool`, `VulkanCommandBuffer`
  - Memory path: `VulkanMemory`, `VulkanBufferMemory`, `VulkanImageMemory`, image views
  - Pooling/caching: `VulkanHandlePool`, `VulkanDescriptorPool/Cache/Set`, `VulkanFenceCache`
  - Render helper: `VulkanFullScreenQuad`
  - Format metadata: `VulkanFormatInfo`, `VulkanFormatMap`, scaling/flag enums
  - Sync/barriers: `VulkanBarrier*` structs, barrier enums, fence APIs
- Version-gated API growth visible in GIR:
  - `1.24+` timeline semaphore fields, extra allocation/config APIs
  - `1.26+` encode/query and image pool encode helpers

### Dependencies
- Strongly tied to:
  - GStreamer core object model (`GstObject`, `GstMiniObject`, `GstBufferPool`, `GstMemory`, context/query APIs)
  - GLib/GObject type system and ownership annotations
  - Vulkan handles/enums/flags (`Vk*`)
  - `GstVideo` format/info structures for video pipelines

### Integration role
- Acts as the canonical ABI/introspection contract for Vulkan-capable GStreamer elements.
- Encodes ownership/transfer semantics (`full`, `none`, `inout`) critical for bindings and plugin interop.
- Provides standardized context propagation helpers (`*_handle_context_query`, `*_run_context_query`, `gst_vulkan_handle_set_context/context_query`) for pipeline-wide Vulkan resource sharing.

### Risks / gotchas
- This chunk is partial (1/2), ending mid-symbol (`VulkanImageView` method list truncated), so coverage is incomplete.
- Many C macros are `introspectable="0"`: available in C but not reliably in higher-level bindings.
- Lifecycle hazards:
  - Extension/layer toggles only effective before `gst_vulkan_device_open()`.
  - Explicit lock discipline required for command pools (host synchronization).
  - Barrier/layout/access fields are easy misuse points for undefined Vulkan behavior.
- Ownership annotations are dense; binding or app misuse can cause leaks/UAF, especially around wrapped external handles and async `DestroyNotify`.

### Study notes
- Treat this file as API map + ownership contract; pair with C headers/sources for behavior.
- For next chunk, prioritize:
  - Remaining classes/methods not fully visible here
  - Additional enums/flags and any new versioned APIs
  - Completion of `VulkanImageView` and downstream window/swapper/filter/integration surfaces if present.

### Chunk 2: `chunk-333d1b0d87a9-00002-of-00002`

## `sources/multimedia/gstreamer/girs/GstVulkan-1.0.gir` (chunk `00002/00002`)

### Purpose
This chunk defines the latter half of the `GstVulkan` GIR API surface: Vulkan instance/device discovery, queue/operation orchestration, memory wrappers, window/swapchain presentation helpers, deferred resource cleanup (`Trash`), video-filter base support, plus global utility/context/format functions. It is metadata for bindings and ABI-facing contracts, not implementation logic.

### Important Symbols and Configuration
- Core object groups exposed here:
  - `VulkanInstance`, `VulkanPhysicalDevice`, `VulkanQueue`, `VulkanWindow`
  - `VulkanOperation` (command buffer + barrier/semaphore/query orchestration)
  - `VulkanMemory` / `VulkanMemoryAllocator`
  - `VulkanSwapper` (render-to-surface helper)
  - `VulkanTrash`, `VulkanTrashList`, `VulkanTrashFenceList` (fence-based deferred free)
  - `VulkanVideoFilter` (base transform helper for instance/device/queue lifecycle)
- `VulkanInstance` config signals/properties:
  - Properties: `requested-api-major`, `requested-api-minor`
  - Signal: `create-device` (override device creation, thread-safe by docs)
- API/version controls:
  - `check_version`, `check_api_version`, `get_version`, `get_api_version`
  - Distinction documented between requested API ceiling vs physically supported API.
- Extension/layer flow:
  - `fill_info()` required before enable/query of extensions/layers.
  - Enable/disable only effective before `open()`.
- `VulkanOperation` workflow:
  - `begin()` -> record commands/barriers/dependencies -> `end()` -> `wait()`/`reset()`
  - Sync path may switch between classic and `Synchronization2` (`use_sync2()`, `pipeline_barrier2()`).
- Windowing:
  - `VulkanWindow` is abstract with virtuals (`open`, `close`, `get_surface`, `get_presentation_support`, etc.).
  - `get_surface()` explicitly transfers destroy responsibility to caller.
- Environment/config note from docs:
  - `GST_VULKAN_INSTANCE_API_VERSION` can set default API version (debug builds), overridden by requested API properties.

### Dependencies
- Heavy coupling to:
  - GStreamer core types (`GstObject`, `GstElement`, `GstContext`, `GstQuery`, `GstMemory`, `GstBuffer`, `GstCaps`)
  - `GstBaseTransform` and `GstVideo` (`GstVideoInfo`, `GstVideoRectangle`, `GstVideoFormat`)
  - GLib/GObject (`GError`, `GQuark`, signals, callbacks, ownership transfer annotations)
  - Vulkan handles/enums/flags (`VkInstance`, `VkQueue`, `VkFormat`, `VkImage*`, `VkResult`, etc.)
- Context propagation relies on `GST_QUERY_CONTEXT` helpers (`run_context_query`, `handle_context_query`, `context_get/set_*`).

### Integration Role
- This chunk is the contract layer that lets Vulkan-capable elements:
  - discover/share instance/device/queue/display via `GstContext`,
  - allocate/map Vulkan-backed memory for buffer/image pipelines,
  - perform queue submissions with dependency tracking and barrier transitions,
  - render to platform windows through swapper/window abstractions,
  - defer object destruction safely until fence signal.
- Utility functions (`vulkan_ensure_element_data`, `vulkan_ensure_element_device`, format mapping helpers) are key glue for portable element initialization and caps/format negotiation.

### Risks and Sharp Edges
- Lifecycle/order hazards:
  - Many methods are valid only pre/post specific states (`fill_info` before extension queries, `open` before version reads, etc.).
- Ownership/refcount complexity:
  - Mixed transfer semantics (`full`, `none`, inout double pointers) are easy to misuse in bindings.
- Thread-safety/synchronization pitfalls:
  - Queue submission locking requirements; command-buffer lock/unlock macros; operation docs require precise lock discipline.
- API bifurcation:
  - Sync1 vs Sync2 barrier/semaphore struct type differences (`VkImageMemoryBarrier` vs `VkImageMemoryBarrier2KHR`) can cause mismatched usage.
- Introspection gaps:
  - Some methods/macros marked `introspectable="0"`; binding consumers may miss critical capabilities.
- Deferred cleanup correctness:
  - `Trash`/fence mechanisms depend on signaling progress; missed GC/wait paths risk leaks.

### Study Notes
- Trace these flows first when reading implementation C files:
  1. Context negotiation (`set_context`/query helpers) -> instance/device/queue acquisition.
  2. `VulkanOperation` begin/end and barrier update paths.
  3. Memory type selection (`find_memory_type_index_with_requirements`) and wrapped vs owned memory lifetimes.
  4. `VulkanWindow` virtual dispatch and platform-specific surface creation/destruction.
  5. `TrashList` acquire/add/gc/wait semantics under fence signaling.
- Treat “moved-to” free functions as compatibility aliases; prefer class/record methods in new bindings.
