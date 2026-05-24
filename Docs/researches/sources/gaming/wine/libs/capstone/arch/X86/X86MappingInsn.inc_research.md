# Research: sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc/chunk-9f55506a016b-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc/chunk-9f55506a016b-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc/chunk-9f55506a016b-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc/chunk-9f55506a016b-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc/chunk-9f55506a016b-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc/chunk-9f55506a016b-00006-of-00007_research.md` |
| 7 | 1572864-1690751 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc/chunk-9f55506a016b-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9f55506a016b-00001-of-00007`

## `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc` (chunk 1/7)

### Purpose
Auto-generated X86 instruction mapping table for Capstone.  
This chunk defines per-instruction metadata entries used to map internal opcode IDs (e.g., `X86_ADC32rr`) to public Capstone instruction IDs (e.g., `X86_INS_ADC`) plus semantic metadata.

### Important symbols/configuration
- Entry shape appears as:
  - `internal_opcode`, `public_insn_id`, `mode_flag`
  - Optional metadata under `#ifndef CAPSTONE_DIET`: read regs, write regs, groups, and two trailing flags.
- `CAPSTONE_DIET` strips most semantic metadata (regs/groups), leaving lighter mapping only.
- `mode_flag` is commonly `1` for 64-bit forms and `0` otherwise.
- Repeated variant suffixes encode opcode forms:
  - `_rm/_mr/_rr/_ri/_mi`, `_REV`, `_alt`, `_Int`, `_NOREX`, width suffixes (`8/16/32/64`).

### Dependencies
- X86 opcode/insn/reg/group enums (e.g., `X86_*`, `X86_INS_*`, `X86_REG_*`, `X86_GRP_*`) from Capstone’s X86 generated headers.
- Consumed by X86 mapping/decoder code in Capstone to serve detail APIs (`regs_read`, `regs_write`, groups, branch/call classification).

### Integration role
- Central metadata source for X86 detail mode in Wine’s vendored Capstone.
- Drives higher-level behavior such as:
  - instruction classification (`CALL`, `RET`, `INT`, SIMD/FPU/privileged groups),
  - mode gating (`X86_GRP_MODE64`, `X86_GRP_NOT64BITMODE`),
  - register side-effect reporting (e.g., `EFLAGS`, `RSP/ESP`, implicit regs like `RAX/RDX` on mul/div),
  - branch-relative tagging for control flow (`Jcc`, `JMP`, `CALLpcrel*`).

### Risks / caveats
- Auto-generated file: manual edits are fragile and likely overwritten by regeneration.
- Metadata quality risk in sparse entries (`{0}` groups/regs) and alias-heavy variants (`_alt`, `_Int`) can affect analysis consumers.
- Mode/group mismatches would cause incorrect disassembly semantics (especially control-flow and privileged instruction handling).
- Truncated chunk ends mid-entry (`X86_SAR8r1`), so full-file conclusions must be deferred until remaining chunks are reviewed.

### Study notes
- Strong recurring patterns:
  - ALU ops generally write `EFLAGS`; `ADC/SBB` often read+write `EFLAGS`.
  - Stack/control-flow ops explicitly model `ESP/RSP` effects.
  - SIMD/FPU families are heavily grouped (`SSE1/2/3/4.1/4.2`, `SSSE3`, `FPU`, `MMX`, `3DNOW`, `BMI/BMI2`, `ADX`, `AES`).
  - Legacy mode restrictions are explicit (`NOT64BITMODE`) for obsolete/16-32-bit-only instructions.
- This chunk spans broad opcode range (roughly `A...S` families), including scalar ALU, SIMD, x87, control flow, stack, system/privileged, and bit-manipulation instructions.

### Chunk 2: `chunk-9f55506a016b-00002-of-00007`

## Chunk Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc` (bytes 262144–524288)

- **Purpose**: This chunk is part of Capstone’s X86 instruction-mapping table, translating internal opcode IDs (e.g., `X86_SBB32rr`) to public instruction enums (e.g., `X86_INS_SBB`) plus metadata used for operand/feature semantics.

