# Research: sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsn.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsn.inc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsn.inc/chunk-eaf223536172-00001-of-00002_research.md` |
| 2 | 262144-291895 | `Docs/researches/chunks/sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsn.inc/chunk-eaf223536172-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-eaf223536172-00001-of-00002`

## Chunk `chunk-eaf223536172-00001-of-00002` — `sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsn.inc` (partial)

- **Purpose**
  - Auto-generated ARM instruction mapping table for Capstone.
  - Maps backend opcode IDs (e.g., `ARM_ADCri`, `ARM_t2LDRi12`) to public instruction IDs (`ARM_INS_*`) and optional metadata.

- **Observed structure**
  - Repeating record form:
    - `{ <backend opcode>, <public insn> , ...optional metadata... }`
  - Metadata is gated by `#ifndef CAPSTONE_DIET`; in diet mode only core mapping remains.
  - Non-diet metadata slots appear as:
    - implicit reads (`ARM_REG_*`)
    - implicit writes (`ARM_REG_*`)
    - groups/features (`ARM_GRP_*`)
    - two trailing flags (often `0/1`; likely branch-related behavior flags, inferred from `BL`/`BLX` patterns).

- **Important symbols/config patterns**
  - Opcode namespaces:
    - `ARM_*` (ARM mode)
    - `ARM_t2*` (Thumb-2)
    - `ARM_sys*` (system variants)
  - Instruction namespaces:
    - `ARM_INS_*` (public API instruction enum)
  - Group tags encode ISA/feature classification:
    - examples: `ARM_GRP_ARM`, `ARM_GRP_THUMB2`, `ARM_GRP_NEON`, `ARM_GRP_VFP2`, `ARM_GRP_V8`, `ARM_GRP_CRYPTO`, `ARM_GRP_DATABARRIER`, `ARM_GRP_PRIVILEGE`.
  - Register side effects captured for some ops:
    - flags/state: `ARM_REG_CPSR`, `ARM_REG_FPSCR`, `ARM_REG_ITSTATE`
    - control flow regs: `ARM_REG_PC`, `ARM_REG_LR`.

- **Dependencies**
  - Depends on enum/type definitions from Capstone ARM headers for:
    - opcodes (`ARM_*`)
    - public instruction IDs (`ARM_INS_*`)
    - registers (`ARM_REG_*`)
    - groups (`ARM_GRP_*`).
  - Consumed by ARM mapping/disassembly internals via include-based table assembly.

- **Integration role**
  - Central translation layer between decoder-internal opcodes and exported disassembly metadata.
  - Enables downstream API features: mnemonic identity, group tagging, implicit register effects, branch/call classification.

- **Risks / maintenance concerns**
  - File is generated; manual edits are likely to be overwritten.
  - Metadata sparsity is high (`{ 0 }` fields dominate), so some instructions may expose limited semantic detail.
  - `CAPSTONE_DIET` removes metadata entirely, reducing analysis fidelity for clients relying on groups/implicit regs.
  - Large alias surface (many opcode variants mapping to one `ARM_INS_*`) increases risk of inconsistent metadata across variants.

- **Study notes**
  - This chunk is the first half (`bytes 0–262144`) and ends mid-entry (`ARM_t2SHASX`), so full table semantics require chunk 2.
  - Useful reading strategy:
    - first identify mapping-only entries,
    - then focus on entries with non-zero regs/groups/flags (control-flow, privilege, VFP/NEON, v8 crypto/extensions).

### Chunk 2: `chunk-eaf223536172-00002-of-00002`

### CHUNK Notes: `sources/gaming/wine/libs/capstone/arch/ARM/ARMMappingInsn.inc` (bytes `262144-291895`)

**Purpose**
- This chunk is part of Capstone ARM’s instruction-metadata mapping table: it maps internal decode opcodes (e.g., `ARM_t2SMLABB`, `ARM_tBL`) to public instruction IDs (`ARM_INS_*`) plus semantic metadata used by disassembly detail output.
- It mainly covers late Thumb-2 (`ARM_t2*`) entries, then transitions into Thumb-1 (`ARM_t*`) entries.

**Important symbols / configuration**
- Entry shape (as seen repeatedly):  
  `{ internal_opcode, public_insn_id, [detail fields under #ifndef CAPSTONE_DIET] }`
- `#ifndef CAPSTONE_DIET` gates rich metadata; diet builds keep minimal mapping only.
- Detail fields visible in this chunk:
  - implicit read regs array (e.g., `{ ARM_REG_CPSR, 0 }`)
  - implicit write regs array (e.g., `{ ARM_REG_LR, ARM_REG_PC, 0 }`)
  - group tags array (e.g., `ARM_GRP_THUMB2`, `ARM_GRP_CALL`, `ARM_GRP_DIVIDE`, `ARM_GRP_THUMB2DSP`, `ARM_GRP_NOTMCLASS`, `ARM_GRP_TRUSTZONE`, `ARM_GRP_V8`, etc.)
  - two trailing flags (used consistently for control-flow classification; e.g., branch-relative vs indirect behavior patterns on `B/BL/BLX/BX/TBB/TBH`).

**Dependencies**
- Relies on ARM enum spaces defined elsewhere:
  - internal opcode enums (`ARM_t2*`, `ARM_t*`)
  - public instruction IDs (`ARM_INS_*`)
  - register enums (`ARM_REG_*`)
  - group enums (`ARM_GRP_*`).
- Consumed by ARM backend detail-generation logic when clients enable instruction detail mode.

**Integration role**
- Acts as the normalization layer between decoder-specific instruction variants (immediate/register/post-index/etc.) and stable public instruction semantics.
- Group tags and implicit reg effects drive downstream consumers (CFG builders, call detection, privilege/security filtering, ISA feature gating).

**Risks / quality observations**
- Many entries use `{ 0 }` for reg effects; if not complemented elsewhere, implicit side effects may be under-described.
- Several instructions have empty group sets (`{ 0 }`), e.g., `ARM_t2TSB`, `ARM_t2TT*`, `ARM_tBLXNSr`, `ARM_tBXNS`; tool behavior may be weaker for feature/security classification.
- Control-flow correctness depends on trailing flags being accurate; mismarks here can break branch/call analysis.
- Architecture-scope tagging is subtle (`ARM_GRP_NOTMCLASS`, `ARM_GRP_V8`, `ARM_GRP_TRUSTZONE`, `ARM_GRP_PREV8`); mistakes can cause wrong availability reporting.

**Study notes**
- Clear pattern: variant-heavy opcodes map to one `ARM_INS_*` canonical ID (e.g., many `STR*` forms -> `ARM_INS_STR`/`STRB`/`STRH`).
- Useful sentinel examples in this chunk:
  - `ARM_t2SUBS_PC_LR`: explicit CPSR/SPSR/PC/LR effects and `NOTMCLASS` tagging.
  - `ARM_tBL`, `ARM_tBLXi`, `ARM_tBLXr`, `ARM_tBX`, `ARM_tBcc`, `ARM_tCBZ/CBNZ`: good references for branch/call metadata conventions.
  - DSP cluster (`SMLA*`, `SMU*`, `UQ*`, etc.) shows consistent `ARM_GRP_THUMB2DSP` labeling.
