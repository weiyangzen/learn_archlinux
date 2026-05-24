# Research: sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc/chunk-f5d910db37b8-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc/chunk-f5d910db37b8-00002-of-00003_research.md` |
| 3 | 524288-579661 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc/chunk-f5d910db37b8-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f5d910db37b8-00001-of-00003`

### Chunk Notes: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc` (bytes 0–262144)

**Purpose**
- Auto-generated AArch64 instruction-mapping data for Capstone.
- Maps internal decoder opcodes (e.g., `AArch64_ADDXri`) to public Capstone instruction IDs (e.g., `ARM64_INS_ADD`).
- Provides optional per-instruction metadata used by detail mode (implicit regs, groups, control-flow traits).

**Important symbols / structure**
- Repeating entry shape:
  - Internal opcode enum
  - Public `ARM64_INS_*` enum
  - Under `#ifndef CAPSTONE_DIET`: metadata fields
- Metadata visibly includes:
  - Implicit registers read/write arrays (e.g., `ARM64_REG_NZCV`, `ARM64_REG_LR`, `ARM64_REG_SP`)
  - Group tags (e.g., `ARM64_GRP_NEON`, `ARM64_GRP_CRYPTO`, `ARM64_GRP_PAC`, `ARM64_GRP_JUMP`, `ARM64_GRP_CALL`, `ARM64_GRP_BRANCH_RELATIVE`)
  - Two trailing integer flags used for control-flow classification (exact semantics inferred from patterns like `B`, `BL`, `BLR`, `BR`).

**Configuration behavior**
- `CAPSTONE_DIET` strips most metadata, keeping only core opcode→instruction mapping.
- Non-diet builds retain richer semantic classification for disassembly detail APIs.

**Dependencies**
- Depends on enum/type definitions from Capstone ARM64 headers and generated AArch64 backend tables.
- Consumed by AArch64 mapping/detail logic in Capstone’s disassembly pipeline.
- This is generated data; correctness depends on generator + upstream instruction definitions.

**Integration role**
- Central translation layer between decode-time instruction variants and stable public API IDs.
- Normalizes many encodings/variants (scalar/NEON/SVE/SME/PAC/atomic/system) under shared Capstone instruction IDs while preserving variant metadata.
- Feeds features like instruction groups, implicit register reporting, and branch/call analysis.

**Risks / maintenance concerns**
- Manual edits are fragile and likely overwritten by regeneration.
- If enum ordering or generated tables diverge from consumers, mappings silently misclassify instructions.
- `CAPSTONE_DIET` can hide metadata-dependent behavior differences in downstream tools.
- Chunk ends mid-entry (`AArch64_LDRHpost`), so full-file validation is required before conclusions on completeness.

**Study notes**
- Naming conventions are highly informative:
  - Suffixes like `W/X`, `v*`, `Z*`, `P*`, `*_REAL`, `post/pre`, `ri/rr` encode operand class/addressing form/ISA extension.
- Good verification targets:
  - Control-flow ops (`B/BL/BLR/BR`) for group/flag consistency.
  - PAC/system/atomic families for implicit register and group tagging consistency.
- For future research, pair this file with:
  - The generator source
  - AArch64 detail-printer / mapping consumer code to confirm trailing-flag semantics.

### Chunk 2: `chunk-f5d910db37b8-00002-of-00003`

### CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc` (bytes 262144–524288)

- **Purpose:** This chunk is a large segment of Capstone’s AArch64 instruction mapping table, translating internal opcode IDs (`AArch64_*`) to public Capstone instruction enums (`ARM64_INS_*`) plus optional metadata (register effects, groups, branch flags).
- **Structure:** Entries are repetitive structs of the form `{ internal_op, public_insn, ...metadata... }`, with metadata compiled out under `#ifdef CAPSTONE_DIET`.
- **Important symbols/configuration:**  
  - `AArch64_*` keys: internal opcode variants (scalar, NEON, SVE/SME, addressing forms like `post/pre/ro/ui`, lane/indexed forms).  
  - `ARM64_INS_*` values: normalized public instruction IDs (many variants collapse to one public mnemonic).  
  - `#ifndef CAPSTONE_DIET`: toggles detailed metadata presence.  
  - Metadata fields observed: register arrays and group tags (`ARM64_GRP_NEON`, `ARM64_GRP_CRYPTO`, `ARM64_GRP_PRIVILEGE`, `ARM64_GRP_PAC`, `ARM64_GRP_RET`, `ARM64_GRP_JUMP`, `ARM64_GRP_BRANCH_RELATIVE`, `ARM64_GRP_INT`, `ARM64_GRP_FPARMV8`), plus branch-related booleans.
