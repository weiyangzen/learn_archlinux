## Chunk Notes: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsnOp.inc` (bytes 262144–465981)

### Purpose
This chunk is a large operand-access mapping table for AArch64 instructions (mostly `S*` through `Z*`).  
Each row ties:
- a concrete decoder opcode variant (`AArch64_*`)
- to a normalized instruction id (`AArch64_INS_*`)
- plus per-operand access flags (`CS_AC_READ`, `CS_AC_WRITE`, combinations, or `0`).

It is metadata, not instruction semantics implementation.

### Important symbols / configuration
- `AArch64_<variant>`: very specific encodings/forms (`_POST`, `_pre`, `_ZPmZ_*`, `_indexed`, `_shift`, etc.).
- `AArch64_INS_<mnemonic>`: canonical Capstone instruction id surfaced to API users.
- `CS_AC_READ`, `CS_AC_WRITE`: operand access bits.
- `0` entries in access arrays: access info absent/unspecified for that operand form in this table.
- Common patterns:
  - Accumulate ops use `CS_AC_WRITE | CS_AC_READ` on destination.
  - Shift/indexed forms often mark extra immediate/index operand as `CS_AC_READ`.
  - Many SVE/SME forms (`Z*`, `P*`, `M*`) are present.

### Dependencies
- Depends on Capstone’s AArch64 opcode/id enums and operand-access flag definitions.
- Included/consumed by AArch64 mapping logic in Capstone (generated `.inc` data table usage).
- Upstream source is likely auto-generated from instruction definitions (not hand-authored line-by-line).

### Integration role
This table powers operand-access reporting in disassembly output.  
Downstream tools (dataflow analysis, emulation helpers, vulnerability tooling) rely on these flags to determine read/write behavior per operand.

### Risks / gaps seen in this chunk
- Many entries have `{ 0 }` access metadata, especially for newer SVE/SME and some crypto/system instructions, which can under-report dependencies.
- Alias/canonical remaps are non-obvious (examples in chunk: some `SUB*` forms mapping to `ADD/ADDS/CMP`, some typed stores mapping to broader `STR` ids); consumers must treat `AArch64_INS_*` as normalized mnemonics, not raw opcode names.
- Memory and writeback forms are subtle; wrong flags here can break register liveness and memory-side-effect analysis.
- Presence of anonymous opcode names (`AArch64_anonymous_*`) indicates generated/internal opcode naming that may be harder to audit manually.

### Study notes
- Read this file as a lookup matrix, not logic flow.
- Focus review on:
  1. Instructions with writeback/post-index variants (`ST*`, `STR*`, `STP/STNP`, exclusive stores).
  2. Saturating/narrowing/widening vector families (`SQ*`, `UQ*`, `SH*`, `XTN/UQXTN/SQXTN`).
  3. SVE/SME predicate/vector forms where access is often zeroed.
- Cross-check with Capstone tests for operand access coverage; missing flags here usually surface as API metadata regressions, not decode failures.
