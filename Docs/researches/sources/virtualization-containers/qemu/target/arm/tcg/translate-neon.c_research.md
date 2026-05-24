# Research: sources/virtualization-containers/qemu/target/arm/tcg/translate-neon.c

Source group: `group-036692-dacbb5b4c917`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/arm/tcg/translate-mve.c`
- **Purpose:** AArch32 M-profile Vector Extension (MVE/Helium) translator: decodes MVE ops and emits TCG IR, with heavy use of helper calls and selective gvec fast paths.
- **Important symbols/config:**
  - `mve_eci_check`, `mve_update_eci`, `mve_update_and_store_eci`, `mve_skip_first_beat`: core beat-wise execution/ECI state machine.
  - `mve_qreg_offset`, `mve_qreg_ptr`, `mve_check_qreg_bank`: register addressing and v8.1-M small Q-bank limits.
  - `mve_no_predication`: gate for inline vectorized TCG (`tcg_gen_gvec_*`) vs helper fallback.
  - Large macro families (`DO_1OP*`, `DO_2OP*`, `DO_2SHIFT*`, etc.) generate many `trans_*` handlers with size/feature dispatch tables.
  - Predicate-flow ops (`VPST`, `VPNOT`, `VPSEL`, `VCMP*`) explicitly mark `DISAS_UPDATE_NOCHAIN`.
- **Dependencies:** `helper-mve.h` helper ABI, `translate.h` / `translate-a32.h`, generated decoder `decode-mve.c.inc`, VFP access checks, `CPUARMState` fields (`vfp.zregs`, `condexec_bits`, `v7m.vpr`), TCG/gvec primitives.
- **Integration role:** Sits at decode-to-IR boundary for MVE; enforces architectural validity (feature bits, UNPREDICTABLE choices), performs register/memory/ECI side effects, and delegates element semantics to helpers.
- **Risks:** ECI/predication ordering bugs are high impact; many UNPREDICTABLE cases are intentionally treated as UNDEF (behavioral policy choice); macro/table density makes wrong size/helper mapping easy; mixed helper vs gvec paths can diverge semantically.
- **Study notes:** Trace one op family end-to-end (`trans_* -> do_* -> helper/gvec`), then validate ECI transitions and writeback timing; pay special attention to ops that update predicate state and ops with accumulate semantics under partial execution.

### `sources/virtualization-containers/qemu/target/arm/tcg/translate-neon.c`
- **Purpose:** AArch32 NEON translator for data-processing and load/store instruction groups, producing TCG via gvec or scalar/helper fallback.
- **Important symbols/config:**
  - Generated decoders: `decode-neon-dp.c.inc`, `decode-neon-ls.c.inc`, `decode-neon-shared.c.inc`.
  - Register/element access helpers: `vfp_reg_ptr`, `neon_load_element*`, `neon_store_element*`.
  - Reusable translators: `do_neon_ddda*`, `do_3same`, `do_vector_2sh`, `do_2scalar`, `do_long_3d`, `do_narrow_3d`, etc.
  - Memory structure-load/store logic: `neon_ls_element_type`, `trans_VLDST_multiple`, `trans_VLD_all_lanes`, `trans_VLDST_single`.
  - Feature-gated advanced ops: dot/i8mm, bf16/fhm, crypto (AES/SHA), fp16/fp32 conversions and rounding-mode ops.
- **Dependencies:** ARM feature checks (`aa32_*`/`ARM_FEATURE_NEON`), VFP/FP status plumbing (`fpstatus_ptr`, AHP flag), NEON element helpers (`read_neon_element*`, `write_neon_element*`), TCG gvec OOL/helper APIs.
- **Integration role:** Main A32 NEON lowering layer; centralizes encoding validity checks, register-alignment constraints, memory alignment semantics, and helper dispatch selection.
- **Risks:** Many overlapping-register hazards (some explicitly handled by “load-before-store” patterns, others rely on constraints); alignment/endianness rules for structured loads are subtle; feature matrix complexity can cause decode drift; helper-vs-gvec behavior parity must be preserved.
- **Study notes:** Review per-family templates (3same, 2shift, 3diff, 2scalar) rather than per-instruction first; then focus on edge validation paths (`D16-D31` access, odd-reg constraints, `size==3` alternate encodings, alignment rejection rules).

### `sources/virtualization-containers/qemu/target/arm/tcg/translate-sme.c`
- **Purpose:** AArch64 SME/SME2/SME2.1 translator: emits TCG for ZA/ZT0 data movement, tile/array addressing, outer products, accumulates, LUT/zip/convert, and streaming-mode vector ops.
- **Important symbols/config:**
  - Access checks: `sme_sm_enabled_check`, `sme_smza_enabled_check`, `sme2_zt0_enabled_check`.
  - ZA address derivation: `get_tile_rowcol`, `get_zarray`, `get_tile` (handles modulo, vector grouping, endian fixups, host pointer materialization).
  - Massive `TRANS_FEAT(...)` coverage for feature-gated op families.
  - Descriptor construction: `simd_desc(...)`, `make_svemte_desc(...)`; behavior branches on `fpcr_ah`, `be_data`, MTE active state.
  - Core vector/tile kernels: `do_outprod*`, `do_azz*`/`do_azz_acc*`, `do_z2z_*`, `do_lut*`, `do_zipuzp_*`.
- **Dependencies:** `helper-sme.h`, `helper-sve.h`, `translate-a64.h`, generated decoder `decode-sme.c.inc`, `CPUARMState.za_state` layout, SVE/SME predicate/vector pointer helpers, FP status providers.
- **Integration role:** SME decode-to-IR hub connecting architectural SME state (streaming mode, ZA/ZT0 accessibility, VL limits) to helper-backed execution; also enforces architectural trap/unallocated conditions.
- **Risks:** Pointer arithmetic into ZA storage is correctness-critical; VL/MaxSVL checks must match pseudocode order; high combinatorial feature gating (`aa64_sme*`) is error-prone; overlap handling differs by helper path and can regress silently.
- **Study notes:** Build a mental model of ZA as `zarray` slices first, then map instruction families by dataflow pattern (`tile<->vector`, `array accum`, `outer product`); verify operations with explicit comments about pseudocode ordering (e.g., MaxSVL/CurrentVL and trap precedence).

