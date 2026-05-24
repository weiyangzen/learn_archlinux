## CHUNK Notes — `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (bytes 0–262144)

### Purpose
- Auto-generated X86 decode data for Capstone (`TableGen` output; header says “do not edit”).
- This chunk defines:
  - `x86OperandSets[][6]`: canonical operand layouts (up to 6 operands per instruction form).
  - Start of `x86DisassemblerInstrSpecifiers[15285]`: per-instruction-form entries mapping mnemonics/forms to operand-set IDs.

### Important Symbols / Configuration
- `OperandSpecifier { ENCODING_*, TYPE_* }` pairs drive how each operand is parsed.
- Common encodings in this chunk:
  - Scalar/legacy: `ENCODING_RM`, `REG`, `IB/IW/ID/Iv`, `DI/SI`, `FP`, `RO/RB`, `Ia`.
  - Vector/modern: `VVVV`, `WRITEMASK`, `VSIB*`, `RM_CD{2,4,8,16,32,64}` (compressed displacement forms), `IRC`.
- Common operand types:
  - GPR widths (`R8/R16/R32/R64/Rv`), memory (`M`), immediates (`IMM/UIMM8/IMM3/IMM5/REL`), SIMD regs (`XMM/YMM/ZMM`), mask regs (`VK`), bounds regs (`BNDR`), MMX (`MM64`), control/debug/segment regs.
- `TYPE_DUP*` + `ENCODING_DUP` patterns appear heavily; indicates table-level operand duplication/reuse semantics.
- In `x86DisassemblerInstrSpecifiers`, first numeric field matches operand-set index usage (e.g., `ADC16i16 -> 2`, `ADC16mr -> 5`, etc.); many entries are zero/default placeholders.

### Dependencies
- Depends on enum/struct definitions (`OperandSpecifier`, `InstructionSpecifier`, `ENCODING_*`, `TYPE_*`) from Capstone X86 disassembler headers/runtime.
- Depends on generator pipeline (LLVM-style TableGen inputs) rather than manual source maintenance.

### Integration Role
- Core lookup layer between opcode decode and semantic operand extraction:
  1. Decoder identifies instruction-form entry in `x86DisassemblerInstrSpecifiers`.
  2. Entry references an operand-set ID.
  3. Operand decode logic interprets each `{encoding,type}` tuple to materialize operands.
- Supports broad ISA span in one table: legacy x87/int, SSE/AVX, AVX-512 (masking, compressed disp, VSIB gathers/scatters).

### Risks / Maintenance Concerns
- High coupling by numeric indices: corruption/misalignment breaks many instruction forms at once.
- Generated giant static tables are hard to review manually; regressions are subtle and widespread.
- Placeholder/zero entries can be mistaken for missing support unless cross-checked with generator rules and alias handling.
- Hand-editing is unsafe; changes must happen in upstream TableGen sources.

### Study Notes
- Best way to reason about a decode bug is by operand-set ID first, not by mnemonic text.
- For AVX-512 issues, focus on `WRITEMASK`, `VVVV`, and `RM_CD*` combinations.
- For gather/scatter issues, focus on `VSIB*` + `TYPE_MVSIB*` entries.
- Next useful step: inspect where `InstructionSpecifier` and `OperandSpecifier` are consumed in X86 decoder code to confirm field semantics beyond the first numeric field visible here.
