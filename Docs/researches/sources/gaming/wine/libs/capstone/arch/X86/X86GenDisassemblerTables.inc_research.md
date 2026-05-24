# Research: sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc`
Chunk count: 9

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00001-of-00009_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00002-of-00009_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00003-of-00009_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00004-of-00009_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00005-of-00009_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00006-of-00009_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00007-of-00009_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00008-of-00009_research.md` |
| 9 | 2097152-2162698 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc/chunk-d0b05ed8a389-00009-of-00009_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d0b05ed8a389-00001-of-00009`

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

### Chunk 2: `chunk-d0b05ed8a389-00002-of-00009`

## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (bytes 262144–524288)

### Purpose
This chunk is part of a generated X86 disassembler lookup table: each instruction name comment (e.g., `MOV64rr`, `VCVTPS2DQZrrkz`) maps to a small integer class ID used by decode logic.

### Important symbols / configuration patterns
- Entry shape is effectively: `instruction-index -> decode-form-id`.
- The integer IDs (e.g., `26`, `27`, `203`, `538`) are heavily reused, indicating shared operand/encoding templates.
- `0` entries appear frequently and likely represent unsupported/placeholder/special-cased decode paths in this table.
- Naming suffixes encode operand/encoding form:
  - classic: `rm`, `rr`, `ri`, `mi`, `mr`
  - vector/EVEX: `k`, `kz`, `b`, `mb`, `rmb`, `rrb`
  - scalar/vector width variants: `128`, `256`, (implicit wider forms), plus `Y`/`Z` families.
- This chunk spans many ISA groups: MMX/SSE/AVX/AVX-512, system instructions, bit-manipulation, and large FMA families.

### Dependencies
- Depends on generated instruction naming/enumeration consistency (the comment labels and numeric slot ordering).
- Depends on other generated decoder tables that interpret the decode-form IDs (this chunk alone does not define operand semantics).
- Likely consumed by Capstone’s X86 backend decode pipeline derived from LLVM TableGen outputs.

### Integration role
- Acts as a central dispatch bridge from normalized instruction entries to decode templates.
- Enables broad instruction coverage by reusing a smaller set of operand/encoding form IDs across thousands of mnemonics/variants.
- Critical for AVX-512 variant explosion handling (`k/kz/broadcast` forms).

### Risks
- Auto-generated file: manual edits are fragile and likely overwritten by regeneration.
- Misalignment between instruction enum order and this table would cause widespread wrong decodes.
- `0` entries may hide unsupported or intentionally excluded forms; behavior depends on fallback/special handling elsewhere.
- High regularity in AVX-512/FMA blocks makes off-by-one or generation bugs hard to spot manually.

### Study notes
- To fully interpret IDs (`26`, `203`, `538`, etc.), locate companion generated tables that define each decode-form structure.
- Verify how `0` is handled in decode control flow (error, fallback table, or opcode-specific handler).
- This chunk begins and ends mid-sequence, so complete meaning of adjacent entries requires neighboring chunks.

### Chunk 3: `chunk-d0b05ed8a389-00003-of-00009`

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

### Chunk 4: `chunk-d0b05ed8a389-00004-of-00009`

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

### Chunk 5: `chunk-d0b05ed8a389-00005-of-00009`

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `d0b05ed8a389-00005-of-00009`)

### Purpose
This chunk is a large, generated lookup slice of X86 disassembler context classes (`IC_*`) indexed by numeric slots. It appears to map prefix/encoding-state combinations to decode contexts used before opcode interpretation.

### Important symbols / configuration patterns
- Core families present:
  - Legacy-like: `IC`, `IC_64BIT`, `IC_64BIT_REXW`, `IC_OPSIZE`, `IC_ADSIZE`, and combined variants.
  - VEX: `IC_VEX`, `IC_VEX_W`, `IC_VEX_L`, plus `*_XS`, `*_XD`, `*_OPSIZE`.
  - EVEX: `IC_EVEX_*` with extended features:
    - vector length: `L`, `L2`
    - masking: `K`, `KZ`
    - broadcast/RC-like flag class: `B`
    - combinations like `IC_EVEX_L2_W_OPSIZE_KZ`, `IC_EVEX_L_W_XD_B`, etc.
