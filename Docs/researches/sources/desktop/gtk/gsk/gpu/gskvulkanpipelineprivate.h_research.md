# Research: sources/desktop/gtk/gsk/gpu/gskvulkanpipelineprivate.h

Source group: `group-010503-bf8fd89afa9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gsk/gpu/gskvulkanimage.c`
- **Purpose:** Core Vulkan-backed `GskGpuImage` implementation: image format selection, allocation/binding, view/framebuffer/descriptor creation, layout transitions, and platform interop (swapchain, dmabuf, D3D12).
- **Important symbols/config:**
  - `struct _GskVulkanImage`: owns Vulkan handles + allocator state + cached descriptor sets + current sync/layout state.
  - Format capability path: `gsk_vulkan_device_get_format_features()` → `gsk_vulkan_device_supports_format()` → `gsk_vulkan_device_check_format()`.
  - Image constructors: `gsk_vulkan_image_new_*` for upload/offscreen/atlas/swapchain/dmabuf/d3d12resource.
  - YCbCr path: `gsk_vulkan_get_ycbcr_flags()`, `gsk_vulkan_ycbcr_get()`, `vkCreateImageView(...VkSamplerYcbcrConversionInfo...)`.
  - Transition/state tracking: `gsk_vulkan_image_transition()`, `gsk_vulkan_image_set_vk_image_layout()`.
- **Dependencies:** Vulkan core + EXT/KHR external-memory APIs, GDK memory format/dmabuf helpers, `GskVulkanDevice`, `GskVulkanAllocator`, `GskVulkanYcbcr`, `GskGpuImage`.
- **Integration role:** Central image primitive used by renderer/frame code; bridges GTK formats to Vulkan resource creation and cross-API sharing.
- **Risks/edge cases:**
  - Complex fallback ladders for format selection can hide driver quirks and silently drop capabilities (e.g., mipmap/blit/filter flags masked).
  - `gsk_vulkan_image_transition()` compares `vk_pipeline_stage` against `VK_IMAGE_LAYOUT_GENERAL` before semaphore wait; enum-domain mismatch suggests likely logic bug.
  - External import/export paths (dmabuf/D3D12) are failure-heavy and extension-sensitive; disjoint dmabuf explicitly unsupported.
  - Lifetime correctness is critical: swapchain images are non-owned (`allocator == NULL`) while others are destroyed/freed in finalize.
- **Study notes:** Trace one constructor end-to-end (e.g., `new_for_offscreen`) then compare with `new_for_dmabuf` to understand owned vs imported memory and synchronization differences.

## `sources/desktop/gtk/gsk/gpu/gskvulkanimageprivate.h`
- **Purpose:** Private API surface for `GskVulkanImage` creation, transitions, and Vulkan handle access.
- **Important symbols/config:**
  - Constructors split by usage (`swapchain`, `atlas`, `offscreen`, `upload`, dmabuf, d3d12resource).
  - Accessors for Vulkan objects/state (`VkImage`, `VkImageView`, format, framebuffer, layout/access/stage).
  - Transition helper declaration plus macro `gdk_vulkan_image_transition_shader(...)`.
- **Dependencies:** `gskgpuimageprivate.h`, `gskvulkandeviceprivate.h`, dmabuf and optional Win32 types.
- **Integration role:** Contract layer used by other Vulkan GPU modules without exposing details publicly.
- **Risks/edge cases:** The macro `gdk_vulkan_image_transition_shader` appears out-of-sync with `gsk_vulkan_image_transition` signature (missing semaphore/cmd buffer args), likely stale/broken helper.
- **Study notes:** Validate call sites for the macro and transition function to confirm current intended API.