- **Key symbols and structure**:
  - Entry shape is consistently: `{ internal_opcode, public_insn, mode64_flag, ...metadata... }`.
  - `mode64_flag` appears to be `1` for 64-bit-only/64-bit forms and `0` otherwise.
  - Under `#ifndef CAPSTONE_DIET`, entries include implicit read/write registers and instruction groups.
  - Common metadata symbols in this chunk:
    - Registers: `X86_REG_EFLAGS`, `X86_REG_CL`, `X86_REG_XMM0`, string-op regs like `RDI/RCX/RAX`.
    - Groups: `X86_GRP_AVX`, `X86_GRP_AVX512`, `X86_GRP_VLX`, `X86_GRP_NOVLX`, `X86_GRP_AES`, `X86_GRP_BMI/BMI2`, `X86_GRP_SHA`, `X86_GRP_SSE1/SSE2`, `X86_GRP_FPU`, `X86_GRP_PRIVILEGE`, `X86_GRP_INT`, `X86_GRP_MODE64`, `X86_GRP_NOT64BITMODE`.
  - Naming suffixes encode operand forms and EVEX variants: `rm`, `rr`, `rmi`, `rri`, `k`, `kz`, `b`, `_Int`, `_alt`, `_REV`.

- **Instruction coverage seen in this chunk**:
  - Scalar/int/control: `SAR/SHL/SHR/SHLD/SHRD`, `SBB`, `SUB`, `TEST`, `SCAS/STOS`, `STI/STC/STD/STAC`, `SYSCALL/SYSRET`, `SGDT/SIDT`.
  - Legacy FP: `FSUB/FSUBR/FSQRT/FTST/FUCOM*`.
  - SIMD/crypto/system extensions: SHA, AES, BMI/TBM.
  - Very large AVX/AVX2/AVX-512 surface: arithmetic (`VADD*`, `VDIV*`), compare (`VCMP*`, `VCOMIS*`), blend/logic (`VBLEND*`, `VAND*`), broadcast/extract, and many conversion families (`VCVT*`, `VCVTT*`, signed/unsigned, 32/64-bit, packed/scalar, masked EVEX forms).

- **Dependencies and integration role**:
  - Depends on X86 enum/type definitions (`X86_*` opcode IDs, `X86_INS_*`, `X86_REG_*`, `X86_GRP_*`).
  - Consumed by the X86 mapping layer to expose normalized instruction IDs and semantic metadata in disassembly output (especially when diet mode is off).

- **Risks / review hotspots**:
  - High-volume repetitive data makes metadata drift likely (missing group tags or implicit regs on specific variants).
  - `_Int`/`_alt`/`_REV` forms are especially error-prone for semantic parity with base forms.
  - Mixed presence of feature groups (`0` vs expected group) in adjacent variants suggests potential inconsistency points to validate.
  - Chunk ends mid-entry (`#ifn...`), so table completeness/compile correctness cannot be confirmed from this slice alone.

- **Study notes**:
  - Treat this as declarative semantic mapping, not algorithmic logic.
  - For auditing, diff by instruction family (e.g., all `VCVTTPS2*`) and verify consistent group/implicit-reg metadata across width/mask/broadcast variants.
  - `CAPSTONE_DIET` materially changes available semantic detail; behavior differences in downstream consumers may depend on this build flag.

### Chunk 3: `chunk-9f55506a016b-00003-of-00007`

## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc` (bytes 524288–786432)

### Purpose
This chunk is part of Capstone’s X86 instruction mapping table: it maps many internal opcode symbols (for specific encodings/forms) to public Capstone instruction IDs, plus optional metadata used for detailed disassembly.

### Important symbols/configuration
- Entry pattern is consistently:
  - internal opcode enum (example: `X86_VFMADD132PDZ128rkz`)
  - public instruction ID (example: `X86_INS_VFMADD132PD`)
  - a small numeric flag (`0`/`1`)
  - optional metadata under `#ifndef CAPSTONE_DIET`
