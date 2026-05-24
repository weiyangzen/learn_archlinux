## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `d0b05ed8a389-00004-of-00009`)

**Purpose**
- Auto-generated decode-table data for Capstone’s X86 backend (vendored in Wine).
- This chunk is mostly instruction-form to decode-class mappings (e.g., `VPMOV*`, `VPS*`, `VPXOR*`, `VRCP*`, `VSQRT*`, `VSUB*`, `VUNPCK*`, scalar/system ops like `XADD`, `XCHG`, `XOR`, `XSAVE`, etc.).
- It then begins `x86DisassemblerContexts[16384]`, which maps context IDs to decode conditions (mode/prefix/encoding state).

**Important symbols/configuration visible here**
- Large anonymous table entries shaped like `{ numeric_id, /* INSN_FORM */ }`.
- `x86DisassemblerContexts[16384]` with enums like:
  - Legacy mode flags: `IC`, `IC_64BIT`, `IC_OPSIZE`, `IC_ADSIZE`, `IC_64BIT_REXW`, `IC_XS`, `IC_XD`.
  - Vector encoding families: `IC_VEX*`, `IC_EVEX*`.
  - Vector-length variants: `*_L`, `*_L2`.
  - Width/prefix combinations: `*_W`, `*_OPSIZE`, `*_XS`, `*_XD`.
- Form-name suffix patterns encode operand/feature variants: `rm/rr`, `rmb`, `k`, `kz`, `Y`, `Z128/Z256`, etc.
- Many `0` entries indicate “no direct decode class here”/placeholder slots in this generated layout.

**Dependencies**
- Depends on shared enum/order contracts defined in Capstone/LLVM-generated X86 disassembler metadata.
- Consumed by X86 decode engine sources that index these tables by opcode/form/context.
- Tied to VEX/EVEX/XOP/legacy prefix interpretation logic elsewhere in the backend.

**Integration role**
- This file is pure data glue between raw instruction bytes and semantic instruction IDs.
- The context table is central for selecting the correct decode path under 16/32/64-bit mode, REX.W, operand/address-size overrides, and VEX/EVEX prefix state.

**Risks**
- High fragility to index drift: numeric IDs must stay aligned with other generated enums/tables.
- Manual edits are unsafe and likely overwritten on regeneration.
- `0`/duplicate mappings can hide subtle decode gaps or aliasing bugs if upstream generation changes.
- Extremely large static tables increase maintenance/debug complexity when investigating a single wrong decode.

**Study notes**
- Treat this as generated artifact first, not handwritten logic.
- For debugging a bad mnemonic decode, trace:
  1. Selected context ID (`x86DisassemblerContexts`),
  2. Instruction-form index,
  3. Numeric decode class target.
- Best next files to inspect are the generator source (`X86GenDisassemblerTables*.inc` provenance) and the runtime decoder that indexes these arrays.