- Repetition is highly regular in fixed-size blocks, suggesting bitfield-driven Cartesian expansion over prefix bits (64-bit mode, REX.W, size overrides, SIMD prefix class XS/XD, VEX/EVEX modifiers).

### Dependencies
- Depends on `IC_*` enum/constant definitions declared elsewhere in generated/decoder headers.
- Depends on decode logic that interprets this table by index (index construction logic is not in this chunk).
- As a generated `.inc`, it likely depends on LLVM/Capstone tablegen inputs, not manual source authoring.

### Integration role
- This table is part of the fast-path dispatch in the X86 decoder: index -> context class -> narrower opcode table path.
- It bridges architectural mode/prefix state with the correct opcode semantics domain (legacy vs VEX vs EVEX variants).

### Risks
- Extremely sensitive to index alignment: any off-by-one or mismatched generator version can silently misdecode many instructions.
- Manual edits are unsafe due to dense repetitive structure and implicit index contracts.
- Large static table footprint can affect cache behavior, though it trades memory for decode speed/predictability.

### Study notes
- Best read as generated state-space expansion, not line-by-line logic.
- To understand meaning, pair with:
  1. `IC_*` definitions/comments,
  2. index-bit construction code,
  3. the tablegen source that emits this array.
- The transitions around boundaries (e.g., legacy -> VEX -> EVEX `K/KZ/B`, `L/L2`) are useful landmarks for reconstructing the encoded state dimensions.

### Chunk 6: `chunk-d0b05ed8a389-00006-of-00009`

## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (bytes `1310720-1572864`)

### Purpose
- This chunk is auto-generated decode data for Capstone’s X86 backend (LLVM-style tablegen output), not handwritten logic.
- It primarily contains:
  - A dense instruction-context matrix (`IC_*` entries) for prefix/encoding-dependent decode selection.
  - The start of `static const InstrUID modRMTable[]`, mapping decode table slots to internal instruction IDs (with mnemonic comments).

### Important symbols / configuration in this chunk
- `IC_*` context tags encode decode conditions, including:
  - Legacy mode/prefix state: `IC`, `IC_64BIT`, `IC_REXW`, `IC_OPSIZE`, `IC_ADSIZE`, `IC_XS`, `IC_XD`, combinations.
  - VEX state: `IC_VEX`, `IC_VEX_W`, `IC_VEX_L`, `IC_VEX_OPSIZE`, and combined variants.
  - EVEX state: `IC_EVEX_*` variants including `K`, `KZ`, `B`, `L`, `L2`, `W`, `OPSIZE`, `XS/XD` combinations.
- `InstrUID` values in `modRMTable[]` are numeric internal IDs (not raw opcodes), with comments like `/* ADD32mr */`.
- `/* TableN */` comments indicate generated subtable boundaries/state-machine nodes in the decoder.

### Dependencies
- Depends on:
  - `InstrUID` type and instruction enum space defined elsewhere in the X86 disassembler sources.
  - Decoder runtime that indexes these tables using opcode bytes, ModRM, prefix bits, and mode (16/32/64-bit).
  - Tablegen-generated consistency with other files (instruction definitions, decode logic, context enums).

### Integration role
- This file is core data for fast table-driven decode:
  - Context tables choose the correct interpretation under legacy/VEX/EVEX and prefix combinations.
  - `modRMTable[]` resolves specific instruction forms (`mr/rm/rr/ri`, width variants, etc.).
- The excerpt shows broad ISA coverage in one unified map: legacy integer ops, x87, MMX/SSE, system/privileged ops, virtualization (`VM*`), TSX (`XBEGIN/XEND/XABORT`), PKU (`RDPKRU/WRPKRU`), and mode-specific variants.

### Risks / maintenance concerns
- High fragility: positional table data means off-by-one or reorder errors can silently misdecode instructions.
- Manual edits are risky and likely to desynchronize from generator inputs.
- Many `0x0` entries are intentional gaps/reserved/unsupported slots; misinterpreting them as missing bugs can cause incorrect fixes.
- Subtle semantic risk in EVEX/VEX combinatorial rows (`K/KZ/B/L/L2/W/OPSIZE/XS/XD`) if generator rules drift from ISA spec.

### Study notes
- Treat this as generated truth data; analyze with the generator/spec, not by editing this file directly.
- Useful reading strategy:
  - Track one instruction family across tables (e.g., `ADD*`, `MOV*`, `CMOV*`) to learn operand-form encoding patterns.
  - Compare 16/32/64-bit mirrored table groups to see mode expansion behavior.
  - Use mnemonic comments as anchors; hex IDs are opaque without the corresponding instruction-ID mapping source.

