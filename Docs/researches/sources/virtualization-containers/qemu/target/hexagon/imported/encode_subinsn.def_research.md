# Research: sources/virtualization-containers/qemu/target/hexagon/imported/encode_subinsn.def

Source group: `group-036702-5530d0223545`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/hexagon/imported/allext.idef`
- **Purpose:** Top-level instruction-extension aggregator for `.idef` semantic definitions.
- **Important symbols/config:** `EXTNAME`/`EXTSTR` are set to `mmvec`, then `mmvec/ext.idef` is included, then both macros are undefined.
- **Dependencies:** Depends on extension-local file `mmvec/ext.idef` and preprocessor-based include conventions.
- **Integration role:** Pulled in by `allidefs.def` to merge extension semantics into the base ISA instruction set.
- **Risks:** Extension add/remove work is centralized here; missing `#undef` or bad `EXTNAME` usage can leak macros into later includes.
- **Study notes:** When adding a new extension, mirror this include block pattern and verify tag namespace collisions.

### `sources/virtualization-containers/qemu/target/hexagon/imported/allext_macros.def`
- **Purpose:** Top-level aggregator for extension macro definitions.
- **Important symbols/config:** Sets `EXTNAME mmvec` / `EXTSTR "mmvec"` and includes `mmvec/macros.def`.
- **Dependencies:** `mmvec/macros.def` plus shared macro-loading machinery.
- **Integration role:** Ensures extension-specific helper macros are available wherever core macro defs are processed.
- **Risks:** Macro shadowing/conflicts with core macros; include-order sensitivity.
- **Study notes:** Keep extension macro names scoped/prefixed to avoid semantic macro collisions.

### `sources/virtualization-containers/qemu/target/hexagon/imported/allextenc.def`
- **Purpose:** Top-level aggregator for extension encoding descriptions.
- **Important symbols/config:** Sets `EXTNAME mmvec`, includes `mmvec/encode_ext.def`, then undefines `EXTNAME`.
- **Dependencies:** Extension encoding file and `DEF_EXT_*` encoding macro interface.
- **Integration role:** Bridges extension opcode space into the global encoding table (`encode.def` includes this).
- **Risks:** Encoding-space conflicts are easy to introduce if extension fields overlap existing class patterns.
- **Study notes:** Validate extension encodings against `DEF_EXT_SPACE` allocations in core encoding files.

### `sources/virtualization-containers/qemu/target/hexagon/imported/allidefs.def`
- **Purpose:** Master include list for base instruction semantic files.
- **Important symbols/config:** Includes major semantic groups (`branch`, `ldst`, `compare`, `mpy`, `alu`, `float`, `shift`, `system`, `subinsns`, `allext`).
- **Dependencies:** All listed `.idef` files.
- **Integration role:** Establishes complete semantic catalog used by Hexagon decode/translate generation.
- **Risks:** Include-order dependencies (macros/tags) can create subtle breakage if reordered.
- **Study notes:** Treat this as the semantic “assembly root” when tracing where a tag definition comes from.

### `sources/virtualization-containers/qemu/target/hexagon/imported/alu.idef`
- **Purpose:** Defines a very large portion of ALU/scalar/vector arithmetic semantics via `Q6INSN`.
- **Important symbols/config:** Heavy macro families (`COND_ALU`, `STD_HL_INSN`, `SUBSTD_HL_INSN`, `CROUND`, `VRMINORMAX`, `VMINORMAX`) generate instruction variants; architecture gates via `ATTRIBS(A_ARCHV2/A_ARCHV3)`.
- **Dependencies:** Core helper macros (`fSAT*`, `fGET*`, `fSET*`, `fIMMEXT`, `CANCEL`, predicate helpers) from `macros.def`; tag/encoding consistency with `encode_pp.def`.
- **Integration role:** Semantic side for many tags later referenced in encoding tables and translator decode paths.
- **Risks:** Macro-generated tag explosion increases mismatch risk with encodings; signed/unsigned and saturation edge cases are dense; conditional `CANCEL` behavior affects packet semantics.
- **Study notes:** Validate by family (e.g., `A2_*`, `A4_*`, `S4_*`) and cross-check each generated tag appears in encoding defs.

