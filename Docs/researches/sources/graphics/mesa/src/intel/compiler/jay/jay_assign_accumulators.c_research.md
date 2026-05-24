# Research: sources/graphics/mesa/src/intel/compiler/jay/jay_assign_accumulators.c

Source group: `group-021514-0ccf6e4d88e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/jay/.clang-format`
- **Purpose:** Local formatting policy for Jay sources, inheriting parent style but tightening register/bitfield-heavy C formatting.
- **Important config:** `ColumnLimit: 80`, aligned bitfields/macros/operands, `BreakStringLiterals: false`, `BinPackParameters: OnePerLine`, `SpaceBeforeParens: ControlStatementsExceptControlMacros`.
- **Dependencies:** `clang-format` version supporting newer keys (`AlignConsecutiveBitFields`, `BreakBinaryOperations`, etc.).
- **Integration role:** Keeps low-level compiler code readable and diff-stable across contributors.
- **Risks:** Version drift in `clang-format` can cause inconsistent output or ignored keys.
- **Study notes:** Compare with parent `.clang-format` to see what Jay explicitly overrides.

### `sources/graphics/mesa/src/intel/compiler/jay/README.md`
- **Purpose:** Minimal project status + contributor policy statement.
- **Important content:** Jay is an Xe2 compiler experiment, WIP, not benchmark-ready; explicit “human-authored patches only” policy.
- **Dependencies:** None technical; policy links to external discussion.
- **Integration role:** Sets social/maintenance constraints before technical onboarding.
- **Risks:** Tooling/automation workflows may conflict with strict authorship expectations.
- **Study notes:** Treat as governance context for contribution process, not architecture docs.