- `CAPSTONE_DIET` strips rich metadata fields; non-diet builds include implicit regs and group tags.
- Group tags seen here: `X86_GRP_AVX`, `X86_GRP_AVX2`, `X86_GRP_AVX512`, `X86_GRP_FMA4`, `X86_GRP_XOP`, `X86_GRP_PFI`, `X86_GRP_MODE64`, `X86_GRP_NOT64BITMODE`, `X86_GRP_NOVLX`.
- Notable explicit implicit-register metadata appears in `VMASKMOVDQU` (`EDI`/`RDI` depending on mode).

### Instruction families covered in this slice
- Extract/insert/vector-lane ops: `VEXTRACT*`, `VINSERT*`
- Fixup/classification/exponent/mantissa ops: `VFIXUPIMM*`, `VFPCLASS*`, `VGETEXP*`, `VGETMANT*`
- FMA families and variants: `VFMADD*`, `VFMSUB*`, `VFNMADD*`, `VFNMSUB*`, including `132/213/231`, addsub, FMA4, `_REV`, `_Int`
- Gather/prefetch and GFNI-like ops: `VGATHER*`, `VGATHERPF*`, `VGF2P8*`
- Misc AVX vector ops: `VHADD*`, `VHSUB*`, `VLDDQU`, `VMASKMOV*`, `VMAX*`

### Dependencies and integration role
- Depends on enum/type definitions elsewhere for:
  - internal opcode names (`X86_*`)
  - public instruction IDs (`X86_INS_*`)
  - groups (`X86_GRP_*`) and registers (`X86_REG_*`)
- Integrated into the X86 backend’s opcode-to-API mapping path, enabling:
  - stable instruction IDs in disassembly output
  - instruction group classification (`detail->groups`)
  - implicit register metadata where provided

### Risks and quality concerns
- Highly repetitive generated data; manual edits are error-prone and hard to review.
- Metadata inconsistency risk: many masked EVEX forms (`*k`, `*kz`) show zeroed group fields while nearby forms carry group tags; may be intentional or generator artifact, but can affect consumers relying on group membership.
- The third numeric flag (`0/1`) appears semantically important (often `1` on `*64*` variants and mode-specific forms); wrong values could break mode/operand interpretation.
- `CAPSTONE_DIET` removes metadata, so behavior differences between diet/non-diet builds are expected and can surprise downstream tooling.

### Study notes
- Use suffix decoding to reason quickly:
  - `Z128/Z256/Z` for EVEX width families
  - `rm/rr/mr` for operand form
  - `k/kz` for opmask/zeroing
  - `mb` for broadcast memory forms
  - `i/ib` immediate-bearing forms
- For audits, compare one mnemonic family across legacy AVX, AVX2, AVX512, FMA4, and XOP entries to spot missing/uneven group tags.
- Verify any behavior claim against neighboring chunks, since this is only a partial file view.

### Chunk 4: `chunk-9f55506a016b-00004-of-00007`

## CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc` (chunk `9f55506a016b-00004-of-00007`)

- **Purpose**
  - This chunk is part of Capstone’s X86 instruction-mapping table: it maps many internal opcode variants (`X86_*`) to public instruction IDs (`X86_INS_*`) plus metadata used by disassembly output and feature grouping.
  - It is data-driven (no control flow), likely generated from upstream LLVM/Capstone tables.

- **Important symbols/configuration observed**
  - Repeating record shape: `{ internal_opcode, public_insn, mode_flag, ...metadata... }`.
  - `#ifndef CAPSTONE_DIET` gates richer metadata; diet builds keep minimal mapping and drop most per-instruction details.
  - Metadata arrays include:
    - implicit read regs,
    - implicit write regs,
    - instruction groups (`X86_GRP_*`),
    - trailing numeric fields (likely feature/flag auxiliaries).
  - `mode_flag` is often `0`/`1`; in this chunk `1` aligns frequently with 64-bit-sensitive forms (e.g., some `...64...` VM instructions, `VMOVQ`-related forms).
  - Suffix conventions are heavily systematic:
    - `rm`/`rr`/`mr` = operand form,
    - `Y`, `Z128`, `Z256`, `Z` = vector width families (AVX/AVX2/AVX-512),
    - `k`/`kz` = mask and zeroing forms,
    - `b`/`bk` = broadcast/masked broadcast forms,
    - `_REV`, `_Int`, `_alt` = alternate operand ordering or alias mapping variants.

