# Research: sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_remap_color_attachment.c

Source group: `group-020784-063ec5d8bc08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_ray_queries.c`
- **Purpose:** Lowers NIR ray-query intrinsics (`rq_*`) into explicit per-query state (struct vars) plus traversal calls, then canonicalizes vars back to SSA.
- **Important symbols/config:**  
  - `MAX_SCRATCH_STACK_ENTRY_COUNT` (76) and dynamic choice between scratch vs LDS/shared stack.  
  - `radv_get_intersection_type()`, `radv_get_ray_query_type()` define lowered state layout.  
  - `lower_rq_initialize/load/proceed/terminate/*intersection*` implement query semantics.  
  - `radv_use_bvh_stack_rtn()` + `radv_build_bvh_stack_rtn_addr()` path for HW stack return ops.
- **Dependencies/integration:** Uses `radv_nir_rt_common` traversal builders (`radv_build_ray_traversal*`) and instance/matrix loaders; wired as a shader pass over globals/locals and all ray-query intrinsics.
- **Risks:** Stack mode selection affects occupancy/LDS pressure; dominance-based `ignore_cull_mask` optimization relies on metadata correctness; `break_flag` emulation differs from direct `break` path; null-AS handling is defensive but easy to regress.
- **Study notes:** Track lifetime of `trav_*` fields and how candidate/closest transitions mirror Vulkan ray query rules.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_view_index.c`
- **Purpose:** Rewrites `load_view_index` to `load_layer_id` for FS multiview via layered rendering.
- **Important symbols/config:** Single intrinsic callback `pass()`.
- **Dependencies/integration:** Standard `nir_shader_intrinsics_pass`.
- **Risks:** Valid only where `gl_Layer` carries view selection (FS multiview path).
- **Study notes:** Small but critical semantic bridge for multiview FS inputs.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_vs_inputs.c`
- **Purpose:** Lowers vertex `load_input` to hardware buffer/prolog argument loads, format-aware unpack/swizzle/defaulting; includes const-fold optimization for known OOB components.
- **Important symbols/config:**  
  - `lower_load_vs_input_from_prolog()` for dynamic-input prolog path.  
  - `lower_load_vs_input()` main VRAM fetch path with typed/untyped load choice.  
  - Format helpers (`adjust_format`, `format_needs_swizzle`, `adjust_vertex_fetch_alpha`, `oob_input_load_value`).  
  - `radv_nir_optimize_vs_inputs_to_const()`.
- **Dependencies/integration:** Requires graphics state key (`vi.*`), shader args (`vertex_buffers` descriptors), AC format tables.
- **Risks:** Alignment handling is safety-critical (typed loads can hang on bad alignment); 64-bit slot/high-half logic is subtle; stride/range-check splitting can regress if format assumptions change.
- **Study notes:** Follow `desc_index` computation and why loads are split to satisfy backend offset/index constraints.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_opt_fs_builtins.c`
- **Purpose:** Constant-folds selected FS builtins (`front_face`, `front_face_fsign`, `sample_id`) from fixed pipeline state.
- **Important symbols/config:** `vgt_outprim_type`, `gfx->rs.cull_mode`, dynamic-vs-static rasterization-samples checks.
- **Dependencies/integration:** Runs as NIR intrinsics pass with graphics state key.
- **Risks:** Must not fold when state is dynamic or topology/cull combination is not decisive.
- **Study notes:** Good example of pipeline-state-driven builtin simplification.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_opt_tid_function.c`
- **Purpose:** Detects values that are functions of thread/subgroup invocation ID and rewrites shuffles/boolean expressions to cheaper subgroup ops.
- **Important symbols/config:**  
  - FOTID tracking via `instr->pass_flags`.  
  - Recursive evaluator `constant_fold_scalar()` (bounded by `FOTID_MAX_RECURSION_DEPTH`).  
  - Shuffle optimizers: bitwise-mask, rotate, `dpp16_shift`, xor/masked-swizzle paths.
- **Dependencies/integration:** Uses subgroup size/options struct (`radv_nir_opt_tid_function_options`) and NIR const-op evaluator.
- **Risks:** Explicit HW mapping assumption (`local_invocation_index` layout) is non-portable; wrong options for subgroup/ballot shape can miscompile.
- **Study notes:** Read together with target-specific subgroup lowering to understand legality gates.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_remap_color_attachment.c`
- **Purpose:** Remaps FS color output locations to attachment indices and drops writes to unused attachments.
- **Important symbols/config:** Builds `color_remap[MAX_RTS]` from `gfx_state->ps.epilog.color_map`.
- **Dependencies/integration:** NIR store-output rewrite pass during PS pipeline lowering.
- **Risks:** Must preserve special outputs (`FRAG_RESULT_DUAL_SRC_BLEND` not remapped/removed).
- **Study notes:** This pass is a compact bridge between shader output locations and render-pass/epilog mapping.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_common.c`
- **Purpose:** Core RT traversal/building utilities shared by query and RT-stage lowering: node/address transforms, matrix/instance loads, software intersection fallbacks, and traversal loops (legacy + GFX12/BVH8).
- **Important symbols/config:**  
  - `radv_use_bvh_stack_rtn`, `radv_build_bvh_stack_rtn_addr`.  
  - `radv_build_ray_traversal()` and `radv_build_ray_traversal_gfx12()`.  
  - `create_bvh_descriptor()`, `hit_is_opaque()`, triangle/AABB case handlers.  
  - Software box/triangle intersection implementations for fallback.
