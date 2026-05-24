### `sources/virtualization-containers/qemu/tests/tcg/i386/x86.csv` (chunk `chunk-dce3ab444c08-00002-of-00003`)

- **Purpose**
  - This chunk is a dense instruction-spec table for x86 vector/virtualization opcodes, likely consumed by QEMU TCG i386 test tooling to drive encode/decode/semantic coverage.
  - It enumerates many instruction forms per mnemonic (register widths, memory forms, masking/broadcast/rounding variants, legacy vs VEX/EVEX/XOP encodings).

- **Important symbols/configuration observed**
  - **Per-row structure (inferred):** human syntax forms, lowercase mnemonic form, opcode/encoding string, validity markers, required ISA feature, addressing/encoding constraints, operand access pattern, and mode/width hints.
  - **Encoding families:** `VEX.*`, `EVEX.*`, `XOP.*`, plus legacy byte encodings (`0F ...`).
  - **Feature gates:** `AVX*`, `AVX2`, `AVX512*` subsets (`F`, `BW`, `DQ`, `VL`, `VNNI`, `VBMI`, `VBMI2`, `IFMA`, etc.), `GFNI`, `PCLMULQDQ/VPCLMULQDQ`, AMD-only `XOP`/`FMA4`, and virtualization features `VTX`/`SVM`.
  - **Operand/behavior markers:** mask/zeroing `{k}{z}`, suppress-all-exceptions `{sae}`, embedded rounding `{er}`, broadcast forms (`m32bcst`, `m64bcst`), VSIB gather addressing (`/vsib`), and operand R/W contracts like `w,r,r` vs `rw,r,r,r`.

- **Dependencies**
  - Depends on a parser/generator that understands this CSV schema and opcode grammar.
  - Depends on CPU feature detection and test gating (many rows are extension-specific or vendor-specific).
  - Depends on assembler/disassembler conventions for operand order and syntax variants.

- **Integration role in repo**
  - Acts as a canonical data source for i386 TCG test generation/validation across a very large instruction surface.
  - Bridges syntax-level test cases to concrete opcode encodings and feature prerequisites.
  - Helps keep coverage consistent across legacy, AVX, AVX2, AVX-512, AMD XOP/FMA4, and virtualization instruction sets in one table.

- **Risks / quality concerns**
  - **Schema opacity:** without header/format doc, column meanings are easy to misread.
  - **High duplication risk:** many near-identical variants (width/mask/encoding) increase drift/inconsistency risk.
  - **Host capability mismatch:** rare extensions (`XOP`, `FMA4`, `AVX512PF/ER`, `VTX/SVM`) can cause fragile or always-skipped tests if gating is wrong.
  - **Chunk boundary truncation:** this chunk starts/ends mid-stream, so validation of row continuity requires full-file context.

- **Study notes**
  - In this segment, instruction families cluster around:
    - floating-point convert/divide/max/min/move ops,
    - large FMA/FMA4 and fused-negated variants,
    - gather/scatter-adjacent and permutation families,
    - packed integer arithmetic/compare/blend/broadcast/compress/expand,
    - virtualization control ops (`VMCALL`, `VMXON`, `VMRUN`, etc.).
  - For deeper auditing, compare one mnemonic across VEX vs EVEX rows to verify consistent operand order, feature tags, and R/W metadata.
