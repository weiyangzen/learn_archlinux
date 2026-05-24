# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeARM_64.c

Source group: `group-014020-e0ccaa1a421b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeARM_32.c`

- **Purpose**
  - ARM32 backend for SLJIT: lowers SLJIT IR ops (`sljit_emit_op*`, jumps, calls, mem/fp/simd/atomic ops) into ARMv6/ARMv7 machine code.
  - Handles full code-finalization pass in `sljit_generate_code`, including label/jump/const patching and executable-memory write/flush flow.
  - Exposes platform/capability probes (`sljit_get_platform_name`, `sljit_has_cpu_feature`).

- **Important symbols/configuration**
  - ABI and arch selection: `__SOFTFP__`, `SLJIT_CONFIG_ARM_V6`, `SLJIT_CONFIG_ARM_V7`.
  - Register mapping: `reg_map`, `freg_map`, `freg_ebit_map`, plus temp regs (`TMP_REG1/2`, `TMP_PC`, float temps).
  - Instruction encodings as constants (`ADD`, `BLX`, `VMOV`, `LDREX`, etc.) and emit macros (`RD/RN/RM`, `EMIT_DATA_TRANSFER`, `EMIT_FPU_OPERATION`).
  - ARMv6 literal-pool machinery: `push_cpool`, `push_inst_with_literal`, `patch_pc_relative_loads`, `resolve_const_pool_index`.
  - Jump/const rewriting: `detect_jump_type`, `set_jump_addr`, `set_const_value`, `mov_addr_get_length`.
  - Prologue/epilogue logic: `sljit_emit_enter`, `emit_stack_frame_release`, `sljit_emit_return_*`.
  - Core integer immediate strategy: `get_imm`, `compute_imm`, `load_immediate`, `emit_op`.

- **Dependencies**
  - Core SLJIT runtime/helpers from surrounding sources: buffer allocators (`ensure_buf`, `ensure_abuf`), executable allocator, label/jump/const bookkeeping, argument check macros, W^X/cache macros (`SLJIT_UPDATE_WX_FLAGS`, `SLJIT_CACHE_FLUSH`).
  - Toolchain/runtime division helpers on ARM32 (`__aeabi_uidivmod`, `__aeabi_idivmod`) for software div/mod paths.
  - Compile-time feature hooks (`SLJIT_IS_FPU_AVAILABLE`, argument-check toggles, SIMD/atomic feature macros).

- **Integration role**
  - This is the architecture-specific emission layer used by PCRE2’s embedded SLJIT JIT when targeting 32-bit ARM.
  - Receives architecture-neutral SLJIT IR API calls and emits concrete ARM instructions, preserving ABI rules and patchability (rewritable jumps/constants).

- **Risks / sharp edges**
  - ARMv6 constant-pool distance/alignment logic is complex; incorrect pool flush timing can corrupt PC-relative loads.
  - Runtime patching (`sljit_set_jump_addr`, `sljit_set_const`) relies on strict instruction layout assumptions.
  - Softfp vs hardfp calling-convention paths diverge substantially; ABI mismatch is high-risk.
  - Correctness depends on cache flush + W^X transitions after code mutation.
  - Many fast paths depend on encoded immediate forms; edge constants can fall into slower multi-instruction/literal paths.

- **Study notes**
  - Best reading order: register maps/instruction macros -> `emit_op_mem`/`emit_op` -> prologue/epilogue -> jump emission -> `sljit_generate_code`.
  - For ARMv6, track `compiler->cpool_*` fields through both emit-time and finalize-time passes.
  - Compare `sljit_emit_call` and `sljit_emit_icall` under `__SOFTFP__` to understand argument reshuffling.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeARM_64.c`

- **Purpose**
  - ARM64 backend for SLJIT: emits AArch64 code for integer/fp/simd/memory/control-flow operations and finalizes relocatable/rewritable code.
  - Implements branch-form optimization and address materialization choices during final pass (`reduce_code_size`, `detect_jump_type`, `generate_jump_or_mov_addr`).
  - Provides platform/capability exposure (`sljit_get_platform_name`, `sljit_has_cpu_feature`, `sljit_cmp_info`).

- **Important symbols/configuration**
  - Atomic capability marker: `__ARM_FEATURE_ATOMICS` (`ARM_ATOMIC_INFO`, CAS/LSE support paths).
  - Register mapping: `reg_map`/`freg_map`, temp GP/FP regs (`TMP_REG1/2`, `TMP_LR`, `TMP_FP`).
  - A64 opcode constants (`ADDI`, `BLR`, `FCVT`, `LDXR/STXR`, `CAS`, SIMD ops).
  - Immediate encoders: `logical_imm`, `load_immediate`, `emit_imm64_const`.
  - Jump/mov-addr shrinking/patch flags: `PATCH_COND`, `PATCH_B`, `PATCH_B32`, `PATCH_ABS48`, `PATCH_ABS64`.
  - Core emitters: `emit_op_imm`, `emit_op_mem`, `emit_fop_mem`, SIMD emit functions, atomic load/store functions.
  - Runtime patchers: `sljit_set_jump_addr`, `sljit_set_const`.

- **Dependencies**
  - Same shared SLJIT infrastructure as ARM32: buffer management, metadata lists, executable allocator, W^X/cache maintenance, argument validation macros.
  - A64 feature macros for atomic path selection (`CAS*` vs `LDXR/STXR` loops style primitives).

- **Integration role**
  - Architecture backend for SLJIT when PCRE2 JIT targets AArch64.
  - Converts generic SLJIT operations into compact A64 sequences, then patches final control-flow/constant forms after label resolution.

- **Risks / sharp edges**
  - Multi-form branch/address generation is dense; wrong range classification can mispatch jumps.
  - Immediate encoding logic (`logical_imm` + MOVZ/MOVN/MOVK fallbacks) is correctness-critical for constants.
  - Atomic behavior differs with/without LSE (`__ARM_FEATURE_ATOMICS`), increasing behavioral matrix.
  - Stack frame construction has platform-specific behavior (`_WIN32` probing path) and alignment constraints.
  - Runtime patch routines assume exact instruction templates at patch sites.

- **Study notes**
  - Start with `reduce_code_size` + `detect_jump_type` + `generate_jump_or_mov_addr` to understand final code shaping.
  - Then review `emit_op_imm` for most integer-op lowering decisions.
  - For atomics, read load/store pairs with and without `SLJIT_ATOMIC_USE_LS` to map LSE vs exclusive-monitor strategies.

