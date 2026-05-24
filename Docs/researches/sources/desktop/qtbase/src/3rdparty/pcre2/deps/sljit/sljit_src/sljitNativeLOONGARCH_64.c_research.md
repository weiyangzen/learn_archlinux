# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeLOONGARCH_64.c

Source group: `group-014022-9e4619566060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeLOONGARCH_64.c`

- **Purpose:** LoongArch64 SLJIT backend that lowers SLJIT IR ops into 32-bit LoongArch machine instructions, including integer/FP/SIMD/atomic ops, prologue/epilogue, branches/jumps, constant materialization, and final executable code emission/patching.
- **Important symbols/configuration:**
  - Register mapping and temporaries: `reg_map`, `freg_map`, `TMP_REG*`, `EQUAL_FLAG`, `OTHER_FLAG`.
  - Encoding macros: `RD/RJ/RK/...`, `IMM_I*`, `OPC_*`, large instruction opcode table (`ADD_D`, `JIRL`, `FADD_D`, `VLD`, etc.).
  - CPU feature probing: `get_cpu_features()`, `cpucfg`, `getauxval(AT_HWCAP)`, `LOONGARCH_HWCAP_LSX/LASX`, `LOONGARCH_SUPPORT_AMCAS`.
  - Jump/link-time relaxation logic: `reduce_code_size`, `detect_jump_type`, `mov_addr_get_length`, `load_addr_to_reg`.
- **Dependencies:**
  - SLJIT core runtime/compiler internals (`ensure_buf`, `ensure_abuf`, `set_jump`, `set_label`, `allocate_executable_memory`, `SLJIT_UPDATE_WX_FLAGS`, `SLJIT_CACHE_FLUSH`, check macros).
  - Linux auxv API via `<sys/auxv.h>` for LSX/LASX detection.
- **Integration role:** This is the architecture-specific execution engine used by SLJIT inside PCRE2’s JIT path when targeting LoongArch64; it connects generic SLJIT op APIs (`sljit_emit_op*`, `sljit_emit_fop*`, `sljit_emit_simd_*`, `sljit_emit_atomic_*`) to concrete ISA bytes.
- **Risks:**
  - Very high sensitivity to bitfield/immediate encoding correctness (single mask/shift mistakes break runtime codegen).
  - Jump shrinking/patching is complex and stateful (`PATCH_B/J/REL32/ABS*`), so address-diff edge cases are critical.
  - SIMD/atomic paths branch on runtime capabilities; mismatched feature checks vs emitted opcodes can fault on unsupported CPUs.
  - Maintainability nits visible in snippet (e.g., duplicated condition check in `sljit_emit_simd_lane_mov`, duplicated `FMOV_*` defines).
- **Study notes:**
  - Read in this order: instruction encoding macros → `push_inst` → `emit_op/emit_single_op` → `sljit_generate_code` patch flow.
  - For control flow correctness, trace one conditional jump through `sljit_emit_jump` → `reduce_code_size` → `detect_jump_type` → `load_addr_to_reg`.
  - For platform support, focus on `sljit_has_cpu_feature`, SIMD gates, and atomic LL/SC vs AMCAS fallback logic.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeMIPS_32.c`

- **Purpose:** 32-bit MIPS backend helpers for constants, FP register transfers, jump-address patching, and call argument marshaling/call emission with ABI and delay-slot handling.
- **Important symbols/configuration:**
  - FP/sign manipulation: `emit_copysign`.
  - Immediate/constant emitters: `load_immediate`, `emit_const`.
  - FP transfer APIs: `sljit_emit_fset64`, `sljit_emit_fcopy`.
  - Runtime patching: `sljit_set_jump_addr` patches `LUI/ORI`.
  - Call ABI shuffling: `call_with_args`, used by `sljit_emit_call`/`sljit_emit_icall`.
  - CPU feature gates: `cpu_feature_list & CPU_FEATURE_FR`, `SLJIT_MIPS_REV` impact on `MTHC1/MFHC1` and required hazard `NOP`s.
- **Dependencies:**
  - Shared SLJIT instruction emission/check framework (`push_inst`, `emit_op_mem`, `emit_stack_frame_release`, validation macros).
  - MIPS ABI conventions and delay-slot constraints.
- **Integration role:** Provides MIPS32-specific lowering for key runtime-sensitive operations in SLJIT-generated code, especially call setup and FP data movement, feeding PCRE2 JIT on MIPS32 targets.
- **Risks:**
  - Correctness depends on CPU feature/revision handling for FP high-half moves; wrong path can corrupt doubles.
  - Delay-slot scheduling and `MOVABLE_INS`/`UNMOVABLE_INS` placement are easy to regress.
  - `call_with_args` has intricate stack/register packing and tail-call interactions.
- **Study notes:**
  - Validate ABI behavior by tracing `call_with_args` with mixed `F32/F64/int` args.
  - Check all codepaths that conditionally emit hazard `NOP`s for older MIPS revisions.
  - Compare constant patch flow (`sljit_set_jump_addr`) with emitted templates to ensure structural assumptions stay aligned.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeMIPS_64.c`

- **Purpose:** 64-bit MIPS counterpart for constant loading, FP copy/set, jump target patching, and call argument remapping/call emission.
- **Important symbols/configuration:**
  - FP sign-copy path: `emit_copysign` using `DMFC1/DMTC1` or 32-bit variants.
  - 64-bit immediate synthesis: `load_immediate` (multi-step shifting/ORI strategy).
  - 64-bit constant template: `emit_const` and patcher `sljit_set_jump_addr` (6-instruction pattern).
  - Call path: `call_with_args`, `sljit_emit_call`, `sljit_emit_icall`.
- **Dependencies:**
  - Same SLJIT core helpers/check macros as other backends.
  - MIPS64 ISA behavior plus revision-based FP hazard handling (`SLJIT_MIPS_REV`).
- **Integration role:** Architecture glue for MIPS64 JIT generation, especially robust 64-bit address/immediate materialization and call lowering for SLJIT users (including PCRE2 JIT).
- **Risks:**
  - `load_immediate` is algorithmically dense; boundary/sign-extension bugs would be hard to detect and architecture-specific.
  - Jump patcher assumes fixed instruction layout; template drift would silently mispatch.
  - Call argument remapping uses delayed instruction placement; subtle ordering bugs can surface under register pressure.
- **Study notes:**
  - Start by unit-tracing `load_immediate` for small, signed-32, and full-64 constants.
  - Cross-check emitted constant templates against `sljit_set_jump_addr` write points (`inst[0], [1], [3], [5]`).
  - Compare call setup behavior with MIPS32 version to isolate ABI vs pointer-width differences.

