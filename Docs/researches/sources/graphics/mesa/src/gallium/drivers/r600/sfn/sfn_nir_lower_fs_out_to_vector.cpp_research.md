# Research: sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_fs_out_to_vector.cpp

Source group: `group-021114-adffd59d39ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_64bit.cpp`
- **Purpose:** NIR lowering suite for r600 to handle 64-bit values where hardware/backend constraints require splitting, repacking, or limiting vector width.
- **Important symbols/config:** `LowerLoad64Uniform`, `LowerSplit64op`, `LowerSplit64BitVar`, `Lower64BitToVec2`, `StoreMerger`; exported passes: `r600_split_64bit_uniforms_and_ubo`, `r600_split_64bit_alu_and_phi`, `r600_nir_split_64bit_io`, `r600_nir_64_to_vec2`, `r600_merge_vec2_stores`.
- **Dependencies:** NIR core (`nir_builder`, intrinsics, ALU ops), GLSL type helpers, `NirLowerInstruction` wrapper from `sfn_nir.h`.
- **Integration role:** Early/mid lowering bridge between generic NIR 64-bit semantics and later r600 SFN backend assumptions (mostly 32-bit/vec2-friendly paths and <=2 component 64-bit ops).
- **Risks:** Several suspicious spots worth audit: PHI filter compares `num_components == 64` (likely meant bit size), PHI lowering uses `nir_unpack_32_2x16_split_x` twice, `split_store_output` rewrites a local `nir_src` copy instead of intrinsic sources, unreachable `m_old_stores.push_back` after `return`.
- **Study notes:** Understand this file in three layers: IO/vector splitting, ALU op emulation, and late store merge cleanup; verify with NIR validation after each pass.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_alu.cpp`
- **Purpose:** Targeted ALU lowering for unsupported/quirky ops on r600.
- **Important symbols/config:** `Lower2x16` (`pack/unpack_half_2x16`), `LowerSinCos` (normalized trig lowering varies by `amd_gfx_level`), `FixKcacheIndirectRead` (expands indirect `load_ubo` to conditional direct loads for UBO IDs >=14).
- **Dependencies:** `sfn_nir_lower_alu.h`, `sfn_nir.h`, NIR ALU/intrinsic builders.
- **Integration role:** Pre-backend cleanup pass for known hardware behaviors (math normalization and constant-cache access constraints).
- **Risks:** `FixKcacheIndirectRead` can generate long `bcsel` chains when many UBOs are present, potentially inflating instruction count/pressure.
- **Study notes:** Compare behavior on R600 vs later classes for trig path; kcache workaround is gated by `num_ubos > 14`.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_alu.h`
- **Purpose:** Public pass declarations for ALU-related lowering.
- **Important symbols/config:** `r600_nir_lower_pack_unpack_2x16`, `r600_nir_lower_trigen`, `r600_nir_fix_kcache_indirect_access`.
- **Dependencies:** `amd_family.h`, `nir.h`.
- **Integration role:** Hook points used by pipeline pass orchestration.
- **Risks:** None in header; correctness depends on call ordering in pass pipeline.
- **Study notes:** Keep this aligned with implementation file exports.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_fs_out_to_vector.cpp`
- **Purpose:** Vectorizes fragment shader output stores by merging compatible scalar/small-vector `store_deref` operations into wider vector writes.
- **Important symbols/config:** Base framework `NirLowerIOToVector`; FS specialization `NirLowerFSOutToVector`; state maps `m_vars[16][4]`, per-block intrinsic multiset ordering by type/location.
- **Dependencies:** NIR builder/deref, GLSL type introspection, utility bit ops.
- **Integration role:** Reduces IO instruction count and aligns output writes with backend expectations for packed color outputs.
- **Risks:** Potential indexing bug in `vec_instr_stack_pop` (`loc2` derived from `var` not `var2`), and careful handling needed for mixed component widths/swizzles.
- **Study notes:** Algorithm is dominance-walk + reverse rewrite; inspect `create_new_io_var` and `create_combined_vector` for packing semantics.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_fs_out_to_vector.h`
- **Purpose:** Declaration for FS output vectorization pass.
- **Important symbols/config:** `r600_lower_fs_out_to_vector`.
- **Dependencies:** `nir.h`.
- **Integration role:** Enables pass inclusion from broader NIR lowering pipeline.
- **Risks:** None in header.
- **Study notes:** Stage-specific (fragment output) by design.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_tess_io.cpp`
- **Purpose:** Rewrites tessellation/vertex-stage tess IO intrinsics to r600 LDS addressing and adds tess-factor emission support.
- **Important symbols/config:** `r600_lower_tess_io_filter`, address builders (`r600_tcs_base_address`, `emil_lsd_in_addr`, `emil_lsd_out_addr`), `replace_load_instr`, `emit_store_lds`, `r600_append_tcs_TF_emission`.
- **Dependencies:** NIR builders/intrinsics, varying-slot enums, r600-specific LDS intrinsics.
- **Integration role:** Core translation from logical tess IO to hardware LDS memory layout and TF export protocol.
- **Risks:** Complex stage/primitive-specific addressing math; static locals inside lowering impl may be fragile if assumptions about traversal/lifetime change.
- **Study notes:** Verify per-primitive outer/inner tess-factor component math (`LINES/TRIANGLES/QUADS`) and write-mask slicing logic.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_tex.cpp`
- **Purpose:** Texture-operation workaround and lowering passes for r600 sampler quirks.
- **Important symbols/config:** `r600_nir_lower_int_tg4` (integer Gather4 coord shift), `r600_nir_lower_txl_txf_array_or_cube` (convert shadow txl/txb on arrays/cubes to txd), `r600_nir_lower_cube_to_2darray`.
- **Dependencies:** NIR tex builder helpers (`nir_get_texture_size`, `nir_cube_amd`), tex source manipulation APIs.
- **Integration role:** Normalizes texture ops to forms backend/hardware executes correctly.
- **Risks:** Coordinate math and gradient synthesis are precision-sensitive; cube-to-2D array lowering must preserve derivatives and array slice behavior.
- **Study notes:** The TG4 shift rationale is explicitly documented; test integer samplers and cube-array shadow cases.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_lower_tex.h`
- **Purpose:** Declarations for texture lowering passes.
- **Important symbols/config:** `r600_nir_lower_int_tg4`, `r600_nir_lower_txl_txf_array_or_cube`, `r600_nir_lower_cube_to_2darray`.
- **Dependencies:** forward `nir_shader`.
- **Integration role:** Pass registration/use interface.
- **Risks:** Header guard end comment `LALA_H` is inconsistent (cosmetic).
- **Study notes:** Keep declarations synchronized with cpp exports.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_nir_vectorize_vs_inputs.c`
- **Purpose:** Vectorizes VS generic input `load_deref` ops by merging split components into wider loads.
- **Important symbols/config:** rewrite predicates (`r600_variable_can_rewrite`, `r600_instr_can_rewrite`), hash/set stack grouping (`r600_vec_instr_set_*`), variable remap table `updated_vars[16][4]`.
- **Dependencies:** NIR + Mesa set/dynarray utilities + xxhash.
- **Integration role:** Lowers IO overhead and aligns attribute loads with vector-friendly backend handling.
- **Risks:** `r600_vectorize_io_impl` computes progress but returns `false` (likely bug); pass could silently report no progress despite rewrites.
- **Study notes:** Similar design to FS output vectorizer but C-style and VS-input specific; compare for possible dedup/refactor.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_optimizer.cpp`
- **Purpose:** Backend IR optimization pipeline (copy-prop, DCE, peephole, source-vector simplification).
- **Important symbols/config:** top-level `optimize`, visitors `DCEVisitor`, `CopyPropFwdVisitor`, `CopyPropBackVisitor`, `SimplifySourceVecVisitor`, helper predicate/const replacement logic.
- **Dependencies:** SFN IR instruction classes, `sfn_peephole`, value/register model, debug logging.
- **Integration role:** Main cleanup stage before scheduling/RA to reduce instruction count and register pressure.
- **Risks:** Several transformations depend on precise parent/use tracking and pin semantics; mistakes can break SSA/register correctness across blocks.
- **Study notes:** Run with `SfnLog::opt` to trace fixed-point behavior; forward and backward copy-prop are intentionally separate passes.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_optimizer.h`
- **Purpose:** Optimizer API declarations.
- **Important symbols/config:** `dead_code_elimination`, forward/backward copy propagation, `simplify_source_vectors`, `optimize`.
- **Dependencies:** `sfn_shader.h`.
- **Integration role:** Entry points for backend compilation pipeline.
- **Risks:** None in header.
- **Study notes:** `optimize` orchestrates these primitives in looped sequence.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_peephole.cpp`
- **Purpose:** Local algebraic/canonicalizing rewrites and predicate fusion on SFN ALU IR.
- **Important symbols/config:** `PeepholeVisitor` (mov/add/mul/muladd simplifications, source mod folding, omod folding, clamp fusion), `ReplacePredicate` with `pred_from_op` mapping.
- **Dependencies:** SFN ALU/group IR and opcode metadata (`alu_ops`).
- **Integration role:** Late micro-optimization to expose simpler forms for scheduler/RA and reduce redundant mov/predicate chains.
- **Risks:** Predicate fusion is correctness-sensitive around non-SSA and block adjacency; source pin/channel constraints can block or mis-handle rewrites if violated.
- **Study notes:** Good file for hardware-specific idiom knowledge (omod legality and kill/predicate behavior).

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_peephole.h`
- **Purpose:** Declares `peephole(Shader&)`.
- **Important symbols/config:** single pass interface.
- **Dependencies:** `sfn_shader.h`.
- **Integration role:** Used by optimizer pipeline.
- **Risks:** None in header.
- **Study notes:** Minimal API surface.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_ra.cpp`
- **Purpose:** Graph-coloring-style register allocation over computed live ranges, including grouped vec channels and clause-local allocations.
- **Important symbols/config:** `Interference`/`ComponentInterference`, grouped allocation (`pin_group`/`pin_chgr`), scalar clause-local allocation (`g_clause_local_start/end`), final color assignment/reset pinning.
- **Dependencies:** `LiveRangeMap`, register pin semantics, debug logging.
- **Integration role:** Converts virtual register indices to physical register selections under interference and hardware constraints.
- **Risks:** Allocation failure path returns `false`; group priority heuristics and pinned/register-array handling are complex and easy to regress.
- **Study notes:** Read together with live range construction code (`sfn_valuefactory` side) to understand `m_color`, `m_start/end`, and `m_alu_clause_local`.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_ra.h`
- **Purpose:** RA entry declaration.
- **Important symbols/config:** `register_allocation(LiveRangeMap&)`.
- **Dependencies:** `sfn_valuefactory.h`.
- **Integration role:** Called after scheduling/liveness prep.
- **Risks:** Header guard name `INTERFERENCE_H` is generic (possible collision risk in larger codebases).
- **Study notes:** Single exported API.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_scheduler.cpp`
- **Purpose:** Instruction scheduler that packs SFN IR into hardware-friendly CF blocks and ALU groups with slot/type constraints.
- **Important symbols/config:** `CollectInstructions`, `BlockScheduler`, scheduling domains (`alu/tex/fetch/free/gds/waitack`), ALU group assembly, kcache reservation checks, LDS/address hazards, PV/PS forwarding, ALU block splitting (`<=128 slots` rule).
- **Dependencies:** SFN IR hierarchy, chip family/class constants, block/group abstractions, value factory.
- **Integration role:** Central backend phase mapping optimized IR to executable block/group order respecting r600 execution model.
- **Risks:** Very stateful (pending idx loads, LDS group state, array hazard tracking, predicate/kill constraints); unscheduled-instruction assertions show fragile edge-case surface.
- **Study notes:** Focus on `collect_ready*`, `schedule_alu*`, `maybe_split_alu_block`, and array read/write hazard visitors for correctness/perf tuning.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_scheduler.h`
- **Purpose:** Scheduler entry declaration.
- **Important symbols/config:** `Shader* schedule(Shader *original)`.
- **Dependencies:** `sfn_shader.h`.
- **Integration role:** Called after optimization and before/around RA depending on pipeline.
- **Risks:** In-place scheduling (`original` reused) means callers must respect mutation semantics.
- **Study notes:** API intentionally narrow.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_shader.cpp`
- **Purpose:** Core shader translation layer from NIR to SFN backend IR; manages IO metadata, instruction emission, control flow conversion, intrinsic lowering dispatch, and final shader-info export.
- **Important symbols/config:** `Shader` class lifecycle (`translate_from_nir`, `process`, `scan_shader`, `process_cf_node`, `emit_instruction`), IO models (`ShaderInput/Output`), intrinsic handlers (`process_intrinsic`, scratch/LDS/UBO/global/reg ops), instruction dependency chaining via `InstructionChain`.
- **Dependencies:** NIR APIs, r600 shader structs, all SFN instruction classes, value factory/live range setup, stage-specific shader subclasses.
- **Integration role:** Front door of backend codegen; produces the IR consumed by optimizer/scheduler/RA and emits final metadata for driver runtime.
- **Risks:** Large responsibility surface with many stage/hardware special cases; ordering constraints in `InstructionChain` and memory/barrier handling are critical for correctness.
- **Study notes:** Best read in phases: scan+metadata, CF translation, intrinsic lowering, dependency chaining, and final info emission; use logging flags (`SfnLog`) for trace-driven understanding.

