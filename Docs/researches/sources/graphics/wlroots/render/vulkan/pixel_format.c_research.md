# Research: sources/graphics/wlroots/render/vulkan/pixel_format.c

Source group: `group-022306-0ad5451c0b63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wlroots/render/vulkan/meson.build`
- **Purpose:** Build-time gating and setup for the Vulkan renderer subdir.
- **Important symbols/configuration:** Checks `renderers` option for `vulkan`; requires `dependency('vulkan', version: '>=1.2.182')`; validates header `vulkan/vulkan.h`; finds `glslang`/`glslangValidator`; records `glslang_version`.
- **Dependencies:** Vulkan loader pkg-config + Vulkan headers package + glslang toolchain.
- **Integration role:** Appends Vulkan source files to `wlr_files`, links `dep_vulkan`, sets feature flag `vulkan-renderer`, and enters `subdir('shaders')`.
- **Risks:** If Vulkan is optional, missing deps silently skip this subdir; if explicitly enabled, build hard-fails with actionable messages.
- **Study notes:** Header check is separate from loader dependency, reflecting real distro packaging split.

### FILE: `sources/graphics/wlroots/render/vulkan/pass.c`
- **Purpose:** Implements Vulkan render-pass recording/submission, draw ops (`rect`/`texture`), color-transform handling, and cross-device synchronization.
- **Important symbols/configuration:** `render_pass_impl` (`submit`, `add_rect`, `add_texture`); `vulkan_begin_render_pass`; `unwrap_color_transform`; `vk_color_transform_create`; `create_3d_lut_image`; queue submit via `vkQueueSubmit2KHR` with timeline/binary semaphores.
- **Dependencies:** wlroots render/color APIs, pixman regions, matrix utilities, Vulkan command/pipeline APIs, DMA-BUF and DRM syncobj timeline helpers.
- **Integration role:** Main per-frame render path used after renderer begins a buffer pass; consumes pipelines/render setups from renderer code and texture views from texture code.
- **Risks:** Complex acquire/release barriers and foreign queue-family ownership transitions are error-prone; synchronization fallback paths can degrade performance; color-transform fast path supports only specific transform shapes, otherwise LUT path is required.
- **Study notes:** Render pathway selection (linear/sRGB/two-pass) is driven by output inverse-EOTF and framebuffer availability; two-pass path tracks updated regions for clipped final blit.

### FILE: `sources/graphics/wlroots/render/vulkan/pixel_format.c`
- **Purpose:** Maps DRM formats to Vulkan formats and queries per-format capabilities for SHM textures and DMA-BUF modifier import/render usage.
- **Important symbols/configuration:** `formats[]` mapping table; usage/feature masks (`vulkan_render_usage`, `vulkan_shm_tex_usage`, `vulkan_dma_tex_usage`); `vulkan_format_props_query`; modifier probes (`query_modifier_usage_support`, `query_modifier_support`).
- **Dependencies:** Vulkan format-property queries (`vkGetPhysicalDevice*` APIs), libdrm format/modifier naming, wlroots DRM format-set helpers.
- **Integration role:** Populates device format capability caches and advertised format sets used by texture import and render-buffer setup.
- **Risks:** Endianness-conditional mappings; YCbCr formats depend on sampler-YCbCr support; mutable-sRGB fallback complexity may vary by driver/modifier.
- **Study notes:** Logs per-modifier texture/render support with reasons; rejects unsupported importability early.

### FILE: `sources/graphics/wlroots/render/vulkan/renderer.c`
- **Purpose:** Core Vulkan renderer backend implementation (renderer vtable, command/staging buffers, render setup/pipeline creation, sync interop, readback, lifecycle).
- **Important symbols/configuration:** `renderer_impl`; stage allocator (`vulkan_get_stage_span`, `vulkan_stage_mark_submit`, GC); command-buffer lifecycle (`vulkan_acquire_command_buffer`, `vulkan_end_command_buffer`, waits/resets); framebuffer setup (`vulkan_setup_one_pass_framebuffer`, `vulkan_setup_two_pass_framebuffer`); pipeline setup (`setup_get_or_create_pipeline`, `find_or_create_render_setup`).
- **Dependencies:** Generated shader blobs, Vulkan synchronization/timeline APIs, wlroots addon/list infra, DRM sync primitives and DMA-BUF helpers.
- **Integration role:** Central coordinator linking device bootstrap (`vulkan.c`), format capabilities (`pixel_format.c`), textures (`texture.c`), and render-pass execution (`pass.c`).
- **Risks:** Some teardown/sync paths block (`vkQueueWaitIdle`, blocking waits when implicit sync interop unavailable); many cached objects increase lifecycle complexity; resource pressure can trigger descriptor/staging growth behavior.
- **Study notes:** Two-pass render uses subpass 0 for linear blend and subpass 1 for output transform; includes dummy 3D LUT descriptor for pipelines that require bound set even when LUT unused.

### FILE: `sources/graphics/wlroots/render/vulkan/texture.c`
- **Purpose:** Vulkan texture implementation for wlroots: creation/import, updates, views/descriptors, readback, and destruction semantics.
- **Important symbols/configuration:** `texture_impl`; `write_pixels` staging upload; `vulkan_import_dmabuf`; `vulkan_texture_get_or_create_view`; `vulkan_texture_from_buffer`.
- **Dependencies:** Pixel-format metadata, Vulkan external-memory import APIs, DMA-BUF modifier constraints, renderer staging/sync helpers.
- **Integration role:** Supplies texture objects consumed by render passes and pipeline layouts; bridges wlroots buffers (DMA-BUF or data pointer) to Vulkan images.
- **Risks:** DMA-BUF import correctness depends on modifier/plane/disjoint rules; deferred destruction tied to last-used command buffer can complicate lifetime reasoning; format mismatch on updates returns failure without conversion.
- **Study notes:** Supports mutable sRGB views when available; caches per-layout/per-sRGB image views + descriptor sets for reuse.

### FILE: `sources/graphics/wlroots/render/vulkan/util.c`
- **Purpose:** Shared Vulkan utility helpers.
- **Important symbols/configuration:** `vulkan_find_mem_type`; `vulkan_strerror`; `vulkan_change_layout`.
- **Dependencies:** Vulkan core memory/property and barrier APIs.
- **Integration role:** Used broadly across device setup, texture import/upload, readback, and render-pass code.
- **Risks:** `vulkan_change_layout` is intentionally narrow (color aspect, single layer/mip); not a generic barrier helper for depth/array/mip cases.
- **Study notes:** Error-string mapping covers many common `VkResult` values but not exhaustive.

### FILE: `sources/graphics/wlroots/render/vulkan/vulkan.c`
- **Purpose:** Vulkan instance/device bootstrap and teardown, physical-device selection via DRM matching, extension/feature probing, and function-pointer loading.
- **Important symbols/configuration:** `vulkan_instance_create/destroy`; `vulkan_find_drm_phdev`; `vulkan_open_phdev_drm_fd`; `vulkan_device_create/destroy`; debug callback wiring.
- **Dependencies:** Vulkan instance/device extension ecosystem, libdrm node/device APIs, wlroots DMA-BUF sync capability checks, format-query layer (`vulkan_format_props_query`).
- **Integration role:** Provides initialized `wlr_vk_device` consumed by renderer creation path.
- **Risks:** Large required extension set means hard failure on partial drivers; `load_device_proc` aborts on missing proc; lack of implicit sync interop forces blocking fallbacks.
- **Study notes:** Attempts high-priority queue when supported, with fallback to normal priority; computes format capability database immediately after device creation.