- **Dependencies and integration role**
  - Depends on X86 enum/type definitions from Capstone headers (opcode enums, instruction enums, register enums, group enums).
  - Consumed by X86 decoder/disassembler mapping logic to:
    - normalize many machine encodings into canonical `X86_INS_*`,
    - attach semantic groups like `AVX`, `AVX2`, `AVX512`, `VLX`, `BWI`, `NOVLX`, `PCLMUL`, `PRIVILEGE`, `VM`, etc.
  - This chunk specifically covers large AVX/AVX2/AVX-512 vector families (`VMAX*`, `VMIN*`, `VMOV*`, `VP*`) and VMX/SVM instructions (`VMCALL`, `VMRUN`, `VMWRITE`, `VMXON`, etc.).

- **Risks / correctness concerns**
  - High-volume repetitive entries are prone to silent metadata drift (wrong group tag, missing `VLX`, wrong mode tag).
  - Many entries have `{ 0 }` group metadata while nearby variants are grouped; may be intentional but worth validating against ISA expectations.
  - Alias/alt entries (`VPCMP` vs `VPCMP*`) and `_REV` forms increase risk of inconsistent operand semantics in downstream pretty-print/detail APIs.
  - `CAPSTONE_DIET` builds lose detail; tools relying on groups/implicit regs must not assume availability.

- **Study notes**
  - Treat this file as authoritative lookup data, not hand-maintained logic.
  - When auditing, compare by instruction family (all widths/forms together) to catch missing/mismatched tags.
  - VM-related rows are useful anchors for privilege/mode classification behavior.

### Chunk 5: `chunk-9f55506a016b-00005-of-00007`

## `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc` (chunk `9f55506a016b-00005-of-00007`)

- **Purpose**
  - This chunk is a dense slice of Capstone’s X86 instruction-mapping table: it maps internal opcode symbols (e.g. `X86_VPMAXUDZ256rrk`) to public Capstone instruction IDs (e.g. `X86_INS_VPMAXUD`) plus optional metadata.
  - It is data-driven decode metadata, not executable logic.

- **Important symbols / schema**
  - Repeating entry shape is:
    - `{ internal_opcode, public_insn_id, 0, ...metadata under `#ifndef CAPSTONE_DIET`... }`
  - Metadata block pattern:
    - `{ regs_read }, { regs_write }, { groups... }, 0, 0`
  - Common group tags seen:
    - `X86_GRP_AVX`, `X86_GRP_AVX2`, `X86_GRP_AVX512`, `X86_GRP_VLX`, `X86_GRP_BWI`, `X86_GRP_DQI`, `X86_GRP_XOP`, `X86_GRP_NOVLX`.
  - Naming conventions visible in this chunk:
    - `Z`/`Y` variants (EVEX/VEX-era encodings), `128`/`256` width markers, `k`/`kz` mask+zero forms, `b` broadcast forms, `_alt` alias entries, `_REV` reversed semantic variants.

- **Instruction families covered in this slice**
  - Large AVX/AVX2/AVX-512 vector families including:
    - `VPCMP*`, `VPCOM*`, `VPCOMPRESS*`, `VPEXPAND*`
    - `VPERM*`, `VPERMI2*`, `VPERMT2*`
    - `VPGATHER*`, `VPHADD*`, `VPHSUB*`
    - `VPINSR*`, `VPEXTR*`
    - `VPMOV*` convert/mask move families (`VPMOVM2*`, `VPMOV*2M`, signed/unsigned narrowing/widening)
    - `VPMAX*`, `VPMIN*`, `VPMUL*`, `VPMADD*`
  - Also includes legacy/AMD XOP-tagged families (`VPCOM*`, `VPHADD*`/`VPHSUB*` XOP forms).

