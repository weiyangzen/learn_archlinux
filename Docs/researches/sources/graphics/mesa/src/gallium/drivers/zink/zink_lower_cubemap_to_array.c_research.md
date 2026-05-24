# Research: sources/graphics/mesa/src/gallium/drivers/zink/zink_lower_cubemap_to_array.c

Source group: `group-021166-1e3e52761269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_format.c`
- **Purpose:** Format adaptation utilities for Zink, mainly to map/normalize Gallium `pipe_format` values to Vulkan-compatible behavior and clamp channel values safely.
- **Important symbols/configuration:** `zink_decompose_vertex_format`, `zink_format_get_emulated_alpha`, `zink_format_emulate_x8`, `zink_format_clamp_channel_color`, `zink_format_clamp_channel_srgb`.
- **Dependencies:** Mesa util-format APIs (`util_format_description`, swizzle/type helpers), math helpers (`MIN2/MAX2/CLAMP/BITFIELD_MASK`), `pipe_color_union`.
- **Integration role:** Used by resource/view/pipeline paths that need compatible format selection, emulated alpha/luminance handling, and safe writes into typed channels.
- **Risks:** `size >> 4` indexing in `zink_decompose_vertex_format` assumes expected channel bit sizes; unexpected sizes could misindex. `new_format` is declared but effectively unused (dead tail return), indicating maintainability debt.
- **Study notes:** Key policy is “emulate unsupported alpha/luminance/intensity via red(/rg) equivalents” and “treat X-channel variants as A-channel variants when needed.”

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_format.h`
- **Purpose:** Public interface for Zink format helpers.
- **Important symbols/configuration:** Declarations matching `zink_format.c`; inline `zink_format_needs_mutable(a,b,has_srgb_mutable)` deciding if image mutable-format support is required.
- **Dependencies:** `u_formats.h`, `u_format.h`, Vulkan core header.
- **Integration role:** Shared by pipeline/resource/image-view setup code to decide alias compatibility and mutable format necessity.
- **Risks:** `zink_format_needs_mutable` encodes several compatibility shortcuts (sRGB-linear pairs, x8 emulation, emulated alpha). Future format additions can silently break assumptions if not added.
- **Study notes:** Good entry point for understanding “when two formats are considered safely aliasable without mutable-format creation flags.”

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_format_test.c`
- **Purpose:** Roundtrip test for `pipe_format <-> VkFormat` conversion logic.
- **Important symbols/configuration:** Iterates `PIPE_FORMAT_COUNT`, uses `vk_format_from_pipe_format`, `vk_format_to_pipe_format`, special-case ETC1→ETC2 alias.
- **Dependencies:** `vk_format.h`, util format naming for diagnostics.
- **Integration role:** Regression check for format mapping table consistency.
- **Risks:** Scope is narrow: only roundtrip identity/alias check for supported Vulkan formats; does not validate emulation helpers or channel clamp behavior.
- **Study notes:** Useful sanity test when touching `vk_format` conversion tables.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_helpers.h`
- **Purpose:** Tiny helper mapping Gallium texture filter enum to Vulkan filter enum.
- **Important symbols/configuration:** `zink_filter(enum pipe_tex_filter)`.
- **Dependencies:** Vulkan `VkFilter`, Gallium `PIPE_TEX_FILTER_*`, `UNREACHABLE`.
- **Integration role:** Centralizes one frequently repeated conversion.
- **Risks:** Only handles `NEAREST` and `LINEAR`; any new enum requires explicit update or hits `UNREACHABLE`.
- **Study notes:** Minimal but critical in sampler creation paths.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_inlines.h`
- **Purpose:** Inline selectors for context function pointers based on active pipeline flavor.
- **Important symbols/configuration:** `zink_select_draw_vbo`, `zink_select_draw_mesh_tasks`, `zink_select_launch_grid`.
- **Dependencies:** `zink_context` layout (`draw_vbo[]`, `pipeline_changed[]`, etc.), assertions.
- **Integration role:** Fast runtime dispatch between pipeline variants (gfx/mesh/compute).
- **Risks:** Relies on `pipeline_changed[...]` indexes being valid and preinitialized function pointer tables.
- **Study notes:** Helps avoid include-cycle complexity (“include hell”) by isolating simple inline dispatch logic.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_instance.py`
- **Purpose:** Code generator for `zink_instance.h/.c` from Vulkan registry (`vk.xml`) and curated extension/layer policy.
- **Important symbols/configuration:** `EXTENSIONS`, `LAYERS`, `REPLACEMENTS`, large `header_code`/`impl_code` Mako templates, validation against `ExtensionRegistry`.
- **Dependencies:** `mako`, `xml.etree`, `zink_extensions` helpers (`Extension`, `Layer`, `Version`, registry wrapper), platform detection.
- **Integration role:** Produces instance creation/verification code including extension/layer discovery, conditional enablement, and debug stub loaders.
- **Risks:** Generated output correctness depends on template logic and extension metadata. Nonstandard extensions skip validation by design. Replacement map handles macro naming compatibility hacks.
- **Study notes:** Darwin-specific portability extension insertion and MoltenVK handling are key platform branches.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_kopper.c`
- **Purpose:** Swapchain/display-target lifecycle and present/acquire/readback orchestration for Zink’s Kopper path (X11/Wayland/Win32).
- **Important symbols/configuration:** `zink_kopper_displaytarget_create/destroy`, `kopper_CreateSurface`, `kopper_CreateSwapchain`, `kopper_acquire`, `kopper_present`, `zink_kopper_present_queue`, readback helpers, swap-interval handling.
- **Dependencies:** Vulkan WSI APIs, Zink screen/context/resource internals, Mesa hash tables/queues/fences/atomics, platform surface structs.
- **Integration role:** Bridges Gallium display-target semantics to Vulkan swapchain behavior, including async present, damage regions, buffer age tracking, and swapchain recreation.
- **Risks:** Complex concurrency/state machine (async presents, semaphore recycling, old swapchain pruning, cross-thread QueuePresent) is error-prone; many race-avoidance branches and fallback waits indicate fragile timing boundaries.
- **Study notes:** Focus on lifecycle transitions: acquire → submit wait semaphore handoff → present queueing → semaphore retirement. Wayland has explicit async restrictions and present-mode nuances.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_kopper.h`
- **Purpose:** Public structs/constants/APIs for Kopper integration.
- **Important symbols/configuration:** `ZINK_READBACK_THRESHOLD`, `kopper_swapchain_image`, `kopper_swapchain`, `kopper_displaytarget`, `zink_kopper_present_info`, inline helpers (`zink_kopper_has_srgb`, `zink_kopper_acquired`).
- **Dependencies:** `kopper_interface.h`, Vulkan types, util queue/set, forward-declared Zink structs.
- **Integration role:** Contract layer between Kopper logic and wider Zink code.
- **Risks:** Struct fields encode nuanced ownership/lifetime (`acquire` semaphore vs `acquired` resource, `age_locked`, `old_swapchain` chain); misuse can cause leaks/races.
- **Study notes:** Read header and `.c` together to track invariants around `dt_idx`, `age`, and async present counters.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_lower_cubemap_to_array.c`
- **Purpose:** NIR lowering pass that rewrites selected cubemap sampling ops into 2D-array sampling, including cube-face coordinate remap and gather edge handling.
- **Important symbols/configuration:** `lower_cubemap_to_array_filter`, `lower_cube_sample`, `lower_cube_txs`, `handle_cube_gather`, `handle_cube_edge`, exported `zink_lower_cubemap_to_array`.
- **Dependencies:** NIR builder/builtin builder, GLSL sampler type helpers, instruction-lowering framework.
- **Integration role:** Shader-compile-time transform for nonseamless cube sampling paths selected by `nonseamless_cube_mask`.
- **Risks:** Math-heavy face remap logic is correctness-sensitive; edge remap tables and LOD/bias rewriting (`tex/txb -> txl`) are subtle and easy to regress.
- **Study notes:** Key flow is filter tex instructions by sampler/operation/mask, rewrite sampler type, transform coords to `(u,v,face)` in 2D-array space, then emit equivalent tex ops.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_pipeline.c`
- **Purpose:** Vulkan pipeline creation for Zink (graphics, compute, and graphics-pipeline-library variants), plus pipeline-keyed cache insertion helpers.
- **Important symbols/configuration:** `zink_create_gfx_pipeline`, `zink_create_compute_pipeline`, `zink_create_gfx_pipeline_input/output/library/combined/separate`, `zink_find_or_create_input*`, `zink_find_or_create_output*`.
- **Dependencies:** Zink program/context/screen/state types, Vulkan pipeline structs/extensions, NIR/SPIR-V artifacts, Mesa locks/sets/hash helpers.
- **Integration role:** Core compilation/linking path translating Gallium/Zink state into Vulkan pipeline objects with extension-aware dynamic state selection and fallback behavior.
- **Risks:** Heavy feature gating across `EXT_extended_dynamic_state*`, line rasterization, feedback loop modes, descriptor buffer mode, mesh/tess variants; incorrect gating can cause invalid pipelines or subtle runtime mismatches.
- **Study notes:** Track split between monolithic pipelines and GPL components; dynamic-state coverage drives cache key shape and pipeline combinatorics.

## FILE: `sources/graphics/mesa/src/gallium/drivers/zink/zink_pipeline.h`
- **Purpose:** API declarations for pipeline creation and cached input/output-key lookup.
- **Important symbols/configuration:** Prototypes for all creation paths and `zink_find_or_create_*` helpers.
- **Dependencies:** `zink_types.h`, Vulkan types, C/C++ linkage guard.
- **Integration role:** External contract for pipeline subsystem consumers in Zink.
- **Risks:** Interface is broad; callers must match correct creation path (full vs library vs combined) and state assumptions.
- **Study notes:** Use as index to navigate `zink_pipeline.c`; function groups correspond to cache strategy and Vulkan GPL mode.

