# Research: sources/graphics/mesa/src/intel/vulkan/genX_simple_shader.c

Source group: `group-021567-05217ff08aea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/genX_query.c`

- **Purpose:** Implements ANV Vulkan query handling end-to-end: pool creation/destruction, reset, begin/end, timestamp writes, CPU result reads, GPU result copies, and (GFX125+ RT) acceleration-structure property query writes.
- **Important symbols/config:**
  - Slot/address helpers: `query_slot`, `anv_query_address`, `khr_perf_query_*_offset/address`.
  - Availability writes: `emit_query_mi_flush_availability`, `emit_query_mi_availability`, `emit_query_pc_availability`, `emit_query_eop_availability`.
  - Public entrypoints: `Create/DestroyQueryPool`, `GetQueryPoolResults`, `CmdResetQueryPool`, `ResetQueryPool`, `CmdBegin/EndQueryIndexedEXT`, `CmdWriteTimestamp2`, `CmdCopyQueryPoolResults*`, `CmdWriteAccelerationStructuresPropertiesKHR`.
  - Query-type layout decisions in `CreateQueryPool`; `ANV_PIPELINE_STATISTICS_MASK`; many `GFX_VERx10` feature branches.
- **Dependencies:** `anv_private.h`, `genX_mi_builder.h`, `anv_internal_kernels.h`, intel perf (`intel_perf*`), tracepoints, Vulkan util helpers, RT BVH headers under `ANV_SUPPORT_RT`.
- **Integration role:** Core bridge between Vulkan query API semantics and Intel HW commands (`PIPE_CONTROL`, `MI_*`, internal copy shaders). Shares state with command-buffer flush tracking (`state.queries.*`, pending pipe bits) and perf-query pass orchestration.
- **Risks/hotspots:**
  - Synchronization/order correctness across MI vs PIPE_CONTROL paths and across engine classes.
  - Timeout path (`wait_for_available`) can escalate to device loss.
  - `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR` GPU-copy path is explicitly unimplemented (`UNREACHABLE`).
  - KHR perf self-modifying command relocation flow (`self_mod_locations`) is complex and fragile.
- **Study notes:** Start from per-query memory layout rules in `CreateQueryPool`, then trace begin/end write locations and how `GetQueryPoolResults` interprets each query type.

## `sources/graphics/mesa/src/intel/vulkan/genX_shader.c`

- **Purpose:** Emits generation-specific GPU command packets for shader stages (graphics, compute, mesh/task, RT group handles) and computes command footprint sizing.
- **Important symbols/config:**
  - Stage emitters: `emit_vs/hs/ds/gs/ps/cs_shader`, plus `emit_task_shader`, `emit_mesh_shader` (GFX125+).
  - Streamout and vertex input setup: `emit_3dstate_streamout`, `emit_ves_vf_instancing`, `batch_emit_vertex_input`.
  - Dispatch/descriptor helpers: `write_cs_descriptor`, `shader_emit`, `init_instructions`, `write_rt_shader_group`, `shader_cmd_size`.
  - Prefetch/scratch/protection controls: `get_surface_count`, `get_sampler_count`, `device_needs_protected`, scratch buffer/scratch space paths.
- **Dependencies:** `anv_private.h`, `anv_shader.h`, `genX_pack`/`genX_rt_pack`, `intel_compute_slm`, NIR XFB metadata.
- **Integration role:** Central packet-construction layer connecting compiled shader metadata (`brw_*_prog_data`) to runtime command buffers and DGC/RT descriptor outputs.
- **Risks/hotspots:**
  - Heavy per-generation branching and workaround logic (`Wa_*`) increases regression risk.
  - Streamout declaration/hole generation is easy to mis-handle for missing varyings.
  - Protected/unprotected dual command variants must stay structurally consistent.
- **Study notes:** Read by stage in `shader_emit`, then inspect how each stage consumes `prog_data` fields (dispatch mode, URB read lengths, SLM, barriers, scratch).

## `sources/graphics/mesa/src/intel/vulkan/genX_simple_shader.c`

