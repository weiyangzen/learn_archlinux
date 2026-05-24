# Research: sources/virtualization-containers/qemu/target/mips/tcg/micromips_translate.c.inc

Source group: `group-036737-b0f7edb96fd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/mips/tcg/micromips_translate.c.inc`

- **Purpose:** Implements microMIPS instruction decode+TCG translation for both 16-bit and 32-bit encodings, including Release 6 behavior changes and many legacy aliases.
- **Important symbols/config:**
  - Large opcode/minor-opcode enums (`POOL32*`, `POOL16*`, `PCREL`, `POOL32AXF`, `POOL32FXF`) encode the decode tables.
  - Register remap helpers: `mmreg()`, `mmreg2()` map compact-register fields to GPR numbers.
  - Bitfield/immediate macros: `uMIPS_RD/RS/...`, `SIMM`, `ZIMM`.
  - Main decode entrypoints: `decode_isa_micromips()` and `decode_micromips32_opc()`.
  - Pool handlers: `gen_pool16c_insn`, `gen_pool16c_r6_insn`, `gen_pool32axf`, `gen_pool32fxf`.
- **Dependencies / integration role:**
  - Uses core translator interfaces (`DisasContext`, `CPUMIPSState`, `gen_*` emitters, `check_insn*`, exception generators).
  - Interacts with branch/delay-slot state via `ctx->hflags` (`BDS_STRICT`, `BDS16`, `BDS32`, `BMASK`, etc.) and `ctx->base.is_jmp`.
  - Build/runtime feature gates: `TARGET_MIPS64`, `CONFIG_USER_ONLY`, CP0/CP1 availability, ISA revision checks.
- **Risks:**
  - High alias density (same encoding -> different instruction by ISA mode/field relation) is easy to regress.
  - Delay-slot size/strictness logic is fragile; wrong `BDS*` handling changes control-flow correctness.
  - Subtle exception differences (`RI` vs `DBp` vs semihosting path) depend on flags and operand patterns.
  - Immediate decode paths (especially compact encodings like `ADDIUSP`, `MOVEP`, PCREL forms) are easy sign/scale bug points.
- **Study notes:**
  - Follow decode in two layers: 16-bit fast path in `decode_isa_micromips()`, else 32-bit path in `decode_micromips32_opc()`.
  - For tricky ops, verify: ISA gate check -> helper called -> branch/exception side effects on `ctx`.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/mips16e_translate.c.inc`

- **Purpose:** Implements MIPS16e (code-compressed ASE) decode and translation, including extended 32-bit forms (`EXTEND`) and MIPS64 I64 subset.
- **Important symbols/config:**
  - Opcode enums (`M16_OPC_*`), subfunction enums (`I8_*`, `RRR_*`, `RR_*`, `I64_*`).
  - Register map helper: `xlat()` for compact register index translation.
  - Prologue/epilogue helpers: `gen_mips16_save()`, `gen_mips16_restore()`, plus `decr_and_store/load()`.
  - Decode entrypoints: `decode_ase_mips16e()`, `decode_extended_mips16_opc()`, `decode_i64_mips16()`.
- **Dependencies / integration role:**
  - Same translator backend APIs (`gen_ld/st`, `gen_arith_imm`, `gen_compute_branch`, `gen_muldiv`, exceptions).
  - Uses ISA/width gates (`check_insn`, `check_mips_64`, `TARGET_MIPS64`) heavily.
  - Handles mixed 2-byte/4-byte instruction lengths (`n_bytes`) for frontend PC advance.
- **Risks:**
  - `EXTEND` recomposition of immediate/offset fields is error-prone.
  - Save/restore encodings (`SVRS`) combine many bitfields; wrong decode corrupts stack frame semantics.
  - Branches with “no delay slot” comments rely on correct `gen_compute_branch` delay argument.
  - 64-bit-only opcodes must consistently fault on 32-bit targets.
- **Study notes:**
  - Start with normal 16-bit switch, then inspect `EXTEND` path for equivalent widened encodings.
  - Validate frame operations by tracing one `SVRS` save/restore pair end-to-end on SP and callee-saved regs.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/msa.decode`

