## `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk `1bb1a0d1070a-00006-of-00007`)

### Purpose
This chunk is part of a large instruction-metadata table mapping many X86 internal opcode variants (especially AVX/AVX2/AVX-512 forms) to Capstone-visible instruction IDs plus operand access flags.

### Important symbols/configuration
- Entry shape is consistently:
  - comment with internal opcode + public ID + mnemonic, e.g. `X86_VPSLLDZrrk -> X86_INS_VPSLLD: vpslld`
  - a numeric field (`0` in this chunk)
  - operand access array like `{ CS_AC_WRITE, CS_AC_READ, CS_AC_READ, 0 }`
- Access flags seen:
  - `CS_AC_READ`
  - `CS_AC_WRITE`
  - `CS_AC_READ | CS_AC_WRITE` (read-modify-write forms, common with masked merge forms `...k`)
  - `CS_AC_IGNORE` (immediates/control fields not treated as read/write data operands)
  - `{ 0 }` (unset/unknown/placeholder in this table)
- Naming patterns encode form details:
  - width/form: `Y`, `Z128`, `Z256`, `Z` (EVEX/AVX-512 families)
  - operands: `rr`, `rm`, `rmb`, `mi`, `ri`, etc.
  - masking: `k` (merge), `kz` (zeroing), consistent with AVX-512 semantics

### Dependencies
- Depends on Capstone constants/enums (`X86_INS_*`, `CS_AC_*`) and matching internal opcode names (`X86_*`) generated from X86 backend tables.
- Consumed by X86 mapping/detail code to populate instruction detail output (operand access behavior).

### Integration role
- This table is a core bridge from decode result to API metadata: it lets downstream consumers (including Wine-integrated tooling) query whether operands are read, written, RMW, or ignored for many vector instructions.
- Covers broad SIMD families in this slice: `VPMUL*`, `VPOPCNT*`, `VPOR/VPXOR`, `VPSH*`, `VPSLL*/VPSRL*/VPSRA*`, `VPSUB*`, `VPTERNLOG*`, `VPTEST*`, `VPUNPCK*`, `VRANGE*`, `VRCP*`, and more.

### Risks / quality concerns in this chunk
- Many entries are `{ 0 }` in places where nearby variants have explicit access flags (notably several `VPSLLD/VPSRAD/VPSRLD/VPSLLVD/VPSRLVD` EVEX forms).  
  - Risk: incomplete operand-access metadata for some encodings.
- Some families show subtle per-form differences (e.g., `k` vs `kz`, memory/scatter/test forms).  
  - Risk: easy to introduce semantic drift if regenerated/edited without cross-checking ISA mask/merge behavior.
- File appears generated and highly repetitive.  
  - Risk: manual edits are error-prone and may be overwritten by generation pipeline.

### Study notes
- Treat this as generated mapping data, not hand-authored logic.
- For validation, compare suspicious `{ 0 }` rows against neighboring forms and ISA semantics (especially AVX-512 masked merge vs zeroing).
- If changing behavior, verify through Capstone detail tests that `cs_insn.detail->x86.operands[*].access` matches expected read/write semantics for affected mnemonics.
