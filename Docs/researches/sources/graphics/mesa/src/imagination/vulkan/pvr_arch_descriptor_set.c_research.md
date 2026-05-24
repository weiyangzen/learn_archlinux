# Research: sources/graphics/mesa/src/imagination/vulkan/pvr_arch_descriptor_set.c

Source group: `group-021441-616c6baca4a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/imagination/vulkan/meson.build`
- **Purpose:** Defines build targets for the Imagination Vulkan driver (`vulkan_powervr_mesa`) and per-arch static libs.
- **Important symbols/config:** `pvr_entrypoints` generator target, `pvr_files`, `common_per_arch_files`, `rogue_files`, `with_imagination_srv` conditional, `powervr_per_arch_libs`, ICD JSON targets.
- **Dependencies:** Mesa Vulkan runtime/util/WSI interfaces, `libdrm`, CSB generator, PDS/USC toolchains, optional Services winsys sources.
- **Integration role:** Produces the shared Vulkan ICD and dev ICD manifest; links common/compiler/PDS/USC/WSI libs and per-arch code.
- **Risks:** Hardcoded ICD API version (`1.4`), feature-conditional source sets can diverge, and symbol checks only run when `with_symbols_check` is enabled.
- **Study notes:** Trace generated `pvr_entrypoints.[hc]` and the `PVR_PER_ARCH` compile flag (`-DPVR_BUILD_ARCH_ROGUE`) to understand arch dispatch.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_border.c`
- **Purpose:** Manages GPU border-color table lifecycle and per-format packing for built-in/custom Vulkan sampler border colors.
- **Important symbols/config:** `pvr_tex_format_table`, `pvr_tex_format_compressed_table`, `pvr_arch_border_color_table_init/get_or_create_entry/release_entry`, swizzle helpers (`pvr_invert_swizzle`, `pvr_border_color_swizzle_to_tex_format`).
- **Dependencies:** Format mapping (`pvr_arch_get_tex_format*`), Gallium `util_format_*` packers, device feature checks (`tpu_border_colour_enhanced`), BO map/unmap APIs.
- **Integration role:** Supplies sampler-visible border color entries indexed by Vulkan border color type or allocated custom entries.
- **Risks:** Non-enhanced hardware compressed-path is unfinished (`pvr_finishme`), heavy table correctness reliance, and custom-entry exhaustion returns device-memory-style failure.
- **Study notes:** Follow sampler creation/use-sites to see when custom entries are allocated and released.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_cmd_query.c`
- **Purpose:** Implements arch-specific query command recording (`Reset`, `CopyResults`, `Begin`, `End`) with explicit sub-command barriers.
- **Important symbols/config:** `PVR_PER_ARCH(CmdResetQueryPool)`, `CmdCopyQueryPoolResults`, `CmdBeginQuery`, `CmdEndQuery`, pipeline stage masks involving `PVR_PIPELINE_STAGE_QUERY_BIT`.
- **Dependencies:** Command buffer sub-command APIs, query program insertion (`pvr_arch_add_query_program`), render-pass/hw-pass state access.
- **Integration role:** Encodes query operations as event/compute-style sub-commands synchronized against graphics/transfer work.
- **Risks:** Void entrypoints drop errors after failed sub-command starts/ends, and query begin can force render split when pool changes mid-graphics sub-command.
- **Study notes:** Correlate with `pvr_query.*` to see how query programs write/query pool memory layout.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_csb.c`
- **Purpose:** Provides control stream builder allocation/linking/termination mechanics for graphics/compute streams.
- **Important symbols/config:** `pvr_csb_buffer_extend`, `pvr_arch_csb_alloc_dwords`, `pvr_arch_csb_copy`, `pvr_arch_csb_emit_link/return/terminate`, relocation mark handling.
- **Dependencies:** BO allocator/map APIs, hardware stream link command definitions, deferred stream dynarray storage.
- **Integration role:** Core allocator for command emission; stitches multiple CS BOs with stream-link packets.
- **Risks:** Deferred-copy path currently only supports streams fitting one BO (`pvr_finishme`), relocation mark misuse can corrupt carry-over state, and guard-space invariants are critical.
- **Study notes:** Review debug modes (`DUMP_CONTROL_STREAM`, relocation mark asserts) to understand corruption diagnostics.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_descriptor_set.c`
- **Purpose:** Implements descriptor writes/copies and template updates into driver descriptor memory formats.
- **Important symbols/config:** `write_*` helpers for buffer/image/sampler/texel/dynamic descriptors, `UpdateDescriptorSets`, `UpdateDescriptorSetWithTemplate`.
- **Dependencies:** Descriptor layout metadata (`offset`, `stride`, `dynamic_buffer_idx`), image/buffer view prepacked states, device feature flags (extended integer lookup).
- **Integration role:** Translates Vulkan descriptor payloads into hardware-consumable descriptor blobs used at draw/dispatch.
- **Risks:** Relies on layout/type correctness via asserts; some descriptor paths assume non-null handles; YCbCr sampled-image path enforces combined sampler constraint.
- **Study notes:** Compare normal update and template update paths to verify identical packing semantics.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_device.c`
- **Purpose:** Device bring-up/teardown and initialization of key GPU-side programs/state (PDS/USC kernels, queues, free lists, border table, robustness, SPM state).
- **Important symbols/config:** `PVR_PER_ARCH(create_device/destroy_device)`, free-list sizing constants, suballocator sizes, `pvr_arch_calc_fscommon_size_and_tiles_in_flight`, multiple `pvr_device_init_*` helpers.
- **Dependencies:** Winsys creation, BO store/suballocators, precompiled USC blobs (`pco_usclib_common`), queue/query/spm/border modules.
- **Integration role:** Central orchestration point that wires all runtime subsystems and lifetime ordering.
- **Risks:** Large error-unwind chain is fragile to maintenance, several alignment/FIXME notes remain, and feature-specific init branches can diverge across GPU variants.
- **Study notes:** Validate init/finish symmetry function-by-function; this file defines many cross-module ordering constraints.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_formats.c`
- **Purpose:** Defines Vulkan format capability/mapping tables for texture state and PBE output packing/accumulation formats.
- **Important symbols/config:** `pvr_format_table`, `pvr_pbe_format_table`, `pvr_arch_get_tex_format*`, `pvr_arch_get_pbe_*`, `pvr_arch_format_is_pbe_downscalable`.
- **Dependencies:** Pipe-format conversion (`vk_format_to_pipe_format`), hardware enum packmodes, feature checks (e.g., `pbe_filterable_f16`).
- **Integration role:** Canonical format translation layer used by image state, renderpass setup, border color, and PBE programming.
- **Risks:** Table completeness/synchronization is critical; unsupported formats fail via invalid enums/logging and can surface later if not checked upstream.
- **Study notes:** Keep texture-format and PBE-format tables mentally separate; they answer different hardware questions.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_framebuffer.c`
- **Purpose:** Creates/destroys framebuffer objects and associated render-state resources (PPP state, scratch buffer, SPM per-render states, render-target mutexes).
- **Important symbols/config:** `pvr_arch_render_state_setup`, `CreateFramebuffer`, `DestroyFramebuffer`, `pvr_render_state_create_ppp_state`.
- **Dependencies:** Render-pass HW setup, SPM scratch/bgobj/eot helpers, GPU upload/suballoc APIs, framebuffer attachment metadata.
- **Integration role:** Bridges Vulkan framebuffer creation to driver-side render-state objects reused during command recording/submission.
- **Risks:** Multi-allocation and staged init require strict cleanup ordering; imageless mode handling is minimal by design and depends on later binding correctness.
- **Study notes:** Pair with `pvr_render_state_cleanup` implementation to confirm full resource lifecycle.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_hw_pass.c`
- **Purpose:** Builds hardware renderpass scheduling (`hw_setup`) by merging/splitting subpasses, allocating on-chip storage, handling resolves, depth/stencil loads/stores, and z-replication.
- **Important symbols/config:** `pvr_arch_create_renderpass_hwsetup`, `pvr_close_render`, `pvr_merge_subpass`, `pvr_can_combine_with_render`, extensive internal context/attachment/subpass structs.
- **Dependencies:** Format sizing/downscale capability, Vulkan render-pass/subpass metadata, bitsets/lists, custom allocation and resolve heuristics.
- **Integration role:** Core planner that converts logical Vulkan subpass graph into executable hardware render chunks and per-subpass storage routes.
- **Risks:** High algorithmic complexity and many mutable counters/lists increase regression risk; merge heuristics may trade performance differently across workloads; many realloc OOM paths.
- **Study notes:** Study dataflow in three phases: pre-count references, schedule subpasses, then close/finalize render with EOT/init setups.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_image.c`
- **Purpose:** Implements image-view and buffer-view creation/destruction, including texture-state packing, swizzle composition, and YCbCr handling.
- **Important symbols/config:** `CreateImageView`, `CreateBufferView`, `pvr_adjust_non_compressed_view`, `pvr_ycbcr_csc_index`.
- **Dependencies:** Core Vulkan view helpers, format/YCbCr metadata, texture state packer (`pvr_arch_pack_tex_state`), image plane layout info.
- **Integration role:** Produces prepacked texture/image descriptors consumed by descriptor set writes and shader sampling/storage paths.
- **Risks:** Special-case logic for compressed/uncompressed reinterpret views and 3D->2D view compatibility is easy to break; asserts enforce some strict assumptions (e.g., conversion presence).
- **Study notes:** Track `PVR_TEXTURE_STATE_SAMPLE/STORAGE/ATTACHMENT` variants; same view may carry multiple hardware states.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_job_common.c`
- **Purpose:** Provides common job-time packing helpers for PBE state and tiles-in-flight/partition configuration.
- **Important symbols/config:** `pvr_arch_pbe_get_src_format_and_gamma`, `pvr_arch_pbe_pack_state`, `pvr_arch_setup_tiles_in_flight`.
- **Dependencies:** Hardware register pack macros, format introspection, runtime device feature/runtime-info values.
- **Integration role:** Shared low-level configuration logic used by render job assembly for output writes and ISP/USC execution tuning.
- **Risks:** Heavily feature-conditional math/packing; incorrect swizzle/source-format decisions can silently corrupt render output; multiple hardware assumptions are guarded only by asserts.
- **Study notes:** Verify callers provide consistent `surface_params`/`render_params`; this code assumes upstream validation of layout/format compatibility.