### Chunk 7: `chunk-d0b05ed8a389-00007-of-00009`

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `00007/00009`)

### Purpose
This chunk is a generated decode-lookup region for Capstone’s X86 backend. It maps decoder table slots (`Table2798` … `Table11211`) to internal instruction IDs (hex values with mnemonic comments), not executable logic.

### Important symbols and configuration patterns
- `TableNNNN` blocks are dispatch tables used by the decoder state machine.
- Entries like `0xXXXX /* INSN */` map to concrete instruction forms; `0x0` means “no valid decode in this slot”.
- Operand/form suffixes are systematic and important:
  - `rm/rr/mr/ri/mi/rmi/rri` = operand/addressing form.
  - Width/mode tags: `16/32/64`, `Y`, `Z128`, `Z256`, etc.
  - EVEX mask/merge variants: `k`, `kz`, plus memory-broadcast-like forms (`rmb`, `rmbk`, `rmbkz`).
  - Special tags like `_REV`, `_Int`, `_BAD` indicate alternate/reversed/int-mode/invalid compatibility forms.
- The chunk heavily expands vector families across encoding generations:
  - SSE/SSSE3/SSE4-era ops.
  - AVX/AVX2 (`V*` forms).
  - AVX-512 with mask/zeroing permutations (large table explosion).
- Also includes privileged/system and feature-gated instruction groups (VMX/SMX/XSAVE, SHA/AES, BMI/BMI2, CRC32, MOVDIR*, etc.).

### Dependencies
- Depends on generated instruction-ID enums and decode metadata produced by the X86 TableGen pipeline used by Capstone.
- Consumed by X86 decoder runtime code that walks these tables based on opcode map, prefixes, mode, and ModRM fields.
- Relies on consistent instruction-ID numbering across generated X86 backend artifacts.

### Integration role
This file is the data backbone for byte-stream-to-instruction resolution. In Wine’s bundled Capstone, this determines whether an X86 byte pattern resolves to:
- a valid instruction variant,
- a mode-specific variant (16/32/64),
- or an invalid slot (`0x0`).

### Risks
- Manual edits are high-risk: table index/order integrity is critical.
- A single shifted/mistyped entry can silently misdecode many opcodes.
- Large AVX-512 variant matrices (`k/kz/rmb*`) are especially error-prone for regressions.
- `0x0` placeholders are semantically meaningful; changing them can incorrectly enable unsupported decodes.

### Study notes
- Treat this as generated artifact; investigate generator inputs rather than patching here.
- For debugging decode issues, correlate:
  - table index used by decoder path,
  - selected table slot value,
  - target instruction ID definition.
- Good focus areas in this chunk:
  - transitions from legacy SSE to AVX/AVX-512 expansion,
  - mode-split system instruction tables,
  - repeated masked/broadcast permutations that can hide form-specific bugs.

### Chunk 8: `chunk-d0b05ed8a389-00008-of-00009`

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `00008/00009`)

### Purpose
This chunk is a generated X86 decode table segment: it maps decode states/subtables (`Table11213` … `Table18191`) to internal instruction/action IDs (hex values), primarily for SIMD/crypto/FMA-era instructions.

### Important symbols/configuration in this chunk
- Repeated `TableNNNNN` blocks with small fixed entry lists.
- Entries are numeric IDs plus comments naming the resolved instruction form, e.g. `VFMADD213PSYm`, `VPTERNLOGDZ128rmi`.
- `0x0` entries mark empty/invalid slots for that decode branch.
- Strong operand-form suffix encoding in names:
  - Location/type: `m`, `r`, `rm`, `rr`, `mr`, `rmi`, `rri`.
  - AVX-512 masking/zeroing/broadcast variants: `k`, `kz`, `mb`, `rmb`, `rrbkz`, etc.
  - Width/group markers: `128`, `256`, `Y`, `Z`.
  - Scalar special forms: `_Int`, `SS`, `SD`.
