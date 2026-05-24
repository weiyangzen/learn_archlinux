# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeX86_64.c

Source group: `group-014026-1aeb6224be9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeS390X.c`

- **Purpose:** s390x backend for SLJIT: maps SLJIT IR ops to IBM Z instructions, handles ABI prologue/epilogue, jumps/labels/constants patching, FP/SIMD, and atomic ops.
- **Important symbols/configuration:**
  - Register maps: `reg_map`, `freg_map`, `gpr()`, temporary regs `tmp0/tmp1`.
  - Feature detection: `have_facility_static`, `have_facility_dynamic`, `have_eimm/have_ldisp/...`, `getauxval(AT_HWCAP)`, `stfle`.
  - Instruction builders/macros: `SLJIT_S390X_RR/RRE/RIA/RILA/RXA/RXYA/...`, `push_inst`.
  - Codegen core: `sljit_generate_code` (instruction serialization, literal pool, jump patching).
  - ABI entry/exit: `sljit_emit_enter`, `emit_stack_frame_release`, `sljit_emit_return_*`.
  - Condition logic: `get_cc`, `update_zero_overflow`.
- **Dependencies:** SLJIT core helpers (`ensure_buf`, `ensure_abuf`, `check_*`, `reverse_buf`, label/jump structs), Linux auxv/HWCAP, platform assembler, cache/W^X macros.
- **Integration role:** This is the architecture leaf implementing SLJIT public API hooks (`sljit_emit_op*`, `sljit_emit_jump/call`, FP/SIMD/atomic APIs) used by PCRE2 JIT when built for s390x.
- **Risks:**
  - ABI-sensitive register usage (`r12/r13` warnings in comments) and mixed legacy naming (`tmp0/tmp1` TODOs).
  - Range-sensitive addressing/immediates (12/20/32-bit paths) can be fragile in edge cases.
  - Runtime feature caches use static mutable state without explicit synchronization.
  - Complex jump/literal-pool rewriting (`PATCH_POOL`, `PATCH_IMM32`) is correctness-critical.
- **Study notes:** Start tracing `sljit_emit_op2` and `sljit_generate_code`; then map facility guards (`have_*`) to each emitted instruction family.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeX86_32.c`

- **Purpose:** 32-bit x86 backend for SLJIT, covering instruction encoding, calling convention setup, call/tail-call marshalling, frame management, select/cmov, mem pair moves, and FP move/constant helpers.
- **Important symbols/configuration:**
  - Encoders: `emit_x86_instruction`, `emit_vex_instruction`, `emit_do_imm`.
  - Prologue/epilogue: `sljit_emit_enter`, `emit_stack_frame_release`, `sljit_emit_return_*`.
  - Call machinery: `call_get_stack_size`, `call_with_args`, `tail_call_with_args`, `post_call_with_args`.
  - Feature/OS branches: `_WIN32` stack probing logic, `emit_endbranch`, shadow stack handling in `skip_frames_before_return`.
- **Dependencies:** Shared SLJIT x86 macros/tables (`reg_map`, `freg_map`, opcode constants, `EMIT_MOV`, `BINARY_IMM32`, `emit_groupf`), CPU feature flags (CMOV/SSE/SSE4.1/CET).
- **Integration role:** Implements the SLJIT API for 32-bit targets, including ABI-specific argument reshaping and tail-call stack transformations used by higher SLJIT layers.
- **Risks:**
  - Dense manual encoding logic (ModRM/SIB/displacement sizing) is high regression risk.
  - Complex tail-call stack rewrites are ABI- and offset-sensitive.
  - Multiple code paths by OS/feature (`_WIN32`, CMOV availability, SSE variants) increase test matrix.
- **Study notes:** Validate argument-path logic first (`SLJIT_ENTER_REG_ARG`, `CALL_RETURN`), then inspect immediate/memory encoding edge cases in `emit_x86_instruction`.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeX86_64.c`

- **Purpose:** 64-bit x86 backend for SLJIT: REX/VEX-capable instruction encoding, prologue/epilogue by ABI, call argument shuffling, far jump/materialized-address handling, FP helper ops, and shadow-stack-aware return prep.
- **Important symbols/configuration:**
  - Encoders: `emit_x86_instruction`, `emit_vex_instruction`, `emit_load_imm64`, `emit_do_imm32`.
  - Jump patch helpers: `detect_far_jump_type`, `generate_mov_addr_code`.
  - Frame logic: `sljit_emit_enter`, `emit_stack_frame_release`, `sljit_emit_return_*`.
  - ABI splits: `_WIN64` vs non-Windows in argument mapping and saved FP register handling.
  - Mode toggling: `compiler->mode32` controls operand width behavior in mixed 32/64 operations.
- **Dependencies:** Shared x86 backend constants/macros and SLJIT core APIs; CPU feature checks (CMOV/CET shadow stack); platform ABI conventions.
- **Integration role:** Primary SLJIT implementation for x86-64 JIT emission, including relocatable jumps/constants and function call interop.
- **Risks:**
  - REX/VEX and operand-size interactions are subtle; small encoding mistakes can corrupt codegen.
  - Jump/address patch transformations (`PATCH_MD`, `PATCH_MW`) depend on precise size accounting.
  - `mode32` state transitions must stay consistent across helper calls.
- **Study notes:** Follow control flow from `sljit_emit_call/icall` into `call_with_args`, then inspect far-jump/mov-addr rewrite paths for relocation correctness.

