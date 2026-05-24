### `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk `1bb1a0d1070a-00002-of-00007`)

**Purpose**
- This chunk is a large instruction-metadata table for X86 in Capstone, mapping concrete opcode variants to:
  - flag effects (`X86_EFLAGS_*`, `X86_FPU_FLAGS_*`)
  - operand access roles (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_IGNORE`).
- It covers a wide span from scalar integer/system ops (e.g., `ROL/ROR/SAL/SAR/SHL/SHR/SBB/SUB/TEST/SETcc`) into heavy AVX/AVX2/AVX-512 vector families (`VADD*`, `VAND*`, `VCVT*`, `VCMP*`, `VBLEND*`, `VDIV*`, etc.).

**Important symbols / configuration patterns**
- Entry shape is consistent: comment with internal opcode + public insn id + mnemonic, then:
  1. flag mask field
  2. operand-access array terminated by `0`.
- Flag modeling uses explicit semantics:
  - modify/reset/set/test/undefined per flag bit for EFLAGS
  - FPU condition-code modeling via `X86_FPU_FLAGS_*`.
- Access modeling encodes per-operand behavior:
  - read/write for destructive two-operand forms
  - three/four-operand forms for AVX/EVEX (`dst/src1/src2[/imm]`).
- Variant suffixes carry semantic differences:
  - `rm/rr/rmi/...` (memory/register/immediate forms),
  - `_Int`, `_alt`, `_REV` (alternate lowered forms),
  - `Z`, `k`, `kz`, `b` (EVEX width/mask/zeroing/broadcast forms).

**Dependencies**
- Depends on Capstone X86 enum/constants for:
  - instruction ids (`X86_INS_*`)
  - internal opcode names (`X86_*` comments)
  - flag/access bitmasks (`X86_EFLAGS_*`, `X86_FPU_FLAGS_*`, `CS_AC_*`).
- As an `.inc` table, it is consumed by X86 mapping/detail logic elsewhere (not shown in this chunk).

**Integration role**
- Feeds the instruction-detail pipeline used by disassembly consumers (including Wine’s vendored Capstone) for:
  - operand read/write attribution
  - flag side-effect reporting
  - consistency across many ISA extensions and operand encodings.

**Risks / quality concerns in this chunk**
- Many entries have `0` for flags and/or `{0}` access, especially in newer EVEX families; these may indicate unmodeled semantics, stubs, or intentionally omitted detail.
- Large duplicated variant matrices (`*_rm`, `*_rr`, `*_k`, `*_kz`, `*_b`) increase drift risk: one variant can be corrected while peers remain stale.
- `_alt` / `_Int` / `_REV` coexistence can create ambiguity in which row is authoritative for tooling behavior.
- The chunk ends mid-table (`VDIVPDZrrbkz` block), so conclusions are partial.

**Study notes**
- Best way to review is by instruction family, not linearly:
  1. legacy integer/flag-heavy ops (easy to validate against ISA docs),
  2. SSE/AVX arithmetic and compare ops,
  3. AVX-512 masked/broadcast variants,
  4. conversion (`VCVT*`) matrix consistency.
- For audits, compare sibling variants for same mnemonic to catch inconsistent `CS_AC_*` masks quickly.
