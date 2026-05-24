# Research: sources/virtualization-containers/qemu/target/hexagon/imported/subinsns.idef

Source group: `group-036703-a146d213726d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/hexagon/imported/mpy.idef`

- **Purpose:** Defines Hexagon multiply-family instruction semantics (scalar, vector, complex, mixed-precision, polynomial/GF2) via `Q6INSN(...)` entries and macro generators.
- **Important symbols/configuration:**
  - Instruction generators: `STD_SP_MODES`, `STD_USP_MODES`, `VCMPYIR`, `CMPY64`, `CMPY128`, `CMPY128RND`.
  - Core semantic helpers: `fMPY16SS/UU/SU`, `fMPY32SS/UU/SU`, `fMPY3216SS/SU`, `fSCALE`, `fSAT`, `fSATN`, `fROUND`, `fSETHALF/WORD`, `fGETHALF/UHALF/BYTE`.
  - Arch gating/slot constraints: `A_ARCHV2`, `A_ARCHV3`, `A_RESTRICT_SLOT3ONLY`.
- **Dependencies:** Relies heavily on the shared Hexagon semantic macro layer (`f*` helpers), register naming conventions (`RdV`, `RddV`, `RxxV`, etc.), and instruction-definition framework (`Q6INSN`, `ATTRIBS`).
- **Integration role:** This is the DSP-heavy arithmetic core used by decoder/translator generation; it maps ISA mnemonics to precise arithmetic behavior (accumulate/nac, shift-by-1 modes, rounding, saturation, conjugate variants).
- **Risks/fragile points:**
  - Extensive macro reuse/redefinition (`#undef`/`#define vmac_sema`, `mixmpy_sema`, `cmpy_sema`) increases maintenance risk and accidental semantic drift.
  - Signed vs unsigned lane extraction (`fGETHALF` vs `fGETUHALF`, `fGETBYTE` vs `fGETUBYTE`) is easy to misuse.
  - Rounding constants and shift staging (`+0x8000`, `>>16`, `>>31`, `:<<1`) are subtle and regression-prone.
  - Multiple “raw/sat/rnd/pack” variants make behavior differences easy to overlook in tests.
- **Study notes:**
  - Read in families: 16x16 scalar, 32x32, vector MAC, complex MAC, mixed 32x16, finite-field.
  - Build a matrix of `{signedness, scale(:<<1), rounding, saturation, accumulate op}` per family.
  - Pay attention to conjugate forms (`Rt32*`) and lane-selection (`hi/lo`, even/odd halfwords).

---

### `sources/virtualization-containers/qemu/target/hexagon/imported/shift.idef`

- **Purpose:** Defines shift/rotate, bitfield insert/extract, bit-test/set/clear, vector shift/pack/saturate, shuffle, and bit-manipulation instructions.
- **Important symbols/configuration:**
  - Macro generators: `RSHIFTTYPES`, `RSATSHIFTTYPES`, `ISHIFTTYPES`, `ISHIFTTYPES_NOASR`, `ISHIFTTYPES_ONLY_ASL/ASR`, `SHIFTOPI`.
  - Bidirectional and typed shift helpers: `fBIDIR_ASHIFTR/ASHIFTL/LSHIFTR/LSHIFTL`, `fASHIFTR/LSHIFTR/fROTL`.
  - Bitfield helpers: `fEXTRACTU_BIDIR`, `fINSERT_BITS`, `fSXTN`, `fZXTN`, `fEXTRACTU_RANGE`, `fINSERT_RANGE`.
  - Arch variants and special ops: `A_ARCHV2/A_ARCHV3`, CABAC decode (`S2_cabacdecbin`), CLB/CL0/CL1/CT0/CT1, `brev`, interleave/deinterleave.
- **Dependencies:** Same shared Hexagon semantics framework (`Q6INSN`, `ATTRIBS`, `f*` operations), plus external tables for CABAC (`rLPS_table_64x4`, `AC_next_state_*`).
- **Integration role:** Covers general data-movement/bit-manipulation semantics that many translated basic blocks depend on; includes scalar and packed-vector forms critical for DSP-style codegen.
- **Risks/fragile points:**
  - Signed shift amount handling (`fSXTN(7,32,RtV)`) plus bidirectional shift behavior is nontrivial.
  - Width/offset runtime forms (`*_rp`) can produce edge cases (negative offset branch behavior, mask construction).
  - Saturating/packing vector paths (`vasrhub`, `vsat*`, trunc/round) are sensitive to off-by-one and sign-extension mistakes.
  - CABAC instruction has table/state coupling; silent mismatch with table definitions would be severe.
