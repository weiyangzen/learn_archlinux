# Research: sources/graphics/mesa/src/broadcom/vulkan/v3dv_version_dispatch.h

Source group: `group-020831-a40567ccb464`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dv_queue.c`
- **Purpose:** Core Vulkan queue submit path for v3dv; translates recorded `v3dv_job`s into kernel `DRM_IOCTL_V3D_SUBMIT_*` calls (CL/TFU/CSD/CPU jobs), and enforces Vulkan wait/signal ordering.
- **Important symbols/config:** `v3dv_queue_driver_submit`, `queue_handle_job`, `set_multisync`/`set_in_syncs`/`set_out_syncs`, `queue_wait_idle`, per-job handlers (`handle_cl_job`, `handle_csd_job`, query/timestamp CPU handlers), `queue->last_job_syncs.first[]`, `V3DV_BARRIER_*`, `V3D_DBG(SYNC)`.
- **Dependencies:** DRM syncobj APIs (`drmSyncobjWait`, import/export sync file), `vk_sync` abstractions, Mesa util sync helpers (`sync_accumulate`), v3dv job/cmd-buffer infrastructure, kernel multi-sync extension structs.
- **Integration role:** Final execution boundary between Vulkan submission semantics and Broadcom V3D kernel interfaces, including cross-queue serialization and semaphore/fence semantics.
- **Risks:** Sync correctness is fragile (transitive waits, first-job logic, no-op signal job ordering). Many malloc/free/manual cleanup paths in CPU job handlers are error-prone. Suspend/resume and barrier merging paths can cause subtle ordering regressions.
- **Study notes:** Start from `v3dv_queue_driver_submit` loop (cmd buffers/jobs), then trace per job type into `handle_*` and multisync setup. Verify how `signal_count > 0` forces final no-op submit for global completion ordering.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dv_uniforms.c`
- **Purpose:** Builds shader uniform streams (`job->indirect`) from compiler `quniform` metadata and current command buffer/pipeline state.
- **Important symbols/config:** `v3dv_write_uniforms_wg_offsets`, `write_tmu_p0/p1`, `write_ubo_ssbo_uniforms`, `check_push_constants_ubo`, texture-size helpers, `QUNIFORM_*` switch, BO tracking lists (`texture_bo_list`, `state_bo_list`, `buffer_bo_list`).
- **Dependencies:** Descriptor-map lookup helpers, pipeline shared maps, cmd buffer dynamic state, BO allocation/mapping, Vulkan descriptor types (including inline uniform blocks).
- **Integration role:** Connects compiled shader expectations (uniform contents and ordering) with runtime descriptor/push-constant/dynamic state values and ensures referenced BOs are attached to the job.
- **Risks:** Uses `abort()` on push-constant BO allocation/map failure (hard failure path). Correctness depends on exact `QUNIFORM_*` handling and index remapping (UBO index 0 reservation). Secondary CB fallback for `QUNIFORM_FB_LAYERS` uses coarse value (`2048`).
- **Study notes:** Follow `uinfo->contents[i]` cases and BO collection at function end; this is the best map from compiler uniform enums to runtime data sources.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dv_version_dispatch.h`
- **Purpose:** Version-dispatch glue header for v3dv’s multi-hardware-generation code (`v3d42_*` and `v3d71_*`).
- **Important symbols/config:** `v3dX(x)` macro remapping, conditional include flow with/without `v3dX` predefinition, forward declarations shared by versioned backends.
- **Dependencies:** `v3d_tiling.h`, `v3d_util.h`, `v3d_macros.h`, `v3dvx_private.h`.
- **Integration role:** Central compile-time dispatch mechanism allowing one source pattern to emit per-version implementations.
- **Risks:** Macro/include-order sensitivity; wrong macro state can silently bind calls to wrong backend symbol set.
- **Study notes:** Read together with files using `v3dX(...)` to understand symbol expansion paths in non-version-specific callers.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dv_wsi.c`
- **Purpose:** WSI integration for surfaces/swapchains and presentation-device compatibility checks.
- **Important symbols/config:** `v3dv_wsi_init`, `v3dv_wsi_finish`, `v3dv_wsi_can_present_on_device`, `filter_surface_capabilities`, Vulkan entrypoints for `GetPhysicalDeviceSurfaceCapabilities*KHR`.
- **Dependencies:** Mesa WSI common DRM layer (`wsi_device_init`, `wsi_common_drm_devices_equal`, WSI entrypoints), instance DRI options.
- **Integration role:** Bridges v3dv physical device with platform WSI stack and adjusts reported surface capabilities for hardware constraints.
- **Risks:** Capability filtering is platform-conditional (`VK_ICD_WSI_PLATFORM_DISPLAY` strips `VK_IMAGE_USAGE_STORAGE_BIT`); incorrect device matching can break presentability in mixed display/render FD setups (e.g., XWayland).
- **Study notes:** Small but critical for external behavior; check how display vs render FD handling aligns with deployment environment.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_cmd_buffer.c`
- **Purpose:** Main versioned command emission engine for graphics jobs: BCL/RCL packet emission, render pass load/store/clear logic, dynamic state packets, draw calls, secondary execution, suspend/resume patching.
- **Important symbols/config:** `v3dX(cmd_buffer_emit_render_pass_rcl)`, `cmd_buffer_render_pass_emit_loads/stores`, `v3dX(cmd_buffer_emit_gl_shader_state)`, draw emitters, `cmd_buffer_update_ez_state` (v42), `v3dX(cmd_buffer_prepare_suspend_job_for_submit)`, many `V3D_VERSION`-gated paths and hardware workarounds (`GFXH-*` comments).
- **Dependencies:** v3dv job/cmd buffer state, compiled shader prog data, format tables, CL packet pack macros, Vulkan dynamic graphics state.
- **Integration role:** Converts high-level Vulkan recording into exact V3D packet streams and job transitions; this is the core raster command-generation layer.
- **Risks:** Extremely high complexity and version divergence; correctness depends on subtle conditions (tile alignment, subpass boundaries, load/store ops, multiview, resolves, EZ). Suspend/resume cloning and branch patching are sensitive to lifetime and concurrent use.
- **Study notes:** Break into paths: render-pass setup (RCL), per-draw state emission, and secondary/suspend orchestration. Hardware workaround comments are key to understanding seemingly odd packet sequences.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_descriptor_set.c`
- **Purpose:** Versioned descriptor GPU-memory sizing helpers and combined-image-sampler layout offsets.
- **Important symbols/config:** `v3dX(descriptor_bo_size)`, `v3dX(max_descriptor_bo_size)`, `v3dX(combined_image_sampler_texture_state_offset)`, `..._sampler_state_offset`, `supported_descriptor_types[]`.
- **Dependencies:** V3D packet lengths (`SAMPLER_STATE`, `TEXTURE_SHADER_STATE`) and Vulkan descriptor type enums.
- **Integration role:** Provides size/layout constants used by descriptor allocation/update paths.
- **Risks:** Static cached `max` initialization is simple but global-state based; correctness depends on packet-length definitions staying consistent across versions.
- **Study notes:** This file is foundational for descriptor BO suballocation math; low complexity but easy to misuse if assumptions about supported descriptor types change.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_device.c`
- **Purpose:** Versioned device-level helpers: sampler state packing (including custom border color encoding), framebuffer internal-bpp/MSAA analysis, clear-color packing, Z/S utility mapping.
- **Important symbols/config:** `v3dX(pack_sampler_state)`, `encode_border_color`, `v3dX(framebuffer_compute_internal_bpp_msaa)`, `v3dX(get_hw_clear_color)`, `v3dX(zs_buffer_from_aspect_bits)`.
- **Dependencies:** Vulkan format introspection, v3dv format tables, util color packing, version-specific packet fields.
- **Integration role:** Shared utility layer used by image/sampler/render-pass setup and pipeline state programming.
- **Risks:** Border-color swizzle/reverse behavior differs by hardware generation and is easy to regress. Numeric conversions/clamping for format classes are subtle.
- **Study notes:** Cross-read with `v3dvx_image.c` and `v3dvx_formats.c` for swizzle/type assumptions; sampler correctness often hinges on this file.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_format_table.h`
- **Purpose:** Declares per-version format-related helper APIs generated/implemented in versioned files.
- **Important symbols/config:** Prototypes for `tfu_supports_tex_format`, `get_internal_type_bpp_for_output_format`, `meta_emit_copy_buffer*`, `get_internal_depth_type`, `clamp_for_format_and_type`, `translate_stencil_op`.
- **Dependencies:** V3D macro/pack headers and v3dv forward types.
- **Integration role:** Interface contract between format users and versioned format implementations.
- **Risks:** API drift risk if declarations and versioned definitions diverge.
- **Study notes:** Use as index of format-related functionality; map each prototype to implementation sites.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_formats.c`
- **Purpose:** Versioned Vulkan-format database and format capability logic (RT/texture mapping, swizzles, blending/resolve/TFU support, internal type/bpp translation).
- **Important symbols/config:** `format_table[]` and extension tables (`4444`, `ycbcr`, `maintenance5`), `v3dX(get_format)`, `v3dX(get_internal_type_bpp_for_output_format)`, `v3dX(format_supports_tlb_resolve)`, `v3dX(format_supports_blending)`, `v3dX(tfu_supports_tex_format)`.
- **Dependencies:** Vulkan enum helpers (`VK_ENUM_OFFSET`, extension numbers), util format metadata, hardware format enums.
- **Integration role:** Canonical format truth source consumed by image views, render setup, sampler handling, and feature exposure.
- **Risks:** High regression surface when adding formats/extensions. Notable code risk: `format_supports_blending` uses `return bpp == V3D_INTERNAL_BPP_32 || V3D_INTERNAL_BPP_64;` which is logically always true for `type == 16F` due constant truthiness.
- **Study notes:** Treat this as authoritative mapping layer; audit extension-table coverage and capability predicates when debugging format support mismatches.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dvx_image.c`
- **Purpose:** Packs versioned `TEXTURE_SHADER_STATE` for image views and buffer views, including swizzle/format/layout/version-specific fields.
- **Important symbols/config:** `pack_texture_shader_state_helper`, `v3dX(pack_texture_shader_state)`, `v3dX(pack_texture_shader_state_from_buffer_view)`, handling for cube-array storage path and v42 vs v71 reverse/swap behavior.
- **Dependencies:** Image/view metadata, format table swizzles, tiling/slice layout, CL address packing, Vulkan format helpers.
- **Integration role:** Produces the texture state blobs consumed by descriptor updates and shader sampling/image access.
- **Risks:** Subtle swizzle/reverse rules differ by generation; cube-array depth semantics differ for sampling vs storage. Comments note BO is not auto-added to job at pack time (caller must ensure BO refs).
- **Study notes:** Read with `v3dvx_device.c` border-color logic and descriptor/uniform emission paths to validate end-to-end texture state interpretation.