## `sources/desktop/gtk/gsk/gpu/gskvulkanmemory.c`
- **Purpose:** Vulkan memory allocator implementations: direct, buddy-suballocator, stats wrapper, and external-memory placeholder allocator.
- **Important symbols/config:**
  - `GskVulkanDirectAllocator`: one Vulkan allocation per request; maps if host-visible/coherent.
  - `GskVulkanBuddyAllocator`: power-of-two subdivision (`N_SUBDIVISIONS=10`), merge-on-free via buddy offset XOR, with one cached top block.
  - `GskVulkanStatsAllocator`: wraps allocator and logs allocation/free metrics.
  - `GskVulkanExteralAllocator` (typo in type name): tracks externally created `VkDeviceMemory`.
- **Dependencies:** Vulkan allocation APIs, GLib arrays (`gdkarrayimpl.c`), allocator interface in private header.
- **Integration role:** Backing memory strategy used by image/resource code; external allocator supports import/export flows.
- **Risks/edge cases:**
  - Buddy allocator correctness depends on strict alignment and size-slot math; subtle corruption possible if assumptions break.
  - Stats allocator prints on every alloc/free; heavy debug overhead if enabled broadly.
  - External allocator requires caller discipline to set/reset `alloc->vk_memory` correctly before free.
- **Study notes:** Good file for understanding memory policy layers; review `find_slot()` and buddy merge path first.

## `sources/desktop/gtk/gsk/gpu/gskvulkanmemoryprivate.h`
- **Purpose:** Allocator interface/types and inline ref/alloc/free helpers.
- **Important symbols/config:**
  - `GSK_VULKAN_MEMORY_MAPPABLE` = HOST_VISIBLE | HOST_COHERENT.
  - `GskVulkanAllocation` fields: `vk_memory`, `map`, `offset`, `size`, `memory_flags`.
  - Vtable-like `GskVulkanAllocator` with `alloc/free/free_allocator` and manual `ref_count`.
- **Dependencies:** Vulkan + GLib.
- **Integration role:** Shared abstraction consumed by image/resource modules, enabling allocator strategy swapping.
- **Risks/edge cases:** Manual refcounting and function-pointer dispatch need strict lifecycle discipline; no thread-safety guards visible here.
- **Study notes:** Keep this open while reading `gskvulkanmemory.c`; it defines the behavioral contract each allocator must honor.

## `sources/desktop/gtk/gsk/gpu/gskvulkanpipeline.c`
- **Purpose:** Vulkan graphics pipeline cache keyed by shader op + specialization + blend + layout + render format.
- **Important symbols/config:**
  - `GskVulkanPipeline` cached object with `VkPipeline`.
  - Blend table `blend_attachment_states[]` maps `GskGpuBlend` to Vulkan blend config.
  - Cache lifecycle: `gsk_vulkan_pipeline_init_cache()/finish_cache()`.
  - Builder: `gsk_vulkan_pipeline_get()` loads SPIR-V modules by resource path and creates pipeline with specialization constants (`flags`, `color_states`, `variation`).
- **Dependencies:** `GskGpuCache/GskGpuCached`, shader op metadata, GDK display Vulkan module/cache APIs, profiler hooks.
- **Integration role:** Avoids repeated pipeline creation during frame rendering; core performance path.
- **Risks/edge cases:**
  - Hash uses pointer values (`op_class`, `vk_layout`), so cache identity assumes stable pointer lifetimes.
  - `g_assert (blend <= G_N_ELEMENTS (...))` should likely be `<`; off-by-one would allow invalid index at runtime in non-assert builds.
  - Two specialization map arrays declared as `[6]` with only 3 entries used; harmless but noisy.
- **Study notes:** Map shader naming convention (`*.vert.spv`, `*-clipmask.frag.spv`) to shader assets to understand variant explosion.

## `sources/desktop/gtk/gsk/gpu/gskvulkanpipelineprivate.h`
- **Purpose:** Private declarations for pipeline cache lifecycle and retrieval.
- **Important symbols/config:** `gsk_vulkan_pipeline_get(...)` key parameters mirror cache key dimensions; `gsk_vulkan_pipeline_get_vk_pipeline()` exposes raw handle.
- **Dependencies:** `gskvulkandeviceprivate.h` and Vulkan types.
- **Integration role:** Minimal interface consumed by Vulkan frame/command encoding code.
- **Risks/edge cases:** Thin header, little validation at interface boundary; correctness depends on callers passing consistent render pass/layout/format combos.
- **Study notes:** Pair with `gskvulkanpipeline.c` when tracing render pass setup.