- Covered instruction families include:
  - FMA (`132/213/231`, add/sub, negated forms),
  - AES/GFNI (`VAES*`, `VGF2P8*`),
  - BMI/BMI2-like scalar ops (`ANDN`, `BEXTR`, `PDEP`, `PEXT`, `SARX/SHLX/SHRX`),
  - AVX2 gather/maskmov/permute/broadcast,
  - AVX-512 expand/compress/conflict/popcnt/test/shift/permute/blend/range/reduce/class/ternlog/scatter,
  - Legacy SSE4.1/SHA/CLMUL-style immediate forms near the end.

### Dependencies
- Depends on generated instruction IDs and decode-state layout defined elsewhere in Capstone’s generated X86 backend artifacts.
- Consumed by X86 disassembler decode logic in the same backend (table-driven dispatch).
- As a generated `.inc`, it is tightly coupled to the generator version and source ISA descriptions.

### Integration role
- Core data plane for instruction selection during byte-stream decoding.
- Bridges prefix/opcode/modrm/immediate decode paths to specific semantic instruction forms (including EVEX mask/broadcast/zeroing variants).
- In Wine’s vendored Capstone copy, this directly affects disassembly correctness for modern x86 instructions.

### Risks
- Manual edits are high-risk: a single wrong ID or misplaced `0x0` can silently misdecode instructions.
- Variant explosion (`rm`/`rr` + `k`/`kz` + width + broadcast) increases chances of subtle mismatches.
- Sparse tables with many `0x0` placeholders can hide off-by-one index errors.
- Chunk-only view: surrounding table-indexing logic is not visible here, so local correctness must be validated end-to-end.

### Study notes
- Treat this file as generated; prefer regenerating over hand-editing.
- When debugging decode issues, track:
  - decode state/table number,
  - slot index chosen,
  - resolved hex ID,
  - final mnemonic/form comment.
- Build a suffix cheat sheet (`rmkz`, `rmbk`, `_Int`, `Y/Z/128/256`) before tracing AVX-512 paths.

### Chunk 9: `chunk-d0b05ed8a389-00009-of-00009`

## `sources/gaming/wine/libs/capstone/arch/X86/X86GenDisassemblerTables.inc` (chunk `...00009-of-00009`)

- **Purpose:** This tail chunk is a generated decode lookup region mapping X86 instruction-form keys to internal instruction IDs (hex values), mainly for AVX-512 EVEX forms plus legacy AMD extension families.
- **Important symbols/configuration:**
  - `/* TableNNNNN */` blocks are compact dispatch tables; each entry maps one operand/encoding variant to an opcode record ID.
  - Suffix patterns encode form details: `rm/rri/rmi`, `128/256`, `k` (mask), `z` (zeroing), `b` (broadcast/SAE-style encoded variants), `i` (immediate), and `_REV` alternate operand ordering.
  - Heavy AVX-512 families appear (`VPTERNLOG*`, `VFIXUPIMM*`, `VREDUCE*`, `VRANGE*`, `VGETMANT*`, `VFPCLASS*`, `VPSHLD*`, `VPSHRD*`, `VGF2P8AFFINE*`), then non-EVEX legacy/AMD extensions (`VPCOM*`, `VPROT*`, `BLC*`, `TZMSK`, `T1MSKC`, `LWP*`, `PF*`, `3DNow!`-style ops).
  - Frequent `0x0` entries indicate unsupported/invalid/missing form slots in a fixed table layout.
- **Dependencies:** This file depends on LLVM TableGen-generated X86 opcode/enumeration ordering and companion X86 disassembler decode logic that indexes these tables; it is not standalone semantic logic.
- **Integration role:** Capstone’s X86 decoder uses these tables as a fast form-to-instruction resolution layer during byte-stream disassembly; correctness here directly affects mnemonic/operand selection.
- **Risks:**
  - Manual edits are high-risk due to positional indexing; one shifted value can silently misdecode many instructions.
  - `0x0` holes and near-duplicate masked/unmasked variants are easy to mishandle in downstream logic.
  - `_REV` variants imply operand-order sensitivity; wrong table selection can produce syntactically valid but semantically wrong disassembly.
- **Study notes:**
  - Treat this as data, not algorithmic code; trace from decode-state selector -> table ID -> entry index -> opcode ID.
  - For debugging, compare adjacent form families (`rmik` vs `rmbik` vs `rmikz`) to isolate mask/broadcast/zeroing dispatch bugs.
  - This chunk appears to include the file’s terminal region (legacy extension tables and final sentinel `0x0`).