- **Opcode coverage visible in this chunk:** heavy load/store families (`LDR*`, `STR*`, `ST*`), atomic/memory-order ops (`LDSET*`, `SWP*`, `STL*`), SVE/SME vector forms (`*_Z*`, `*_P*`, `*_M*`), crypto (`SHA*`, `SM3*`, `SM4*`, `PMULL*`), PAC/privileged/system (`PAC*`, `MRS/MSR`, `SVC`, `SYS*`), and saturating/rounding arithmetic (`SQ*`, `UQ*`, `SQR*`, etc.).
- **Dependencies:** Depends on Capstone ARM64 enum/type definitions for instruction IDs, register IDs, and instruction groups; also depends on upstream AArch64 opcode naming conventions used by the generator/source backend.
- **Integration role:** Core lookup data used by the AArch64 disassembly pipeline to emit stable instruction IDs and instruction-detail metadata to Capstone consumers in Wine.
- **Risks/maintenance concerns:**  
  - Many entries have zeroed metadata; consumers relying on precise implicit reg/group info may see incomplete detail for newer SVE/SME variants.  
  - Variant collapsing (`many AArch64_* -> one ARM64_INS_*`) can hide fine-grained encoding distinctions unless other layers preserve them.  
  - Likely generated file; manual edits may be overwritten by regeneration.  
  - Partial chunk ends mid-symbol (`AArch64_UQA...`), so interpretation is limited to visible slice.
- **Study notes:**  
  - Suffixes encode addressing/shape semantics (`post`, `pre`, `roW/roX`, `ui`, `i`, `indexed`, lane width tags).  
  - Group tags are sparse but crucial for semantic classification (control-flow, privilege, crypto, SIMD).  
  - For deeper behavior, pair this table with the consumer code that reads these fields and with enum definitions to confirm exact struct field meaning.

### Chunk 3: `chunk-f5d910db37b8-00003-of-00003`

## `sources/gaming/wine/libs/capstone/arch/AArch64/AArch64MappingInsn.inc` (chunk `f5d910db37b8-00003-of-00003`)

- **Purpose**: This chunk is a generated mapping table that binds many AArch64 opcode variants (`AArch64_*`) to Capstone public instruction IDs (`ARM64_INS_*`), mostly covering late-alphabet instructions (`U*`, `W*`, `X*`, `Z*`) including SVE/SME and NEON forms.
- **Key symbols/patterns**:
- `AArch64_<ENCODING_VARIANT>, ARM64_INS_<MNEMONIC>` is the core mapping pair.
- Variant suffixes (`_ZPmZ_`, `_ZZZ_`, `_PPP_`, `_v8i16`, `_shift`, etc.) distinguish operand shape/ISA form while collapsing to one public mnemonic.
- `#ifndef CAPSTONE_DIET` gates detail metadata; in diet builds, only minimal mapping survives.
- Metadata tuple layout here is mostly `{ implicit_reads }, { implicit_writes }, { groups }, flags...`; most entries are zeroed.
- Non-zero group tags seen: `ARM64_GRP_NEON` (AdvSIMD forms) and `ARM64_GRP_PAC` (`XPAC*` family).
- Notable explicit register effect: `AArch64_XPACLRI` marks `LR` as both read and written.
- **Dependencies**:
- Depends on enum/type definitions from Capstone AArch64 headers (`ARM64_INS_*`, `ARM64_GRP_*`, `ARM64_REG_*`).
- Depends on upstream-generated AArch64 opcode names (`AArch64_*`) matching decoder/backend outputs.
- **Integration role**:
- Sits between decoded internal opcode IDs and user-facing disassembly API output.
- Supplies instruction grouping/implicit register semantics used by detail mode consumers (analysis tools, emulation helpers, rule engines).
- **Risks/quality concerns**:
- Heavy repetition + generated nature means manual edits are fragile; regeneration source is the true authority.
- Many entries have zeroed metadata; if upstream semantics evolve, detail mode may miss group/implicit-reg annotations.
- Anonymous generated opcodes (`AArch64_anonymous_*`) mapped to `BFMOPS/FMOPS/BFMOPA/FMOPA` are opaque and can hinder debugging/regression triage.
- Mixed families (SVE/SME/NEON/scalar/PAC) increase risk of silent misclassification if enum drift occurs.
- **Study notes**:
- Verify behavior by tracing one mnemonic across forms (e.g., `UQSHL`, `UZP1`, `ZIP2`) and checking emitted `ARM64_INS_*` + group tags in non-diet mode.
- For security tooling, prioritize PAC entries (`XPACD`, `XPACI`, `XPACLRI`) and confirm implicit reg effects are complete.
- For vector analysis, compare SVE-form entries (often no `NEON` tag) vs NEON `v*` entries (`ARM64_GRP_NEON`) to avoid conflating ISA subsets.
