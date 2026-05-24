## File: [X86MappingInsnOp.inc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc) (chunk `1bb1a0d1070a-00004-of-00007`)

### Purpose
This chunk is a large generated operand-access metadata table for X86 instructions in Capstone.  
Each entry ties an internal opcode form (e.g., `X86_VMAXPSZ256rrkz`) to per-operand access flags (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_IGNORE`, or combinations).

### Important symbols/configuration
- `X86_<FORM>`: internal instruction form (encoding/variant-specific).
- `X86_INS_<MNEMONIC>`: normalized public instruction id.
- `CS_AC_*` array: operand-level access classification used by detail mode.
- Variant suffixes encode semantics:
  - `rm`/`rr`/`mr`: operand addressing/form.
  - `Z`, `128`, `256`: EVEX/width families.
  - `k` vs `kz`: masked merge vs masked zeroing behavior.
  - `_Int` / immediate forms: extra immediate operand, often `CS_AC_IGNORE`.
  - `_REV`: reversed operand ordering aliases.

### Dependencies
- Depends on Capstone X86 enum space (`X86_INS_*`, internal `X86_*` forms).
- Depends on shared access-flag constants (`CS_AC_*`) and instruction-detail emission code that consumes this table.

### Integration role
This table feeds operand-access reporting for many SIMD/AVX/AVX2/AVX-512 and virtualization instructions (`VM*`, `VPCMP*`, `VP*`, `VMOV*`, etc.).  
It is central to correctness of `cs_detail` operand access info used by analyzers, emulators, and reverse-engineering tools.

### Risks observed in this chunk
- Many entries use `{ 0 }` (no access metadata), especially in newer EVEX families (`VGETEXP*`, `VGETMANT*`, `VPBROADCAST*`, some blend/broadcast forms), which can under-report reads/writes.
- Some `_REV` entries also have `{ 0 }`, suggesting alias forms may lose operand-access detail.
- Masked forms (`k`/`kz`) are sensitive: merge forms should often be `READ|WRITE` on destination, while zeroing forms are usually `WRITE`; any mismatch causes analysis drift.
- Inconsistency across near-identical variants (legacy/VEX/EVEX) is likely due to generator gaps rather than ISA semantics.

### Study notes
- Treat this file as generated data, not hand-maintained logic.
- Prioritize auditing clusters with `{ 0 }` and `_REV` forms against neighboring populated variants.
- Cross-check scalar merge ops (`VMOVSD/VMOVSS`, `VMAX*/VMIN*`, `VMUL*`) where lane-preservation semantics often require destination read in masked/merge forms.
- If fixing, prefer upstream generator/source-of-truth changes over direct manual edits to this table.