- **Dependencies / integration role**
  - Depends on enums/macros from Capstone X86 headers (`X86_INS_*`, `X86_GRP_*`, internal opcode enum symbols).
  - Feeds Capstone’s X86 decode-to-API mapping layer so disassembly exposes stable instruction IDs and feature-group metadata.
  - `CAPSTONE_DIET` compile mode strips much of metadata, affecting downstream feature/group introspection.

- **Risks / quality concerns**
  - High-volume generated table is prone to subtle metadata drift (wrong/missing group tags) that won’t break compile but can break feature filtering.
  - Alias pairs (`*_alt`) can create ambiguity if consumers assume one mnemonic per opcode.
  - Many entries show `{ 0 }` group arrays; some may be intentional, but this is a hotspot for incomplete tagging.
  - Chunk starts/ends mid-table (and ends mid-entry), so local correctness cannot be fully judged without adjacent chunks.

- **Study notes**
  - Treat this file as generated data; prefer tracing generation pipeline over manual edits.
  - For auditing, use pattern checks:
    - base vs `k`/`kz`/`b` variants should keep consistent `X86_INS_*` and expected groups.
    - `Y` vs `Z` families should reflect AVX2 vs AVX-512(+`VLX`/`BWI`/`DQI`) grouping where applicable.
  - Cross-validate with neighboring chunks and enum definitions to confirm no missing/duplicate opcode mappings.

### Chunk 6: `chunk-9f55506a016b-00006-of-00007`

### `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc` (chunk `chunk-9f55506a016b-00006-of-00007`)

**Purpose**
- This chunk is a dense instruction-mapping table for Capstone’s X86 backend, mapping many internal opcode variants to canonical public instruction IDs (`X86_INS_*`) plus optional metadata (register effects and instruction groups).
- The slice covers mostly vector/SIMD families in the `VP*` and `VR*` ranges (AVX/AVX2/AVX-512 and some XOP-era ops).

**Important symbols/config patterns**
- Repeated entry shape: `{ internal_opcode, public_insn, 0, ...metadata... }`.
- Metadata is gated by `#ifndef CAPSTONE_DIET`; diet builds keep only minimal mapping and drop rich detail.
- Group tags frequently used here: `X86_GRP_AVX`, `X86_GRP_AVX2`, `X86_GRP_AVX512`, `X86_GRP_VLX`, `X86_GRP_BWI`, `X86_GRP_DQI`, `X86_GRP_NOVLX`, `X86_GRP_XOP`, `X86_GRP_CDI`.
- Variant suffixes encode form details: `Z128/Z256/Z` (EVEX width families), `Y` (256-bit AVX2 forms), `k/kz` (mask + zeroing), `b` (broadcast-capable mem forms), `ri/mi/rm/rr` operand forms, and occasional `_REV` alternates.
- `VPTEST*` entries visibly mark `X86_REG_EFLAGS` writes, unlike most vector arithmetic entries.

**Dependencies**
- Depends on large enum sets (`X86_*` opcodes, `X86_INS_*` instruction IDs, `X86_GRP_*` groups, `X86_REG_*`) defined elsewhere in Capstone’s X86 generated headers/sources.
- Consumed by X86 decode/disassembly paths that need canonical instruction IDs and detail metadata for API output.

**Integration role**
- Central lookup layer between decoder-internal opcodes and user-facing disassembly semantics.
- Supplies feature-group classification used by clients for filtering/capability reasoning (e.g., AVX512/VLX/BWI checks) and detail-mode register/group reporting.

**Risks / quality concerns**
- Many near-duplicate entries increase risk of silent metadata drift (one form updated, sibling forms not).
- Numerous `{ 0 }` group blocks in this chunk may indicate intentionally unclassified forms or missing classification; both affect downstream feature-group consumers.
- Inconsistent group tagging across similar families (some forms tagged AVX512/VLX, others zeroed) should be treated as potential correctness hotspots.
- `_REV` and mask/broadcast permutations are easy places for operand-order or semantic mismatches if regenerated incorrectly.

