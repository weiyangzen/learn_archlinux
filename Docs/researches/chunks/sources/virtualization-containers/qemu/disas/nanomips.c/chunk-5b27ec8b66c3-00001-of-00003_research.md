### `sources/virtualization-containers/qemu/disas/nanomips.c` (chunk `00001/00003`, bytes `0-262144`)

**Purpose**
- Implements the nanoMIPS disassembler text-generation layer in QEMU: decode bitfields from instruction words and format assembly mnemonics/operands.
- This chunk is the front/middle of the file: core helpers + many per-instruction formatter functions (`static char *FOO(...)`).

**Important symbols and configuration**
- `Dis_info`: carries current PC (`m_pc`), output callback (`fprintf_func`), output stream, and `sigjmp_buf` for non-local error exits.
- Bit/field helpers: `extract_bits`, `sign_extend`, `extract_op_code_value`, and a large family of `extract_*` functions (auto-generated style naming).
- Register decoding/remapping:
- `GPR`, `FPR`, `AC` convert register indices to names with bounds checks.
- `decode_gpr_gpr4`, `decode_gpr_gpr3`, `decode_gpr_gpr4_zero`, etc. map compact nanoMIPS encodings to architectural register numbers.
- Immediate/field encoding helpers: `encode_count3_from_count`, `encode_eu_from_u_andi16`, `encode_msbd_from_size`, etc.
- Branch/address rendering: `ADDRESS(value, instruction_size, info)` computes `PC + offset + insn_size`.
- Predicate helpers (e.g., `ADDIU_32__cond`, `BEQC_16__cond`) define decode-side validity/variant selection rules.
- Formatting pipeline: instruction functions extract fields, map regs, then return `img_format("MNEM ...")`.

**Dependencies**
- QEMU headers: `qemu/osdep.h`, `disas/dis-asm.h`.
- GLib routines: `g_strdup_vprintf`, `g_strdup_printf`, `g_strjoinv`, `g_autofree`.
- C runtime mechanisms: `assert`, `siglongjmp`/`sigjmp_buf`, `printf` format macros (`PRIx64`, `PRId64`).

**Integration role**
- Acts as a large instruction-printer library for nanoMIPS disassembly.
- Likely consumed by decode/dispatch logic elsewhere in this file (or later chunks) that selects one formatter per matched opcode/encoding variant.

**Risks / quality concerns**
- Error handling is non-local (`siglongjmp`), which is brittle if callers are not carefully scoped.
- `IMGASSERTONCE` is currently empty, so intended sanity checks are effectively disabled.
- Several functions include explicit comments like `/* !!!!!!!!!! - no conversion function */` and `/* hand edited */`, signaling known manual patches and potential semantic drift.
- Many near-duplicate extract/format functions increase maintenance risk for copy/paste mistakes.
- A few zero-operand returns include trailing spaces (`"ERET "`, `"EHB "`), which may create formatting inconsistencies.
- Chunk ends mid-function (`MTHLIP`), so full control/data flow is incomplete in this view.

**Study notes**
- Read this file as three layers: `extract_*` bitfield layer, `decode_*` register remap layer, and mnemonic formatter layer.
- Verify tricky immediates/offsets first: sign-extension and shifted offsets (`__s1`, `__s2`, `__s3`) are central to correct branch/load/store rendering.
- Pay extra attention to compressed forms (`*_16_`, `*_4X4_`, `*_GP_`, `*_SP_`) and DSP/FPU variants; they are where custom remaps and special encodings cluster.

