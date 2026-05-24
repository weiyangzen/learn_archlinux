# Research: sources/graphics/mesa/src/imagination/vulkan/pvr_arch_query_compute.c

Source group: `group-021444-b17dcfe21ca0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_pass.c`

- **Purpose**
  - Implements architecture-specific Vulkan render pass lifecycle: `CreateRenderPass2`, `DestroyRenderPass`, `GetRenderAreaGranularity`.
  - Builds internal subpass/attachment structures, computes dependency flush behavior, creates HW renderpass setup, and generates load-op shader state (including multiview handling).

- **Important symbols/configuration**
  - Load-op path: `pvr_subpass_load_op_init`, `pvr_render_load_op_init`, `pvr_render_pass_load_ops_setup`.
  - Multiview correction: `pvr_per_view_attachment_first_use_info_*`, `pvr_render_load_op_multiview_load_should_be_clear()`.
  - Flush/userpass logic: `pvr_is_subpass_initops_flush_needed()`, `pvr_init_subpass_isp_userpass()`.
  - HW constraints: `PVR_SPM_LOAD_IN_BUFFERS_COUNT(dev_info)`, feature gates like `gs_rta_support`, `eight_output_registers`.

- **Dependencies**
  - Vulkan helpers (`vk_alloc`, `vk_render_pass`, `vk_format`, `vk_util`), PVR HW setup (`pvr_arch_create_renderpass_hwsetup`, `pvr_hw_pass`), PDS/USC load-op shader generation (`pvr_arch_load_op_shader_generate`), tile-buffer capacity management.

- **Integration role**
  - Produces render pass metadata consumed by graphics pipeline creation and command submission.
  - Attaches per-hw-render and per-subpass load-op programs for render initialization/clears/loads and multiview correctness.

- **Risks**
  - Complex cleanup ownership across nested setup loops; failures rely on strict partial-destroy ordering.
  - Heavy use of attachment indices and masks; mismatch bugs can silently corrupt load/clear behavior.
  - Multiview first-use workaround indicates underlying HW-setup mismatch; future refactors may regress clear-vs-load semantics.

- **Study notes**
  - Read this with `pvr_hw_pass` and `pvr_arch_load_op_shader_generate`.
  - Trace one case end-to-end: MSAA + input attachments + multiview to validate `flush_on_dep`, `isp_userpass`, and corrected init ops.


### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_pipeline.c`

- **Purpose**
  - Core pipeline implementation for compute and graphics: shader compilation (SPIR-V -> NIR -> PCO), shader resource layout allocation, USC/PDS program generation/upload, and pipeline executable introspection APIs.

- **Important symbols/configuration**
  - Pipeline lifecycle: `pvr_pipeline_init/finish`, `CreateComputePipelines`, `CreateGraphicsPipelines`, `DestroyPipeline`.
  - Shader data flow: `pvr_early_init_shader_data`, `pvr_preprocess_shader_data`, `pvr_postprocess_shader_data`.
  - PDS generation paths:
    - Vertex attribute DMA programs: `pvr_pds_vertex_attrib_programs_create_and_upload`.
    - Descriptor upload programs: `pvr_pds_descriptor_program_create_and_upload`.
    - Fragment coefficient/kick programs: `pvr_pds_coeff_program_create_and_upload`, `pvr_pds_fragment_program_create`.
    - Compute PDS program: `pvr_pds_compute_program_create_and_upload`.
  - Resource allocation/layout helpers: `pvr_alloc_*_sysvals`, `pvr_alloc_*_varyings`, `pvr_setup_descriptors`.
  - Dynamic rendering fallback MRT setup when no render pass is provided.

- **Dependencies**
  - NIR/PCO compiler stack, Vulkan runtime helpers (`vk_graphics_state`, `vk_pipeline_layout`, `vk_pipeline_cache`), PVR USC/PDS upload APIs, descriptor layout internals, render pass HW setup metadata.
  - YCbCr lowering via immutable samplers (`nir_pvr_lower_ycbcr_tex`, `lookup_ycbcr_conversion`).

- **Integration role**
  - Central bridge between Vulkan pipeline objects and hardware programs/state blobs used by command buffer emission.
  - Encodes stage-local metadata (register ranges, descriptors, tile buffers, blend constants) later patched/bound at draw/dispatch time.

- **Risks**
  - Many stage-conditional paths and TODO/FIXME markers (spill/scratch, blend/sample-location details, passthrough behavior) imply partial feature maturity.
  - Numerous manual allocations/reallocations for const maps and staging buffers increase OOM/cleanup complexity.
  - Assertions on stage support and format/output mappings can become fragility points if new shader stages/features are added.

- **Study notes**
  - Follow one graphics compile path with and without `renderPass` (dynamic rendering) to understand MRT/resource mapping differences.
  - Cross-reference descriptor and vertex DMA const-map entries with command buffer patching code to understand runtime binding.


### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_query_compute.c`

- **Purpose**
  - Implements query operations via internal compute dispatches (availability write, copy results, reset pool) using precompiled USC kernels plus generated PDS primary/secondary programs.

