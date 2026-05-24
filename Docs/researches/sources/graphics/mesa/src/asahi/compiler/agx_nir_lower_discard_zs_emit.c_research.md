# Research: sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_discard_zs_emit.c

Source group: `group-020792-b1539c090af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/compiler/README.md`
- **Purpose:** Documents AGX special-register conventions and non-monolithic shader ABI contracts for vertex/fragment stages.
- **Important symbols/configuration:** `r0l` nesting counter, `r1` link register, vertex IDs in `r5/r6`, vertex prolog uniform slot formulas (`6n+5` / `6n+12`), fragment sample-shading register contracts, fragment epilog output register layout, fixed uniform layout (`u0..u7` roles).
- **Dependencies:** Tied to hardware register semantics and linker/prolog/epilog codegen assumptions.
- **Integration role:** Source-of-truth for compiler ABI-sensitive logic in prolog/epilog generation and shader part linking.
- **Risks:** ABI drift can silently corrupt linkage (wrong IDs, wrong RT/depth/stencil handoff, sample-mask misbehavior).
- **Study notes:** Cross-check these contracts against `agx_compile.c` handling of IDs, sample shading, and depth/stencil/sample mask paths.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_builder.h.py`
- **Purpose:** Generates inline AGX IR builder helpers from opcode metadata.
- **Important symbols/configuration:** `agx_alloc_instr`, generated `agx_<op>_to` and convenience `agx_<op>`, filtering of `scoreboard` imm except `wait`, `BINOP_BITOP` LUT wrappers, helpers like `agx_fmov_to`, `agx_push_exec`, `agx_ushr_to`.
- **Dependencies:** `mako.template`, `agx_opcodes` metadata, runtime `agx_builder_insert`, `agx_temp`.
- **Integration role:** Provides most instruction-construction API consumed by lowering/selection passes.
- **Risks:** Opcode schema changes can break generator output or produce invalid signatures/imm wiring.
- **Study notes:** Compare generated header with opcode table changes whenever adding/changing ISA ops.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_compile.c`
- **Purpose:** Main AGX backend pipeline from lowered NIR to AGX IR, optimization, RA/scheduling, binary packing, and shader metadata output.
- **Important symbols/configuration:** debug flags table (`AGX_MESA_DEBUG`), `AGX_CODE_ALIGN`, NIR optimization loops, intrinsic/ALU/tex lowering switches, CF and loop emission, coefficient-register assignment for FS, wait insertion, pseudo lowering, rodata upload, disassembly self-test, stage-specific final info population.
- **Dependencies:** NIR framework, Asahi ABI/layout/disasm libs, AGX IR/builder/opcode modules, many backend passes (`agx_dce`, `agx_ra`, `agx_insert_waits`, etc.).
- **Integration role:** Central orchestrator connecting frontend NIR lowering and backend machine encoding for all shader stages/preamble parts.
- **Risks:** High complexity; subtle ordering dependencies between NIR lowers and backend passes; many correctness-sensitive hardware workarounds (barriers, sample mask, divergent shuffle, depth/stencil semantics).
- **Study notes:** Read in pipeline order: preprocess/lower, instruction selection (`agx_emit_*`), CFG emission, backend passes, binary emission, then stage metadata synthesis.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_compile.h`
- **Purpose:** Public compile-time interface/types for AGX shader compilation outputs and keys.
- **Important symbols/configuration:** `agx_shader_info`, FS varying/coefficient binding structs, `agx_shader_key` and nested device/FS key bits, `agx_nir_options`, `agx_format` enum, compact kernel-info helper.
- **Dependencies:** NIR types, Mesa shader enums/stats, backend code consuming these contracts.
- **Integration role:** ABI between driver/frontend and compiler backend; key controls feature toggles and codegen behavior.
- **Risks:** Bitfield packing and structure contract changes can break driver/compiler interoperability.
- **Study notes:** Track how each key flag is consumed in `agx_compile.c` and helper passes.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_compiler.h`
- **Purpose:** Core AGX IR definitions, builder/cursor API, context/block/instruction structures, and pass declarations.
- **Important symbols/configuration:** `agx_index` encoding, `agx_instr`, `agx_block`, `agx_context`, register/uniform limits, iterator macros, helper constructors (`agx_immediate`, `agx_uniform`, etc.), pass prototypes.
- **Dependencies:** Mesa util containers/bitsets/worklists, NIR, opcode definitions.
- **Integration role:** Shared backbone for all AGX backend passes and instruction selection code.
- **Risks:** Layout assumptions are pervasive (`static_assert(sizeof(agx_index)==8)`); small changes can break hashing, RA, and pack/disasm logic.
- **Study notes:** Understand `agx_index` and cursor semantics first; they explain most pass behavior and invariants.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_dce.c`
- **Purpose:** SSA dead-code elimination pass for AGX IR, with optional partial destination nulling.
- **Important symbols/configuration:** `agx_dce(ctx, partial)`, loop-header PHI seeding, per-dest liveness check via `seen` bitset, `can_eliminate` opcode guard.
- **Dependencies:** AGX IR iteration macros and opcode metadata.
- **Integration role:** Early and pre-RA cleanup to reduce pressure and keep RA correctness on dead destinations.
- **Risks:** Assumes loop-header phis aren’t dead; misuse of `partial` can alter multi-dest semantics if invariants fail.
- **Study notes:** Compare with liveness pass behavior to understand kill/use interplay.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_debug.h`
- **Purpose:** Defines compiler debug flag bitmask interface.
- **Important symbols/configuration:** `enum agx_compiler_dbg` bits (`AGX_DBG_SHADERS`, `NOOPT`, `WAIT`, `NOPREAMBLE`, etc.), `agx_get_compiler_debug()`.
- **Dependencies:** `util/macros.h` for `BITFIELD_BIT`.
- **Integration role:** Global runtime toggles used throughout compile pipeline.
- **Risks:** Flag behavior drift between declaration and handling in `agx_compile.c`.
- **Study notes:** Keep table in `agx_compile.c` and enum in sync.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_insert_waits.c`
- **Purpose:** Assigns scoreboard slots and inserts wait instructions to enforce async hazard ordering.
- **Important symbols/configuration:** async detection via `AGX_IMMEDIATE_SCOREBOARD`, `AGX_MAX_PENDING`, per-slot write bitsets, barrier-triggered waits, debug trivial mode (`AGX_DBG_WAIT`).
- **Dependencies:** opcode metadata, builder insertion API, debug flags.
- **Integration role:** Late backend correctness pass before final pseudo lowering/encoding.
- **Risks:** Local (block-only) model may be conservative/suboptimal; incorrect hazard tracking can cause data races.
- **Study notes:** Examine interaction with async memory/texture ops and exit-block no-final-wait exception.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_ir.c`
- **Purpose:** Small IR utility helpers for immediate legality and negatable source position.
- **Important symbols/configuration:** `agx_allows_16bit_immediate`, `agx_negate_src_index`.
- **Dependencies:** opcode enums.
- **Integration role:** Referenced by optimizers/lowerings when legalizing immediates and algebraic rewrites.
- **Risks:** Missing opcode updates can mis-legalize or assert unexpectedly.
- **Study notes:** Keep aligned with ISA operand encoding constraints.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_liveness.c`
- **Purpose:** Backward may-analysis for SSA liveness and kill-flag annotation.
- **Important symbols/configuration:** `agx_liveness_ins_update`, worklist fixed-point over CFG, PHI edge handling with predecessor-indexed sources.
- **Dependencies:** sparse bitset/worklist utilities, CFG predecessor data.
- **Integration role:** Feeds RA and later passes needing accurate live-in/out and kill flags.
- **Risks:** PHI edge semantics are delicate; unreachable/odd CFG can violate assumptions if not cleaned.
- **Study notes:** Pair with unreachable-block cleanup and parallel copy lowering logic.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_lower_64bit.c`
- **Purpose:** Post-RA lowering of pseudo 64-bit move operations into 32-bit halves.
- **Important symbols/configuration:** transforms `MOV`/`MOV_IMM` with `AGX_SIZE_64` into two 32-bit moves; `agx_lower_64bit_postra`.
- **Dependencies:** builder API and register indexing conventions (halfword increments).
- **Integration role:** Final legalization before encoding, after RA assigns physical registers.
- **Risks:** Assumes contiguous register halves and only move-class 64-bit remaining.
- **Study notes:** Verify no other 64-bit ALU op leaks past NIR lowering.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_lower_divergent_shuffle.c`
- **Purpose:** Workaround for shuffle undefined behavior with inactive lanes by guarding index source through `r0h`.
- **Important symbols/configuration:** shuffle opcode detector, reserved scratch register `agx_register(1, AGX_SIZE_16)` (`r0h`), zero-before/after-block discipline.
- **Dependencies:** IR iteration/builder; correctness flag `ctx->any_quad_divergent_shuffle`.
- **Integration role:** Late safety lowering when divergent control flow uses shuffle/quad shuffle.
- **Risks:** Relies on `r0h` reservation invariant; conflicting use would break correctness.
- **Study notes:** Trace where `any_quad_divergent_shuffle` is set during intrinsic lowering.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_lower_parallel_copy.c`
- **Purpose:** Lowers parallel copy semantics (including split/collect/RA moves) into sequential safe instructions.
- **Important symbols/configuration:** path resolution + cycle breaking via swaps, class-separated handling (GPR vs memory), 64->32 splitting, opportunistic 16->32 vectorization, memory-memory fallback through scratch regs.
- **Dependencies:** builder ops (`mov`, `swap`), register-class conventions, AGX modeled register limits.
- **Integration role:** Critical RA support pass for phi resolution and copy coalescing correctness.
- **Risks:** Complex graph logic; edge cases around partial overlap/splitting can silently corrupt dataflow.
- **Study notes:** Understand three-phase algorithm: unblockable copies, partial split, cycle swaps.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_lower_pseudo.c`
- **Purpose:** Rewrites pseudo instructions into real ISA-level sequences.
- **Important symbols/configuration:** lowering for `MOV/NOT/SIGNEXT/ICMP/FCMP/BALLOT`, CF ops (`BEGIN_CF`, `BREAK`, `BREAK_IF_*`), `SWAP` lowering (EXTR trick or XOR swap).
- **Dependencies:** builder helpers, opcode enums, LUT utility.
- **Integration role:** Late legalization step after optimization, before final register cache tuning/packing.
- **Risks:** CF lowering touches nesting counter semantics; wrong translation breaks control flow.
- **Study notes:** Compare with initial pseudo producers (`agx_emit_*`, optimization passes) to ensure opcode coverage.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_lower_spill.c`
- **Purpose:** Lowers spill-created memory-register `MOV`s into explicit stack load/store instructions.
- **Important symbols/configuration:** `spill_fill` computes stack byte offsets from spill base + memory reg index, format/mask derivation, vec>4 chunking for spilled vec6 gradients.
- **Dependencies:** compile context spill layout (`spill_base_B`, `scratch_size_B`), stack op builders.
- **Integration role:** Post-RA spill materialization before final code emission.
- **Risks:** Offset/mask miscompute causes scratch corruption; assumes scratch allocation bounds are valid.
- **Study notes:** Validate against RA spill slot assignment and texture-gradient spill cases.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_lower_uniform_sources.c`
- **Purpose:** Legalizes invalid uniform operands by inserting moves to GPRs.
- **Important symbols/configuration:** `agx_instr_accepts_uniform(op, src_index, value, size)` policy table, low-half uniform restriction for some ops, no-64-bit-on-ALU rule, `agx_lower_uniform_sources`.
- **Dependencies:** opcode semantics and uniform-file hardware constraints.
- **Integration role:** Required correctness pass after copyprop/CSE can introduce uniform sources.
- **Risks:** Policy omissions can cause invalid encoding or unnecessary register pressure.
- **Study notes:** Keep table synced with ISA findings and new opcode introductions.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir.h`
- **Purpose:** Declares AGX-specific NIR lowering/optimization pass entry points.
- **Important symbols/configuration:** address/algebraic/select/fence/texture/subgroup/fminmax lower and fuse pass prototypes.
- **Dependencies:** NIR shader/instruction types.
- **Integration role:** Interface boundary between NIR pipeline orchestration and generated/manual pass implementations.
- **Risks:** Declaration/definition mismatch is easy when generated pass names change.
- **Study notes:** Map each prototype to call sites in `agx_compile.c`.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_algebraic.py`
- **Purpose:** Generates AGX-specific NIR algebraic passes (cleanup, fuse, late lower).
- **Important symbols/configuration:** rule sets for shift masking, pack/extract lowering, select rewrites, `extr`/`ubfe` fusion, imad/imsub/iaddshl fusion, LEA fuse/lower, pass emit names (`agx_nir_fuse_lea`, `agx_nir_lower_algebraic_late`, etc.).
- **Dependencies:** `nir_algebraic` codegen framework and opcode naming alignment.
- **Integration role:** Supplies auto-generated optimization/lowering C used by NIR pipeline stages.
- **Risks:** Rule ordering and predicates (`is_used_once`, const constraints) strongly affect correctness/perf.
- **Study notes:** Read alongside `agx_nir_lower_address.c` since LEA patterns are consumed there.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_address.c`
- **Purpose:** Lowers generic global memory/atomic NIR ops into AGX-specific load/store/atomic intrinsics with base+offset+shift extraction.
- **Important symbols/configuration:** match struct (`base`, `offset`, `sign_extend`, `shift`), format/shift selection by bit size, LEA and `iadd` constant-pattern matching, pass sequence (cleanup amul -> fuse lea -> lower intrinsics -> lower lea).
- **Dependencies:** NIR builder/intrinsics, algebraic generated passes, format utilities.
- **Integration role:** Key bridge from generic addressing to AGX backend-friendly addressing modes.
- **Risks:** Pattern matcher is subtle; wrong sign-extension or shift derivation breaks memory addressing.
- **Study notes:** Validate transformations for atomics (shift-must-match path) and constant-offset edge cases.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_cull_distance.c`
- **Purpose:** Implements cull-distance semantics by rewriting VS/TE outputs and FS-side discard logic.
- **Important symbols/configuration:** VS writes booleanized cull planes to `VARYING_SLOT_CULL_PRIMITIVE`; FS loads coefficients via `load_coefficients_agx` and discards when coefficients imply all-negative primitive.
- **Dependencies:** NIR IO intrinsics, varying slot enums, AGX coefficient model.
- **Integration role:** Stage-paired lowering enabling cull-distance behavior without direct non-provoking-vertex reads.
- **Risks:** Relies on interpolation/derivative reasoning and coefficient validity assumptions.
- **Study notes:** Read together with interpolation lowering and FS coefficient register assignment.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_discard_zs_emit.c`
- **Purpose:** Lowers fragment depth/stencil output writes and discard ops to AGX-specific intrinsics (`store_zs_agx`, `demote_samples` path).
- **Important symbols/configuration:** `lower_zs_emit` block reverse scan, forced-early-Z removal path, single `store_zs_agx` aggregation, discard rewrite to `demote_samples`.
- **Dependencies:** fragment output semantics, NIR builder helpers.
- **Integration role:** Prepares fragment side effects for later sample-mask/test orchestration.
- **Risks:** Ordering with early tests and sample-mask lowering is correctness-critical.
- **Study notes:** Follow with `agx_nir_lower_sample_mask.c` to see full discard/test behavior.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_fminmax.c`
- **Purpose:** Rewrites fp32 `fmin/fmax` to AGX ops and conditionally canonicalizes outputs to handle denorm flushing correctness.
- **Important symbols/configuration:** `could_be_denorm` heuristic over scalar provenance, replacement to `fmin_agx/fmax_agx`, optional `+(-0.0)` canonicalization.
- **Dependencies:** NIR scalar analysis APIs and fp math controls.
- **Integration role:** Correctness pass compensating AGX min/max denorm behavior.
- **Risks:** Heuristic may miss complex non-ALU provenance (phis/bcsels acknowledged as TODO).
- **Study notes:** Inspect generated code around denorm-sensitive workloads and compare with pass comments.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_frag_sidefx.c`
- **Purpose:** Ensures fragment shaders with memory side effects execute with correct depth-test timing by injecting depth writes when needed.
- **Important symbols/configuration:** `insert_z_write` using `load_depth_never_agx` and `load_frag_coord_z`; side-effect gating via `writes_memory`; helper-write lowering call.
- **Dependencies:** fragment-stage NIR intrinsics and driver policy around early/late tests.
- **Integration role:** Preserves side-effect semantics when default depth behavior could skip execution.
- **Risks:** Interacts closely with discard/sample-mask/early-fragment-tests paths.
- **Study notes:** Track when this pass short-circuits (early tests or existing depth/stencil writes).

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_interpolation.c`
- **Purpose:** Lowers interpolation cases not directly handled by iterator hardware (flat and at-offset paths) using coefficient math.
- **Important symbols/configuration:** coefficient validity check `cf_valid`, `interpolate_at_offset`, perspective divide via RHW load, flat interpolation with fan special-case, instruction filter `needs_lower`.
- **Dependencies:** AGX coefficient intrinsic (`load_coefficients_agx`), pixel coord loads, barycentric intrinsics.
- **Integration role:** Converts higher-level interpolation intrinsics into backend-consumable operations and AGX-specific intrinsics.
- **Risks:** Numerical/edge-case sensitivity (invalid coefficients, perspective correctness, fan behavior).
- **Study notes:** Pair with FS coefficient binding logic in `agx_compile.c`.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_sample_mask.c`
- **Purpose:** Implements disciplined lowering of `demote_samples`/discard semantics into AGX `sample_mask_agx`, including depth/stencil test triggering rules.
- **Important symbols/configuration:** documented invariants for sample-mask ordering and single-test behavior, paths for early-tests vs late-tests, `run_tests_after_last_discard`, replacement pass to `sample_mask(...,0)`.
- **Dependencies:** fragment shader metadata (`uses_discard`, `early_fragment_tests`, writes_zs/writes_memory), NIR CFG traversal.
- **Integration role:** Central correctness layer for discard + depth/stencil/sample interactions.
- **Risks:** Very footgun-prone; control-flow placement bugs can cause double tests or missed kills.
- **Study notes:** Validate with complex conditional discard shaders and sample shading combinations.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_shared_bitsize.c`
- **Purpose:** Ensures shared-memory access offsets are 16-bit by inserting `u2u16` conversions.
- **Important symbols/configuration:** pass checks `nir_is_shared_access` and `nir_get_io_offset_src`.
- **Dependencies:** NIR intrinsics and AGX local-memory offset constraint.
- **Integration role:** Small legalizing pass preventing invalid shared-memory address operand width.
- **Risks:** Missing coverage for new shared-like intrinsics would break codegen.
- **Study notes:** Confirm it runs both preprocess and late compile paths where shared ops may be introduced.