- **Study notes:**
  - Separate mental model into: scalar shifts, pair shifts, vector half/word shifts, bitfield ops, bit-count/reverse ops.
  - Validate immediate-width encodings (`#u5`, `#u6`, `#U5`, `#S6`) against helper semantics.
  - Track which ops are true arithmetic vs logical vs rotate, especially in accumulate/boolean-combine variants.

---

### `sources/virtualization-containers/qemu/target/hexagon/imported/subinsns.idef`

- **Purpose:** Defines compact “sub-instructions” for short-form arithmetic, loads/stores, frame prologue/epilogue, and conditional return/jump patterns.
- **Important symbols/configuration:**
  - Subinsn marker and categories: `A_SUBINSN`, `SA1_*`, `SL1/SL2_*`, `SS1/SS2_*`.
  - Frame/control-flow semantics: `SS2_allocframe`, `SL2_deallocframe`, `SL2_return*`, `SL2_jumpr31*`.
  - Core helpers: `fEA_RI`, `fEA_REG`, `fLOAD`, `fSTORE`, `fFRAME_SCRAMBLE/UNSCRAMBLE`, `fWRITE_SP/FP/LR`, `fJUMPR`.
  - Predicate variants use old/new predicate state and speculation controls (`fLSBOLD`, `fLSBNEW0`, `fBRANCH_SPECULATE_STALL`).
- **Dependencies:** Depends on memory subsystem semantics, stack/frame ABI helpers, predicate-state model, and control-flow bookkeeping attributes (`A_RETURN`, `A_RET_TYPE`, slot restrictions).
- **Integration role:** Implements compressed ISA forms and ABI-critical stack/return behavior; essential for correct function entry/exit emulation and small-form memory ops.
- **Risks/fragile points:**
  - Frame ops are high-impact: FP/LR scramble/unscramble or SP update ordering bugs break call/return correctness.
  - Conditional return/jump forms combine predicate timing (`old` vs `new`) with speculative/load-cancel behavior.
  - Subinsn register-width naming (`Rd16`, `Rdd8`) is encoding-facing; semantic value width still needs precise handling.
- **Study notes:**
  - Audit prologue/epilogue as a pair (`allocframe` ↔ `dealloc_return`) including memory address computations.
  - Compare predicate-conditioned variants side-by-side (`_t`, `_f`, `_tnew`, `_fnew`) to confirm only predicate source/taken hint differs.
  - Verify memory size attributes match load/store helper widths.

---

### `sources/virtualization-containers/qemu/target/hexagon/imported/system.idef`

- **Purpose:** Defines system/interface instructions: traps, pause, synchronization barriers, and cache/L2 fetch/maintenance operations.
- **Important symbols/configuration:**
  - OS/control ops: `J2_trap0`, `J2_pause`.
  - Sync/barrier: `Y2_isync`, `Y2_barrier`, `Y2_syncht`.
  - Cache ops: `Y2_icinva`, `Y2_dcfetchbo`, `Y2_dczeroa`, `Y2_dccleana`, `Y2_dccleaninva`, `Y2_dcinva`.
  - L2 prefetch forms: `Y4_l2fetch` (packed `Rt32` fields) and `Y5_l2fetch` (halfword fields in `Rtt32`).
  - Attributes constrain scheduling/slots (`A_COF`, `A_RESTRICT_SLOT0ONLY`, `A_DCFLUSHOP`, `A_DCFETCH`, etc.).
- **Dependencies:** Hooks into privileged/system-side semantic helpers (`fTRAP`, `fPAUSE`, `fISYNC`, cache ops, `fL2FETCH`) outside ordinary ALU semantics.
- **Integration role:** Bridges guest ISA system instructions to emulator-side side-effect handlers; important for memory ordering and cache-maintenance correctness.
- **Risks/fragile points:**
  - Side-effect instructions are ordering-sensitive; wrong barrier semantics can cause hard-to-debug memory model issues.
  - Field extraction in `l2fetch` argument packing must match ISA bit layout exactly.
  - `dcinva` is mapped to `fDCCLEANINVA(EA)` here; worth validating against architecture intent.
- **Study notes:**
  - Treat as semantic stubs with strong ordering requirements rather than arithmetic behavior.
  - Confirm slot restrictions and attributes are preserved by downstream decoder/packetizer logic.
  - Cross-check trap/sync/cache helpers in runtime implementation for privilege/exception behavior.