**Study notes**
- Treat this file as generated data; prefer tracing back to generation rules over manual edits.
- For auditing, compare one instruction family end-to-end across widths/forms (e.g., `VPSLLD*`, `VPTESTNMD*`, `VPXOR*`) and verify group/register metadata consistency.
- Pay extra attention to EVEX form matrices (`rm/rmb/rmk/rmkz/rr/rrk/rrkz`) since coverage is broad and error-prone.

### Chunk 7: `chunk-9f55506a016b-00007-of-00007`

### CHUNK `chunk-9f55506a016b-00007-of-00007`  
Source: `sources/gaming/wine/libs/capstone/arch/X86/X86MappingInsn.inc` (partial tail region)

**Purpose**
- This chunk is a large slice of Capstone’s X86 instruction-mapping table: each record maps an internal opcode/form (`X86_*`) to a public instruction ID (`X86_INS_*`) plus optional metadata (regs read/write, groups, branch flags).
- It primarily covers late-alphabet SIMD/system families (`VRCP*` through `XTEST`).

**Important Symbols / Configuration**
- `X86_*` (left field): internal opcode/form variant (encodes form details like vector width, masking, broadcast, immediate).
- `X86_INS_*` (middle field): normalized public instruction enum exposed by disassembly APIs.
- Third numeric field (`0`/`1`): mode/form discriminator; `1` appears on many `*64`/64-bit forms.
- `#ifndef CAPSTONE_DIET`: metadata is only compiled in non-diet builds.
- Metadata payload pattern (inferred): `{regs_read}, {regs_write}, {groups}, branch_rel, ...`.
- Group tags seen: `X86_GRP_AVX`, `X86_GRP_AVX512`, `X86_GRP_VLX`, `X86_GRP_NOVLX`, `X86_GRP_PRIVILEGE`, `X86_GRP_MODE64`, `X86_GRP_RTM`, `X86_GRP_HLE`, `X86_GRP_FPU`, `X86_GRP_FSGSBASE`, `X86_GRP_SSE1`, `X86_GRP_SSE2`, `X86_GRP_PFI`, etc.
- Register side effects explicitly modeled for some ops (e.g., `EFLAGS`, `YMM0-15`, `EAX/ECX/EDX`, `RAX/RDX` for XSAVE/XRSTOR family).

**Dependencies**
- Depends on enum/type definitions declared elsewhere: `X86_*`, `X86_INS_*`, `X86_REG_*`, `X86_GRP_*`, and `CAPSTONE_DIET`.
- Consumed by X86 detail/semantic layers that expose instruction groups and implicit register effects.

**Integration Role**
- Acts as a canonical lookup table bridging decode results to API-facing instruction identity and semantic annotations.
- Enables downstream consumers (analysis, feature detection, lifter tooling) to query instruction class/mode and implicit effects.
- This chunk specifically contributes AVX/AVX512 vector math/shuffle/scatter metadata plus system/transactional/xsave/xor-family mappings.

**Risks / Quality Concerns**
- Many entries carry zeroed metadata (`{0}` groups/regs), while nearby variants are tagged; this can cause inconsistent classification across equivalent forms.
- Mode/group subtlety (`VLX` vs `AVX512` vs `NOVLX`) is easy to mis-tag and can break ISA filtering logic.
- Form explosion (`Z*`, `128/256`, `k/kz`, `b`, `_Int`) increases chance of drift between variants.
- If `CAPSTONE_DIET` is enabled, semantic richness disappears; tooling relying on groups/implicit regs must handle missing detail.

**Study Notes**
- Naming pattern is highly structured:
- `Z` often marks EVEX forms; `Y` commonly VEX-256 lineage.
- `128/256` indicate vector length classes.
- Suffixes: `m/r` memory/register source, `k` mask, `kz` mask+zeroing, `b` broadcast, `i` immediate.
- `_Int` appears on immediate/control subforms; `*_REV` marks reversed operand encodings.
- Useful anchor families in this chunk: `VREDUCE*`, `VRNDSCALE*`, `VRSQRT14/28*`, `VSCALEF*`, `VSHUF*`, `VSQRT*`, `VSUB*`, `VXOR*`, `VUNPCK*`, then system/RTM/HLE/XSAVE/XOR classic scalar ops.