### `sources/virtualization-containers/qemu/target/hexagon/imported/branch.idef`
- **Purpose:** Implements jump/call/loop/control-flow semantics, including conditional, hinted, and compound jump forms.
- **Important symbols/config:** Macro generators `OLDCOND_JUMP`, `NEWCOND_JUMP`, `STD_CMPJUMP`, `STD_CMPJUMPNEWRS`; branch prediction/speculation hooks via `fBRANCH_SPECULATE_STALL`.
- **Dependencies:** Predicate/read-newvalue helpers, PC/immediate helpers, COF macros (`fBRANCH`, `fJUMPR`, `fCALL*`) from `macros.def`.
- **Integration role:** Canonical control-flow behavior model for direct/indirect branches, calls, hardware loops.
- **Risks:** Dot-new predicate timing and speculation metadata are easy to mis-model; loop-end semantics (`endloop*`) are stateful and sensitive.
- **Study notes:** When debugging control flow, inspect both semantic branch target writes and speculation/hint flags.

### `sources/virtualization-containers/qemu/target/hexagon/imported/compare.idef`
- **Purpose:** Defines scalar/vector compare, predicate logic, mux, predicate transfer, and compare-immediate instructions.
- **Important symbols/config:** Predicate result convention uses `f8BITSOF` and bit-lane packing for vector compares; includes compound predicate ops and conditional moves.
- **Dependencies:** Predicate bit macros and element extraction helpers from `macros.def`.
- **Integration role:** Supplies predicate-producing operations used broadly by conditional ALU/branch/store instructions.
- **Risks:** Predicate bit-layout assumptions (byte/halfword/word lane packing) can cause silent behavioral drift if altered.
- **Study notes:** Verify each vector compare’s bit mapping (`fSETBIT`/`fSETBITS`) against ISA docs before modifying.

### `sources/virtualization-containers/qemu/target/hexagon/imported/encode.def`
- **Purpose:** Wrapper that assembles all encoding definition sources with overridable macro hooks.
- **Important symbols/config:** Provides no-op fallbacks for `DEF_FIELD32`, `DEF_CLASS32`, `DEF_ENC32`, `DEF_PACKED32`, `DEF_ENC_SUBINSN`, `DEF_EXT_*`, etc., then includes `encode_pp.def`, `encode_subinsn.def`, `allextenc.def`, then undef-cleanup.
- **Dependencies:** Consumer-provided macro definitions (table builders/parsers), included encoding files.
- **Integration role:** Reusable “encoding DSL loader” enabling multiple passes over the same encoding sources.
- **Risks:** Missing consumer macro definitions degrade to silent no-ops; can hide integration bugs.
- **Study notes:** Ensure the include site defines the intended `DEF_*` callbacks before including this file.

### `sources/virtualization-containers/qemu/target/hexagon/imported/encode_pp.def`
- **Purpose:** Primary declarative opcode map for 32-bit instruction classes and many instruction tags.
- **Important symbols/config:** Defines `ICLASS_*` bit patterns, class/field metadata (`DEF_CLASS32`, `DEF_FIELD32`, `DEF_FIELDROW_DESC32`), and huge macro-driven encoding families (`STD_LD_ENC`, `ALU32_*`, `MPY_ENC`, etc.).
- **Dependencies:** `DEF_*` interfaces from `encode.def`, semantic tag names from `.idef` files.
- **Integration role:** Central decode/encode truth source linking bit patterns to instruction tags.
- **Risks:** Tag/encoding mismatch risk is high due to macro expansion volume; legacy vs non-legacy encoders (`LEGACY_DEF_ENC32`) can diverge behavior.
- **Study notes:** For any instruction bug, trace tag in `.idef` then find exact `DEF_ENC32` line family and enclosing class constraints.

### `sources/virtualization-containers/qemu/target/hexagon/imported/encode_subinsn.def`
- **Purpose:** Defines duplex/subinstruction encoding forms and packed 32-bit pair layouts.
- **Important symbols/config:** `DEF_ENC_SUBINSN` for L1/L2/S1/S2/A subinsns; `DEF_PACKED32` for packed pair compositions; slot subfields (`SUBFIELD_B_SLOT1`, `SUBFIELD_A_SLOT0`).
- **Dependencies:** Subinstruction class symbols (`SUBINSN_*`) and `DEF_ENC_SUBINSN`/`DEF_PACKED32` handlers.
- **Integration role:** Enables compressed/paired instruction decode paths and mapping into full packet semantics.
- **Risks:** Packed class combinations are brittle; reserved pattern handling must remain exact.
- **Study notes:** Keep a matrix of allowed packed class combinations when extending duplex forms.

