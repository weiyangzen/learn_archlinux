## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk-1bb1a0d1070a-00003-of-00007)

### Purpose
This chunk is a large slice of Capstone’s X86 instruction-metadata table mapping many opcode variants to:
- EFLAGS effects (first field, often `0`, sometimes like `X86_EFLAGS_MODIFY_ZF`)
- Per-operand access semantics (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_READ | CS_AC_WRITE`, `CS_AC_IGNORE`)

It primarily covers AVX/AVX2/AVX-512 floating-point/vector families (`VDIV*`, `VEXP*`, `VEXPAND*`, `VEXTRACT*`, `VFIXUPIMM*`, and large FMA/FMSUB/VFNM* groups).

### Important Symbols / Configuration
- Opcode/mnemonic mapping comments like `/* X86_VDIVPSZ256rrk, X86_INS_VDIVPS: vdivps */`
- Access flags:
  - `CS_AC_WRITE`: destination overwrite
  - `CS_AC_READ | CS_AC_WRITE`: merge/update destination (common with masked merge forms)
  - `CS_AC_IGNORE`: immediate/unused slot placeholder
- EFLAGS markers:
  - Mostly `0` for SIMD/FMA ops
  - `X86_EFLAGS_MODIFY_ZF` seen for `VERR`/`VERW`

### Dependencies
This table depends on shared enum/macro definitions from Capstone X86 headers:
- Internal instruction IDs (`X86_*`)
- Public instruction enums (`X86_INS_*`)
- EFLAGS effect constants (`X86_EFLAGS_*`)
- Operand access constants (`CS_AC_*`)

### Integration Role
This data is consumed by X86 detail/semantics population during disassembly, enabling:
- Operand read/write reporting (important for analyzers, lifters, taint/def-use)
- Flag side-effect reporting
- Consistent behavior across many encoding forms (`r/m`, mask `k`, zeroing `kz`, broadcast `b`, scalar `_Int` variants, etc.)

### Risks / Quality Concerns
- High-volume repetitive entries are error-prone; one bad access flag can silently break downstream dataflow analysis.
- Masked forms (`k` vs `kz`) are subtle:
  - merge forms should often be `READ|WRITE` on destination
  - zeroing forms often `WRITE` only
  Any inconsistency here causes incorrect dependency modeling.
- Notable anomalies worth targeted verification:
  - some `VEXTRACT*mr` entries in this chunk show first operand as `CS_AC_READ`, which may be suspicious for memory-destination encodings.
  - some scalar `_Int` forms use `CS_AC_IGNORE` for one source slot; these should be checked against true operand behavior.

### Study Notes
- Pattern heuristic in this chunk:
  - Pure arithmetic vector ops (`VDIV*`): dst `WRITE` (or `READ|WRITE` under masked merge), sources `READ`
  - `VFIXUPIMM*`: destination frequently `READ|WRITE` + immediate marked `IGNORE`
  - 4-operand legacy FMA forms (`*4*`): typically one `WRITE` destination + three `READ` sources
- For future review, diff this table against a trusted ISA semantic source for:
  1. `VEXTRACT*` store forms
  2. scalar `_Int` variants
  3. all AVX-512 mask/zeroing permutations (`k`/`kz`)
