# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_pipeline.cc

Source group: `group-020960-08a85386e8ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_pipeline.cc`

- **Purpose**: Core Turnip (freedreno Vulkan) pipeline implementation for Adreno A6xx/A7xx/A8xx. It builds graphics/compute pipelines, compiles/caches shaders, emits GPU register/draw-state command streams, and manages dynamic state re-emission at draw time.
- **Important symbols/configuration**:
  - `tu_pipeline_builder`: central assembly context (device/cache/create info/GPL state/layout/flags).
  - `tu6_emit_*` family: emits specific hardware state blocks (VPC, blend, viewport, depth/stencil, rasterization, sample locations, fragment shading rate, etc.).
  - `tu6_emit_load_state` / `tu6_load_state_size`: descriptor prefetch packet generation based on active sets/stages/types.
  - `tu_emit_program_state`: wires compiled shaders into `tu_program_state`, emits config/VPC/linkage, computes descriptor dynamic offsets, per-view/per-layer viewport behavior, shading-rate flags.
  - `tu_pipeline_builder_compile_shaders`: key path for shader key derivation, cache lookup/insert, optional NIR retention, GPL link-time behavior, feedback reporting.
  - `tu_hash_shaders` / `tu_hash_compute`: BLAKE3 pipeline cache keys including layout + keys + debug hash key.
  - `tu_CreateGraphicsPipelines` / `tu_CreateComputePipelines`: Vulkan entrypoints with early-return-on-failure handling.
- **Dependencies**:
  - NIR/SPIR-V stack (`nir`, `nir_serialize`, `spirv/nir_spirv.h`), IR3 backend (`ir3_nir.h`, `ir3_*` linkage/const state), Vulkan common helpers (`vk_pipeline`, `vk_render_pass`, dynamic state helpers).
  - Turnip internals: command stream (`tu_cs`), command buffer state (`tu_cmd_buffer`), descriptor layouts, renderpass/subpass state, LRZ and RMV hooks.
  - Heavy chip-generation templating via `template <chip CHIP>` and `TU_GENX(...)`.
- **Integration role**:
  - Sits at boundary between Vulkan API objects and low-level Adreno packets/register programming.
  - Merges Graphics Pipeline Library pieces, preserves partial state for later linking, and coordinates static-vs-dynamic state ownership.
  - Provides pipeline executable introspection (`VK_KHR_pipeline_executable_properties`) using stored NIR/disasm/stats.
- **Risks / tricky areas**:
  - Dynamic-state masking logic (`emit_pipeline_state`, `keep/remove`) is subtle; incorrect masking can leave stale or missing hardware state.
  - Many hardware quirks/workarounds are encoded inline (A750 GS adjacency hang, A7xx depth clamp behavior, UBWC/sysmem prim-mode behavior); regressions are chip-specific.
  - Descriptor preload skips variable-count and inactive sets; correctness depends on accurate `active_desc_sets/active_stages`.
  - GPL/LTO/NIR-retention paths have nuanced ownership/refcounting of cached shader/NIR objects.
  - FDM/per-view/per-layer viewport transforms are mathematically sensitive and easy to break with multiview/custom-resolve interactions.
- **Study notes**:
  - Read in this order: builder init (`tu_pipeline_builder_init_graphics`) -> shader compile/cache (`tu_pipeline_builder_compile_shaders`) -> program emit (`tu_emit_program_state`) -> static state emit (`tu_pipeline_builder_emit_state`) -> draw-time dynamic re-emit (`tu_emit_draw_state`).
  - Track three state layers explicitly: pipeline static draw states, dynamic draw states, and runtime dirty flags.
  - For debugging pipeline mismatches, inspect `set_state_mask`, `static_state_mask`, and stage-specific `tu_shader_key` construction first.

## FILE: `sources/graphics/mesa/src/freedreno/vulkan/tu_pipeline.h`

- **Purpose**: Public/internal declarations for Turnip pipeline objects and pipeline-state data contracts shared across compilation, command emission, and command buffer execution.
- **Important symbols/configuration**:
  - `enum tu_dynamic_state`: Turnip draw-state slots; note aliasing `TU_DYNAMIC_STATE_A7XX_FRAGMENT_SHADING_RATE = TU_DYNAMIC_STATE_PRIM_MODE_SYSMEM` (chip-conditional semantic reuse).
  - `struct tu_pipeline`: base pipeline object with CS storage, suballoc BO, shader pointers, dynamic/static masks, program state, LRZ/bandwidth/disable-FS metadata, executable blobs.
  - `struct tu_program_state`: emitted stage draw states + descriptor linkage + push-constant mode + FDM/per-view/per-layer viewport behavior flags.
  - `struct tu_graphics_lib_pipeline` / `tu_graphics_pipeline` / `tu_compute_pipeline`: specialization for GPL, full graphics, and compute.
  - `tu6_shared_constants_enable` and `tu_push_consts_type`: push-constant policy selection (shared vs per-stage vs preamble path).
- **Dependencies**:
  - Includes command-stream, descriptor set, shader, suballocator, and common Turnip headers.
  - Types bridge Mesa Vulkan common structs with IR3 backend state (`ir3_const_state`, `nir_shader`, shader keys).
- **Integration role**:
  - Defines the ABI between pipeline creation and draw-time state emission.
  - Stores persisted GPL intermediate data (`nir_shaders`, per-stage keys/layout stitching data) for later link-time composition.
- **Risks / tricky areas**:
  - Dynamic-state enum aliasing can confuse maintenance if call sites assume unique IDs.
  - Multiple viewport/FDM mode flags (`per_view_viewport`, `per_layer_viewport`, `fake_single_viewport`) encode nuanced behavior; misuse can break multiview/FDM correctness.
  - Ownership/refcount expectations for `layouts`, cached shaders, and retained NIR must match `tu_pipeline.cc` teardown.
- **Study notes**:
  - Use this header as the map of “what state exists”; then map each field to where it is written/read in `tu_pipeline.cc`.
  - Focus on `tu_program_state` comments: they explain why viewport/scissor handling is unusually complex in this driver.

