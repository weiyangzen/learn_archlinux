# Research: sources/graphics/mesa/src/imagination/vulkan/pvr_arch_job_transfer.c

Source group: `group-021443-1ce7585ed95d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_job_transfer.c`

### Purpose
Imagination Vulkan transfer backend for submit-time blit/copy/fill work. It builds hardware register state, PDS/USC programs, ISP/TSP primitive/control streams, and handles many format/layout/MSAA workarounds for both FastScale (3D copy path) and Fast2D (clip path).

### Important symbols and configuration
- Limits/workaround sizing:
  - `PVR_TRANSFER_MAX_PASSES`, `PVR_TRANSFER_MAX_CLIP_RECTS`, `PVR_TRANSFER_MAX_PREPARES_PER_SUBMIT`, `PVR_TRANSFER_MAX_CUSTOM_RECTS`.
- Core state:
  - `struct pvr_transfer_3d_state` (all per-pass HW/program state).
  - `struct pvr_transfer_custom_mapping`, `pvr_transfer_pass`, `pvr_transfer_wa_source` (alignment/stride/unwind workaround decomposition).
- Format selection logic:
  - `pvr_pbe_src_format_*()` family chooses PBE source format for color/depth/stencil/merge.
- Main execution routes:
  - `pvr_3d_copy_blit_core()` (FastScale setup),
  - `pvr_3d_clip_blit()` / `pvr_isp_ctrl_stream()` (Fast2D setup),
  - `pvr_3d_copy_blit()` (routing + custom-mapping decisions),
  - `pvr_queue_transfer()` + `pvr_arch_transfer_job_submit()` (multi-pass batching + submit).
- Hardware feature switches heavily gate behavior:
  - examples: `simple_internal_parameter_format(_v2)`, `paired_tiles`, `pbe_yuv`, `pbe2_in_xe`, `gpu_multicore_support`, enhancement `42064`, `42307`.

### Dependencies
- Vulkan format/runtime helpers: `vk_format.*`, `vk_sync.h`, `vk_log.h`.
- Imagination driver subsystems:
  - CSB register packing (`pvr_csb.h`, enums/helpers),
  - PDS/USC generation/upload (`pvr_usc.h`, PDS helpers),
  - texture/image state packing (`pvr_tex_state.h`),
  - transfer fragment shader cache (`pvr_transfer_frag_store.h`),
  - winsys submission (`pvr_winsys.h`).
- Utility math/bit ops/hash (`u_math`, `bitscan`, `xxhash`) used for parameter packing/legacy internal format transforms.

### Integration role
- This is the transfer queue “compiler+scheduler”: converts `pvr_transfer_cmd` lists into one or more firmware transfer kicks.
- Integrates with command buffer memory allocators/heaps, shader caches, and winsys submit ops.
- Bridges high-level copy/fill/resolve/DS-merge semantics to low-level ISP/PBE/PDS register streams.

### Risks / sharp edges
- Very high combinatorial complexity (format × mem-layout × MSAA × feature bits × workaround path).
- Custom mapping/unwind/split/clip-rect pass generation is correctness-critical and hard to reason about.
- Many “silent fallback/reroute” branches (FastScale→Fast2D) can be fragile for edge cases.
- Potential maintenance smell: some clamps use `PVR_MAX_WIDTH` for height fields in `pvr_modify_command()` (worth audit).
- Fixed-point/f16 conversion helpers are hand-rolled; rounding/packing edge behavior deserves targeted tests.
- Several code paths assume bounded array sizes via asserts; production safety depends on upstream validation.

### Study notes
- Best reading order:
  1. `pvr_queue_transfer()` / `pvr_3d_copy_blit()` / `pvr_3d_clip_blit()`
  2. `pvr_pbe_setup*`, `pvr_isp_tiles()`, `pvr_isp_ctrl_stream()`
  3. custom mapping pipeline: `pvr_get_custom_mapping()` → `pvr_generate_custom_mapping()` → `pvr_modify_command()`
  4. final submit packing: `pvr_submit_info_stream_init()` / `pvr_submit_transfer()`.
- Track state mutations in `pvr_transfer_3d_state` across passes; many later pack steps depend on earlier computed fields.

---

## `sources/graphics/mesa/src/imagination/vulkan/pvr_arch_mrt.c`

### Purpose
MRT/resource allocation and load-op shader setup for render targets. It allocates USC output-register/tile-buffer backing for MRTs, initializes MRT descriptors, and builds upload artifacts for load-op shaders (USC + PDS).

### Important symbols and configuration
- Allocation model:
  - `pvr_mrt_alloc_mask`, `pvr_mrt_alloc_ctx`.
  - `pvr_mrt_alloc_from_buffer()` first-fit allocator with alignment rules (`pbe2_in_xe` affects 64/128-bit alignment).
- MRT setup:
  - `pvr_arch_init_mrt_desc()`, `pvr_alloc_mrt()`,
  - `pvr_arch_init_usc_mrt_setup()`, `pvr_arch_destroy_mrt_setup()`,
  - `pvr_arch_mrt_setup_partial_init()` (pre-sized setup path).
- Load-op lifecycle:
  - `pvr_mrt_load_op_init()`, `pvr_mrt_load_op_state_create()`,
  - cleanup/destroy helpers,
  - `pvr_arch_mrt_load_ops_setup()` entry point.
- Shader/PDS uploads:
  - `pvr_arch_load_op_shader_generate()`,
  - `pvr_pds_fragment_program_create_and_upload()`,
  - `pvr_arch_pds_unitex_state_program_create_and_upload()`.

### Dependencies
- Driver core: `pvr_device`, `pvr_cmd_buffer`, `pvr_formats`, `pvr_image`, `pvr_pass`.
- Vulkan runtime state/image structs (`vk_graphics_state.h`, `vk_image.h`).
- USC/PDS toolchain + upload helpers (`pco_shader`, `pvr_gpu_upload_*`, PDS generators).
- HW utility limits via `rogue_hw_utils.h`.

### Integration role
- Called during render-pass/dynamic-rendering setup to build usable MRT layout for fragment shaders.
- Ensures tile-buffer capacity before load-op generation.
- Produces per-view load-op executable state for HW rendering initialization when load/clear ops require it.

### Risks / sharp edges
- Allocation is greedy first-fit; suboptimal packing may increase tile-buffer count.
- Error mapping in `pvr_arch_init_usc_mrt_setup()` collapses `pvr_alloc_mrt()` failures to `VK_ERROR_OUT_OF_DEVICE_MEMORY`, losing fidelity.
- `pvr_mrt_add_missing_output_register_write()` mutates setup by appending synthetic RT; callers must tolerate this side effect.
- Typo in API parameter name `num_renger_targets` suggests low-risk but worth cleanup for readability/tooling.

### Study notes
- Start from `pvr_arch_mrt_load_ops_setup()` to see when load-op state is required.
- Then inspect `pvr_arch_init_usc_mrt_setup()` + `pvr_alloc_mrt()` for storage-placement policy.
- Finally trace shader generation path in `pvr_arch_load_op_shader_generate()` to understand USC/PDS artifact ownership and cleanup boundaries.