### `sources/virtualization-containers/qemu/target/hexagon/imported/float.idef`
- **Purpose:** Implements scalar/double FP arithmetic, FMA variants, compare/classify, reciprocal approximations, and conversion instructions.
- **Important symbols/config:** Uses helper families for rounding/NaN/flags (`fFMAF`, `fCHECKSFNAN*`, `fFPCANCELFLAGS`, `fFPSETROUND_*`); conversion generation via `CONVERT`, `ALLINTDST`, `ALLFPDST`.
- **Dependencies:** Extensive FP helper macros and runtime math support from `macros.def`.
- **Integration role:** Semantic model for FP behavior, including special library/approximation paths and explicit rounding-mode behavior.
- **Risks:** IEEE edge cases (NaN, inf, signed zero, exception flags) are dense and easy to regress; “lib” FMA variants intentionally differ from basic paths.
- **Study notes:** Test with targeted NaN/inf/subnormal vectors when touching these semantics.

### `sources/virtualization-containers/qemu/target/hexagon/imported/iclass.def`
- **Purpose:** Declares instruction class scheduling/slot/unit metadata.
- **Important symbols/config:** `DEF_PP_ICLASS32` maps class ID to allowed slots/units; `DEF_EE_ICLASS32` defines EE classes (currently invalid).
- **Dependencies:** Class identifiers used in encoding files (`encode_pp.def`).
- **Integration role:** Connects decode classes to packetization/resource constraints.
- **Risks:** Incorrect slot/unit metadata can create packet legality or execution-unit modeling bugs.
- **Study notes:** Treat as policy metadata: edits require validation against packetizer and execution-resource checks.

### `sources/virtualization-containers/qemu/target/hexagon/imported/ldst.idef`
- **Purpose:** Defines load/store semantics across addressing modes, predicated variants, GP-relative forms, memops, atomic/locked/acquire/release, and frame alloc/dealloc helpers.
- **Important symbols/config:** Major macro generators (`STD_LD_AMODES`, `STD_ST_AMODES`, `STD_PLD_AMODES`, `STD_PST_AMODES`, `STD_MEMOP_AMODES`) plus return/dealloc conditional macro family.
- **Dependencies:** Address generation/post-modify/memory helpers (`fEA_*`, `fPM_*`, `fLOAD`, `fSTORE`, `LOAD_CANCEL`, `STORE_CANCEL`) and branch/stack helpers.
- **Integration role:** Core memory-access semantic layer; broad impact on correctness and memory model behavior.
- **Risks:** Side effects under predication/cancel are subtle (especially post-increment and circular modes); atomic/locking semantics are high risk.
- **Study notes:** When changing one addressing macro, audit all generated variants and cancellation paths.

### `sources/virtualization-containers/qemu/target/hexagon/imported/macros.def`
- **Purpose:** Foundational semantic macro library used by virtually all `.idef` files.
- **Important symbols/config:** Control-flow macros (`CANCEL`, `LOAD_CANCEL`, `STORE_CANCEL`, `fBRANCH`, `fCALL*`), predicate/newvalue helpers (`fLSB*`, `fNEWREG*`), arithmetic/saturation/cast helpers, EA/memory ops, FP helpers, loop and implicit-register APIs.
- **Dependencies:** Runtime C helpers and structures (`thread`, `insn`, memory ops, FP helpers, branch/speculation callbacks, register accessors).
- **Integration role:** Defines the DSL semantics contract; instruction bodies are mostly compositions of these macros.
- **Risks:** Macro side effects and hidden `return` paths can be surprising; behavior depends on external runtime helper correctness; broad blast radius for any change.
- **Study notes:** Read this file first when semantics seem odd; many instruction “behaviors” are actually centralized here rather than in individual `Q6INSN` bodies.

