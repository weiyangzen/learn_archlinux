## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `00003/00009`)

### Purpose
This chunk is part of a **generated X86 disassembler lookup table**.  
Each entry maps a dense table index (e.g., `/* 7219 */`) to:
- a small numeric decode key (e.g., `204`, `533`, `0`), and
- a specific instruction form comment (e.g., `VMAXPDZ128rm`, `VPERMT2D256rrkz`).

It encodes how Capstone’s X86 backend recognizes many SIMD/AVX/AVX-512/VEX/EVEX forms.

### Important symbols / structure in this chunk
- Repeated struct-like pattern:
  - `{ <decode_id>, /* <MnemonicVariant> */ },`
- `0` decode IDs are frequent and appear to represent unimplemented/unmapped/invalid slots for that opcode-table position.
- Variant suffixes carry operand/encoding detail:
  - Width/domain: `Y`, `Z128`, `Z256`, `Z` (512)
  - Operand class: `rm`, `rr`, `mr`, `rmb`
  - Masking/zeroing: `k`, `kz`
  - Broadcast/rounding/imm variants: `rb`, `rmi`, `rri`, etc.
- Families heavily present in this span:
  - FMA/FNMSUB/FNMADD forms
  - `VFPCLASS*`, `VGETEXP*`, `VGETMANT*`
  - `VGATHER*`, `VINSERT*`, `VMOV*`
  - `VP*` integer SIMD groups (`VPADD*`, `VPMAX*`, `VPMIN*`, `VPERM*`, `VPCMP*`, `VPMOV*`, etc.)

### Dependencies
- Depends on generated instruction metadata (upstream TableGen-style pipeline).
- Consumed by Capstone X86 decoder tables at runtime (other generated decode tables and dispatch logic must align with these numeric IDs).
- Tight coupling to instruction enum/name sets and operand-decoding templates elsewhere in the same generated subsystem.

### Integration role
This file is a central **data plane** for decode dispatch: raw opcode-path index -> decode template ID -> concrete instruction form.  
Without consistent alignment across related generated tables, decoding correctness breaks even if parser code compiles.

### Risks
- Manual edits are high-risk: IDs and slot ordering are machine-generated and cross-referenced.
- `0` holes can cause missing decode coverage if unexpected in reachable opcode paths.
- Reused decode IDs across many mnemonics are valid only if operand/decode templates truly match; generator bugs can silently misdecode groups.
- AVX-512 variant explosion (`k/kz`, broadcast, scalar-int forms) increases chance of subtle form mismatches.

### Study notes
- Treat this as **index->template mapping data**, not hand-authored logic.
- For debugging one bad instruction decode:
  1. Find mnemonic variant entry here.
  2. Track its numeric decode ID in companion generated decode/action tables.
  3. Verify EVEX/VEX form flags (`k`, `kz`, `rmb`, scalar `_Int`) match expected ISA form.
- Compare neighboring family blocks (e.g., `VPMAX*` vs `VPMIN*`) to spot generator asymmetries quickly.
