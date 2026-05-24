# Research: sources/graphics/mesa/src/intel/vulkan/genX_acceleration_structure.c

Source group: `group-021562-d639f0f2d382`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/genX_acceleration_structure.c`
- Purpose: Intel ANV Vulkan acceleration-structure backend (build sizing/config, build/encode/header passes, copy/serialize/deserialize entrypoints), enabled for `GFX_VERx10 >= 125`.
- Important symbols/config:
  - `anv_build_ops`: hooks into common AS build framework (`begin/end_debug_marker`, size/config, encode stages).
  - `get_bvh_layout()`: defines final BVH memory layout/offsets, alignment, TLAS instance-leaf side table.
  - Embedded SPIR-V blobs: `encode_spv`, `header_spv`, `copy_spv`.
  - Debug controls: `INTEL_DEBUG(DEBUG_BVH_*)`, `INTEL_DEBUG_BVH_ANY`, global `blas_id`/`tlas_id`.
  - Radix sort setup in `anv_device_init_accel_struct_build_state()` (`vk_create_radix_sort_u64`).
- Dependencies:
  - Vulkan common AS helpers (`vk_cmd_build_acceleration_structures`, `vk_get_as_build_sizes`).
  - Internal pipeline/push helpers (`vk_get_bvh_build_pipeline_spv`, `anv_CmdPushConstants2`).
  - Tracepoints (`trace_intel_*`) and barriers (`vk_barrier_compute_*`).
- Integration role:
  - Registers device-level AS build operations and command helpers.
  - Implements public Vulkan entrypoints: build sizes, compatibility query, build, copy, copy-to/from-memory, destroy.
- Risks:
  - Correctness depends on strict barrier/flush ordering between encode/header/copy passes.
  - Layout assumptions (root offset constraint, node-size static asserts) are fragile if structure definitions change.
  - Debug dump path allocates/copies BOs from command recording path; failures propagate command-buffer error.
  - Global `blas_id`/`tlas_id` are non-atomic (debug-only, but potentially racy under concurrent recording).
- Study notes:
  - Trace build flow: `encode_prepare -> encode_as -> init_header_bind_pipeline -> init_header`.
  - Compare compact/update flag handling in `anv_get_build_config()` with Vulkan compaction/update requirements.

## `sources/graphics/mesa/src/intel/vulkan/genX_blorp_exec.c`
- Purpose: ANV glue layer for BLORP execution (state alloc/reloc callbacks, execution on render/compute/blitter queues, measurements/tracepoints, post-BLORP dirty tracking).
- Important symbols/config:
  - Callback-style helpers (`blorp_emit_dwords`, `blorp_alloc_binding_table`, `blorp_alloc_vertex_buffer`, etc.).
  - `genX(blorp_exec)`: queue-mode dispatcher + L3/aux-op handling.
  - `get_color_aux_op()`: maps BLORP ops to ANV aux-op classes.
  - Workaround-heavy render path (`blorp_exec_on_render`) with multiple `INTEL_WA_*` gates.
- Dependencies:
  - BLORP core (`blorp_exec`, params/op enums).
  - ANV cmd buffer state system (dirty bits, pipeline selects, pipe-control helpers).
  - Intel trace/measurement infra (`trace_intel_*`, `anv_measure_snapshot`).
- Integration role:
  - Central bridge from ANV command buffer state machine to BLORP draw/compute/blitter operations.
  - Ensures BLORP side effects are reflected by marking many graphics states dirty.
- Risks:
  - Many generation/workaround branches increase regression risk on new hardware.
  - Over-marking dirty states is safe but may hurt performance.
  - BTI render-target flush sequencing must stay consistent with hardware rules.
- Study notes:
  - Focus on pre/post conditions around `blorp_exec_on_render()` and why state is aggressively dirtied afterward.

## `sources/graphics/mesa/src/intel/vulkan/genX_cmd_compute.c`
- Purpose: Compute and RT dispatch command emission/state flushing for ANV, including direct/indirect dispatch, unaligned RT-oriented dispatch helper, and `CmdTraceRays*` paths (`GFX_VERx10 >= 125` for RT-heavy parts).
- Important symbols/config:
  - `cmd_buffer_flush_compute_state()`: core compute-state synchronizer (L3 mode, descriptors, push constants, walker prerequisites, pipeline flushes).
  - `genX(cmd_buffer_ensure_cfe_state)`: CFE scratch/thread config on newer gens.
  - Walker emitters: `emit_compute_walker` / `emit_indirect_compute_walker` (new gens) vs `emit_gpgpu_walker` (older gens).
  - Driver-value push path: `anv_cmd_buffer_push_driver_values()`.
  - RT state/dispatch globals builders: `cmd_buffer_flush_rt_state()`, `cmd_buffer_emit_rt_dispatch_globals*()`, `cmd_buffer_trace_rays()`.
- Dependencies:
  - BRW/Intel compute metadata (`brw_cs_prog_data`, dispatch info helpers).
  - MI builder for register/memory patching (`mi_builder`, indirect parameter math/copies).
  - GenXML packet packs (`COMPUTE_WALKER`, `3DSTATE_BTD`, `RT_DISPATCH_GLOBALS`, etc.).
- Integration role:
  - Implements Vulkan entrypoints `CmdDispatchBase`, `CmdDispatchIndirect2KHR`, `CmdTraceRaysKHR`, `CmdTraceRaysIndirectKHR`, `CmdTraceRaysIndirect2KHR`.
  - Provides reusable internal hooks used elsewhere (`cmd_dispatch_unaligned`, `cmd_buffer_flush_rt_state`).
- Risks:
  - Subtle cross-gen packet differences and workaround gates can cause hangs/misdispatch if misprogrammed.
  - Indirect dispatch/RT paths rely on valid GPU addresses and precise MI patching.
  - Unaligned dispatch helper assumes RT shader constraints (`local_size[1/2] == 1`, `groupY/Z == 1`).
- Study notes:
  - Read in layers: compute flush path first, then walker emit split by gen, then RT dispatch globals construction/patching.

## `sources/graphics/mesa/src/intel/vulkan/genX_cmd_dgc.c`
- Purpose: Implements `VK_EXT_device_generated_commands` preprocess/execute flows for graphics, compute, and RT using internal kernels and generated command buffers.
- Important symbols/config:
  - Preprocess helpers: `preprocess_gfx_sequences`, `preprocess_cs_sequences`, `preprocess_rt_sequences`.
  - Compute postprocess helper: `postprocess_cs_sequences` (patches driver-known values when needed).
  - Execution entrypoint: `genX(CmdExecuteGeneratedCommandsEXT)` with `isPreprocessed` handling.
  - Uses `layout->vk.dgc_info` feature bits (`IES`, `IB`, `VB`, `PC`) to decide generation/dirty behavior.
- Dependencies:
  - Internal kernel framework (`anv_device_get_internal_shader`, `emit_simple_shader_*`).
  - Command layout/state descriptor writers (`anv_dgc_*` helpers, `write_cs_descriptor`).
  - MI control-flow (`mi_builder`, `mi_goto_if`, `MI_BATCH_BUFFER_START`, return-address patching).
- Integration role:
  - Bridges recorded command state into GPU-generated command streams, then jumps into those streams and returns safely.
  - Integrates with existing gfx/compute/rt flush functions before/after generated execution.
- Risks:
  - Return-address write ordering is sensitive; code mitigates with explicit flush/stall points.
  - Sequence-count zero fast-path and conditional render predicate interactions can be fragile.
  - Preprocessed vs non-preprocessed split has multiple branches; easy place for state-sync regressions.
- Study notes:
  - Track the exact lifecycle: preprocess buffer layout (`cmd_addr/data_addr`) -> optional postprocess -> MI jump -> return patch -> dirty-state updates.