### `sources/graphics/mesa/src/intel/compiler/jay/jay.h`
- **Purpose:** Public entry API for Jay compilation.
- **Important symbols:** `struct jay_shader_bin` (`kernel`, `size`, `stats`), `jay_compile(...)`.
- **Dependencies:** Intel compiler metadata (`brw_compiler.h`), NIR, shader stats types.
- **Integration role:** Boundary between Mesa pipeline and Jay backend.
- **Risks:** ABI coupling to `union brw_any_prog_data/key`; ownership/lifetime of returned bin must be respected.
- **Study notes:** Start here for call graph entry, then jump to `jay_compile` in `jay_from_nir.c`.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_assign_accumulators.c`
- **Purpose:** Post-RA optimization that promotes short-lived GPR values to accumulator registers.
- **Important symbols/config:** `JAY_MAX_ACCUMS=4`; `postra_liveness`; `can_access_accum`; candidate scoring by live-range length; `ra[ip]` assignment map.
- **Dependencies:** Jay IR/opcodes/helpers, Mesa bitset/worklist/dynarray utilities.
- **Integration role:** Runs after register allocation and before final predication/scoreboard lowering to reduce latency and improve code density.
- **Risks:** Conservative/partial hardware legality checks (many TODO restrictions), block-local greedy decisions, implicit accumulator clobber modeling (`MUL_32`) is delicate.
- **Study notes:** Key invariant is “only rewrite when no overlap in `in_use` bit ranges”; verify with post-pass validation and perf regressions around predication/mixed strides.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_assign_flags.c`
- **Purpose:** Block-local flag register allocation with canonical GPR/UGPR boolean form across block boundaries.
- **Important symbols:** `canonicalize_flag`, `assign_flag`, `rewrite_sel_with_zero`, `rewrite_sel_to_csel`, `assign_block`, `copyprop`.
- **Dependencies:** Builder helpers, Jay IR/opcodes, bitsets.
- **Integration role:** Bridges SSA FLAG/UFLAG values from instruction selection into hardware-usable flags while preserving GPR canonical copies.
- **Risks:** Complex rewrite interactions (predication, ballots, CMP/cmod recovery), block-local simplification may add extra moves/CMPs and depend on later DCE/copyprop.
- **Study notes:** Read with boolean lowering (`jay_nir_algebraic.py`) since canonical 0/~0 form is a core contract.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_builder.h`
- **Purpose:** Core IR builder API (cursoring, instruction allocation/cloning, source vector manipulation, helper constructors).
- **Important symbols:** `jay_cursor`, `jay_builder_insert`, `jay_alloc_def`, `jay_collect`, `_jay_CMP`, `_jay_SEND`, predication helpers.
- **Dependencies:** Jay IR/opcodes, Intel message descriptor helpers, Mesa list/ralloc/linear alloc.
- **Integration role:** Shared construction layer used by NIR lowering and nearly all transformation/lowering passes.
- **Risks:** In-place instruction growth/shrink (`jay_grow_sources`, `jay_shrink_sources`) is pointer-sensitive; collect payload pointer packing has architecture assumptions.
- **Study notes:** Understand cursor semantics first (`before_inst`, `after_inst`, edge insertion) to reason about pass correctness.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_builder_opcodes.h.py`
- **Purpose:** Generates opcode-specific builder wrappers/macros from opcode metadata.
- **Important symbols:** `infer_type`, `signature`, Mako `TEMPLATE`, emitted `_jay_OPCODE` and typed convenience helpers.
- **Dependencies:** `mako`, `jay_opcodes.OPCODES`.
- **Integration role:** Prevents handwritten boilerplate and keeps builder API synchronized with opcode table.
- **Risks:** Template bugs can silently misgenerate many helpers; type inference rules are narrow and opcode-dependent.
- **Study notes:** When adding opcodes, verify generated signatures and inferred type behavior for flags/immediates.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_dag.c`
- **Purpose:** Lightweight DAG utility with adjacency/parent-count tracking and head pruning.
- **Important symbols:** `jay_dag_init`, `jay_dag_add_edge`, `jay_dag_finalize`, `jay_dag_prune_head`.
- **Dependencies:** Mesa dynarray + ralloc.
- **Integration role:** Generic scheduling/topological support primitive likely used by ordering passes.
- **Risks:** `for (uint32_t i = dag->node - 1; i >= first_node; --i)` can underflow if `first_node` assumptions break.
- **Study notes:** Node 0 is reserved sentinel; caller must sequence `add_edge`/`next_node` correctly.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_dag.h`
- **Purpose:** Public interface for the internal DAG helper.
- **Important symbols:** `struct jay_dag` fields and five API functions.
- **Dependencies:** `util/u_dynarray.h`.
- **Integration role:** Encapsulates adjacency/head data contract for clients.
- **Risks:** Structure is mutable/public; misuse can violate invariants.
- **Study notes:** Treat `heads` as dynamic worklist of currently parentless nodes.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_extra_info.h.py`
- **Purpose:** Generates packed enum/extra-info accessors for opcode-specific trailing instruction payloads.
- **Important symbols:** emitted `jay_get_*_info`, `jay_*_*` getters/setters, `jay_inst_info_size`, optional `jay_print_inst_info`.
- **Dependencies:** `mako`, opcode/enum metadata from `jay_opcodes`.
- **Integration role:** Centralizes typed metadata access beyond fixed `jay_inst` header.
- **Risks:** Layout/padding is strict (`-Wpadded`); mismatch between opcode metadata and generated switches breaks runtime casting.
- **Study notes:** Critical for passes that mutate SEND/CVT/etc. sideband fields.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_from_nir.c`
- **Purpose:** Main NIR→Jay lowering and full backend pipeline driver through binary emission.
- **Important symbols/config:** `jay_compile`; `nir_to_jay_state`; large lowering handlers (`jay_emit_alu`, `jay_emit_intrinsic`, `jay_emit_texture`, memory/send builders); debug flags (`JAY_DEBUG`).
- **Dependencies:** Broad Mesa/Intel stack (NIR, BRW descriptors, device info, shader enums/stats, Jay passes).
- **Integration role:** Heart of backend: payload setup, CFG/building, optimization/scheduling/RA/lowering orchestration, final program metadata updates.
- **Risks:** Very high complexity and many hardware-specific assumptions/workarounds; several TODO/UNREACHABLE paths (stage features, special intrinsics).
- **Study notes:** Read in phases: payload setup → instruction lowering → control flow lowering → compile pass pipeline; track where each pass is scheduled and why.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_insert_fp_mode.c`
- **Purpose:** Inserts CR0 control-register updates for floating-point denorm and rounding mode requirements.
- **Important symbols:** `set_cr0`, `jay_insert_fp_mode`, `global` mode synthesis from API flags.
- **Dependencies:** Builder + Jay IR, BRW CR0 bit definitions.
- **Integration role:** Ensures per-shader and per-instruction FP semantic compliance late in pipeline.
- **Risks:** Frequent mode flips can add instruction overhead; assumes block-boundary restore is sufficient for control flow behavior.
- **Study notes:** Focus on how CVT rounding mode deltas are handled relative to global mode.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_ir.h`
- **Purpose:** Core IR definitions, utilities, iteration macros, and many invariants.
- **Important symbols:** `jay_def`, `jay_inst`, `jay_block`, `jay_function`, `jay_shader`; file/type enums; CFG/liveness helper APIs; pass macro `JAY_PASS`.
- **Dependencies:** Mesa utility headers, BRW defs, generated `jay_extra_info.h`.
- **Integration role:** Foundation contract every pass relies on pre/post-RA representation.
- **Risks:** Dense packed bitfields + dual-mode semantics (SSA vs post-RA) are easy to misuse; many assumptions encoded in inline helpers.
- **Study notes:** Master `jay_def` encoding, source/dest iterators, and uniform vs non-uniform CFG distinction before reading transforms.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_liveness.c`
- **Purpose:** Computes SSA liveness (`live_in/out`, last-use bits, dead defs) and register demand estimates.
- **Important symbols:** `update_liveness_for_inst`, `jay_compute_liveness`, `jay_calculate_register_demands`.
- **Dependencies:** sparse bitset/worklist utilities, Jay IR.
- **Integration role:** Supplies core data for RA, spilling, scheduling pressure, and validation invariants.
- **Risks:** Relies on split-phi representation and logical/physical CFG merge rules; mistakes propagate widely into allocator behavior.
- **Study notes:** Important nuance: physical-only edges propagate only uniform values.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_lower_post_ra.c`
- **Purpose:** Cleans/lowers IR forms that are illegal or unnecessary after RA.
- **Important symbols:** `lower_non_tied_default`, `lower`, `jay_lower_post_ra`.
- **Dependencies:** Builder/opcodes/IR helpers.
- **Integration role:** Removes RA-only ops (`PRELOAD`, `PHI_DST`, `UNDEF`), handles predication defaults, fixes stride-incompatible moves.
- **Risks:** Post-RA rewrites must preserve physical register semantics exactly; tied-default handling is subtle.
- **Study notes:** Watch MOV special cases (16-bit split copy and F32 move typing for accumulator-friendly codegen).

