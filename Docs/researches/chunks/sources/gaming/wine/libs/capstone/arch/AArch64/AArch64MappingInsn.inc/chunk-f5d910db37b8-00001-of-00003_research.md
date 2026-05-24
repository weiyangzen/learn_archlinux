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
