# Research: sources/graphics/mesa/src/amd/compiler/aco_optimizer_postRA.cpp

Source group: `group-020718-bbbadb1224ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/aco_optimizer_postRA.cpp`
- **Purpose**: Post-register-allocation peephole optimizer for ACO IR. It does a forward transform pass plus cleanup pass to remove dead/rewritten instructions after RA.
- **Important symbols/config**:
  - `pr_opt_ctx`: per-pass state (`uses`, register-writer table `instr_idx_by_regs`, current block/instr cursor).
  - Sentinel `Idx` values: `not_written_yet`, `const_or_undef`, `overwritten_untrackable`, `overwritten_unknown_instr`.
  - Register-space assumptions: SGPR up to 127 tracked subset, VGPR base `256`, max register slots `512`.
  - Core transforms: `try_apply_branch_vcc`, `try_optimize_to_scc_zero_cmp`, `try_optimize_scc_nocompare`, `try_combine_dpp`, `try_reassign_split_vector`, `try_eliminate_scc_copy`, `try_optimize_branching_sequence`, `try_skip_const_branch`.
- **Dependencies**:
  - `aco_ir.h` IR types/helpers (`Instruction`, `Operand`, `Definition`, opcodes, `needs_exec_mask`, DPP/VOP helpers, etc.).
  - `dead_code_analysis()` for initial use counts and dead elimination decisions.
- **Integration role**:
  - Runs as `optimize_postRA(Program*)` after RA; mutates instruction streams and temp use counts, then compacts blocks.
  - Bridges RA imperfections (copy patterns, exec/scc/vcc sequences, split-vector register propagation) with backend-friendly forms.
- **Risks/constraints**:
  - Deliberately conservative around subdword tracking, loop headers, calls, exec overwrites, inactive-lane semantics.
  - Some rewrites can violate ideal register-assignment constraints (noted explicitly in split-vector propagation).
  - Architecture gates (e.g., GFX level checks, VOPC/v_cmpx behavior differences) are critical for correctness.
- **Study notes**:
  - Read `save_reg_writes` + `last_writer_idx` + `is_overwritten_since` first; they define legality for nearly all peepholes.
  - `try_optimize_branching_sequence` is the most complex high-impact path (exec-copy elimination/reassignment, loop-header saveexec hoist).
  - `ctx.uses` updates are central; each rewrite balances producer/consumer counts to keep cleanup pass safe.

## `sources/graphics/mesa/src/amd/compiler/aco_print_asm.cpp`
- **Purpose**: Disassembles emitted machine code and prints annotated assembly with block labels and binary words.
- **Important symbols/config**:
  - `get_referenced_blocks()` + `print_block_markers()` map instruction offsets to `BB#`.
  - Two backends:
    - LLVM disassembler path (`print_asm_llvm`) for GFX8+ when available.
    - CLRX external tool path (`print_asm_clrx`) fallback/non-LLVM environments.
  - `disasm_instr()` contains targeted decode workarounds for known LLVM decode gaps/edge encodings.
- **Dependencies**:
  - `aco_ir.h`, `amd_family.h`.
  - Optional LLVM C/MC disasm APIs under `AMD_LLVM_AVAILABLE`.
  - External `clrxdisasm` binary on non-Windows fallback path.
- **Integration role**:
  - `check_print_asm_support()` probes runtime availability.
  - `print_asm()` is the entrypoint used by debug tooling to inspect generated ISA and constant-data payload.
- **Risks/constraints**:
  - CLRX path shells out (`popen/system`) and uses temp files; environment/tooling availability affects output.
  - Device-name mapping (`to_clrx_device_name`) is incomplete by design for newer gfx/families; unsupported combos return null.
  - Disassembler mismatch handling is heuristic for some opcodes, so new ISA patterns may need updates.
- **Study notes**:
  - Compare LLVM and CLRX output logic to understand block-label reconstruction and repeat suppression.
  - `disasm_instr()` is the maintenance hotspot when LLVM decode behavior changes across versions.

## `sources/graphics/mesa/src/amd/compiler/aco_print_ir.cpp`
- **Purpose**: Pretty-printer for ACO IR/program state across compilation stages, including operands, defs, block metadata, instruction-format-specific fields, and constant data.
- **Important symbols/config**:
  - Core printers: `aco_print_operand`, `aco_print_instr`, `aco_print_block`, `aco_print_program`.
  - Rich format decoding in `print_instr_format_specific()` (SOPP waits, sendmsg, SMEM/VMEM flags, MIMG/MTBUF/EXP metadata, DPP/SDWA annotations, sync/cache fields).
  - Helpers for register naming (`print_physReg`), reg-class display, reduction-op names (`reduce_ops`).
  - Output flags influence verbosity (`print_live_vars`, `print_perf_info`, `print_kill`, `print_no_ssa`).
- **Dependencies**:
  - `aco_builder.h`, `aco_ir.h`, AMD register/constants headers (`ac_shader_util.h`, `amdgfxregs.h`).
- **Integration role**:
  - Main human-facing IR introspection layer for compiler debugging and validation between passes.
  - Encodes many architecture/version-specific textual conventions that match ACO internals.
- **Risks/constraints**:
  - High coupling to opcode/format enums and cache/sync encodings; drift causes misleading debug output.
  - Many per-format branches; new opcode formats/features require explicit printer updates.
- **Study notes**:
  - Start from `aco_print_instr()` control flow, then dive into `print_instr_format_specific()` cases relevant to your target ISA path.
  - Useful for cross-checking post-RA/post-lowering transformations from optimizer passes.

## `sources/graphics/mesa/src/amd/compiler/aco_reduce_assign.cpp`
- **Purpose**: Pre-RA setup pass that inserts linear VGPR lifetime markers for reduction-like pseudo ops that need WWM-safe temporaries.
- **Important symbols/config**:
  - Entry: `setup_reduce_temp(Program*)`.
  - Tracks blocks containing reductions/interp-permlane ops (`hasReductions`) and max temp class size (`maxSize` 1 or 2 dwords).
  - Inserts `p_start_linear_vgpr` and `p_end_linear_vgpr` around top-level regions; wires created temps into reduction operands.
  - `need_vtmp` logic depends on reduction op kind, cluster size, and gfx level.
- **Dependencies**:
  - `aco_ir.h` IR model and opcode definitions.
  - RA contract: this pass prepares operand temps so RA can allocate needed linear VGPRs correctly.
- **Integration role**:
  - Runs immediately before RA per file comment; modifies pseudo reduction instructions and control-region prologue/epilogue placement.
- **Risks/constraints**:
  - Placement relies on top-level block boundaries and `p_logical_end` search; CFG/layout assumptions matter.
  - Heuristic `need_vtmp` matrix is architecture/op-specific and can require updates for new hardware semantics.
  - Iteration/insertion logic mutates instruction vectors in-place; correctness depends on careful iterator handling.
- **Study notes**:
  - Validate where `inserted_at` / `vtmp_inserted_at` are updated; that governs reuse vs reinsertion of linear VGPR temps.
  - Review reduction op tables with this pass to ensure operand slot conventions stay aligned.

