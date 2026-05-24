# Research: sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_dataflow_deadcode.c

Source group: `group-021101-6c23f252f17d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_compiler_util.c`
- **Purpose:** Shared low-level utilities for swizzle/mask math, writemask rewrites, source classification, loop matching, constants/immediates handling, and presub feasibility checks.
- **Important symbols/config:** `rc_swizzle_to_writemask`, `combine_swizzles*`, `rc_adjust_channels`, `rc_normal_rewrite_writemask`, `rc_inst_can_use_presub`, `rc_make_conversion_swizzle`, `rc_get_constant_value`, `rc_inline_to_float`.
- **Dependencies:** `radeon_opcodes` metadata (`HasTexture`, `NumSrcRegs`, flow flags), dataflow iteration helpers, r300 native-swizzle checks, compiler constant table.
- **Integration role:** Core helper layer used by optimization, dataflow, pair translation/scheduling/regalloc, and literal/presub transforms.
- **Risks:** Many implicit assumptions (valid masks/swizzles, pre-initialized instruction forms); presub legality logic is hardware-specific and easy to regress; loop matching relies on structurally valid control-flow nesting.
- **Study notes:** Trace `conversion_swizzle` lifecycle (`rc_make_conversion_swizzle` -> rewrite functions) and presub admissibility path (`rc_inst_can_use_presub`) first; those drive many downstream transformations.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_compiler_util.h`
- **Purpose:** Public declarations for compiler utility helpers.
- **Important symbols/config:** Exposes swizzle/writemask transforms, presub checks, flow matching, immediate extraction, and inline float conversion.
- **Dependencies:** Pulls `radeon_program_constants.h` and `radeon_opcodes.h` types.
- **Integration role:** Contract boundary between utility implementation and most optimization/scheduling/dataflow passes.
- **Risks:** Signature mismatch risk (notably `rc_rewrite_swizzle` param name suggests mask, impl uses conversion swizzle).
- **Study notes:** Treat this header as the utility API map for cross-file call graph reconstruction.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_dataflow.c`
- **Purpose:** Generic register read/write traversal, remapping, and reader-discovery engine with control-flow/loop-aware liveness-like tracking.
- **Important symbols/config:** `rc_for_all_reads_*`, `rc_for_all_writes_*`, `rc_remap_registers`, `rc_get_readers`, `rc_get_readers_sub`; `rc_reader_data` abort flags (`AbortOnRead`, `AbortOnWrite`, `ExitOnAbort`).
- **Dependencies:** Opcode metadata, pair-instruction helpers, flow-control matchers, memory pool growth helpers.
- **Integration role:** Foundational analysis primitive used by copy propagation, presub transforms, scheduling, regalloc, and dead-code logic.
- **Risks:** Complex branch/loop state machine (`BranchMasks`, jump to loop head) is subtle; conservative abort behavior can disable optimizations; paired vs normal instruction paths must stay behaviorally aligned.
- **Study notes:** Read `get_readers_for_single_write` end-to-end with its comments; it encodes the compiler’s core “safe reader set” policy.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_dataflow.h`
- **Purpose:** Dataflow API surface and callback type definitions.
- **Important symbols/config:** Read/write iterators by channel/mask/src, remap callback, `rc_reader`/`rc_reader_data`, pass entrypoints (`rc_dataflow_deadcode`, `rc_dataflow_swizzles`, `rc_optimize`, etc.).
- **Dependencies:** Program constants and instruction/pair forward declarations.
- **Integration role:** Shared interface tying many passes to a common dataflow vocabulary.
- **Risks:** Callback contracts are permissive and easy to misuse (e.g., assuming deduped reads when callbacks may fire multiple times).
- **Study notes:** Keep this header open while reading any pass that scans or rewrites registers.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_dataflow_deadcode.c`
- **Purpose:** Backward dead-code elimination plus source swizzle pruning for normal instructions.
- **Important symbols/config:** `updatemask_state`, `instruction_state`, loop/branch stacks, `update_instruction`, `rc_dataflow_deadcode`.
- **Dependencies:** `rc_compute_sources_for_writemask`, instruction IP recomputation, instruction removal, input/output recomputation.
- **Integration role:** Removes dead writes and trims unused source channels before later backend-sensitive passes.
- **Risks:** Control-flow handling is intentionally pessimistic in loops; correctness depends on reverse traversal and stack discipline; assumes normal-instruction form.
- **Study notes:** Validate how `WriteALUResult` is propagated; special-register liveness is easy to overlook in later refactors.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_dataflow_swizzles.c`
- **Purpose:** Normalizes non-native source swizzles by splitting sources/instructions or rewriting constants to legal patterns.
- **Important symbols/config:** `rewrite_source`, `try_rewrite_constant`, `try_splitting_instruction`, `rc_dataflow_swizzles`; relies on `SwizzleCaps->IsNative/Split`.
- **Dependencies:** Constant table mutation, temporary allocation, utility swizzle helpers, opcode traits (`IsComponentwise`, texture flags).
- **Integration role:** Hardware-compatibility legalization pass for swizzles before final codegen/scheduling.
- **Risks:** Constant-rewrite state machine is dense and error-prone; instruction splitting increases instruction count/perf cost; KIL-specific workaround indicates fragile hardware behavior.
- **Study notes:** Start with pass-level strategy (`total_splits` heuristic) before diving into `try_rewrite_constant` mechanics.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_inline_literals.c`
- **Purpose:** Converts eligible immediate constants to compact R300 inline-literal encoding (`RC_FILE_INLINE`).
- **Important symbols/config:** `ieee_754_to_r300_float`, per-source conversion logic in `rc_inline_literals`, native swizzle check before commit.
- **Dependencies:** Bitcast utility, constant table, opcode metadata, swizzle caps.
- **Integration role:** Reduces constant register pressure and enables downstream peepholes (e.g., presub/bias patterns).
- **Risks:** Strict representability limits (small exponent/mantissa); abs+negative literal handling is constrained; presub sources explicitly unhandled (`XXX`).
- **Study notes:** Pair with `rc_inline_to_float` in util for round-trip understanding.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_list.c`
- **Purpose:** Minimal intrusive-ish doubly-linked list wrapper for compiler-side ad hoc collections.
- **Important symbols/config:** `rc_list`, `rc_list_add`, `rc_list_remove`, `rc_list_count`, `rc_list_print`.
- **Dependencies:** Memory pool allocator.
- **Integration role:** Used by scheduler/variable utilities for small dynamic lists.
- **Risks:** `rc_list_remove` does not null-update removed node fields; not safe against double-remove misuse.
- **Study notes:** Semantics are intentionally simple (append-only add, linear traversal).

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_list.h`
- **Purpose:** Type and prototype definitions for `rc_list`.
- **Important symbols/config:** `struct rc_list` with `Item/Prev/Next`.
- **Dependencies:** Forward `memory_pool`.
- **Integration role:** Shared tiny container abstraction.
- **Risks:** No ownership/lifetime policy documented beyond pool allocation.
- **Study notes:** Keep in mind this is not a generic utility; it is compiler-internal convenience.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_opcodes.c`
- **Purpose:** Defines opcode metadata table and source-usage computation for writemask-aware analysis.
- **Important symbols/config:** `rc_opcodes[]` descriptors (`HasTexture`, `IsFlowControl`, `IsComponentwise`, `IsStandardScalar`), `rc_compute_sources_for_writemask`.
- **Dependencies:** Opcode enum/types, texture target constants.
- **Integration role:** Central semantic truth used by dataflow, optimizers, translators, and legality checks.
- **Risks:** Any incorrect opcode flags propagate widely; source-mask logic for special ops (TEX/TXD/EXP/LIT/IF/KIL) is critical for deadcode and reader analysis.
- **Study notes:** Audit metadata and `rc_compute_sources_for_writemask` together when debugging liveness or wrong-source pruning.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_opcodes.h`
- **Purpose:** Opcode enum, metadata struct, accessor, and source-mask API declaration.
- **Important symbols/config:** `rc_opcode`, `rc_opcode_info`, `rc_get_opcode_info` assertions.
- **Dependencies:** Standard assert and instruction forward declarations.
- **Integration role:** Canonical opcode contract across compiler.
- **Risks:** Enum/table drift would break assert at runtime; bitfield widths in `rc_opcode_info` constrain extensibility.
- **Study notes:** Read opcode comments; they encode intended algebraic semantics used by transform passes.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_optimize.c`
- **Purpose:** Main peephole/micro-optimization pass suite (constant folding, copy-prop, presub extraction, channel merging, omod folding, A0 load cleanup).
- **Important symbols/config:** `copy_propagate`, `constant_folding`, `rc_opt_presubtract`, `peephole_mul_omod`, `merge_channels`, `optimize_A0_loads`.
- **Dependencies:** Dataflow reader engine, swizzle/native checks, variable analysis (`rc_get_variables`), util mask/swizzle helpers.
- **Integration role:** Major IR simplification/performance pass before/around pairing and backend lowering.
- **Risks:** High complexity and many hardware conditionals (`is_r500`, fragment/vertex split); several fragile heuristics and strict preconditions; potential argument-order bug candidate in `omod_filter_reader_cb` call to `rc_src_reads_dst_mask`.
- **Study notes:** Track each optimization family independently; the pass is sequential and transformations interact (constant folding enables presub, merges create new copy-prop opportunities).

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_pair_dead_sources.c`
- **Purpose:** Marks unused pair-instruction source slots as dead.
- **Important symbols/config:** `mark_used`, `mark_used_presub`, `rc_pair_remove_dead_sources`.
- **Dependencies:** Opcode `NumSrcRegs`, source-type classification, presub source count helper.
- **Integration role:** Cleanup pass after pair transformations/scheduling to reduce source pressure and avoid stale `Used` bits.
- **Risks:** Depends on correct swizzle/source typing; presub handling must mirror pair semantics exactly.
- **Study notes:** Small file; good entry point for understanding pair source bookkeeping.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_pair_regalloc.c`
- **Purpose:** Register allocation for pair IR (inputs + temporaries), including interference-graph coloring and class-based writemask packing.
- **Important symbols/config:** `do_advanced_regalloc`, `variable_get_class`, `rc_pair_regalloc`, `alloc_input_simple`, `remap_register`.
- **Dependencies:** RA utility library, variable/liveness infrastructure, dataflow scanners, class tables from `regalloc_state`.
- **Integration role:** Maps logical pair temporaries/inputs to hardware slots while respecting swizzle and class constraints.
- **Risks:** Complex class selection for r300/r400 swizzle legality; conservative fallbacks can hurt packing; derivative/presub constraints block rewrites.
- **Study notes:** Understand class selection (`rc_find_class`) and post-color rewrite (`rc_variable_change_dst`) before tweaking heuristics.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_pair_schedule.c`
- **Purpose:** Dependency-driven scheduler for pair ALU/TEX blocks, including optional RGB/Alpha pairing and RGB->Alpha conversion.
- **Important symbols/config:** `schedule_instruction`, `reg_value` DAG-like tracking, ready queues (`ReadyFullALU/RGB/Alpha/TEX`), `emit_all_tex`, `pair_instructions`, `convert_rgb_to_alpha`.
- **Dependencies:** Dataflow channel iterators, reader analysis, pair merge helpers, tex semaphore flags, debug option `RADEON_TEX_GROUP`.
- **Integration role:** Final ordering/packing stage for pair IR to balance hazards, texture grouping, and instruction pairing opportunities.
- **Risks:** Very subtle dependency accounting for read/write same-reg cases; global-reader-based conversion may fail under tight source budgets; many hardware empirical rules (KIL/TEX semaphores).
- **Study notes:** Follow pipeline: scan block -> unlink -> emit ready instructions. Most bugs appear in dependency decrement/queue transitions.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_pair_translate.c`
- **Purpose:** Converts eligible normal ALU instructions into pair representation and adapts opcodes/operands to pair semantics.
- **Important symbols/config:** `final_rewrite`, `set_pair_instruction`, `classify_instruction`, `translate_omod`, `rc_pair_translate`.
- **Dependencies:** Opcode metadata, pair source allocator, swizzle helpers, fragment output mapping from compiler context.
- **Integration role:** Bridge from generic IR to pair backend IR for R300/R500 fragment pipelines.
- **Risks:** Semantic rewrites (ADD->MAD, MOV->MAX, CMP arg order swap) must stay synchronized with backend expectations; unsupported features trigger hard errors.
- **Study notes:** Verify presub handling path carefully; pair source placement (`src0/src1`) is a hard constraint.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program.c`
- **Purpose:** Core instruction-list utilities and generic local transformation driver.
- **Important symbols/config:** `rc_local_transform`, `rc_find_free_temporary`, instruction alloc/insert/remove, `rc_recompute_ips`.
- **Dependencies:** Compiler state and opcode metadata.
- **Integration role:** Infrastructure used by virtually every pass for IR mutation and traversal stability.
- **Risks:** `max_temp_index` cache assumes controlled mutation of temp destinations; IPs are explicitly unstable between passes.
- **Study notes:** Recompute IPs before any pass relying on positional comparisons.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program.h`
- **Purpose:** Core IR data model (src/dst regs, sub-instruction, instruction node, program container).
- **Important symbols/config:** `rc_src_register`, `rc_dst_register`, `rc_sub_instruction`, `rc_instruction`, `rc_program`, transformation callback struct.
- **Dependencies:** Constants/opcodes/pair definitions.
- **Integration role:** Central ABI for all compiler passes.
- **Risks:** Heavy bitfields; small-width fields can silently truncate if misused; many passes assume default swizzle/write-mask initialization invariants.
- **Study notes:** Treat as ground truth for memory layout and legal field combinations.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_alu.c`
- **Purpose:** ALU normalization/expansion transforms for hardware compatibility (fragment and vertex), plus derivative handling and output-alpha forcing.
- **Important symbols/config:** `radeonTransformALU`, `r300_transform_vertex_alu`, `radeonStubDeriv`, `radeonTransformDeriv`, `rc_force_output_alpha_to_one`.
- **Dependencies:** Instruction emit helpers, temp allocation, constant insertion, utility helpers.
- **Integration role:** Early/mid lowering pass that replaces unsupported op patterns with equivalent supported instruction sequences.
- **Risks:** Uses hard assertions/unreachable for some paths; transform side-effects (extra temporaries/instructions) impact later scheduling/regalloc.
- **Study notes:** Map each transformed opcode to its emitted sequence; order relative to optimization passes matters.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_alu.h`
- **Purpose:** Declarations for ALU transform entrypoints.
- **Important symbols/config:** Function prototypes for ALU/derivative/output-alpha passes.
- **Dependencies:** Core program IR.
- **Integration role:** Pass registration surface.
- **Risks:** Minimal; mostly synchronization with implementation signatures.
- **Study notes:** Use as quick index of available ALU transform stages.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_constants.h`
- **Purpose:** Shared enums/macros for register files, swizzles, masks, texture targets, saturate/omod/presub ops.
- **Important symbols/config:** `rc_register_file`, `rc_swizzle`, `RC_MAKE_SWIZZLE`/`GET_SWZ`/`SET_SWZ`, `RC_MASK_*`, `rc_presubtract_src_reg_count`.
- **Dependencies:** None beyond C.
- **Integration role:** Fundamental constant layer consumed everywhere in compiler code.
- **Risks:** Macro-heavy bit packing is easy to misuse; implicit conventions (e.g., swizzle values > `W` are constants/unused) are pervasive.
- **Study notes:** Internalize swizzle encoding and mask macros first; many algorithms are bit-manipulation wrappers around these.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_pair.c`
- **Purpose:** Utility operations for pair instruction source allocation and source iteration/introspection.
- **Important symbols/config:** `rc_pair_alloc_source`, `rc_pair_foreach_source_that_*_reads`, `rc_pair_get_src`, `rc_pair_get_src_index`.
- **Dependencies:** Presub source-count logic, source-type/swizzle helpers.
- **Integration role:** Shared mechanics used by pair translation/scheduling/cleanup passes.
- **Risks:** Source slot allocation constraints are tight (max 3 + presub alias); subtle behavior around `RC_PAIR_PRESUB_SRC`; `rc_pair_foreach_source_that_rgb_reads` logic is nontrivial and worth auditing.
- **Study notes:** Understand allocation quality heuristic and presub special-casing before modifying pair merge logic.

### `sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_pair.h`
- **Purpose:** Pair IR structure definitions and pass/util declarations.
- **Important symbols/config:** `rc_pair_instruction_source`, `rc_pair_instruction_arg`, `rc_pair_sub_instruction`, `rc_pair_instruction`, `RC_PAIR_PRESUB_SRC`.
- **Dependencies:** Opcode/constants/code headers.
- **Integration role:** Canonical IR contract for R300/R500 fragment pair backend pipeline.
- **Risks:** Bitfield layout and swizzle/source encoding assumptions must match all pair passes.
- **Study notes:** Keep this alongside `radeon_pair_translate.c` and `radeon_pair_schedule.c` when analyzing pair backend behavior.

