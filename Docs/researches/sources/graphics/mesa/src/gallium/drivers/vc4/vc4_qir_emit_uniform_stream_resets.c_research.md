# Research: sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir_emit_uniform_stream_resets.c

Source group: `group-021155-f4d8db9a926b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_program.c`
- Purpose: Main VC4 shader pipeline driver file, covering shader-state creation from TGSI/NIR, NIR optimization/lowering, NIR→QIR emission, stage end emission (FS/VS/coord), compile/cache lookup, and Gallium bind/update hooks.
- Important symbols/configuration: `vc4_shader_ntq()`, `ntq_emit_*` family (ALU/intrinsic/tex/CF), `nir_options`, `vc4_get_compiled_shader()`, `vc4_update_compiled_fs()/vc4_update_compiled_vs()`, `vc4_shader_state_create()/delete()`, `vc4_program_init()/fini()`, per-stage keys (`vc4_fs_key`, `vc4_vs_key`), threaded FS fallback logic.
- Dependencies: NIR/TGSI infrastructure, Mesa util/hash/ralloc, VC4 QIR/QPU layers, Gallium pipe state and texture/blend/rasterizer state.
- Integration role: Top-level compiler/orchestration layer between frontend shader IR and VC4 machine code object allocation (`vc4_bo_alloc_shader`), plus runtime variant selection via dirty flags and key hashing.
- Risks: Heavy use of assertions and hardware assumptions; control flow requires kernel support flags; threaded FS compile can fail and falls back; shader correctness depends on many key bits (texture wrap/swizzle/compare, UBO size, MSAA, stencil/depth); divergent VS loops are explicitly rejected.
- Study notes: Trace one full path (`vc4_update_compiled_shaders` → `vc4_get_compiled_shader` → `vc4_shader_ntq`) and map where each pass mutates NIR/QIR; then inspect `ntq_store_def` and control-flow execute-mask handling for correctness constraints.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir.c`
- Purpose: Core QIR IR utilities: op metadata, instruction/source semantics, side-effect classification, dumps, temp/uniform allocation, block creation/linking, SF insertion, and optimization pass loop.
- Important symbols/configuration: `qir_op_info[]`, `qir_get_nsrc()`, `qir_has_side_effects()`, `qir_is_mul()/qir_is_tex()`, `qir_dump*()`, `qir_get_temp()`, `qir_emit_def()/qir_emit_nondef()`, `qir_uniform()`, `qir_SF()`, `qir_optimize()`.
- Dependencies: `vc4_qir.h`, `vc4_qpu.h`, Mesa list/log/ralloc helpers.
- Integration role: Shared substrate used by NIR lowering, optimization passes, scheduler, validation, and final QPU codegen preparation.
- Risks: `c->defs` SSA bookkeeping is central and fragile if rewritten incorrectly; implicit texture-uniform accounting affects many passes; SF insertion can alter dependency/condition behavior.
- Study notes: Read with `vc4_qir.h` side-by-side; verify how op metadata (`nsrc`, side effects) drives DCE/scheduling/lowering logic.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir.h`
- Purpose: QIR public contract: IR enums, compile/context structs, helper macros/inlines, pass declarations, and utility iteration macros.
- Important symbols/configuration: `enum qfile`, `enum qop`, `enum quniform_contents`, `struct qreg`, `struct qinst`, `struct qblock`, `struct vc4_compile`, ALU macro generators (`QIR_ALU*`), payload helpers (`QIR_PAYLOAD`), pack/unpack helpers.
- Dependencies: NIR headers, VC4 screen/QPU/kernel packet headers, Gallium types.
- Integration role: Type/ABI layer binding all VC4 compiler passes; most files depend on these struct layouts and helper inlines.
- Risks: Large shared `vc4_compile` state increases coupling; magic sentinel values (`VC4_NIR_*`) and packed bit semantics are easy to misuse.
- Study notes: Treat as architecture map; build a quick symbol index for `vc4_compile` fields and where each field is produced/consumed.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir_emit_uniform_stream_resets.c`
- Purpose: Inserts per-block uniform stream address resets required by kernel branch validation and uniform-stream correctness across CFG.
- Important symbols/configuration: `qir_emit_uniform_stream_resets()`, `QOP_UNIFORMS_RESET`, `QUNIFORM_UNIFORMS_ADDRESS`, `block_reads_any_uniform()`.
- Dependencies: QIR IR helpers, hash/list/maths utilities.
- Integration role: Late QIR pass after scheduling, before final QPU emission, ensuring block-entry uniform pointer correctness.
- Risks: Uniform count bookkeeping must exactly track in-order uniform reads; insertion policy (non-entry blocks + exit) is correctness-critical.
- Study notes: Verify interaction with `qir_reorder_uniforms()` and branch-heavy shaders; inspect emitted prologue instructions per block in QIR dump.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir_live_variables.c`
- Purpose: Computes temp live intervals (`temp_start`/`temp_end`) and per-block def/use/live bitsets for register allocation and shaderdb pressure metrics.
- Important symbols/configuration: `qir_calculate_live_intervals()`, `qir_setup_def_use()`, `qir_live_variables_dataflow()`, `qir_compute_start_end()`, `partial_update_state` for conditional/packed partial writes.
- Dependencies: QIR core, Mesa bitset/register-allocate utilities.
- Integration role: Analysis pass feeding register-pressure-aware decisions and downstream allocation/scheduling behavior.
- Risks: Partial-write/conditional-definition modeling is subtle; SF can invalidate complement-pair assumptions (`sf_state_clear`); mistakes inflate live ranges or cause miscompiles.
- Study notes: Reproduce a small block with conditional packed writes and confirm `def` detection reaches full-channel coverage.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir_lower_uniforms.c`
- Purpose: Rewrites instructions that reference multiple distinct uniforms by hoisting selected uniforms into temps via MOVs.
- Important symbols/configuration: `qir_lower_uniforms()`, `qir_get_instruction_uniform_count()`, `is_lowerable_uniform()`, greedy “most common uniform” selection using hash-table counts.
- Dependencies: QIR helpers and Mesa hash utilities.
- Integration role: Pre-codegen legality/performance prep pass to simplify uniform access constraints before scheduling/emission.
- Risks: Can increase register pressure due to inserted MOVs; relies on correctly excluding implicit texture sideband uniform operands.
- Study notes: Compare QIR before/after on shaders with many uniform-heavy ALU ops; inspect whether per-block MOV duplication is acceptable for RA.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir_schedule.c`
- Purpose: Per-block DAG list scheduler that reorders QIR instructions to reduce pressure while preserving hazards/dependencies.
- Important symbols/configuration: `schedule_node/state`, `calculate_forward_deps()`, `calculate_reverse_deps()`, texture FIFO hazard tracking (`tfreq/tfrcv`), `choose_instruction()` heuristics, `latency_between()`.
- Dependencies: QIR semantics and Mesa DAG utility.
- Integration role: Late QIR optimization before uniform-reset emission and backend encoding.
- Risks: Hazard modeling is complex (THRSW, TLB locking, texture FIFOs, flags); heuristic choices may trade throughput vs pressure unpredictably.
- Study notes: Validate with debug dumps enabled (`debug` path) to see DAG heads and chosen instruction order on texture-heavy fragment shaders.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qir_validate.c`
- Purpose: Debug-mode structural validator for QIR correctness invariants.
- Important symbols/configuration: `qir_validate()`, `fail_instr()`, checks for SSA reassignment, file legality, stage-restricted sources, texture op requirements (`QFILE_TEX_S_DIRECT` must be `QOP_ADD`, implicit tex uniform source presence).
- Dependencies: QIR and QPU helper (`qpu_encode_small_immediate`).
- Integration role: Safety net invoked during optimization (`OPTPASS`) to catch pass-introduced illegal IR early.
- Risks: Compiled out in non-debug builds (`#if !MESA_DEBUG`), so release relies on pass correctness without this guardrail.
- Study notes: Useful for developing new QIR passes; add tests that intentionally break invariants and confirm validator catches them in debug builds.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qpu.c`
- Purpose: Low-level QPU instruction constructor/encoder/merger utilities and serialization of final 64-bit instructions.
- Important symbols/configuration: `qpu_*` builders (`qpu_a_MOV`, `qpu_m_alu2`, `qpu_branch`, immediate loads), `qpu_merge_inst()`, `qpu_num_sf_accesses()`, `qpu_encode_small_immediate()`, `qpu_serialize_one_inst()`.
- Dependencies: `vc4_qpu_defines.h`, QIR types, Mesa helpers.
- Integration role: Backend encoding layer translating scheduled/legal QIR choices into binary QPU instruction words.
- Risks: Bitfield merge logic is intricate (WS/PM/pack/unpack/mux conflicts); wrong merges can silently corrupt semantics; many assert-driven assumptions.
- Study notes: Step through `qpu_merge_inst()` with representative ADD+MUL pairings and special-file accesses to internalize merge failure modes.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qpu.h`
- Purpose: Public API/header for QPU encoding, helper register constructors, ALU wrapper inlines, disassembly/validation prototypes.
- Important symbols/configuration: `struct qpu_reg`, `qpu_ra/rb/rn`, special register helpers (`qpu_unif`, `qpu_vary`, `qpu_tlbc`), ALU macro wrappers (`A_ALU*`, `M_ALU*`), condition complement helper.
- Dependencies: util math/log, `vc4_qpu_defines.h`.
- Integration role: Shared frontend for all code paths that construct or inspect QPU instructions.
- Risks: Inline wrappers can hide low-level constraints; header/API must remain synchronized with `vc4_qpu.c` behavior and hardware definitions.
- Study notes: Use as quick opcode/register construction reference while reading scheduler/emitter code.

## `sources/graphics/mesa/src/gallium/drivers/vc4/vc4_qpu_defines.h`
- Purpose: Canonical VC4 QPU ISA enums and bitfield macros used for encoding/decoding instruction words.
- Important symbols/configuration: opcode enums (`qpu_op_add/mul`), register file addresses (`qpu_raddr/waddr`), signal/cond/pack/unpack enums, field masks/shifts (`QPU_*_MASK/SHIFT`), field helpers (`QPU_SET_FIELD`, `QPU_GET_FIELD`, `QPU_UPDATE_FIELD`).
- Dependencies: basic asserts/macros.
- Integration role: Hardware contract layer consumed by QPU encoder, disassembler, validator, and merge logic.
- Risks: Any enum or mask mismatch breaks encoding globally; macro misuse can produce invalid instructions with subtle runtime failures.
- Study notes: Keep a condensed ISA cheat-sheet from this file (signals, special r/w addresses, conds, packing) for faster debugging of generated instruction words.