- **Dependencies/integration:** Heavy coupling to BVH node layouts (`bvh.h`, `radv_device.h`) and compiler key flags (`bvh8`, `emulate_rt`, gfx level).
- **Risks:** Many architecture-dependent encodings/bitfields; stack overflow/backtracking paths are complex; small mistakes in cull/opaque logic or instance transforms can cause correctness bugs.
- **Study notes:** Start with traversal loop control-flow and stack semantics, then map where callbacks feed higher-level passes.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_common.h`
- **Purpose:** Public RT-common interface: traversal args/vars/callback contracts and helper declarations.
- **Important symbols/config:** `radv_ray_traversal_vars`, `radv_ray_traversal_args`, `radv_ray_flags`, `RADV_BVH_NO_INSTANCE_ROOT`.
- **Dependencies/integration:** Shared ABI contract across ray-query and RT-stage lowering files.
- **Risks:** Struct/API changes here ripple broadly; callback expectations are strict.
- **Study notes:** Treat as the control-plane schema for traversal lowering.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_common.c`
- **Purpose:** Shared RT stage-lowering helpers: SBT entry loads, shader inlining dispatch scaffolding, storage lowering, parameter helpers, and RT prolog generation.
- **Important symbols/config:**  
  - `radv_nir_load_sbt_entry()`.  
  - `radv_visit_inlined_shaders()` + `INLINED_SHADER_BSEARCH_THRESHOLD`.  
  - `radv_nir_lower_rt_storage()` for hit attrib/payload lowering.  
  - `radv_build_rt_prolog()` with launch-ID swizzle logic.
- **Dependencies/integration:** Depends on pipeline group metadata, shader args, and RT function-param conventions.
- **Risks:** Prolog swizzle logic assumes specific launch/workgroup mapping; storage lowering must match ABI expectations across stages.
- **Study notes:** The prolog’s Z-order-like launch-id swizzle is key for RT coherence/perf.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_common.h`
- **Purpose:** Shared RT-stage declarations/constants for both CPS and function-call lowering paths.
- **Important symbols/config:** `MAX_STACK_ENTRY_COUNT`, `RADV_RT_SWITCH_NULL_CHECK_THRESHOLD`, SBT enums, traversal/result structs, helper APIs.
- **Dependencies/integration:** Central header tying pipeline/lowering modules together.
- **Risks:** Constant changes alter codegen/perf behavior globally.
- **Study notes:** Use as index to understand layering between prolog, traversal, and stage ABIs.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_cps.c`
- **Purpose:** Lowers RT shaders to continuation-passing style (CPS) ABI: rewrites RT intrinsics, manages scratch stack/return addresses, and emits indirect continuation calls.
- **Important symbols/config:**  
  - `radv_lower_rt_instruction()` handles `trace_ray`, callable, execute miss/chit, loads, scratch rebasing.  
  - `init_cps_function()` defines CPS param layout.  
  - `radv_nir_lower_rt_abi_cps()` orchestrates full conversion and tail-call emission.
- **Dependencies/integration:** Consumes RT common loaders/matrix helpers, stage-function param conventions, ACO call attributes.
- **Risks:** Stack pointer/size accounting is correctness-critical; CPS arg order must match runtime ABI exactly; null shader handling depends on pipeline flags.
- **Study notes:** Compare with function-based path to see how CPS changes control transfer and payload transport.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_cps.h`
- **Purpose:** Public CPS RT-lowering API declarations.
- **Important symbols/config:** `radv_gather_unused_args`, `radv_nir_lower_rt_abi_cps`, `radv_nir_lower_rt_io_cps`.
- **Dependencies/integration:** Entry points used by pipeline compilation flow.
- **Risks:** Mostly interface stability risk.
- **Study notes:** Minimal header; implementation details live in `.c`.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_functions.c`
- **Purpose:** Function-call-based RT ABI lowering (non-CPS path): defines per-stage param schemas, lowers RT intrinsics to indirect calls, and lowers payload/hit-attribute I/O.
- **Important symbols/config:**  
  - `radv_nir_init_rt_function_params()` and traversal-specific param init.  
  - `lower_rt_instruction()` rewrites trace/callable/chit/miss/loads.  
  - `radv_nir_lower_rt_io_functions()` handles aliased payload var model.  
  - `radv_nir_lower_rt_abi_functions()` end-to-end lowering + cleanup.
- **Dependencies/integration:** Integrates SBT helpers, RT-common geometry helpers, pipeline flags (descriptor heap, no-null shaders), and NIR call-data lowering.
- **Risks:** Payload aliasing model is subtle; wrong deref cloning/copy strategy can corrupt payload semantics; parameter index mapping per stage must stay synchronized.
- **Study notes:** Follow `create_rt_variables()` stage-dependent param-index mapping first; most behavior branches from that table.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_rt_stage_functions.h`
- **Purpose:** Public declarations for function-based RT lowering path.
- **Important symbols/config:** Entrypoint discovery, param init, ABI lowering, RT I/O lowering APIs.
- **Dependencies/integration:** Used by higher-level RT pipeline compilation orchestration.
- **Risks:** Interface drift against implementation.
- **Study notes:** Keep aligned with CPS header to compare both lowering strategies quickly.

