# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeARM_T2_32.c

Source group: `group-014021-7e0f2bcbddac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeARM_T2_32.c`

**Purpose**
- ARM Thumb-2 32-bit backend for SLJIT (stack-less JIT), emitting machine code for integer, FP, SIMD, control flow, calls, and atomic ops.
- Converts SLJIT IR-style API calls (`sljit_emit_op*`, `sljit_emit_jump/call`, etc.) into Thumb16/Thumb32 encodings and final executable code.

**Important symbols/configuration**
- Register maps and temp registers: `reg_map`, `freg_map`, `freg_ebit_map`, `TMP_REG1/2`, `TMP_PC`, `TMP_FREG1/2`.
- Encoding helpers/macros: `RD3/RN3/RM3`, `RD4/RN4/RM4`, `IMM*`, `COPY_BITS`, large opcode constant table (`ADD_W`, `MOVW`, `VADD_F32`, etc.).
- Core emit primitives: `push_inst16`, `push_inst32`, `load_immediate`, `emit_op_imm`, `emit_op_mem`, `emit_fop_mem`.
- Code finalization pipeline: `reduce_code_size` → `sljit_generate_code` → jump/address patching (`detect_jump_type`, `generate_jump_or_mov_addr`) → cache flush + W^X toggling.
- ABI/feature conditionals:
  - `__SOFTFP__` vs hard-float argument/return handling.
  - `__ARM_FEATURE_IDIV` / `__ARM_ARCH_EXT_IDIV__` for hardware divide fallback.
  - `__ARM_NEON` for some immediate FP/SIMD materialization fast paths.
  - `_WIN32` stack probing path in prologue.
  - `SLJIT_ARGUMENT_CHECKS` debug validators for FP/SIMD register ranges.

**Dependencies**
- Relies on SLJIT core infrastructure/types/macros from other files: compiler state, buffer allocators (`ensure_buf`, `ensure_abuf`), label/jump/const linked lists, executable allocator, cache/WX macros, argument validators/checkers.
- Uses platform/runtime helper div routines when IDIV is unavailable (`__aeabi_*divmod` or `__rt_*div`).

**Integration role**
- Backend implementation of public SLJIT API entry points for this architecture (`sljit_emit_enter/return`, `sljit_emit_op*`, `sljit_emit_fop*`, SIMD/atomic/mem ops, call/jump emission, constant/jump patch APIs).
- Lives under PCRE2’s bundled `sljit` in Qt’s `qtbase`, so regex JIT paths on ARM Thumb2 depend on its correctness/perf.
- Handles both codegen-time emission and post-allocation fixups for reloc-like jump/const patching.

**Risks / fragile areas**
- Immediate/jump range logic is dense and sensitive (`get_imm`, jump patch types 1..6, ADR-like shortening); off-by-one/PC-bias mistakes can misbranch.
- Mixed 16/32-bit instruction sizing plus late shrinking (`reduce_code_size`) raises maintenance risk.
- ABI split (softfp/hardfp) and Windows stack-probe path are easy to regress if touched without platform tests.
- Runtime patching APIs (`sljit_set_jump_addr`, `sljit_set_const`) require strict W^X/cache ordering correctness.
- Some features intentionally unsupported (e.g., atomic CAS path), callers must handle `SLJIT_ERR_UNSUPPORTED`.

**Study notes**
- Best reading order:
  1. Register/encoding macros and opcode constants.
  2. Low-level emitters (`push_inst*`, immediate loaders).
  3. Integer/memory op selectors (`emit_op_imm`, `emit_op_mem`).
  4. Prologue/epilogue (`sljit_emit_enter`, `emit_stack_frame_release`).
  5. Jump/call generation and code finalization (`reduce_code_size`, `sljit_generate_code`).
  6. FP/SIMD/atomic specialized paths.
- For modifications, validate at least: short/long conditional branches, large stack frames, softfp/hardfp calls, SIMD lane ops, and runtime patching APIs.