### `sources/graphics/mesa/src/intel/compiler/jay/jay_lower_pre_ra.c`
- **Purpose:** Normalizes IR into allocator-friendly form before RA.
- **Important symbols:** `lower_npot_vector`, `lower_contiguous_sources`, `lower_imm_to_ugpr`, `lower_immediates`.
- **Dependencies:** hash table + math utilities, builder/opcodes/IR.
- **Integration role:** Enforces power-of-two/contiguous vector assumptions and immediate-placement constraints.
- **Risks:** Extra copy/materialization can raise pressure; source swapping for immediates depends on opcode semantics correctness.
- **Study notes:** Constant pooling is per-function and inserted near function start, intentionally trading pressure for dominance simplicity.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_lower_scoreboard.c`
- **Purpose:** Lowers abstract dependency model to hardware SWSB annotations and inserted SYNCs.
- **Important symbols:** SEND token model (`lower_send_local`), regdist model (`lower_regdist`), trivial debug mode.
- **Dependencies:** BRW SWSB definitions, Jay builder/IR/opcodes, bitsets/math/list.
- **Integration role:** Final hazard management for message and ALU pipelines before binary emission.
- **Risks:** High correctness sensitivity; mixed control flow + pipe inference + macro/simd split logic is complex and hardware-coupled.
- **Study notes:** Separate mental models: SBID token hazards vs regdist hazards; then study their fold/merge optimizations.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_lower_spill.c`
- **Purpose:** Converts abstract MEM moves into scratch-space SEND fills/spills.
- **Important symbols:** `ADDRESS_REG` ABI reservation, `insert_spill_fill`, `jay_lower_spill`.
- **Dependencies:** BRW LSC descriptors, builder/opcodes/IR.
- **Integration role:** Materializes actual memory traffic for spilled virtual registers and tracks `spills/fills`.
- **Risks:** ABI assumptions are strict (reserved UGPR/address regs, entrypoint-only setup); stack pointer delta tracking must stay balanced across blocks.
- **Study notes:** Understand scratch address math: per-thread strided stack + per-MEM-register byte offsets.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_nir.c`
- **Purpose:** NIR preprocessing pipeline tailored for Jay lowering (legalization, lowering, indexing, divergence).
- **Important symbols:** `nj_index_ssa_defs`, `jay_process_nir`, fragment output lowering helpers, SIMD-lowering intrinsic pass.
- **Dependencies:** BRW/NIR/intel_nir infrastructure and Jay private hooks.
- **Integration role:** Produces Jay-compatible NIR shape and returns chosen SIMD width used by `jay_compile`.
- **Risks:** Stage-specific logic and ordering dependencies between passes are tight; comments indicate fragile interactions (e.g., post-opt re-materialization).
- **Study notes:** Track pass order carefully; many transformations are intentionally “last-pass only” for stability.

### `sources/graphics/mesa/src/intel/compiler/jay/jay_nir_algebraic.py`
- **Purpose:** Generates NIR algebraic rewrite passes used by Jay (`lower_fsign`, `lower_bool`, `opt_sel_zero`).
- **Important symbols:** rewrite pattern lists and `nir_algebraic.AlgebraicPass(...)` emission.
- **Dependencies:** Python `nir_algebraic` generator infra.
- **Integration role:** Encodes target-aware peepholes before NIR→Jay translation.
- **Risks:** Pattern interactions can be non-obvious; incorrect canonicalization can hurt flag/cmod opportunities downstream.
- **Study notes:** Read patterns alongside `jay_assign_flags.c` and `jay_emit_alu` to see intended canonical boolean/data-flow forms.

