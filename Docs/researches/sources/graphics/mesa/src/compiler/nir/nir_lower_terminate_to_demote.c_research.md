# Research: sources/graphics/mesa/src/compiler/nir/nir_lower_terminate_to_demote.c

Source group: `group-020865-2e3e1d638756`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_shader_calls.c`
- **Purpose:** Lowers ray-tracing shader-call intrinsics (`trace_ray`, `execute_callable`, etc.) into split execution: one primary shader plus per-call resume shaders, with live SSA preservation across calls.
- **Key symbols/config:** `spill_ssa_defs_and_lower_shader_calls`, `lower_resume`, `flatten_resume_if_ladder`, `duplicate_loop_bodies`, `nir_lower_stack_to_scratch`; controlled by `nir_lower_shader_calls_options` (`stack_alignment`, remat callback, vectorizer callback, localized loads, address format).
- **Core mechanics:** Computes liveness at each call, classifies rematerializable defs (`can_remat_*`), spills/fills others via `load_stack`/`store_stack`, rewrites SSA with `nir_phi_builder`, replaces call intrinsics with `nir_rt_trace_ray`/`nir_rt_execute_callable` + `nir_rt_resume`, clones N resume shaders, and prunes non-selected resumes with `halt`.
- **Dependencies:** Uses NIR CFG/SSA utilities, `nir_phi_builder`, sparse bitsets, hash tables, scratch intrinsics, and multiple post-passes (`nir_opt_*`, vectorization, stack-to-scratch lowering).
- **Integration role:** Central RT control-flow lowering pass; bridges high-level callable/trace intrinsics to backend-consumable resume model and scratch stack protocol.
- **Risks/study notes:** Very sensitive to metadata validity, dominance, and call index bookkeeping; loop duplication + if-ladder flattening is complex and easy to break with CF edge cases; remat-chain cap (16) is heuristic; assumes `report_ray_intersection` is inlined earlier.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_single_sampled.c`
- **Purpose:** Assumes fragment shader is effectively single-sampled and rewrites sample/centroid-dependent operations accordingly.
- **Key symbols/config:** `nir_lower_single_sampled`, `lower_single_sampled_instr`, `nir_lower_single_sampled_options` (`lower_sample_mask_in`).
- **Core mechanics:** Replaces sample ID/position with constants, sample/centroid interpolation with pixel equivalents, optionally lowers `sample_mask_in` via helper invocation, and clears/sets relevant `system_values_read` bits.
- **Dependencies:** NIR intrinsic pass infrastructure and shader info bitsets.
- **Integration role:** Simplification pass for single-sample render paths, reducing sample-rate hardware requirements.
- **Risks/study notes:** Must align with helper-invocation lowering strategy to avoid lowering loops (`sample_mask_in` <-> helper); only valid for fragment stage.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_ssbo.c`
- **Purpose:** Lowers SSBO intrinsics to global memory operations using backend-provided SSBO base addresses.
- **Key symbols/config:** `nir_lower_ssbo`, `calc_address`, `nir_lower_ssbo_options` (`native_offset`, `native_loads`).
- **Core mechanics:** Translates `load/store/atomic/atomic_swap_ssbo` to `load/store/atomic_global`; computes address from `load_ssbo_address` + IO offset handling.
- **Dependencies:** NIR memory intrinsics, explicit I/O offset helpers.
- **Integration role:** Normalizes SSBO access into generic global memory path for backends lacking native SSBO ops.
- **Risks/study notes:** Expects robust bounds checks to be done earlier (`nir_lower_robust_access`); address math correctness depends on `native_offset` contract.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_subgroups.c`
- **Purpose:** Comprehensive subgroup lowering framework, converting subgroup intrinsics to target-supported forms.
- **Key symbols/config:** `nir_lower_subgroups`, `lower_subgroups_instr`, many helpers (`lower_to_shuffle`, `lower_scan_reduce`, ballot/mask builders); driven by `nir_lower_subgroups_options` feature flags and callbacks.
- **Core mechanics:** Handles votes, ballot conversions, mask loads, shuffle variants, quad ops, reduce/scan (full and partial masks), 64-bit splitting, scalarization, backend-specific paths (AMD swizzle/mbcnt, Intel shuffle, IR3 conditional read).
- **Dependencies:** Heavy use of NIR subgroup/ballot intrinsics, ALU builders, vector/bit ops; relies on option policy from driver.
- **Integration role:** Primary portability layer between SPIR-V/GL subgroup semantics and diverse hardware subgroup capabilities.
- **Risks/study notes:** High semantic complexity for partial subgroups and cluster sizes; ballot width/component assumptions are critical; many mutually interacting option flags can create subtle behavior shifts.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_system_values.c`
- **Purpose:** Lowers generic/system-value deref loads into explicit NIR system-value intrinsics and derived expressions.
- **Key symbols/config:** `nir_lower_system_values`, `nir_lower_compute_system_values`, `lower_system_value_instr`, `lower_compute_system_value_instr`, `nir_build_lowered_load_helper_invocation`.
- **Core mechanics:** Rewrites many stage/system-value cases (vertex/base IDs, barycentrics, helper invocation, workgroup/global IDs/sizes, subgroup masks), handles matrix/array sysvals, compute-specific ID/index transforms, and optional quad-derivative local-ID shuffling.
- **Dependencies:** NIR deref/intrinsic builders, shader option flags, workgroup metadata, pointer-set to avoid repeated re-lowering.
- **Integration role:** Early normalization layer so downstream passes/backends consume uniform intrinsic forms instead of high-level sysval derefs.
- **Risks/study notes:** Compute ID/index algebra is correctness-critical; bit-size sanitization and base-ID addition rules must match API semantics; one-time lowering guards prevent recursive rewrites.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_sysvals_to_varyings.c`
- **Purpose:** Converts selected built-in system-value inputs into shader input varyings for backends that prefer varying-based ingestion.
- **Key symbols/config:** `nir_lower_sysvals_to_varyings`, `nir_lower_sysvals_to_varyings_options`, `lower_sysvals_intrin`.
- **Core mechanics:** Re-modes matching system-value vars to `nir_var_shader_in` with `VARYING_SLOT_*`, fixes deref modes, and rewrites corresponding load intrinsics to `nir_load_var`.
- **Dependencies:** NIR variable lookup/creation by location and intrinsic rewrite pass.
- **Integration role:** Adapter pass typically run soon after SPIR-V import when backend interface expectations differ.
- **Risks/study notes:** Must preserve interpolation semantics (integer FS inputs forced flat); only covers enumerated sysvals.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_task_shader.c`
- **Purpose:** Common task-shader lowering for mesh/task pipelines, including NV `TASK_COUNT` handling and payload/shared-memory bridging.
- **Key symbols/config:** `nir_lower_task_shader`, `nir_lower_nv_task_count`, `lower_task_intrin`, `requires_payload_in_shared`; options include payload-to-shared toggles and payload header offset.
- **Core mechanics:** Lowers NV task count output through shared memory then emits `launch_mesh_workgroups`; enforces launch as terminating (deletes trailing code, inserts return); optionally rewrites `task_payload_*` ops to shared and copies shared payload back before launch.
- **Dependencies:** NIR shared/task-payload intrinsics, barriers, control-flow cleanup passes (`nir_lower_returns`, dead CF/DCE loop).
- **Integration role:** Standardizes task shader behavior so backends can rely on explicit launch semantics and simpler payload support.
- **Risks/study notes:** Synchronization/barrier placement is critical; payload copy logic assumes workgroup-uniform launch path and active invocations; shared-size accounting must stay aligned.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_terminate_to_demote.c`
- **Purpose:** Re-expresses `terminate` semantics as `demote + halt` so control-flow analysis can treat termination as explicit jump behavior.
- **Key symbols/config:** `nir_lower_terminate_to_demote`, recursive `nir_lower_terminate_cf_list`.
- **Core mechanics:** For `terminate`, deletes following dead CF in scope, mutates to demote, inserts halt; for `terminate_if`, emits explicit `if` containing demote+halt and removes intrinsic.
- **Dependencies:** NIR CF extraction/deletion and jump insertion.
- **Integration role:** Semantics-preserving canonicalization for backends that implement demote/halt but not terminate directly.
- **Risks/study notes:** Must traverse/modify nested CF safely; dead-CF extraction boundaries are correctness-sensitive.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_tess_coord_z.c`
- **Purpose:** Reconstructs full `tess_coord` from `tess_coord_xy` for targets that only provide XY directly.
- **Key symbols/config:** `nir_lower_tess_coord_z`, `lower_tess_coord_z`; `triangles` boolean controls Z computation.
- **Core mechanics:** Replaces `load_tess_coord` with `(x,y,1-x-y)` for triangles or `(x,y,0)` otherwise.
- **Dependencies:** Basic NIR intrinsic rewrite utilities.
- **Integration role:** Small semantic completion pass for tessellation coordinate handling.
- **Risks/study notes:** Assumes triangle barycentric identity when enabled; should align with primitive mode.

### `sources/graphics/mesa/src/compiler/nir/nir_lower_tex.c`
- **Purpose:** Large configurable texture-op lowering pass covering projection, offsets, RECT/1D handling, LOD/gradient rewrites, format/packing/swizzle adjustments, YUV conversion, and backend-specific texture transformations.
- **Key symbols/config:** `nir_lower_tex`, `nir_lower_tex_options`; major helpers include `project_src`, `lower_offset`, `lower_gradient*`, `saturate_src`, `convert_yuv_to_rgb`, `lower_tg4_offsets`, `optimize_txd`, `lower_sampler_lod_bias`.
- **Core mechanics:** Iterates tex instructions and conditionally rewrites opcode/sources/results per option bitmasks and callbacks; may inject extra texture queries/samples, convert implicit to explicit LOD, replace MSAA txf with fragment-fetch paths, and perform result post-processing.
- **Dependencies:** NIR tex builders/query helpers, format-conversion helpers, YCbCr utilities, shader compiler options (`has_texture_scaling`, derivative behavior).
- **Integration role:** Primary texture normalization and target-emulation layer before backend codegen.
- **Risks/study notes:** Very high interaction surface between options; ordering matters (e.g., projection before saturation, tg4 offset expansion timing); YUV conversion depends on correct per-texture format/range/colorimetry masks; derivative/LOD rewrites must preserve stage legality.