- **Purpose:** Decodetree specification for MIPS MSA instruction formats and opcode bit patterns; source for generated decoder (`decode-msa.c.inc`).
- **Important symbols/config:**
  - Argument sets (`&msa_r`, `&msa_i`, `&msa_bit`, `&msa_elm_df`, etc.).
  - Field extractors/transforms (`%elm_df`, `%elm_n`, `%bit_df`, `%bit_m`, `%2r_df_w`, `%3r_df_*`).
  - Pattern templates (`@3r`, `@3rf_w`, `@bit`, `@ldi`, `@ldst`, etc.).
  - Concrete instruction mappings (`ADDV`, `FADD`, `BZ/BNZ`, `LD/ST`, `CTCMSA`, `CFCMSA`, etc.).
- **Dependencies / integration role:**
  - Consumed by QEMU’s decodetree generator; translator implements `trans_*` callbacks matching these instruction names.
  - Relies on helper field functions implemented in `msa_translate.c` (`elm_df`, `elm_n`, `bit_df`, `bit_m`, `plus_1`, `plus_2`).
- **Risks:**
  - Pattern overlaps/ordering errors can misdecode instructions silently.
  - Incorrect df/field transform definitions propagate to many ops.
  - Grouped alternatives (`{ ... }`) need exact disambiguation or translator callback assumptions break.
- **Study notes:**
  - Treat this as decode contract; cross-check each mnemonic here with `trans_<mnemonic>` in `msa_translate.c`.
  - Verify df legality rules at both decode and translator layers.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/msa_helper.h.inc`

- **Purpose:** Declares TCG helper prototypes for MSA operations (`DEF_HELPER_*`) used by translator-generated helper calls.
- **Important symbols/config:**
  - Huge helper surface grouped by op families: arithmetic, compare, shifts, bit ops, lane ops, FP ops, control register ops, loads/stores.
  - Data-format specialized naming (`*_b/h/w/d`, `*_df`) mirrors MSA element widths.
  - `MSALDST_PROTO` macro emits load/store helper declarations per element size.
- **Dependencies / integration role:**
  - Included where helper prototypes are needed; must match implementations in MSA helper source and translator call signatures.
  - Translator (`msa_translate.c`) calls these symbols via `gen_helper_msa_*`.
- **Risks:**
  - Signature mismatch (arg count/types/order) causes build/runtime issues.
  - Missing variant (e.g., width-specific helper) breaks decode-to-translate mapping for that df.
  - Large manual list increases maintenance drift risk when ISA coverage changes.
- **Study notes:**
  - For debugging decode failures, confirm helper exists here, is implemented, and is selected by correct `TRANS_DF_*` table entry.

---

## `sources/virtualization-containers/qemu/target/mips/tcg/msa_translate.c`

- **Purpose:** Implements MSA instruction translation from decoded args to TCG/helper calls; includes generated decoder and df/bit extraction helpers.
- **Important symbols/config:**
  - Includes generated decoder: `#include "decode-msa.c.inc"`.
  - MSA register mapping setup: `msa_translate_init()` initializes `msa_wr_d[]` aliases to FPU-backed storage.
  - Feature gate: `check_msa_enabled()` enforces MSA availability and FPU mode constraints.
  - Decode field helpers: `df_extract_val/df_extract_df`, `elm_n/elm_df`, `bit_m/bit_df`.
  - Translation macro framework: `TRANS`, `TRANS_DF_*` for compact callback wiring.
- **Dependencies / integration role:**
  - Depends on translator core (`translate.h`), FPU state/layout (`fpu_helper.h`), generated decode contracts, and `gen_helper_msa_*` declarations.
  - Writes branch control state for MSA branch ops (`ctx->btarget`, `MIPS_HFLAG_BC`, `MIPS_HFLAG_BDS32`).
  - Uses raw vector register halves (`msa_wr_d`) for branch-zero tests without helper calls.
- **Risks:**
  - Decode/translator mismatch (instruction name/arg shape/df semantics) can reject valid opcodes or mis-execute.
  - 32-bit vs 64-bit gating for some ops (`COPY_U`, `FILL`, element sizes) is subtle.
  - Branch condition generation (`gen_check_zero_element`, `gen_msa_BxZ*`) must stay aligned with architectural “any/all element zero” semantics.
- **Study notes:**
  - Best tracing path: decodetree pattern -> `trans_*` function -> helper call and prechecks.
  - For correctness reviews, focus on: enable checks, df validation (`a->df < 0`), and target-width gating.

