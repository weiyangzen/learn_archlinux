# Research: sources/virtualization-containers/qemu/disas/nanomips.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/disas/nanomips.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/disas/nanomips.c/chunk-5b27ec8b66c3-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/qemu/disas/nanomips.c/chunk-5b27ec8b66c3-00002-of-00003_research.md` |
| 3 | 524288-713872 | `Docs/researches/chunks/sources/virtualization-containers/qemu/disas/nanomips.c/chunk-5b27ec8b66c3-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5b27ec8b66c3-00001-of-00003`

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

### Chunk 2: `chunk-5b27ec8b66c3-00002-of-00003`

## `sources/virtualization-containers/qemu/disas/nanomips.c` (chunk `00002/00003`)

### Purpose
This chunk is the core of nanoMIPS instruction-to-text decoding for a large mid-file slice:
- Many `static char *<OP>(uint64 instruction, Dis_info *info)` formatters extract bitfields and emit assembly text.
- A large table-driven decode hierarchy (`Pool` arrays) maps opcode masks/values to either concrete formatter functions, nested pools, or reserved blocks.

### Important symbols and configuration
- Decode helpers used everywhere: `extract_*`, `GPR(...)`, `FPR(...)`, `AC(...)`, `ADDRESS(...)`, `img_format(...)`, `g_strdup(...)`.
- Type system for decode tables:
  - `TABLE_ENTRY_TYPE`: `instruction`, `call_instruction`, `branch_instruction`, `return_instruction`, `reserved_block`, `pool`.
  - `TABLE_ATTRIBUTE_TYPE` flags: `MIPS64_`, `DSP_`, `MT_`, `CP0_`, `CP1_`, `CP2_`, `VZ_`, `TLB_`, `TLBINV_`, etc.
  - `Pool` struct fields: mask/value match, next table pointer/size, formatter pointer, optional condition, and attribute gating.
- Naming conventions in formatter functions:
  - Width/encoding suffixes like `_16_`, `_32_`, `_S9_`, `_U12_`, `_GP_`, `_4X4_`.
  - ISA/domain suffixes like `_DSP_`, CP0/CP1/CP2 ops, MT/VPE/TLB ops.
- High-value decode tables in this chunk:
  - `P_ADDIU -> P_RI -> P_SYSCALL` chain.
  - `_POOL32A0` (large core dispatch block).
  - `_POOL32A5` (dense DSP/vector arithmetic and pack/shift ops).
  - `P_LSX`, `PP_LSX`, `PP_LSXS` (indexed load/store families).
  - `POOL32Axf_*` groups, including DSP micro-pools and TLB/privileged groups.

### Dependencies
- Strongly depends on shared decode infrastructure outside this chunk:
  - Bitfield extractors and register-name decoders.
  - Condition callbacks (e.g., `*_cond` entries).
  - Feature/attribute enforcement logic that consumes `attributes`.
- Uses GLib-style memory helpers (`g_strdup`, `g_autofree`) and C `PRI*` format macros.

### Integration role
- This chunk is a central dispatch/format layer for nanoMIPS disassembly output in QEMU.
- Integration pattern:
  1. Top-level decode selects a `Pool`.
  2. Mask/value match selects either instruction formatter or nested pool.
  3. Formatter converts fields to canonical assembly syntax string.

### Risks and quality concerns
- Comment drift is visible: many blocks still carry unrelated copied headers (`ADDQH_R.W...`) that do not match actual function behavior.
- High copy-paste density across hundreds of similar formatters increases risk of:
  - Wrong extractor in one operand position,
  - Wrong mnemonic text,
  - Wrong signed/unsigned immediate presentation.
- Several privileged/TLB/MT/CP* instructions depend on attribute gating correctness; if gating is weak, disassembly may show unsupported instructions.
- `reserved_block` coverage is extensive; decode fallthrough behavior must remain deterministic for unknown/illegal encodings.

### Study notes
- Best way to reason about this file is by **pool topology**, not by individual formatter functions.
- Track one family end-to-end (e.g., `SUBQ*`, `SHRA*`, `PRECE*`) from formatter to pool entries to verify mask/value partitioning.
- Keep a quick reference of suffix semantics (`_S9_`, `_U12_`, `_GP_`, `_XS`) to avoid misreading addressing/immediate encoding variants.

