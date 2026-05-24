# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeRISCV_common.c

Source group: `group-014025-fb9785c4d5f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeRISCV_common.c`

### Purpose
RISC-V backend for SLJIT’s code generator.  
It translates SLJIT IR operations into RISC-V machine code (including compressed, FP, atomic, and vector variants), manages jump patching/relaxation, emits prologue/epilogue, and finalizes executable code buffers.

### Important symbols / configuration
- **ISA feature config + autodetect**
  - `SLJIT_CONFIG_RISCV_ATOMIC`, `..._COMPRESSED`, `..._VECTOR`, `..._BITMANIP_A`, `..._BITMANIP_B`, `..._ICOND`
  - Capability macros: `RISCV_HAS_*`, plus info suffix macros used by `sljit_get_platform_name()`.
- **Register model**
  - Virtual-to-physical maps: `reg_map[]`, `freg_map[]`, `vreg_map[]`.
  - Internal temporaries/flags: `TMP_REG1..3`, `EQUAL_FLAG`, `OTHER_FLAG`, `RETURN_ADDR_REG`.
- **Instruction encoding layer**
  - Field builders: `RD/RS1/RS2`, `IMM_I/IMM_S`, compressed builders (`C_*`), opcode constants (`ADD`, `JAL`, `FADD_S`, `VSETVLI`, etc.).
  - Immediate/range constants: `SIMM_*`, `BRANCH_*`, `JUMP_*`, `S32/S44/S52` (RV64).
- **Code emission primitives**
  - `push_inst`, `push_inst16`, `push_imm_s_inst`.
- **Jump/call sizing + patching**
  - `reduce_code_size`, `detect_jump_type`, `mov_addr_get_length` (RV64), `load_addr_to_reg`.
  - Final assembly in `sljit_generate_code`.
- **Core emitters**
  - Frame setup/teardown: `sljit_emit_enter`, `emit_stack_frame_release`, `sljit_emit_return_*`.
  - ALU/dataflow: `emit_op`, `emit_single_op`, `sljit_emit_op0/op1/op2`.
  - Memory path: `push_mem_inst`, `getput_arg_fast/getput_arg`, `emit_op_mem`.
  - Branch/select: `sljit_emit_jump/cmp/ijump/select/fselect`.
  - FP/SIMD: `sljit_emit_fop*`, `sljit_emit_simd_*`.
  - Atomic: `sljit_emit_atomic_load/store`.
  - Constant/addr patching: `sljit_emit_const`, `sljit_set_const`.

### Dependencies
- Internal SLJIT infrastructure (not defined here): buffer management (`ensure_buf`, `ensure_abuf`), allocation (`allocate_executable_memory`), verification (`check_*`), metadata structures (`sljit_jump/label/const`), macros (`FAIL_IF`, `SLJIT_ASSERT`, `SLJIT_UPDATE_WX_FLAGS`, `SLJIT_CACHE_FLUSH`).
- Architecture-specialized includes:
  - `#include "sljitNativeRISCV_32.c"` or `sljitNativeRISCV_64.c`.
- Toolchain feature macros from compiler (`__riscv_*`) for extension autodetection.

### Integration role
This is the central shared RISC-V emitter used by SLJIT in this vendored PCRE2/Qt stack.  
Higher SLJIT APIs call these routines to produce executable JIT code; this file performs:
1. IR-to-instruction lowering,
2. late jump shrink/selection,
3. relocation/constant patching,
4. executable memory finalization + cache/W^X handling.

### Risks / fragile areas
- **Unit mismatches are easy to break**: code size/address math alternates between bytes, 16-bit halfwords, and instructions.
- **Jump relaxation complexity**: conditional/compressed/long-form switching (`PATCH_B/J/REL32/ABS*`) is dense and architecture-width dependent.
- **Compressed encoding constraints**: many `C_*` paths require restricted register subsets (`C_IS_R3`, alignment, offset ranges); subtle invalid-encoding risk if checks drift.
- **Flag semantics coupling**: `EQUAL_FLAG` and `OTHER_FLAG` are reused across many ops; incorrect sequencing can corrupt condition-dependent behavior.
- **Runtime patching correctness**: `sljit_set_const` and jump patching depend on correct instruction shape assumptions and proper cache/W^X synchronization.
- **Vector capability init**: global `sljit_max_vector_length` is initialized via CSR read; unsupported/odd hardware behavior can disable SIMD paths.

### Study notes
- Start with lifecycle: `sljit_emit_*` APIs → buffered code (`push_inst*`) → `reduce_code_size()` → `sljit_generate_code()` patch/finalize.
- For control flow, trace: `sljit_emit_jump/cmp` → placeholder emission → `detect_jump_type`/`load_addr_to_reg`.
- For data ops, trace: `sljit_emit_op2` → `emit_op` (operand materialization + caching) → `emit_single_op` (opcode-level lowering).
- Keep in mind extension gates (`RISCV_HAS_*`) because many fast paths are optional and fallback code is separate.
- RV32 vs RV64 behavior diverges in key places (address materialization, word ops, stack layout, mov32 semantics).