- **Important symbols/configuration**
  - Program creation/destruction: `pvr_create_compute_query_precomp_program`, `pvr_destroy_compute_query_program`, device-level create/destroy entry points.
  - PDS secondary program for constants upload: `pvr_create_compute_secondary_prog`.
  - Runtime data patching: `pvr_write_compute_query_pds_data_section`.
  - Dispatch assembly: `pvr_arch_add_query_program`, `pvr_write_private_compute_dispatch`.
  - Query-type constants: `_PVR_QUERY_*_DATA_COUNT` and per-type const-buffer field indexing.

- **Dependencies**
  - Precompiled USC library (`pco_usclib_common`), PDS generator APIs, command buffer memory alloc/upload helpers, query pool and buffer objects, compute submission helpers.

- **Integration role**
  - Converts high-level query commands into internal query sub-commands executed on a dedicated query compute context.
  - Used by command recording/submission path to keep query operations GPU-side and synchronized with graphics/compute stages.

- **Risks**
  - Manual const-buffer packing of 64-bit addresses and flags is error-prone.
  - Secondary PDS data-section writer handles a constrained entry-type set; unsupported map entries are `UNREACHABLE`.
  - TODOs on multicore support and dedup with descriptor mapping suggest maintainability/perf gaps.

- **Study notes**
  - Compare query pipeline setup here with general compute pipeline setup to identify reusable abstractions.
  - Validate synchronization expectations with `pvr_arch_queue.c` query barriers/events.


### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_queue.c`

- **Purpose**
  - Implements queue creation/destruction and submit-time scheduling/synchronization across graphics, compute, transfer, query, and event sub-commands.

- **Important symbols/configuration**
  - Queue init/teardown: `pvr_queue_init`, `pvr_arch_queues_create/destroy`, per-context creation (`gfx`, `compute`, `query`, `transfer`).
  - Main submit hook: `pvr_driver_queue_submit`.
  - Sub-command processors: `pvr_process_graphics_cmd*`, `pvr_process_compute_cmd`, `pvr_process_transfer_cmds`, `pvr_process_query_cmd`, `pvr_process_event_cmd*`.
  - Sync tracking arrays: `next_job_wait_sync[]`, `last_job_signal_sync[]`.
  - Barrier/event implementation via `null_job_submit` sync chaining.

- **Dependencies**
  - Winsys sync objects and null-job submission ops, per-job submit backends (`pvr_arch_*_job_submit`), command buffer sub-command structures, Vulkan queue/sync abstractions.

- **Integration role**
  - Runtime orchestrator: maps recorded sub-commands into job submissions with correct inter-stage ordering and external wait/signal semaphore behavior.
  - Handles multiview/split-render submits and suspend/resume state propagation for dynamic rendering/query state continuity.

- **Risks**
  - Synchronization is intricate; incorrect stage-mask mapping or sync lifecycle can deadlock or violate Vulkan ordering.
  - `pvr_clear_last_submits_syncs()` enforces full waits each submit cycle; correctness-first but potential throughput cost.
  - Several FIXME/TODO items (e.g., shadow load/store, query pool switch barrier) indicate known semantic/perf gaps.

- **Study notes**
  - Trace one submit with mixed graphics+transfer+query+events to verify how `next_job_wait_sync` and `last_job_signal_sync` evolve.
  - Cross-check stage bit mappings (`pvr_stage_mask_src/dst`) against Vulkan stage semantics.


### `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_sampler.c`

- **Purpose**
  - Implements Vulkan sampler creation/destruction and hardware descriptor encoding for Rogue texture sampler state, including gather variant and border color table integration.

- **Important symbols/configuration**
  - Entry points: `CreateSampler`, `DestroySampler`.
  - Enum mappings: `pvr_sampler_get_hw_filter_from_vk`, `pvr_sampler_get_hw_addr_mode_from_vk`.
  - Quirk handling: `PVR_HAS_QUIRK(..., 51025)` adjusts min/mag filter behavior and LOD biasing for nearest mipmap mode.
  - Descriptor packing via `pvr_csb_pack` into `TEXSTATE_SAMPLER_WORD0/1`.
  - YCbCr path clears overlapping fields due to plane-address reuse in descriptor layout.

- **Dependencies**
  - Border color table management, device info/quirk flags, sampler object helpers, HW bitfield pack/unpack utilities.

- **Integration role**
  - Produces immutable sampler descriptor words consumed by descriptor set binding and shader sampling paths.
  - Encodes compare op metadata and separate gather descriptor variant used by texture gather operations.

- **Risks**
  - Hardware quirk compensation is subtle; mistakes can produce incorrect LOD/filtering edge behavior.
  - YCbCr plane-address overlap rules are brittle; relies on later descriptor write path correctness.
  - Quantization/clamping to fixed-point fields may differ from ideal Vulkan float behavior at boundaries.

- **Study notes**
  - Validate packed fields against Rogue spec for edge cases: unnormalized coords, anisotropy thresholds, clamp-to-border + ycbcr.
  - Pair with descriptor set write code to confirm YUV plane address patching contract.

