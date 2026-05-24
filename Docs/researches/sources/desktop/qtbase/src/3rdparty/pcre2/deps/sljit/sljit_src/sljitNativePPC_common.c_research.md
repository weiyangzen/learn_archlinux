# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativePPC_common.c

Source group: `group-014024-d6a7ce70a24c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativePPC_common.c`

**Purpose**
- Core PowerPC backend for SLJIT code generation (shared 32/64-bit path), including instruction encoding, prologue/epilogue emission, jumps/calls patching, memory ops, integer/FP ops, atomics, labels/constants, and final executable buffer materialization.

**Important symbols/configuration**
- Platform/ABI gates: `SLJIT_CONFIG_PPC_32`, `SLJIT_CONFIG_PPC_64`, `_AIX`, `_CALL_ELF==2`, `SLJIT_PPC_STACK_FRAME_V2`, `SLJIT_PASS_ENTRY_ADDR_TO_CALL`.
- Cache coherency path: `ppc_cache_flush`, `SLJIT_CACHE_FLUSH`, `SLJIT_UPDATE_WX_FLAGS`.
- Register mapping: `reg_map`, `freg_map`, temp regs (`TMP_REG1/2`, `TMP_CALL_REG`, `TMP_ZERO`, `TMP_FREG1/2`).
- Instruction builders/opcodes: `D/A/B/...`, `HI/LO`, large opcode table (`ADD`, `BCx`, `MTCTR`, `LDARX`, etc.).
- Jump sizing/patching: `detect_jump_type`, `generate_jump_or_mov_addr`, `reduce_code_size`, `mov_addr_get_length`.
- Frame mgmt: `sljit_emit_enter`, `emit_stack_frame_release`, `sljit_emit_return_void`, `sljit_emit_return_to`.
- Core emitters: `emit_op_mem`, `emit_op`, `sljit_emit_op0/op1/op2`, `sljit_emit_shift_into`, `sljit_emit_select/fselect`.
- Data-transfer tables: `data_transfer_insts`, `updated_data_transfer_insts` drive load/store opcode choice.

**Dependencies**
- Internal SLJIT runtime/compiler helpers (`ensure_buf`, `ensure_abuf`, `allocate_executable_memory`, `reverse_buf`, `check_*`, label/jump/const metadata walkers).
- PPC-specific split files via include: `sljitNativePPC_32.c` or `sljitNativePPC_64.c`.
- Optional OS/toolchain hooks (`_sync_cache_range` on AIX, GCC/XL C inline asm support).

**Integration role**
- This is the backend implementation that turns architecture-agnostic SLJIT IR calls into PPC machine code, used by bundled PCRE2 JIT when targeting PowerPC platforms in Qt’s 3rdparty tree.

**Risks**
- Heavy compile-time feature branching increases maintenance/test-matrix burden (AIX, ELFv2, endian, POWER7/10, 32/64).
- Jump-size reduction + late patching is correctness-critical; off-by-one/offset bugs can silently misbranch.
- Cache flush / W^X transitions are platform-sensitive and security-sensitive.
- Large immediate/address materialization and stack-frame-distance handling have edge-case complexity.
- Atomics currently support only load-reserve/store-conditional flow without CAS path (`SLJIT_ATOMIC_USE_CAS` unsupported).

**Study notes**
- Read flow in this order: `push_inst` → `reduce_code_size` → `sljit_generate_code` → jump patchers.
- Track condition handling through `get_bo_bi_flags`, `status_flags_state`, and `sljit_emit_op_flags`.
- For memory semantics, map `inp_flags` bits to `data_transfer_insts` indices first; this explains many fast paths.

---

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeRISCV_32.c`

**Purpose**
- RISC-V 32-bit backend helper slice focused on immediate loading, FP constant materialization/copy helpers, constant emission, and runtime jump-address patching.

**Important symbols/configuration**
- Immediate constructors: `load_immediate` with compressed-instruction optimization (`RISCV_HAS_COMPRESSED(200)`, `C_LI/C_LUI/C_ADDI`).
- FP helpers:
  - `sljit_emit_fset64`: builds 64-bit FP constant via stack stores + `FLD`.
  - `sljit_emit_fcopy`: register/FP copy paths, including pair-reg handling for 64-bit value movement on RV32.
- Const/jump patching:
  - `emit_const` emits `LUI + last_ins`.
  - `sljit_set_jump_addr` rewrites encoded `LUI` + `ADDI/JALR` immediate fields in-place with W^X/cache flush handling.

**Dependencies**
- Shared RISC-V macros/instruction encoders (`RD/RS1/IMM_I`, `FRD/FRS1`, compressed encodings).
- Shared SLJIT services (`push_inst`, `push_inst16`, `CHECK_*`, cache/W^X macros).

**Integration role**
- Supplies RV32-specific low-level emit/patch primitives used by broader SLJIT RISC-V backend for relocatable constants and call/jump target rewriting.

**Risks**
- Immediate splitting/rounding (`+0x1000` carry correction) is subtle; patch-time and emit-time logic must stay aligned.
- Jump patcher edits halfword-level instruction storage directly; encoding assumptions are brittle if instruction sequence shape changes.
- FP constant path uses stack scratch space; ABI/stack alignment assumptions must remain consistent with surrounding prologue logic.

**Study notes**
- Verify symmetry between `emit_const` and `sljit_set_jump_addr` (same high/low immediate policy).
- Compressed vs non-compressed path divergence is key for code size and correctness; test both.

---

## `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeRISCV_64.c`

**Purpose**
- RISC-V 64-bit companion slice for robust immediate synthesis (32-bit and full 64-bit forms), FP set/copy, const emission, and runtime jump target patching.

**Important symbols/configuration**
- Immediate builders:
  - `load_immediate32` handles signed/unsigned edge windows and compressed opportunities.
  - `load_immediate` handles full 64-bit cases, shifted-small optimization, split high/low assembly, and temp-reg merge.
- FP helpers:
  - `sljit_emit_fset64` uses direct move from integer register (`FMV_W_X` with 64-bit selector bit).
  - `sljit_emit_fcopy` unified 32/64 variants via opcode bit 25.
- Const/jump patching:
  - `emit_const` constructs 64-bit constant from high32/low32 composition.
  - `sljit_set_jump_addr` rewrites multi-instruction sequence (`LUI/ADDI/.../ADDI|JALR`) with high-half adjustment and cache flush.

**Dependencies**
- Same shared RISC-V/SLJIT macro+emitter infrastructure as RV32.
- Requires temp register contract (`TMP_REG3`, etc.) from shared backend context.

**Integration role**
- Provides RV64-specific constant/jump materialization primitives enabling long-range addresses and full-width literal handling in generated JIT code.

**Risks**
- High complexity in 64-bit immediate decomposition; many boundary conditions (sign extension, inversion paths, shifted forms).
- Patcher assumes fixed instruction layout/indices; backend refactors can silently break runtime rewriting.
- Compressed instruction feature adds alternate encodings that must remain semantically identical.

**Study notes**
- For auditing, table-test `load_immediate` across boundary values (`SIMM`, `S32_MIN/MAX`, sign-flip thresholds, sparse-bit values).
- Keep a mapping doc from logical immediate strategy branch to emitted instruction template; it simplifies debugging miscompiled literals.