## `sources/desktop/gtk/gsk/gpu/gskvulkanrenderer.c`
- **Purpose:** Vulkan renderer class implementation wiring GSK GPU renderer to GDK Vulkan context and swapchain images.
- **Important symbols/config:**
  - `GskVulkanRenderer` stores `targets[]` wrapping swapchain images as `GskGpuImage`.
  - `gsk_vulkan_renderer_update_images_cb()` rebuilds targets on `"images-updated"`.
  - `create_context()` negotiates supported optimizations from display Vulkan feature bits.
  - Non-Vulkan build path returns explicit realize error.
- **Dependencies:** `GskGpuRenderer` base, `GdkVulkanContext`, `GskVulkanDevice`, `GskVulkanImage`.
- **Integration role:** Entry-point renderer backend object bridging scene rendering to Vulkan presentation images.
- **Risks/edge cases:**
  - Backbuffer acquisition assumes valid draw index and initialized `targets`.
  - `make_current/save_current/restore_current` are no-ops; relies on broader architecture not needing explicit context switching here.
- **Study notes:** Read with `gskvulkanframe*` to see how returned backbuffer image gets encoded/presented.

## `sources/desktop/gtk/gsk/gpu/gskvulkanrenderer.h`
- **Purpose:** Public type declaration/API for creating Vulkan renderer.
- **Important symbols/config:** GObject type macros, `gsk_vulkan_renderer_new()`, autoptr cleanup.
- **Dependencies:** Public GDK/GSK headers only.
- **Integration role:** Public construction API used by applications/toolkits selecting Vulkan backend.
- **Risks/edge cases:** Runtime realize can fail if Vulkan not built/available despite successful object creation.
- **Study notes:** Public surface is intentionally tiny; behavior lives mostly in `.c` and GPU renderer base classes.

## `sources/desktop/gtk/gsk/gpu/gskvulkanycbcr.c`
- **Purpose:** Cached management of Vulkan YCbCr conversion objects and related sampler/descriptor/pipeline-layout state.
- **Important symbols/config:**
  - `GskVulkanYcbcrInfo` key drives cache identity.
  - `gsk_vulkan_ycbcr_is_supported()` checks chroma-siting feature requirement.
  - `gsk_vulkan_ycbcr_get()` creates `VkSamplerYcbcrConversion`, immutable-sampler descriptor set layout, and two pipeline layouts.
  - Manual `ref_count` layered on top of cache object; collection deferred while referenced.
- **Dependencies:** Vulkan YCbCr APIs, GPU cache framework, device helpers for pipeline layout creation.
- **Integration role:** Shared conversion resources reused by images/shaders needing YUV sampling.
- **Risks/edge cases:**
  - Dual lifetime system (`GskGpuCached` usage + manual `ref_count`) is subtle; leaks/stale objects possible if unbalanced.
  - Cache key includes `vk_features`; feature-bit variability across paths can reduce reuse.
- **Study notes:** Compare descriptor layout here (`descriptorCount=3`) with image descriptor updates in `gskvulkanimage.c` for consistency.

## `sources/desktop/gtk/gsk/gpu/gskvulkanycbcrprivate.h`
- **Purpose:** Private declarations for YCbCr cache object and accessors.
- **Important symbols/config:**
  - `GskVulkanYcbcrInfo` struct fields define conversion identity (format/features/component mapping/model/range).
  - API exposes cache lifecycle, get/ref/unref, filterability, and Vulkan handle access.
- **Dependencies:** Vulkan device private APIs + GDK Vulkan context types.
- **Integration role:** Internal contract for image/pipeline code to request conversion resources without duplicating setup logic.
- **Risks/edge cases:** Callers must pre-validate support and maintain ref/unref discipline.
- **Study notes:** This header is the quickest map of what YCbCr state is considered canonical vs derived.

