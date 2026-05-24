# Research: sources/graphics/mesa/src/amd/vulkan/radv_llvm_helper.cpp

Source group: `group-020771-96de1d4ca2b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_image.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_image.c)
- Purpose: Core RADV `VkImage` implementation: tiling/layout selection, metadata/compression policy (DCC/CMASK/FMZ/HTILE), BO metadata import/export, memory binding, and Vulkan image entrypoints.
- Important symbols/configuration: `radv_get_surface_flags`, `radv_image_create_layout`, `radv_image_create`, `radv_layout_*` compression predicates, `radv_image_can_fast_clear`; heavily gated by `pdev->info.gfx_level`, queue family mask, image usage flags, DRM modifier info, and `instance->debug_flags`.
- Dependencies: `ac_surface`/addrlib surface computation, winsys BO metadata APIs, Vulkan helper layers (`vk_*`), video helpers (`radv_video_*`), WSI/swapchain helpers, format helpers.
- Integration role: Produces authoritative image memory model used by views, render passes, barriers/layout transitions, and bind/memory requirement queries.
- Risks: Very branch-heavy per-GFX-generation behavior; external import metadata mismatch paths are failure-prone; compression enable/disable logic depends on usage/layout/queue combinations and debug toggles.
- Study notes: Track “early vs late” DCC decisions (`radv_use_dcc_for_image_early/late`) and where they are overridden by explicit modifiers/import metadata.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_image.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_image.h)
- Purpose: Data model and inline policy helpers for RADV images.
- Important symbols/configuration: `struct radv_image`, `radv_image_plane`, metadata offsets (`clear_value_offset`, `dcc_pred_offset`, `tc_compat_zrange_offset`, `hiz_metadata_offset`), inline predicates like `radv_image_has_dcc/htile/fmask`, `radv_image_compress_dcc_on_image_stores`.
- Dependencies: `ac_surface` structures, Vulkan `vk_image` base, device/physical-device capability accessors.
- Integration role: Central contract consumed by image creation, image views, meta clears, descriptor setup, and synchronization logic.
- Risks: Many correctness-critical inline checks hide hardware workarounds; misuse of offset helpers can corrupt metadata VA calculations.
- Study notes: Read this before `radv_image.c`/`radv_image_view.c`; it defines most “feature present” semantics used everywhere else.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_image_view.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_image_view.c)
- Purpose: Builds sampled/storage image descriptors and CB/DS surface state for `VkImageView`.
- Important symbols/configuration: `radv_make_texture_descriptor` (GFX10 vs GFX6-9 paths), `radv_set_mutable_tex_desc_fields`, `radv_image_view_init`, `radv_initialise_color_surface`, `radv_initialise_ds_surface`, non-block-compressed workaround path (`nbc_view`).
- Dependencies: Image metadata/predicates from `radv_image.h`, `ac_descriptors`/surface builders, format conversion helpers, Vulkan image-view base helpers.
- Integration role: Converts image layout info into hardware-facing descriptors used by shaders and render/depth targets.
- Risks: Multiple special cases (3D sliced views, compressed/uncompressed reinterpretation, 96-bit internal views, pre-GFX9 base-mip constraints) can regress silently if descriptor math changes.
- Study notes: Follow `radv_image_view_make_descriptor` flow first; it is the key bridge between abstract view params and final descriptor bits.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_image_view.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_image_view.h)
- Purpose: Public/internal declarations for image-view objects and descriptor/surface payloads.
- Important symbols/configuration: `union radv_descriptor`, `struct radv_image_view`, `struct radv_image_view_extra_create_info` (compression toggles, MRT toggles, client/internal provenance).
- Dependencies: `radv_image.h`, `ac_surface`.
- Integration role: Defines the shared in-memory representation filled by `radv_image_view.c` and consumed by command recording paths.
- Risks: Extra-create flags can alter compression behavior in subtle ways; must stay aligned with descriptor build logic.
- Study notes: Use this as a map of what cached state an image view carries (sampled/storage descriptors plus color/depth attachment state).

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_instance.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_instance.c)
- Purpose: Vulkan instance lifecycle for RADV; parses env/debug/perf options and wires supported instance extensions/platforms.
- Important symbols/configuration: debug/perftest/experimental option tables, `radv_CreateInstance`, `radv_init_dri_options`, `radv_convert_perftest_to_experimental`, extension support table, queue-disable parsing.
- Dependencies: `vk_instance` framework, WSI entrypoints, driconf parsing, OS env option helpers.
- Integration role: Establishes global driver behavior knobs (many consumed by image/shader subsystems) and physical-device creation hooks.
- Risks: Option compatibility/deprecation handling can affect runtime behavior unexpectedly; platform-conditional extension exposure is easy to break.
- Study notes: Correlate parsed flags here with checks in image/shader/perf modules to understand runtime feature toggles.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_instance.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_instance.h)
- Purpose: Instance-level types/constants and lightweight helpers.
- Important symbols/configuration: `RADV_API_VERSION` macros, `enum radv_trace_mode`, `struct radv_instance` flag fields, `radv_is_rt_wave64_enabled`, BVH dump helpers.
- Dependencies: Vulkan instance base, drirc/winsys/shared utility headers.
- Integration role: Declares instance state consumed broadly across RADV.
- Risks: API version and trace/flag bits are cross-cutting; accidental changes ripple across feature exposure and diagnostics.
- Study notes: Keep this synced mentally with `radv_instance.c` option parsing.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_llvm_helper.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_llvm_helper.cpp)
- Purpose: Thread-local LLVM compiler/backend-optimizer cache for shader compilation.
- Important symbols/configuration: `radv_llvm_per_thread_info`, thread-local `std::list`, `radv_init_llvm_compiler`, `radv_compile_to_elf`.
- Dependencies: `ac_llvm_util` init/destroy/compile helpers.
- Integration role: Reduces repeated LLVM setup cost while supporting multiple GPU target-machine configurations per thread.
- Risks: Cache keyed by `(family, tm_options, wave_size)`; mismatches or lifecycle issues can lead to wrong codegen context reuse.
- Study notes: Fallback path still creates/destroys a temporary backend optimizer when no cached entry matches `info->tm`.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_llvm_helper.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_llvm_helper.h)
- Purpose: C interface for LLVM helper routines used from C translation pipeline.
- Important symbols/configuration: `radv_init_llvm_compiler`, `radv_compile_to_elf`, `extern "C"` guards.
- Dependencies: `ac_llvm_util.h`.
- Integration role: Glue layer between C-based shader compiler code and C++ cache implementation.
- Risks: Header guard name/comment mismatch is cosmetic but can confuse quick audits.
- Study notes: Minimal API surface; behavior details live in `.cpp`.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_nir_to_llvm.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_nir_to_llvm.c)
- Purpose: NIR-to-LLVM translation and final ELF shader binary production for RADV.
- Important symbols/configuration: `ac_translate_nir_to_llvm`, `create_function`, ABI callbacks (`radv_load_ubo/ssbo/sampler_desc`), merged-shader/NGG handling, diagnostic handler, `llvm_compile_shader`.
- Dependencies: NIR, `ac_nir_to_llvm`, LLVM C API, RADV shader info/args/binary types, helper cache (`radv_llvm_helper`).
- Integration role: Core backend compile path from optimized IR to runtime-loadable shader binary (`radv_shader_binary_rtld`).
- Risks: Stage-merging and barrier logic is hardware-sensitive; descriptor load tricks for multi-plane formats and NGG special cases are easy regression points.
- Study notes: Trace flow: context init -> function creation -> per-shader translation -> module optimize -> ELF compile -> binary packing.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_nir_to_llvm.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_nir_to_llvm.h)
- Purpose: Declaration of public compile entrypoint for NIR->LLVM path.
- Important symbols/configuration: `llvm_compile_shader(...)`.
- Dependencies: Forward declarations for shader info/args/binary/NIR.
- Integration role: Narrow interface used by higher-level shader compilation orchestration.
- Risks: Signature stability matters; many call sites depend on this exact compile contract.
- Study notes: Simple header; all behavior is in `.c`.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_perfcounter.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_perfcounter.c)
- Purpose: Implements Vulkan performance query counters for RADV (enumeration, pass planning, command emission, result reduction).
- Important symbols/configuration: counter descriptor tables (`radv_query_perfcounter_descs`), register packing macros, pool init (`radv_pc_init_query_pool`), query begin/end GPU packet emission, result ops (`SUM`, `MAX`, ratios, weighted sums).
- Dependencies: `ac_perfcounter` block metadata, command stream emit helpers, AMD register definitions, query pool framework.
- Integration role: Bridges Vulkan KHR performance-query API to low-level register programming and sampled counter math.
- Risks: Register/block/pass scheduling is intricate; wrong scoped-instance math or cond-exec sequencing can produce invalid data; only general queue supported.
- Study notes: Understand three layers separately: descriptor catalog, runtime register/pass allocation, and postprocessing math.

## FILE: [sources/graphics/mesa/src/amd/vulkan/radv_perfcounter.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/radv_perfcounter.h)
- Purpose: Public declarations for RADV performance-counter query pool operations.
- Important symbols/configuration: `struct radv_pc_query_pool` (`pc_regs`, `num_passes`, compiled counter impls), begin/end/get-results APIs.
- Dependencies: `radv_query.h`, forward declarations for device/physical device.
- Integration role: Header contract used by query subsystem and command buffer paths.
- Risks: Struct layout is tightly coupled with `.c` packing/stride assumptions.
- Study notes: Pair with `.c` to follow memory layout of per-pass/per-register sampled data.

