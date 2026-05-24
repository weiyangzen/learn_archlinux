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
