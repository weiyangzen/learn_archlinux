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
