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
