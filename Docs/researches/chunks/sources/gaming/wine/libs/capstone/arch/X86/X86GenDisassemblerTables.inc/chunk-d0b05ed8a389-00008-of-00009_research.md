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
