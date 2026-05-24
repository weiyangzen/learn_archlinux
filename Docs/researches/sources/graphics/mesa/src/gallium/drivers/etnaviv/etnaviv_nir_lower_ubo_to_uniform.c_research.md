# Research: sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_nir_lower_ubo_to_uniform.c

Source group: `group-021033-778e3fbb31f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml_tp.c`
- **Purpose:** Builds and emits TP (tensor processor) jobs for ML tensor transforms/activations (transpose, detranspose, reshuffle, pad, ReLU/abs/logistic via PWL LUTs).
- **Important symbols/configuration:** `struct etna_tp_params` (31 packed register words), `set_default_tp_config()`, `create_*_config()` family, split helpers (`split_reshuffle`, `split_pad`, `split_pwl_lut`), LUT builders (`create_relu_lut_bo`, `create_abs_lut_bo`, `create_log_lut_bo`), lowerers (`etna_ml_lower_*`), compiler/emitter (`etna_ml_compile_operation_tp`, `etna_ml_emit_operation_tp`).
- **Dependencies:** ML graph/resource helpers (`etna_ml_get_resource`, `etna_ml_get_offset`, tensor metadata), BO mapping/VA APIs, command emission (`etna_set_state*`), debug flags (`ETNA_DBG_NPU_PARALLEL`), hardware regs in `state.xml.h`.
- **Integration role:** Converts high-level ML ops into hardware TP descriptors and command stream state; bridges graph lowering stage to executable VIP instructions.
- **Risks:** Heavy bitfield packing is ABI/endianness/compiler-layout sensitive; many magic constants and dimension swaps are fragile; multi-core partition logic (`no_flush`, per-core offsets) can mis-address buffers if split math drifts; LUT quantization/scale rounding is subtle.
- **Study notes:** Verify `etna_tp_params` word layout against HW docs/blob traces; trace one op end-to-end (`lower_*` → `create_*_config` → `emit`) with concrete tensor dims; focus on split-offset loops and special padding rules for stride/padding/5x5 weights.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_ml_tp.h`
- **Purpose:** Public interface for TP lowering/compile/emit routines.
- **Important symbols/configuration:** Prototypes for `etna_ml_lower_*`, `etna_ml_compile_operation_tp`, `etna_ml_emit_operation_tp`.
- **Dependencies:** `etnaviv_ml.h` types (`etna_ml_subgraph`, `etna_operation`, `etna_vip_instruction`, pipe tensor/op structs).
- **Integration role:** Contract between ML planning/lowering and TP backend implementation.
- **Risks:** Header-only API drift risk if enum/struct fields evolve without updating callers.
- **Study notes:** Cross-check all declared functions against implementation and call sites in ML pipeline setup.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_nir.c`
- **Purpose:** NIR lowering passes for Etnaviv-specific IO and ALU behavior.
- **Important symbols/configuration:** `etna_lower_io()` (front-face boolean fix, fragment RT R/B swap with vec4 widening), `etna_lower_alu_impl()` (sin/cos source scaling; HALTI-specific transcendental vec2 transform), `color_index_for_location()`.
- **Dependencies:** NIR builder/intrinsic APIs, shader variant key flags (`frag_rb_swap`, `front_ccw`), compiler metadata handling.
- **Integration role:** Normalizes shader IR to match Vivante hardware expectations before backend codegen.
- **Risks:** Store-deref rewrites depend on correct variable/deref type updates; transcendental rewrite assumes scalar defs and specific optimization ordering; fragile if upstream NIR patterns change.
- **Study notes:** Reproduce with test shaders using scalar/vec3 MRT outputs and `frag_rb_swap`; inspect generated NIR around front-face and sin/cos transforms.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_nir.h`
- **Purpose:** Declares Etnaviv NIR transformation entrypoints.
- **Important symbols/configuration:** `etna_lower_io`, `etna_lower_alu`, `etna_nir_lower_texture`, `etna_nir_lower_to_source_mods`, `etna_nir_lower_ubo_to_uniform`.
- **Dependencies:** NIR headers and `etnaviv_compiler.h` types.
- **Integration role:** Shared pass API used by shader compilation pipeline.
- **Risks:** Pass ordering is external; wrong sequencing can silently miscompile.
- **Study notes:** Map this header’s functions to actual compile pipeline order in compiler driver files.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_nir_lower_source_mods.c`
- **Purpose:** Folds `fneg`/`fabs` producer ops into hardware source modifier flags on ALU instructions.
- **Important symbols/configuration:** `nir_lower_to_source_mods_instr()`, helpers `alu_src_consume_abs/negate`, checks for float-only, <=3 sources, non-64-bit.
- **Dependencies:** NIR ALU graph inspection, compiler-side source-mod flag helpers (`set_src_mod_abs`, `toggle_src_mod_neg`, etc.).
- **Integration role:** Reduces extra ALU ops and matches backend encoding model.
- **Risks:** Only applies when parent is immediate ALU source; swizzle remap correctness is critical; source-count limit means incomplete folding for some ops.
- **Study notes:** Validate with nested `fabs(fneg(x))` patterns and multi-source ALU ops to confirm sign/abs composition.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_nir_lower_texture.c`
- **Purpose:** Texture-op legalization/lowering for Vivante constraints, especially offset handling and source packing.
- **Important symbols/configuration:** `lower_txs`, `lower_tex_offset`, `lower_txl_offset`, `lower_txd_offset`, `lower_tg4_offset`, `legalize_txf_lod`, `legalize_txd_derivatives`, `legalize_txd_comparator`, `legalize_src`, `lower_offset_filter`.
- **Dependencies:** NIR tex pass APIs, custom intrinsics (`nir_load_texture_size_etna`, `nir_load_sampler_lod_parameters`), shader key compare settings, core `halti` level.
- **Integration role:** Rewrites unsupported tex source forms into coordinate-adjusted equivalents consumable by backend/hardware.
- **Risks:** LOD quantization math in `lower_tex_offset` is hardware-specific and brittle; array-layer coordinate split/recombine must preserve semantics; multiple passes can interact unexpectedly.
- **Study notes:** Test each tex opcode (`tex`, `txl`, `txd`, `tg4`, `txf`) with offsets, arrays, and shadow comparators; compare against reference outputs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_nir_lower_ubo_to_uniform.c`
- **Purpose:** Reverts constant UBO block-0 loads back to `load_uniform`.
- **Important symbols/configuration:** `is_const_ubo()` filter (intrinsic `load_ubo`, const block+offset, block==0), `lower_ubo_to_uniform()` offset undoing via `(ubo_offset - range_base) >> 4`.
- **Dependencies:** NIR uniform/UBO intrinsics and metadata (`range_base`, `range`).
- **Integration role:** Optimization/compatibility pass for hardware path that prefers uniforms over UBO block 0.
- **Risks:** Assumes prior lowering convention (`nir_lower_uniforms_to_ubo`) and 16-byte unit math; mismatched range metadata would misaddress uniforms.
- **Study notes:** Verify on shaders with mixed constant/dynamic UBO indices; confirm only block 0 constant accesses are transformed.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_perfmon.c`
- **Purpose:** Declares GPU perf query catalog and exposes supported queries/groups to Gallium.
- **Important symbols/configuration:** `group_names[]`, large `query_config[]` table (`name`, `type`, `group`, source domain/signal, optional `multiply_with_8`), setup/lookup APIs (`etna_pm_query_setup`, `etna_pm_query_config`, `etna_pm_get_driver_query_*`).
- **Dependencies:** Perfmon runtime object (`etna_perfmon_*`), dynarray support, screen object.
- **Integration role:** Capability discovery + query metadata source for perf query creation and user-facing query enumeration.
- **Risks:** Table correctness is critical; several SH entries appear to reuse `ETNA_QUERY_SH_RENDERED_VERTICE_COUNTER` type constants for different names/signals (possible copy/paste mapping issue).
- **Study notes:** Audit one-to-one mapping between `query_config[].type` and constants in `etnaviv_perfmon.h`; verify each signal exists on target HW domains.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_perfmon.h`
- **Purpose:** Perf query IDs, group IDs, and config/source structs.
- **Important symbols/configuration:** `ETNA_QUERY_*` ID definitions (base offset from `ETNA_PM_QUERY_BASE`), `etna_perfmon_source`, `etna_perfmon_config`, `etna_pm_cfg_supported()` helper.
- **Dependencies:** `etnaviv_query.h` base constants, Gallium query info types.
- **Integration role:** Shared namespace and metadata structure for perf query implementation.
- **Risks:** Numeric ID stability matters for userspace expectations; mismatches with `query_config` break query dispatch.
- **Study notes:** Keep this header and `etnaviv_perfmon.c` in strict lockstep during edits.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query.c`
- **Purpose:** Core query dispatch layer between Gallium API and etnaviv SW/accelerated query backends.
- **Important symbols/configuration:** Query vfunc routing (`etna_create/destroy/begin/end/get_result`), combined driver query/group enumeration, render condition state (`ctx->cond_*`), active query state resume/suspend.
- **Dependencies:** SW query module, accelerated query module, context/screen structures.
- **Integration role:** Central glue that installs query hooks on `pipe_context`/`pipe_screen`.
- **Risks:** Correct active-query suspend/resume sequencing is required across context state transitions; mixed SW/PM index arithmetic must stay consistent.
- **Study notes:** Trace lifecycle from `create_query` to result retrieval for one SW and one perfmon query.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query.h`
- **Purpose:** Base query abstraction and ID ranges.
- **Important symbols/configuration:** `struct etna_query_funcs`, `struct etna_query`, cast helper, base ranges `ETNA_SW_QUERY_BASE` / `ETNA_PM_QUERY_BASE`.
- **Dependencies:** Gallium `pipe_context` types.
- **Integration role:** Common interface implemented by SW and accelerated query types.
- **Risks:** All providers rely on this ABI; function pointer contract must remain stable.
- **Study notes:** Check all query implementations fully populate `funcs`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query_acc.c`
- **Purpose:** Generic accelerated query framework (BO-backed samples + provider callbacks).
- **Important symbols/configuration:** provider registry (`occlusion_provider`, `perfmon_provider`, `xfb_provider`), BO realloc/zero (`realloc_query_bo`), begin/end active list handling, result path with flush/prep/map.
- **Dependencies:** resource/BO APIs, context active query list, provider-specific callback implementations.
- **Integration role:** Shared runtime for all HW query types.
- **Risks:** Sample count and BO capacity coupling (fixed 4KB); forced flush behavior impacts performance; assumes query is not active during result read.
- **Study notes:** Inspect provider `samples` accounting conventions; verify they align with generic begin/end semantics.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query_acc.h`
- **Purpose:** Interfaces/structs for accelerated query providers.
- **Important symbols/configuration:** `struct etna_acc_sample_provider`, `struct etna_acc_query`, inline `etna_acc_query_suspend/resume` (both increment `samples`).
- **Dependencies:** base query API.
- **Integration role:** Contract for modular query types (occlusion/perfmon/xfb).
- **Risks:** Shared `samples` increment policy is easy to misuse because providers may also increment in callbacks.
- **Study notes:** Audit each provider for double-increment consistency.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query_acc_occlusion.c`
- **Purpose:** Accelerated occlusion query provider.
- **Important symbols/configuration:** supported types (`OCCLUSION_COUNTER/PREDICATE`), sample max (`MAX_OQ_SAMPLES`), register programming (`VIVS_GL_OCCLUSION_QUERY_ADDR/CONTROL`), sum reduction in `occlusion_result`.
- **Dependencies:** command emission, query BO layout (64-bit samples).
- **Integration role:** Supplies visibility query data through shared accelerated query framework.
- **Risks:** Sample overflow capped with BUG; relies on magic disable value; correctness depends on precise sample index increments.
- **Study notes:** Validate begin/end/resume/suspend increments against expected number of 64-bit entries.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query_acc_perfmon.c`
- **Purpose:** Accelerated perf counter provider using PRE/POST snapshots.
- **Important symbols/configuration:** `struct etna_pm_query` (`signal`, `sequence`, `multiply_with_8`), `pm_query()` writes sequence+sample offset, result sums pairwise deltas.
- **Dependencies:** perfmon config lookup/signal lookup, command stream perf packet emission.
- **Integration role:** Converts perfmon hardware signal sampling into Gallium query values.
- **Risks:** Sequence synchronization failure returns `false`; assumes even sample count; 4KB sample budget (`MAX_PERFMON_SAMPLES`) can truncate long-lived queries.
- **Study notes:** Confirm pairwise accumulation logic with nested suspend/resume and active query state toggles.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query_acc_xfb.c`
- **Purpose:** Accelerated transform-feedback query provider (`PIPE_QUERY_PRIMITIVES_EMITTED`).
- **Important symbols/configuration:** hardware feature gate `ETNA_FEATURE_HWTFB`, TFB query registers (`VIVS_TFB_QUERY_*`), simple 64-bit result at offset 0.
- **Dependencies:** TFB-capable hardware, command emission and BO mapping path.
- **Integration role:** Adds HW-assisted primitives-emitted query support via same accelerated query framework.
- **Risks:** Feature-dependent availability; assumes GPU writes final value directly and no accumulation needed.
- **Study notes:** Confirm suspend includes `VIVS_TFB_FLUSH` necessity on all supported GPUs.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query_sw.c`
- **Purpose:** Software query backend for driver-internal counters.
- **Important symbols/configuration:** supported types (`PRIMITIVES_GENERATED`, draw-calls/RS ops/flushes), counter snapshots at begin/end, static query info list.
- **Dependencies:** `ctx->stats` counters.
- **Integration role:** Fallback/basic query coverage independent of HW perf blocks.
- **Risks:** Values only as accurate as stats accounting elsewhere; no async semantics (`wait` ignored).
- **Study notes:** Audit all increments of `ctx->stats.*` to ensure query meaning is stable.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_query_sw.h`
- **Purpose:** SW query IDs and struct definition.
- **Important symbols/configuration:** `ETNA_QUERY_DRAW_CALLS`, `ETNA_QUERY_RS_OPERATIONS`, `ETNA_QUERY_CTX_FLUSHES`, `struct etna_sw_query`.
- **Dependencies:** base query header.
- **Integration role:** Public contract for SW query creation/enumeration.
- **Risks:** ID collisions if base offsets change.
- **Study notes:** Ensure IDs match `list[]` in `etnaviv_query_sw.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_rasterizer.c`
- **Purpose:** Creates compiled rasterizer state object from Gallium rasterizer state.
- **Important symbols/configuration:** `etna_rasterizer_state_create()`, packed regs `PA_CONFIG`, `PA_LINE_WIDTH`, `PA_POINT_SIZE`, `SE_CONFIG`, `PA_SYSTEM_MODE`, `SE_DEPTH_SCALE`, `TFB_CONFIG`, plus flags (`scissor`, `point_size_per_vertex`).
- **Dependencies:** translate helpers (cull/polygon mode), screen feature flags (`WIDE_LINE`), context/screen.
- **Integration role:** Front-end state translation for draw pipeline setup.
- **Risks:** Unsupported differing front/back fill only logs; asserts on `clip_halfz`; fixed `offset_units * 2.0f` behavior is hardware-specific.
- **Study notes:** Compare register encoding with blob and hardware docs for polygon offset and provoking vertex handling.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_rasterizer.h`
- **Purpose:** Rasterizer state struct and create API declaration.
- **Important symbols/configuration:** `struct etna_rasterizer_state` cached register fields + booleans, cast helper.
- **Dependencies:** Gallium context/state headers.
- **Integration role:** Shared state container consumed by draw emission path.
- **Risks:** Struct layout changes require corresponding emitter updates.
- **Study notes:** Locate emission site that reads these cached fields for full pipeline understanding.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_resource.c`
- **Purpose:** Resource lifecycle manager: allocation/layout/modifiers/TS, import/export handles, pending-use tracking, damage regions.
- **Important symbols/configuration:** layout/modifier conversion helpers, render compatibility checks, TS allocation (`etna_screen_resource_alloc_ts`), miptree setup, layout alignment (`etna_layout_multiple`), resource creation variants, modifier selection priority, handle import/export/get_param, pending resource hash, damage merge logic.
- **Dependencies:** screen specs/features, BO/winsys/renderonly APIs, format helpers, tiling/TS helpers, hash table and box utilities.
- **Integration role:** Core memory/object model for textures/render targets/buffers and sharing paths (scanout, dma-buf, modifiers, external TS).
- **Risks:** Many hardware-specific alignment/modifier constraints; TS shared metadata handling is delicate; import validation failures can be subtle; explicit flush/shared-native-order semantics are easy to regress.
- **Study notes:** Build a matrix of layout choice conditions (bind flags, MSAA, format, features); separately trace external TS flow (`resource_from_handle` + `finish_ts_import` + `get_handle`).

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_resource.h`
- **Purpose:** Resource/level data structures and TS metadata/state helpers.
- **Important symbols/configuration:** `struct etna_ts_sw_meta`, `struct etna_resource_level`, TS validity/flush/seqno inline helpers, `enum etna_resource_status`, `struct etna_buffer_resource`, `struct etna_resource`, utility predicates (`sampler_only`, `hw_tileable`, `ext_ts`).
- **Dependencies:** tiling/internal headers, Gallium/resource utility headers.
- **Integration role:** Central shared definitions for resource management and synchronization semantics.
- **Risks:** Inline helpers encode correctness-critical TS state transitions; seqno comparisons rely on signed wrap behavior.
- **Study notes:** Verify every writer path updates `mark_changed` and TS validity/flushed bits consistently.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_rs.c`
- **Purpose:** Resolve engine (RS) operations: clear, blit/resolve, RS state compilation/submission, YUV tiler path.
- **Important symbols/configuration:** `etna_compile_rs_state`, `etna_submit_rs_state`, clear generators (`etna_rs_gen_clear_cmd`, `etna_rs_gen_ts_clear_cmd`), clear entrypoint `etna_clear_rs`, blit path `etna_try_rs_blit` with manual fallback, alignment helpers (`etna_compute_tileoffset`, `etna_align_box_for_rs`), init hook `etna_clear_blit_rs_init`.
- **Dependencies:** command stream emit/coalesce, resource TS/layout state, format translation, screen feature flags, blit/clear context state.
- **Integration role:** Performance-critical copy/clear backend; also handles TS-aware resolves and resource state transitions.
- **Risks:** Strict alignment requirements (misalignment can hang/scribble, explicit `abort()` paths); many cache/TS flush ordering requirements; fallback conditions complex; swap-RB conditional logic sensitive to shared resource state.
- **Study notes:** Trace one TS clear and one TS-backed resolve to understand cache/TS sequencing; test edge cases around MSAA downsample, multi-pipe layouts, and small dimensions.

## FILE: `sources/graphics/mesa/src/gallium/drivers/etnaviv/etnaviv_rs.h`
- **Purpose:** RS state input/output structs and API declarations.
- **Important symbols/configuration:** `struct rs_state` (high-level request), `struct compiled_rs_state` (register-ready state/relocs), APIs `etna_compile_rs_state`, `etna_align_box_for_rs`, `etna_clear_blit_rs_init`.
- **Dependencies:** context types and reloc types.
- **Integration role:** Contract between callers (clear/blit paths) and RS compiler/emitter logic.
- **Risks:** Bitfield flags in `rs_state` must stay aligned with compiler expectations; compiled struct treated opaque but tightly coupled to submit logic.
- **Study notes:** Keep `rs_state` field semantics synchronized with all call sites in `etnaviv_rs.c` and other clear/blit entrypoints.

