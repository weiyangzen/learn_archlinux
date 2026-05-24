# Research: sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc/chunk-1bb1a0d1070a-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc/chunk-1bb1a0d1070a-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc/chunk-1bb1a0d1070a-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc/chunk-1bb1a0d1070a-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc/chunk-1bb1a0d1070a-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc/chunk-1bb1a0d1070a-00006-of-00007_research.md` |
| 7 | 1572864-1691161 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc/chunk-1bb1a0d1070a-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1bb1a0d1070a-00001-of-00007`

## `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk `0-262144`, partial)

- **Purpose**
  - Auto-generated data table mapping X86 instruction forms (`X86_*` internal opcodes) to:
    - architectural side effects (mostly `X86_EFLAGS_*`, also `X86_FPU_FLAGS_*`)
    - operand access semantics (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_IGNORE`)
  - This is metadata, not executable logic.

- **Important symbols / structure seen**
  - Entry pattern is consistently:
    - comment with internal form + public instruction id (`X86_INS_*`) + mnemonic
    - first field: flag-effects bitmask
    - second field: operand access array ending with `0`
  - Key symbol families:
    - `X86_EFLAGS_*` (`MODIFY`, `TEST`, `RESET`, `UNDEFINED`)
    - `X86_FPU_FLAGS_*`
    - `CS_AC_*` access tags
  - Many variant suffixes encode decode/form details:
    - size/forms: `16/32/64`, `rm/rr/mr/ri/mi/...`
    - aliases/special forms: `_REV`, `_alt`, `_Int`, `_NOREX`, `_NT`

- **Dependencies**
  - Depends on Capstone X86 enum/bitmask definitions for:
    - instruction ids (`X86_INS_*`)
    - flags bitfields
    - operand access constants
  - As an `.inc`, it is intended to be `#include`d by a parent X86 mapping source file that performs lookup.

- **Integration role**
  - Provides canonical instruction semantic metadata used during/after decode for API outputs (implicit flag behavior, operand read/write behavior, and analysis helpers).
  - Enables uniform handling across a very large instruction surface (scalar, SSE/AVX-ish forms, x87, MMX, system instructions, etc.).

- **Risks / quality concerns**
  - Auto-generated file: manual edits are fragile and likely overwritten by generator runs.
  - Any generator bug propagates broadly (many duplicated patterns).
  - Some entries intentionally use `0` (unknown/none), so downstream code must tolerate incomplete metadata.
  - Variant-heavy entries (`_Int`, `_alt`, `_REV`) can diverge subtly; regressions are hard to spot without differential tests.
  - This chunk ends mid-entry (`X86_RDRAND64r`), so full-table validation cannot be done from this chunk alone.

- **Study notes**
  - Read this file as a declarative mapping database, not algorithmic code.
  - For verification, spot-check by instruction families:
    - arithmetic (`ADD/ADC/SUB/...`) vs expected CF/OF/ZF/SF behavior
    - bit-test/bit-manipulation families (`BT/BTS/BLS*`, `PDEP/PEXT`)
    - control-flow conditionals (`J*`, `CMOV*`) for `TEST_*` masks
    - x87 families for `X86_FPU_FLAGS_*`
  - When researching bugs, compare sibling variants in-place (same mnemonic, different operand forms) before assuming decoder logic is wrong.

### Chunk 2: `chunk-1bb1a0d1070a-00002-of-00007`

### `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk `1bb1a0d1070a-00002-of-00007`)

**Purpose**
- This chunk is a large instruction-metadata table for X86 in Capstone, mapping concrete opcode variants to:
  - flag effects (`X86_EFLAGS_*`, `X86_FPU_FLAGS_*`)
  - operand access roles (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_IGNORE`).
- It covers a wide span from scalar integer/system ops (e.g., `ROL/ROR/SAL/SAR/SHL/SHR/SBB/SUB/TEST/SETcc`) into heavy AVX/AVX2/AVX-512 vector families (`VADD*`, `VAND*`, `VCVT*`, `VCMP*`, `VBLEND*`, `VDIV*`, etc.).

**Important symbols / configuration patterns**
- Entry shape is consistent: comment with internal opcode + public insn id + mnemonic, then:
  1. flag mask field
  2. operand-access array terminated by `0`.
- Flag modeling uses explicit semantics:
  - modify/reset/set/test/undefined per flag bit for EFLAGS
  - FPU condition-code modeling via `X86_FPU_FLAGS_*`.
- Access modeling encodes per-operand behavior:
  - read/write for destructive two-operand forms
  - three/four-operand forms for AVX/EVEX (`dst/src1/src2[/imm]`).
- Variant suffixes carry semantic differences:
  - `rm/rr/rmi/...` (memory/register/immediate forms),
  - `_Int`, `_alt`, `_REV` (alternate lowered forms),
  - `Z`, `k`, `kz`, `b` (EVEX width/mask/zeroing/broadcast forms).

**Dependencies**
- Depends on Capstone X86 enum/constants for:
  - instruction ids (`X86_INS_*`)
  - internal opcode names (`X86_*` comments)
  - flag/access bitmasks (`X86_EFLAGS_*`, `X86_FPU_FLAGS_*`, `CS_AC_*`).
- As an `.inc` table, it is consumed by X86 mapping/detail logic elsewhere (not shown in this chunk).

**Integration role**
- Feeds the instruction-detail pipeline used by disassembly consumers (including Wine’s vendored Capstone) for:
  - operand read/write attribution
  - flag side-effect reporting
  - consistency across many ISA extensions and operand encodings.

**Risks / quality concerns in this chunk**
- Many entries have `0` for flags and/or `{0}` access, especially in newer EVEX families; these may indicate unmodeled semantics, stubs, or intentionally omitted detail.
- Large duplicated variant matrices (`*_rm`, `*_rr`, `*_k`, `*_kz`, `*_b`) increase drift risk: one variant can be corrected while peers remain stale.
- `_alt` / `_Int` / `_REV` coexistence can create ambiguity in which row is authoritative for tooling behavior.
- The chunk ends mid-table (`VDIVPDZrrbkz` block), so conclusions are partial.

**Study notes**
- Best way to review is by instruction family, not linearly:
  1. legacy integer/flag-heavy ops (easy to validate against ISA docs),
  2. SSE/AVX arithmetic and compare ops,
  3. AVX-512 masked/broadcast variants,
  4. conversion (`VCVT*`) matrix consistency.
- For audits, compare sibling variants for same mnemonic to catch inconsistent `CS_AC_*` masks quickly.

### Chunk 3: `chunk-1bb1a0d1070a-00003-of-00007`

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

### Chunk 4: `chunk-1bb1a0d1070a-00004-of-00007`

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

### Chunk 5: `chunk-1bb1a0d1070a-00005-of-00007`

### CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (`chunk-1bb1a0d1070a-00005-of-00007`)

- **Purpose:** This chunk is a dense slice of Capstone’s X86 instruction-operand metadata table. Each row maps one internal opcode form (`X86_*`) to a public instruction id (`X86_INS_*`) and per-operand access flags.
- **Core structure in view:** Repeating records like:
  - opcode/form comment (`X86_VPMAXSDZ128rr`, etc.)
  - leading scalar field `0` (uniform here; likely “no extra implicit metadata” for this table dimension)
  - operand access vector using `CS_AC_*` flags, terminated by `0`.
- **Important symbols/config:**
  - `CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_READ | CS_AC_WRITE`, `CS_AC_IGNORE`.
  - Form suffix conventions are heavily used: `rm`, `rr`, `rmi`, `k`, `kz`, `128/256`, `Y`, `Z`, `mb`.
  - `_alt` variants map one encoding to different public mnemonics (`VPCMP` generic vs typed forms like `VPCMPQ`, `VPCMPUD`, etc.).
- **Observed semantic patterns:**
  - Most vector compare/permute/math ops are modeled as `dst=WRITE`, `src1/src2=READ`.
  - Masked merge forms (`...k`) often use `READ|WRITE` on destination (merge semantics).
  - Masked zeroing forms (`...kz`) usually switch destination to `WRITE` only.
  - Immediate control operands are frequently marked `CS_AC_IGNORE`.
- **Dependencies:**
  - Relies on Capstone’s X86 enum space (`X86_*`, `X86_INS_*`) and operand-access constants.
  - Consumed by instruction detail generation (operand read/write reporting in disassembly APIs).
- **Integration role in Wine tree:**
  - This file is part of bundled Capstone under Wine; it enables accurate operand-effect metadata for tools/features that depend on disassembly semantics (analysis, emulation helpers, instrumentation logic).
- **Notable risk signals in this chunk:**
  - Multiple entries have `{ 0 }` access arrays (e.g., several `VPERMDZ*`, `VPERMIL2*`, `VPGATHER*Z128/Z256` forms), indicating missing/unknown operand-access annotations.
  - Inconsistencies between closely related forms (`mrk` vs `mr` / `rrk` vs `rr`) suggest potential correctness drift if autogenerated rules are incomplete.
  - `_REV` forms and alternate IDs increase chance of mismatched operand-order semantics if consumers assume uniform indexing.
- **Study notes / follow-up focus:**
  - Compare all `{ 0 }` entries against Intel semantics and neighboring filled entries.
  - Verify mask semantics (`k` vs `kz`) across families where destination toggles between `WRITE` and `READ|WRITE`.
  - Track whether this file is generated from upstream scripts; fixes should be made at generator level, not hand-edited rows.

### Chunk 6: `chunk-1bb1a0d1070a-00006-of-00007`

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

### Chunk 7: `chunk-1bb1a0d1070a-00007-of-00007`

### CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsnOp.inc` (chunk `...00007-of-00007`)

**Purpose**
- This chunk is the tail of Capstone’s X86 instruction-op metadata table: per internal opcode variant, it records:
  - status-flag effects (EFLAGS/FPU flags bitmasks), and
  - per-operand access (`CS_AC_READ`, `CS_AC_WRITE`, `CS_AC_READ|CS_AC_WRITE`, `CS_AC_IGNORE`).
- It mainly covers late-alphabet instruction families (`V*`, `W*`, `X*`), including AVX/AVX-512 vector math/shuffle/scatter plus legacy/system ops.

**Important symbols/configuration seen**
- Entry shape: `{ <flags_mask_or_0>, { <op0_access>, <op1_access>, ... , 0 } }`.
- Comment triples map variants to canonical instruction:
  - internal form: `X86_VSUBPSZ256rrkz`
  - public id: `X86_INS_VSUBPS`
  - mnemonic: `vsubps`
- Access constants:
  - `CS_AC_WRITE`, `CS_AC_READ`, `CS_AC_READ | CS_AC_WRITE`, `CS_AC_IGNORE`.
- Flag masks:
  - `X86_EFLAGS_*` (e.g., `VTEST*`, `XOR*`, `XADD*`, `XTEST`)
  - `X86_FPU_FLAGS_*` (e.g., `WAIT`, `FXCH`/`XCH_F`)

**Dependencies**
- Depends on enum/index alignment across:
  - internal opcode variants (`X86_<variant>`),
  - public instruction ids (`X86_INS_*`),
  - whichever table/array indexes this metadata by opcode id.
- Consumed by Capstone X86 detail generation (operand access + flag side-effects), so downstream users in Wine tooling rely on this for semantic analysis.

**Integration role**
- Critical semantic layer between decode and consumer-facing metadata.
- Distinguishes variant behavior across AVX-512 suffix patterns (`k` merge-mask, `kz` zero-mask, width/encoding variants, immediates), affecting whether destination is pure write vs read-modify-write.
- Enables higher-level analyses (dataflow, side-effect classification, disasm tooling correctness).

**Notable patterns and risks in this chunk**
- Strong regularity across large AVX-512 families (`VREDUCE*`, `VRNDSCALE*`, `VSCALEF*`, `VSHUFF*`, `VSQRT*`, `VSUB*`, `VXOR*`, `VUNPCK*`), mostly consistent access semantics.
- Expected masked-merge behavior appears in many entries via `CS_AC_READ | CS_AC_WRITE` on destination.
- Some entries are explicit zero-access placeholders (`{ 0 }`), including:
  - `VZEROALL`, `VZEROUPPER` (plausible as no explicit operands),
  - but also specific arithmetic variants like `VSUBPDZrrb`, `VSUBPSZrrb` (+ `k`/`kz`) where neighboring variants carry full metadata; these stand out as potential metadata gaps.
- Scatter variants show mixed write/read modeling on memory-like operand positions; correctness is subtle and easy to regress.
- Because this is dense, repetitive table data, copy/paste or generator drift can silently introduce wrong operand access/flag info.

**Study notes**
- Treat suffixes as semantic hints when auditing:
  - `k` often implies merge (dest read+write), `kz` often pure write.
  - scalar forms (`SD/SS`) frequently include passthrough source reads.
- For confidence checks, compare suspicious zeroed entries against adjacent sibling variants in same family.
- If modifying, verify both operand access and flag masks together; semantic bugs here won’t break decode but will break analysis quality.