### Chunk 3: `chunk-5b27ec8b66c3-00003-of-00003`

### `sources/virtualization-containers/qemu/disas/nanomips.c` (chunk `chunk-5b27ec8b66c3-00003-of-00003`)

**Purpose**
- Defines the late-stage nanoMIPS decode tables and dispatch logic for 16/32/48-bit instruction disassembly.
- Implements recursive table matching (`Disassemble`) and public entrypoint (`print_insn_nanomips`) that reads instruction words, formats raw words, and prints mnemonic text.

**Important symbols / configuration**
- Table hierarchy roots:
  - `MAJOR` selects between `P32` and `P16`.
  - `P32` and `P16` expand into many nested pools (`Pool`) for ISA families.
- Table entry structure usage:
  - `type`: `pool`, `instruction`, `branch_instruction`, `call_instruction`, `return_instruction`, `reserved_block`.
  - `mask` + `value`: opcode match logic.
  - `condition`: optional predicate for ambiguous encodings.
  - `disassembly`: formatter callback.
  - `instructions_size`: `16`, `32`, `48`.
- Feature gating flags visible in entries:
  - `CP1_`, `CP2_`, `CP0_`, `MIPS64_`, `DSP_`, `XMMS_`, `EVA_`, `XNP_`, `EJTAG_`, `MCU_`, `VZ_`, etc.
- Key functions:
  - `Disassemble(...)`: recursive matcher; returns size or negative error code.
  - `nanomips_dis(...)`: wraps dispatch with `sigsetjmp` runtime-fault protection.
  - `read_u16(...)`: target memory read + endian swap.
  - `print_insn_nanomips(...)`: binutils-style disassembler entrypoint.

**Dependencies**
- GLib: `g_strdup`, `g_autofree`.
- BFD/binutils disassembler interfaces: `bfd_vma`, `disassemble_info`, callback hooks (`read_memory_func`, `memory_error_func`, `fprintf_func`).
- Host/target-endian macros and helpers: `BFD_ENDIAN_BIG`, `HOST_BIG_ENDIAN`, `bswap16s`.
- Runtime guard primitives: `sigsetjmp`, `unlikely`.

**Integration role**
- This chunk is the decode backbone for many opcode classes:
  - FP/CP1 arithmetic, conversions, compares (`POOL32F*`).
  - Integer shifts/bitfield ops and special MIPS64 ops (`P_SHIFT`, `POOL32S*`).
  - Load/store addressing forms (`GP`, `U12`, `S9`, EVA, LL/SC families).
  - Branch/call/jump compressed and full-size variants (`P_BAL`, `P_J`, `P_BR*`, `P16_BR`).
- `print_insn_nanomips` is the glue point expected by disassembler frameworks.

**Risks / issues spotted**
- Likely 48-bit read bug in `print_insn_nanomips`:
  - In 48-bit path, third halfword is read into `words[1]` again (`memaddr + 4`) instead of `words[2]`.
  - Consequences: wrong opcode assembly for 48-bit decode, incorrect raw-word printout, possible decode failures/mis-disassembly.
- Recursive first-match decode is order-sensitive; any table reordering can silently alter decoded mnemonics.
- Large use of `reserved_block` means coverage gaps are encoded as “reserved instruction”; easy to misinterpret missing implementation vs true ISA reservation.
- Error reporting is string-based with negative codes; callers may ignore semantic difference between “reserved” and “failed to disassemble”.

**Study notes**
- Mentally model decoding as a trie: each `pool` narrows mask/value space until a terminal formatter callback.
- For debugging wrong mnemonic output, inspect:
  1. word fetch/endianness (`read_u16`),
  2. top-level route (`MAJOR` → `P32`/`P16`),
  3. first matching pool order,
  4. optional `condition` callback behavior.
- If validating ISA coverage, focus on dense families (`POOL32F*`, `POOL32S*`, `P_LS_*`) and compare reserved slots against spec.