- **Purpose:** Provides a lightweight internal dispatch framework for simple fragment/compute shaders used by driver internal operations.
- **Important symbols/config:**
  - Setup paths: `emit_simpler_shader_init_fragment`, `emit_simpler_shader_init_compute`, wrapped by `emit_simple_shader_init`.
  - Push-state helpers: `simple_shader_alloc_push`, `simple_shader_push_state_address`.
  - Dispatch/end: `emit_simple_shader_dispatch`, `emit_simple_shader_end`.
  - Uses generation split: GFX125+ `COMPUTE_WALKER` vs legacy `MEDIA_VFE_STATE` + `GPGPU_WALKER`.
- **Dependencies:** `anv_private.h`, genxml pack macros, `intel_compute_slm`, `intel_genX_state_brw`.
- **Integration role:** Reused by internal kernels (not full user pipeline setup), including query-copy shader path in `genX_query.c`.
- **Risks/hotspots:**
  - Fragment path intentionally uses non-obvious VF/VE setup hack; brittle if assumptions change.
  - Many HW workarounds/preemption/cache controls are required for correctness.
  - Push constant/state pool alignment differs by stage and generation.
- **Study notes:** Compare fragment vs compute init paths first; then follow `emit_simple_shader_dispatch` to see how thread dimensions/push data are encoded.

## `sources/graphics/mesa/src/intel/vulkan/meson.build`

- **Purpose:** Build orchestration for Intel ANV Vulkan driver, including generated entrypoints, per-hardware static libs, shared ICD, and tests.
- **Important symbols/config:**
  - Codegen targets: `anv_entrypoints`, `intel_icd`, `intel_devenv_icd`.
  - Per-GFX static libraries (`foreach _gfx_ver : ['90','110','120','125','200','300','350']`) compiling `genX_*` sources including query/shader/simple_shader.
  - Feature flags: `with_intel_vk_rt` toggles `ANV_SUPPORT_RT` and BVH subdir assets.
  - Final artifacts: `libanv_common` + `libvulkan_intel`; optional symbol check and test binaries.
- **Dependencies:** Broad Mesa/Vulkan/Intel internal deps (`genxml`, `nir`, `intel_perf`, `blorp`, platform-specific X11/Wayland/Android deps, etc.).
- **Integration role:** Defines how architecture-specific code is instantiated and linked into the runtime ICD and tests.
- **Risks/hotspots:**
  - Version list/`-DGFX_VERx10` drift can silently break support matrix.
  - Conditional deps/features (RT, Android, platform WSI) can alter object composition significantly.
- **Study notes:** Track `anv_per_hw_ver_files` and `foreach _gfx_ver` to understand why `genX_*.c` is template-style and compiled multiple times.

## `sources/graphics/mesa/src/intel/vulkan/vp9_tables.h`

- **Purpose:** Static VP9 lookup/probability data and context struct definitions used by Intel Vulkan video code paths.
- **Important symbols/config:**
  - Quant tables: `vp9_dc_qlookup[3][256]`, `vp9_ac_qlookup[3][256]`.
  - VP9 model constants/macros (`TX_SIZE_CONTEXTS`, `PARTITION_CONTEXTS`, `COEFF_PROB_SIZE`, offsets, etc.).
  - Context structs: `tx_probs`, `tx_counts`, `nmv_component`, `nmv_context`, `vp9_frame_context`.
  - Default probability models: `default_*` arrays and `default_nmv_context`.
- **Dependencies:** Header-only data; comments indicate provenance from ffmpeg and intel-vaapi-driver.
- **Integration role:** Canonical probability/quant initialization source for VP9 codec state programming.
- **Risks/hotspots:**
  - Layout-sensitive structs with `dummy*` padding and hardcoded offsets are fragile.
  - Many defaults are `static` (not `const`), so accidental mutation is possible.
- **Study notes:** Validate macro sizes against struct fields and any code that memcpy/serializes `vp9_frame_context`; provenance comments are useful for cross-checking values.

