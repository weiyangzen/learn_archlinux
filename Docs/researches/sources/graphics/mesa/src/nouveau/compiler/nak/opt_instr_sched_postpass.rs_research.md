# Research: sources/graphics/mesa/src/nouveau/compiler/nak/opt_instr_sched_postpass.rs

Source group: `group-021659-e7a75111d345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/ir_proc.rs`
- **Purpose:** Proc-macro derives for IR ergonomics (`SrcsAsSlice`, `DstsAsSlice`, `DisplayOp`, `FromVariants`).
- **Important symbols/config:** `#[proc_macro_derive(...)]`, enum-specialized dispatch generation, fallback `derive_as_slice(...)` for non-enums, `src_type`/`dst_type` attributes.
- **Dependencies:** `syn`, `quote`, `proc_macro2`, local `compiler_proc::{as_slice, from_variants}`.
- **Integration role:** Reduces boilerplate across IR op/data types; keeps trait impls uniform.
- **Risks:** Assumes enum variants are tuple-like single payloads (`#ident::#case(x)`); non-matching variant shapes will fail macro expansion.
- **Study notes:** Compare generated impls with actual IR enums to confirm variant form assumptions.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/legalize.rs`
- **Purpose:** Instruction/source legalization pass enforcing backend constraints before RA/lowering.
- **Important symbols/config:** `LegalizeBuildHelpers` (copy/align/convert helpers), `LegalizeBuilder` (`ConstTracker`-aware `copy_to`), `legalize_instr(...)`, `Shader::legalize()`.
- **Dependencies:** `ir`, `liveness` (`BlockLiveness`, `SimpleLiveness`), `ConstTracker`, debug annotation flags.
- **Integration role:** Normalizes source files, predicate uniformity, immediates/modifiers, vector handling, barrier constraints; invokes `sm.legalize_op(...)`.
- **Risks:** Many `panic!`/`assert!` paths assume SSA-form and valid source kinds; pass ordering bugs can hard-fail.
- **Study notes:** Trace constraints around uniform control flow (`block_uniform`, `pinned`) and vector component dedup copies.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/lib.rs`
- **Purpose:** Crate module index for the NAK compiler pipeline.
- **Important symbols/config:** Declares all core passes (`legalize`, `opt_*`, schedulers, lowering, RA support, SM-specific backends).
- **Dependencies:** Internal modules only; test modules behind `#[cfg(test)]`.
- **Integration role:** Defines compilation surface and pass availability.
- **Risks:** Module ordering itself is benign, but adding/removing modules affects pass linkage and test coverage.
- **Study notes:** Use as pipeline map for navigating where each transformation lives.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/liveness.rs`
- **Purpose:** Liveness infrastructure: classic live-in/out plus next-use analysis.
- **Important symbols/config:** `LiveSet`, `BlockLiveness`, `Liveness`, `SimpleLiveness`, `NextUseLiveness`, `insert_instr_top_down`, `calc_max_live`, `interferes`.
- **Dependencies:** `compiler::bitset`, `compiler::dataflow::BackwardDataflow`, IR SSA abstractions.
- **Integration role:** Feeds scheduling, register pressure estimation, interference queries, legalization decisions.
- **Risks:** Correctness depends on SSA consistency and precise `last_use`/cross-block propagation; subtle off-by-one IP logic is critical.
- **Study notes:** Contrast `SimpleBlockLiveness::is_live_after_ip` with `NextUseBlockLiveness` semantics for spill heuristics.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/lower_copy_swap.rs`
- **Purpose:** Lowers virtual `OpCopy`, `OpSwap`, `OpR2UR` into concrete hardware ops post-RA.
- **Important symbols/config:** `LowerCopySwap::{lower_copy, lower_r2ur, lower_swap}`, SLM spill area tracking (`slm_start/slm_size`), SM-version branches.
- **Dependencies:** IR op set, debug annotation API.
- **Integration role:** Finalizes move/swap semantics across register files (GPR/UGPR/Pred/Bar/Mem).
- **Risks:** Strict assumptions (“Should be run after RA”), many illegal combinations panic; wrong SLM accounting can corrupt local-memory traffic.
- **Study notes:** Validate Mem/Bar copy paths and predicate swap implementations (`PLOP3` vs XOR trick).

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/lower_par_copies.rs`
- **Purpose:** Converts parallel copy sets (`OpParCopy`) into safe sequential copies/swaps.
- **Important symbols/config:** `CopyGraph`, `copy_needs_tmp`, `cycle_use_swap`, `lower_par_copy`.
- **Dependencies:** IR builders, `FxHashMap`.
- **Integration role:** Resolves copy DAGs/cycles for RA output while respecting file-specific temp requirements.
- **Risks:** Cycle handling is delicate for `Mem`/`Bar`; temporary availability (`pc.tmp`) is mandatory in certain cases.
- **Study notes:** The in-code cycle proof is key; test edge cases with duplicated sources and mixed register files.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/nvdisasm_tests.rs`
- **Purpose:** Golden-string integration tests against NVIDIA `nvdisasm` output.
- **Important symbols/config:** `run_nvdisasm`, `DisasmCheck`, `sm_list()` (CUDA version-gated SM set), many opcode-focused tests.
- **Dependencies:** External `nvdisasm` binary, shader encode path, command execution, temp files.
- **Integration role:** Validates encoder/disassembler textual agreement across architectures/features.
- **Risks:** Environment-sensitive (tool availability/version parsing); brittle to disassembler formatting/version churn.
- **Study notes:** `sm_list` gate (`cuda_12`/`cuda_13`) is a maintenance hotspot when new toolkit versions arrive.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_bar_prop.rs`
- **Purpose:** Propagates barrier-register values through SSA/phi to reduce unnecessary conversions.
- **Important symbols/config:** `PhiMap`, `BarPropPass`, recursive `phi_can_be_bar_recur` / `add_phi_recur`, `map_bar`.
- **Dependencies:** IR phi ops, `BitSet`, SSA allocator.
- **Integration role:** Rewrites bar-typed sources/dests and inserts compatibility `OpBMov` when GPR consumers remain.
- **Risks:** Recursive phi reasoning with cycles is subtle; incorrect classification can mis-type phi networks.
- **Study notes:** Follow the two-bitsets (`phi_is_bar`, `phi_is_not_bar`) to understand convergence and pruning.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_copy_prop.rs`
- **Purpose:** Aggressive copy propagation with type/modifier/CBuf legality awareness.
- **Important symbols/config:** `CopyPropEntry` variants (`Copy`, `Prmt`, `ConvBoolToInt`), `CBufRule`, `prop_to_*` family, `try_add_instr`.
- **Dependencies:** IR semantics, SM constraints (`sm>=100` CBuf rules), many opcode-specific patterns.
- **Integration role:** Canonicalizes sources, folds trivial ops, reduces move chains before later lowering/scheduling.
- **Risks:** Complex legality checks (FTZ, swizzles, modifiers, F64 split/merge) make regression risk high.
- **Study notes:** Focus on `prop_to_scalar_src` and `prop_to_f64_src`; they encode most nontrivial correctness rules.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_crs.rs`
- **Purpose:** Removes dead control-reconvergence setup (`SSy/PBk/PCnt`) not referenced by terminators.
- **Important symbols/config:** `live_targets` scan; map pass deleting unused target-defining ops.
- **Dependencies:** IR control-flow ops, `FxHashSet`.
- **Integration role:** Cheap CFG cleanup reducing unnecessary reconvergence instructions.
- **Risks:** Assumes target liveness is fully represented by final block instructions; unusual CFG patterns could be missed.
- **Study notes:** Pair with branch/jump-thread passes to see cumulative control-flow simplification.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_dce.rs`
- **Purpose:** Dead code elimination across SSA, phi, and parallel copy structures.
- **Important symbols/config:** `DeadCodePass` fixed-point (`new_live` loop), `live_ssa`, `live_phi`, `is_instr_live`, selective pruning in `map_instr`.
- **Dependencies:** IR `can_eliminate`, `BitSet`, debug annotation mode.
- **Integration role:** Core cleanup pass after propagation/rewrites; can drop dead phi entries and dead par-copy lanes.
- **Risks:** Predicate handling and phi liveness coupling are easy to get wrong; relies on accurate `can_eliminate`.
- **Study notes:** Distinguish “instruction dead” vs “instruction partially live” handling for `Phi*`/`ParCopy`.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_instr_sched_common.rs`
- **Purpose:** Shared scheduling utilities for pre/post-pass schedulers.
- **Important symbols/config:** Generic `graph` module, `SideEffect` classification, latency estimators, priority structs (`ReadyInstr`, `FutureReadyInstr`), `calc_statistics`.
- **Dependencies:** IR op taxonomy, CFG loop depth, SM latency hooks.
- **Integration role:** Supplies dependency modeling and heuristics primitives used by both schedulers.
- **Risks:** `side_effect_type`/`estimate_variable_latency` must stay aligned with new ops; unknown ops panic.
- **Study notes:** This file is the contract layer between architecture modeling and schedule algorithms.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_instr_sched_postpass.rs`
- **Purpose:** Post-RA local instruction scheduling emphasizing latency-weighted depth.
- **Important symbols/config:** `generate_dep_graph` over physical registers (`RegTracker`), side-effect serialization, `generate_order`, weighted cycle accounting.
- **Dependencies:** `opt_instr_sched_common`, `RegRefIterable`, SM RAW/WAR/WAW latency APIs.
- **Integration role:** Reorders finalized instructions to improve static cycle estimate after register assignment.
- **Risks:** Dependency graph mistakes can violate hazards; barrier/memory serialization is conservative but safety-critical.
- **Study notes:** Compare scoring (depth-driven) versus prepass pressure-aware scheduler.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_instr_sched_prepass.rs`
- **Purpose:** Pre-RA scheduling balancing occupancy, spill avoidance, and ILP.
- **Important symbols/config:** occupancy-cliff math, `ScheduleType`/thresholds, `NetLive` model, `GenerateOrder`, three-pass block-unit scheduling flow.
- **Dependencies:** `SimpleLiveness`, shared scheduler utilities, SM reg limits/latencies, stage-specific GPR caps.
- **Integration role:** Shapes instruction order before RA to reduce peak pressure and preserve occupancy.
- **Risks:** Heuristic complexity is high; incorrect pressure accounting can over-prune schedules or miss better orders.
- **Study notes:** Key insight is multi-register-file spill-cost modeling (`SPILL_FILES`) and fallback schedule-type ladder.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_jump_thread.rs`
- **Purpose:** Simple jump threading and fall-through cleanup.
- **Important symbols/config:** `replacements` map from trivial/empty blocks, `rewrite_cfg`, `opt_fall_through`.
- **Dependencies:** CFG builder, branch/exit ops.
- **Integration role:** Removes redundant hops and can expose cleaner control flow for later passes.
- **Risks:** Assumptions about trivial blocks and reverse traversal rely on loop/forward-edge reasoning.
- **Study notes:** Note explicit warning: may introduce critical edges, so placement before/after RA matters.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_lop.rs`
- **Purpose:** Boolean logic optimization and propagation for `Lop3`/`PLop3`.
- **Important symbols/config:** `LopPass` with `use_counts`, `ssa_lop` cache, `dedup_srcs`, recursive propagation into sources.
- **Dependencies:** Logic LUT semantics, SSA use counting, source canonicalization helpers.
- **Integration role:** Collapses boolean dataflow, removes unused sources, pushes constants, fuses nested logic.
- **Risks:** LUT remapping correctness is delicate; reuse heuristic (`srcs_used` vs use count) trades aggressiveness for safety.
- **Study notes:** Track `src_as_bool` and source slot reuse strategy; this is where most simplification power comes from.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_out.rs`
- **Purpose:** Geometry-stage micro-opt combining adjacent `Out Emit` + `Out Cut` into `EmitThenCut`.
- **Important symbols/config:** `try_combine_outs`, stage guard (`Geometry` only), optional debug annotations.
- **Dependencies:** IR `Out` op semantics and shader stage info.
- **Integration role:** Reduces instruction count in geometry output sequences.
- **Risks:** Strict matching on handle/stream/type; any subtle mismatch skips optimization (safe but potentially missed opportunities).
- **Study notes:** Very localized pass; good candidate for additional combine patterns if needed.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_prmt.rs`
- **Purpose:** Optimizes nested permute (`Prmt`) patterns, including immediate-byte folding.
- **Important symbols/config:** `PrmtSrcs`, `PrmtEntry`, `try_opt_prmt_src`, `try_opt_prmt4`, `ssa_prmt` memoization.
- **Dependencies:** `PrmtSel`/`PrmtSelByte` semantics, source imm extraction.
- **Integration role:** Shrinks cascaded permutes and canonicalizes source layout for downstream passes.
- **Risks:** Byte-lane/sign-bit handling (`msb`) is easy to mis-handle; source budget limited to two inputs.
- **Study notes:** `try_opt_prmt4` is the general combiner; it is worth validating with exhaustive byte-lane tests.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/opt_uniform_instrs.rs`
- **Purpose:** Decides when uniform ops should remain uniform or be lowered to warp-domain, and propagates `R2UR` mappings.
- **Important symbols/config:** `should_lower_to_warp`, `propagate_r2ur`, special-case uniform branch lowering on SM80+.
- **Dependencies:** SM capability queries (`op_can_be_uniform`), IR predicate/source mutation, DCE cleanup.
- **Integration role:** Controls uniform/warp boundary to balance legality and source uniformity pressure.
- **Risks:** Heuristic (`>=2` non-uniform sources) may be architecture-sensitive; incorrect propagation could mis-handle bindless-like SSA uses if generalized.
- **Study notes:** After propagation, pass triggers DCE only when mappings were consumed, minimizing extra work.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/qmd.rs`
- **Purpose:** Builds hardware QMD (queue meta data) blobs for multiple NVIDIA compute class generations.
- **Important symbols/config:** `QMD` trait, macro-generated setters (`qmd_impl_*`), version structs (`Qmd0_6`..`Qmd5_0`), exported C ABI (`nak_fill_qmd`, size/layout queries).
- **Dependencies:** `nvidia_headers`, `nak_bindings`, `compiler::bindings`, `bitview`, device/shader metadata structs.
- **Integration role:** Final bridge from compiled shader metadata to launch descriptor bitfields per architecture.
- **Risks:** Bitfield/layout correctness is critical; wrong shifts/field aliases can break kernel launch. Many `assert!/panic!` are hard-fail safety checks.
- **Study notes:** Architecture selection by `dev.cls_compute` and per-version renamed fields are key maintenance points.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/reg_tracker.rs`
- **Purpose:** Register state tracking utilities (dense and sparse) for dependency/hazard analyses.
- **Important symbols/config:** `RegTracker<T>` fixed arrays by file, `SparseRegTracker<T>`, `RegRefIterable` trait helpers over instr pred/src/dst regs.
- **Dependencies:** IR register model (`RegRef`, `RegFile`), `FxHashMap`.
- **Integration role:** Used by post-RA scheduling and other passes requiring per-register read/write tracking.
- **Risks:** Hard-coded file capacities (e.g., 255 GPR, 80 UGPR) must match architectural assumptions; `Mem` paths panic intentionally.
- **Study notes:** `RegRefIterable` abstraction is the key reuse point; both dense/sparse implementations plug into same traversal logic.

