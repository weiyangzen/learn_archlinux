# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeMIPS_common.c

Source group: `group-014023-d6d487122075`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeMIPS_common.c`

- **Purpose**: Core MIPS backend for SLJIT JIT emission, shared by 32-bit and 64-bit MIPS via `#include "sljitNativeMIPS_32.c"` or `sljitNativeMIPS_64.c`. It defines instruction encoding, register maps, feature detection, code finalization/patching, prologue/epilogue emission, integer/FP ops, jumps, memory ops, and atomics.
- **Important symbols/config**: `reg_map`, `freg_map`, `TMP_REG1..3`, `PIC_ADDR_REG`, `EQUAL_FLAG`/`OTHER_FLAG`, opcode macros (`HI/LO/S/T/D/...`), `CPU_FEATURE_*`, patch flags (`PATCH_B`, `PATCH_J`, `PATCH_ABS32`, `PATCH_ABS48`), and many `SLJIT_MIPS_REV` / `SLJIT_CONFIG_MIPS_32/64` compile-time branches.
- **CPU/runtime feature logic**: `get_cpu_features()` merges compile-time FPU availability with runtime probing (`cfc1`, optional `prctl(PR_GET_FP_MODE)`, odd-SP register probe) to determine FPU, FP64, and FR mode support.
- **Code generation pipeline**: `sljit_generate_code()` copies buffered instructions, resolves labels/jumps/consts, chooses jump form with `detect_jump_type()`, patches branches/jumps/absolute addresses, flips W^X flags, and flushes I-cache (`SLJIT_CACHE_FLUSH` / GCC workaround wrapper).
- **Control-flow integration**: jump/cmp/select APIs (`sljit_emit_jump`, `sljit_emit_cmp`, `sljit_emit_ijump`, `sljit_emit_select`, `sljit_emit_fselect`) heavily account for MIPS delay-slot constraints and branch encoding differences across ISA revisions.
- **Data-path integration**: `emit_op` + `emit_single_op` implement most scalar ops and flag behavior; `emit_op_mem/getput_arg` provide address formation and small locality cache (`compiler->cache_arg/cache_argw`) for repeated memory operands.
- **ABI/frame handling**: `sljit_emit_enter`, `sljit_set_context`, `emit_stack_frame_release`, return helpers manage saved GPR/FPR layout, stack alignment differences (16 vs 32-byte), and argument materialization from ABI register/stack locations.
- **Risks**: high macro/flag density makes regressions subtle (especially flag semantics and delay slots), runtime FR detection path is platform-sensitive, and jump rewriting relies on strict address-range assumptions; patching requires exact instruction templates.
- **Study notes**: best reading path is `emit_op` → `emit_single_op`, then `sljit_emit_cmp/jump` and `detect_jump_type`, then `sljit_generate_code`. Keep `SLJIT_MIPS_REV` and `MIPS32 vs MIPS64` conditionals in view while tracing behavior.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativePPC_32.c`

- **Purpose**: PPC32-specific lowering helpers for SLJIT: immediate loading, single-op instruction selection, constant emission, FP/int conversion helpers, register<->FP copy helpers, and runtime jump target patching.
- **Important symbols/config**: `load_immediate`, `emit_single_op`, `emit_const`, `sljit_emit_fop1_conv_f64_from_sw`, `sljit_emit_fop1_conv_f64_from_uw`, `sljit_emit_fset64`, `sljit_emit_fcopy`, `sljit_set_jump_addr`; uses `ALT_FORM*`/`ALT_SET_FLAGS` modes from shared PPC logic.
- **Instruction strategy**: chooses compact PPC forms (`ADDI/ADDIS/ORI`, `RLWINM`, `EXTSB/EXTSH`, `CNTLZW`, etc.) and immediate-specialized variants for ALU ops to reduce emitted instruction count.
- **FP conversion approach**: uses stack scratch + IEEE754 “magic constant” techniques (building `2^53 + x` forms) for integer-to-float conversion paths instead of relying on newer ISA-only direct conversion ops.
- **Integration role**: supplies PPC32 implementations expected by the common PPC backend path; shared logic delegates architecture-sensitive pieces here.
- **Dependencies**: relies on shared SLJIT compiler state, opcode macros, temp registers, and stack scratch offsets (`TMP_MEM_OFFSET*`) defined outside this file.
- **Risks**: correctness depends on precise scratch-stack conventions and endianness-consistent word layout; ALT form flag combinations are dense and easy to mis-handle when modifying arithmetic/flag behavior.
- **Study notes**: validate `emit_single_op` case-by-case against SLJIT opcode semantics; then inspect conversion helpers and `sljit_set_jump_addr` assumptions (expects `ADDIS` + `ORI` sequence layout).

---

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativePPC_64.c`

- **Purpose**: PPC64-specific arch layer for SLJIT with richer immediate materialization, 32/64-bit mixed-width ALU handling, ABI arg shuffling support, FP conversions, const emission, and jump-address patching.
- **Important symbols/config**: `load_immediate` (multi-path 64-bit constructor using CLZ), `emit_single_op` with `ALT_SIGN_EXT`/`ALT_FORM*`, `call_with_args`, `emit_const`, FP conversion helpers, `sljit_set_jump_addr`.
- **Immediate synthesis**: `load_immediate` is optimized and branchy, selecting short encodings for small/32-bit values and using `cntlzd` + rotate/shift composition for general 64-bit constants.
- **Width semantics**: many ops explicitly distinguish word vs doubleword behavior; helper macros (`UN_EXTS`, `BIN_EXTS`, `BIN_IMM_EXTS`) enforce sign-extension correctness for 32-bit ops on 64-bit registers.
- **FP conversion approach**: uses `FCFID`-based flows and special handling for unsigned cases (including branch path for high-bit-set values) to preserve precision/semantics across U32/U64 and S32/S64 sources.
- **Integration role**: architecture-specific backend half for PPC64, paired with shared PPC frontend/lowering logic.
- **Dependencies**: requires GCC-style inline asm support for `cntlzd` (`ASM_SLJIT_CLZ`); uses shared opcode/macro infrastructure and temp stack slots.
- **Risks**: portability/compiler constraints around inline asm syntax, complexity in sign-extension flag combinations, and hardcoded patch template assumptions in `sljit_set_jump_addr` (5-instruction materialization layout).
- **Study notes**: focus first on `load_immediate` and `emit_single_op` flag interactions, then `call_with_args` register movement rules, then FP unsigned conversion branches and jump patch invariants.

