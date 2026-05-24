# Research: sources/virtualization-containers/qemu/target/hexagon/imported/mmvec/encode_ext.def

Source group: `group-036704-2d5e45c16e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/hexagon/imported/mmvec/encode_ext.def`

**Purpose**
- Declarative opcode encoding map for Hexagon MMVector (`V6_*`) extension instructions.
- Connects mnemonic tags to bit-pattern strings used by QEMU’s Hexagon decode generator.

**Important symbols/configuration**
- `DEF_ENC(TAG, STR)` wraps `DEF_EXT_ENC` with extension name plumbing (`EXTEXTNAME(EXTNAME)`).
- `DEF_CLASS32(...)`, `DEF_FIELD32(...)`, `DEF_FIELDROW_DESC32(...)` define decode classes/fields and human decode-row descriptions.
- `LDST_*` macro family expands large VMEM load/store encoding matrices across addressing modes:
  - base+offset (`_ai`), post-inc immediate (`_pi`), post-inc modifier (`_ppu`)
  - conditional, non-temporal (`:nt`), new/tmp/cur variants, predicate-controlled stores.
- Guarded by `#ifndef NO_MMVEC`.

**Dependencies**
- Requires upstream decode DSL macros (`DEF_EXT_ENC`, `DEF_CLASS32`, `ICLASS_*`, etc.) from Hexagon importer/generator headers.
- Tag names must match semantic definitions in `ext.idef` (e.g., `V6_vaddw`, `V6_vscattermhq`, `V6_extractw`).

**Integration role**
- Decode-side half of MMVector support: converts instruction bits into canonical `V6_*` op IDs.
- Pairs with `ext.idef` execution definitions and `macros.def` runtime helpers.

**Risks**
- Very high macro density; small pattern errors can silently misdecode many instructions.
- Multiple auto-generated families increase chance of tag drift vs. `ext.idef`.
- `NO_MMVEC` gating can hide regressions if build/test matrix is incomplete.

**Study notes**
- Read by blocks: VMEM classes first, then arithmetic groups (`#0`..`#7`).
- Verify one representative instruction end-to-end: bit pattern here -> `EXTINSN` behavior in `ext.idef`.
- Pay special attention to predicate/non-temporal/new/tmp suffix expansions.

---

## `sources/virtualization-containers/qemu/target/hexagon/imported/mmvec/ext.idef`

**Purpose**
- Behavioral specification for MMVector instructions via `EXTINSN(...)`.
- Defines syntax text, attributes, and per-element execution code for hundreds of `V6_*` ops.

**Important symbols/configuration**
- `EXTINSN` defaults to `Q6INSN` unless externally overridden.
- Core iterator generators:
  - `ITERATOR_INSN_*_ANY_SLOT`, `*_SHIFT_SLOT`, `*_PERMUTE_SLOT`, `*_MPY_SLOT`
  - double-vector variants (`*_DOUBLE_VEC`) and `NOV1` variants for arch-version differences.
- Memory-generation macros:
  - `MMVEC_EACH_EA`, `MMVEC_COND_EACH_EA`, `MMVEC_LD/LDC/LDT/LDU`, `MMVEC_STQ`.
- Large operation families generated from higher-order macros:
  - add/sub (wrap/sat), avg/navg, absdiff, compare/predicate ops, pack/unpack, shuffle/deal, widening/narrowing shifts, multiply/reduction kernels.
- Contains explicit gather/scatter/histogram/prefix-sum/vector-permute implementations.

**Dependencies**
- Heavy dependency on helper macros and types from `macros.def` and shared Hexagon runtime headers:
  - data access (`fGET*`, `fSET*`, `fVFOREACH`, `fVELEM`)
  - saturate/arith helpers (`fVSAT*`, `fMPY*`, `fSXTN/fZXTN`)
  - memory backend (`mem_*`, `fLOADMMV`, `fSTOREMMV*`, gather/scatter init/finish/logging).
- Requires consistent instruction tags with `encode_ext.def`.

**Integration role**
- Execution-side half of MMVector ISA emulation.
- Encodes slot/resource/behavior attributes (`A_CVI_*`, `A_LOAD`, `A_STORE`, restriction flags) used by scheduler/decoder/translator pipeline.

**Risks**
- Macro metaprogramming obscures control flow; easy to introduce subtle semantic regressions.
- Arch-version forks (`NOV1`) can desynchronize behavior across CPU variants.
- Gather/scatter and histogram paths touch memory/logging/stateful side effects; high bug impact.
- Some instruction bodies are long and repetitive (especially v6mpy* kernels), increasing maintenance error risk.

**Study notes**
- Best reading path: iterator macro layer -> memory op generators -> one instruction family at a time.
- Correlate any `V6_*` body with its encoding entry in `encode_ext.def`.
- For debugging, focus first on attribute flags and element width (`WIDTH`) assumptions.

---

## `sources/virtualization-containers/qemu/target/hexagon/imported/mmvec/macros.def`

**Purpose**
- Low-level MMVector helper macro library used by `ext.idef` instruction bodies.
- Centralizes predicate-bit ops, vector sizing/iteration, saturating math helpers, and vector memory/gather/scatter primitives.

**Important symbols/configuration**
- Predicate and mask helpers: `fGETQBIT(S)`, `fSETQBIT(S)`, `fGENMASK*`, `fCONDMASK*`, `fNOTQ`.
- Vector geometry helpers: `fVECLOGSIZE`, `fVECSIZE`, `fVBYTES`, `fVELEM`, `fVFOREACH`.
- Memory helpers:
  - aligned/unaligned vector load/store (`fLOADMMV*`, `fSTOREMMV*`)
  - masked store/load variants, `double_access` bookkeeping
  - gather/scatter init/finish and VTCM logging macros.
- Arithmetic helpers for saturation/avg/carry: `fVUADDSAT`, `fVSSUBSAT`, `fVAVG*`, `fCARRY_FROM_ADD32`, etc.
- Feature toggle-style macros: `fUSE_LOOKUP_ADDRESS*`, `fUSE_LOOKUP_ADDRESS_BY_REV`.

**Dependencies**
- Relies on QEMU Hexagon runtime context (`thread`, `insn`, `THREAD2STRUCT`, `mmvecx`) and backend functions (`mem_*`, `sim_mem_read1/write1`, logging helpers).
- Uses shared integer/vector typedefs (`mmvector_t`, `mmqreg_t`, size types).

**Integration role**
- Forms the execution substrate for `ext.idef`; without these macros most instruction bodies are not meaningful.
- Couples ISA semantics to memory subsystem behavior and instrumentation/logging paths.

**Risks**
- Side-effectful statement macros can hide control flow and exception exits.
- Unaligned and masked memory paths are complex; high chance of corner-case bugs.
- Implicit global names (`thread`, `insn`, `EA`, etc.) make reuse brittle and debugging harder.

**Study notes**
- Treat as a “runtime ABI” for `ext.idef`: understand these macros before modifying instruction semantics.
- Prioritize mastering memory macros (`fLOADMMV*`, `fSTOREMMV*`, gather/scatter) and predicate masks first.
- When auditing behavior, expand one macro chain manually to see real execution and side effects.

