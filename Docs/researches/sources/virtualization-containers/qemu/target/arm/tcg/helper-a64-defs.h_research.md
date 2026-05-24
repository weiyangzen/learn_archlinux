# Research: sources/virtualization-containers/qemu/target/arm/tcg/helper-a64-defs.h

Source group: `group-036685-2c62c5faee57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/arm/tcg/crypto_helper.c`
- **Purpose:** TCG helper implementations for Arm crypto extension instructions (AES, SHA-1/256/512, SM3, SM4, RAX1) over AdvSIMD vector lanes.
- **Important symbols/config:**
  - `union CRYPTO_STATE` plus `CR_ST_BYTE/CR_ST_WORD` abstract endian-sensitive lane access.
  - `clear_tail_16()` and `clear_tail()` enforce correct upper-lane zeroing for partial vector operations.
  - `HELPER(crypto_*)` entry points map directly to decoded instructions.
- **Dependencies:** `crypto/aes-round.h`, `crypto/sm4.h`, bitops (`rol32/ror32/...`), TCG gvec descriptor helpers (`simd_oprsz`, `simd_maxsz`, `simd_data`), `vec_internal.h`.
- **Integration role:** Runtime execution layer for translated AArch64/AArch32 crypto opcodes when host-side vector lowering is not done inline.
- **Risks:** Endianness handling is delicate (explicit BE swaps around AES state), many instruction-specific corner semantics (shift/rotate schedule update logic), and correctness is cryptographically sensitive (small arithmetic mistakes silently corrupt results).
- **Study notes:** Track patterns: “per-16-byte block loop + helper core + tail clear”; SHA helpers often reuse compact logical primitives (`cho/par/maj`) and differ mainly in word schedule/update order.

### `sources/virtualization-containers/qemu/target/arm/tcg/debug.c`
- **Purpose:** Architectural ARM debug behavior under TCG: breakpoint/watchpoint matching, debug exception gating/routing, and CPU-visible debug register behavior.
- **Important symbols/config:**
  - Routing/enabling core: `arm_debug_target_el()`, `arm_generate_debug_exceptions()`, `arm_singlestep_active()`.
  - Match path: `bp_wp_matches()`, `linked_bp_matches()`, `check_watchpoints()`, `arm_debug_check_breakpoint()`.
  - Exception delivery: `arm_debug_excp_handler()`, `HELPER(exception_bkpt_insn)`, `HELPER(exception_swstep)`.
  - Register-to-QEMU breakpoint/watchpoint sync: `hw_watchpoint_update[_all]()`, `hw_breakpoint_update[_all]()`.
- **Dependencies:** ARM CPU state (`CPUARMState` cp15 fields), exception helpers/syndrome builders, watchpoint/breakpoint core APIs (`cpu_watchpoint_*`, `cpu_breakpoint_*`), feature checks and EL/security helpers.
- **Integration role:** Bridges architectural debug register programming with QEMU core breakpoint/watchpoint mechanisms and exception injection.
- **Risks:** Many “CONSTRAINED UNPREDICTABLE” cases are implemented as chosen behaviors; changes can regress guest-visible debug semantics. Also includes explicit TODO for instruction-abort priority check.
- **Study notes:** Priority rules are central: single-step > breakpoint; alignment fault > breakpoint; debug gating depends on EL/security/OS lock state.

### `sources/virtualization-containers/qemu/target/arm/tcg/gengvec.c`
- **Purpose:** Generic vector expansion utilities for ARM/NEON operations: emits TCG vector/scalar ops or out-of-line helpers according to host capabilities and instruction semantics.
- **Important symbols/config:**
  - Repeated `GVecGen*` tables select per-element-size implementations (`MO_8..MO_64`), with optional fast paths (`.opt_opc`) and helper fallbacks (`.fno`).
  - QC-updating ops wire `CPUARMState.vfp.qc` through 4-operand gvec paths (e.g., saturating add/sub families).
  - Shift/round/accumulate families have explicit architectural edge handling (`shift == esize`, out-of-range semantics, no-op-with-tail-clear cases).
- **Dependencies:** TCG gvec APIs (`tcg_gen_gvec_*`), helper functions declared elsewhere (`gen_helper_*`), translator state via `translate.h`.
- **Integration role:** Mid-layer between instruction translation and low-level helper execution; controls performance by preferring inline vector ops when supported.
- **Risks:** Semantics-heavy edge cases (signed vs unsigned, rounding, saturating, lane width) are easy to break; “nop but clear tail” behavior is critical for architectural correctness.
- **Study notes:** Read by operation families (shift/round, saturating arithmetic, pairwise ops, bit-reverse/reverse) rather than linearly; patterns repeat with only per-lane arithmetic changing.

### `sources/virtualization-containers/qemu/target/arm/tcg/gengvec64.c`
- **Purpose:** AArch64-focused gvec expansion for newer crypto/SVE2-style vector ops plus QC-aware mixed signed/unsigned saturating additions.
- **Important symbols/config:**
  - Crypto/bit ops: `gen_gvec_rax1`, `gen_gvec_xar`, `gen_gvec_eor3`, `gen_gvec_bcax`.
  - QC ops: `gen_gvec_suqadd_qc`, `gen_gvec_usqadd_qc` with scalar/vector specializations.
  - `gen_gvec_sve2_sqdmulh` dispatches to out-of-line helpers.
- **Dependencies:** `helper-sve.h`, AArch64 translation headers, TCG vector ops, shared ARM CPU state (`vfp.qc`).
- **Integration role:** Extends generic vector lowering with A64/SVE2 instruction coverage and optimized inline forms where possible.
- **Risks:** `XAR` shift-domain differences (AdvSIMD vs SVE2) are normalized in code; mis-handling this would cause ISA-visible mismatch.
- **Study notes:** Compare with `gengvec.c` patterns: same table-driven design, but emphasizes A64-only instructions and 64-bit-friendly vector idioms.

### `sources/virtualization-containers/qemu/target/arm/tcg/gicv5-cpuif.c`
- **Purpose:** Implements GICv5 CPU interface system-register model and interrupt signaling behavior for ARM CPUs.
- **Important symbols/config:**
  - Register field declarations via `FIELD(...)` for `GIC_*`, `GICR_*`, `ICC_*`.
  - Domain and HPPI logic: `gicv5_logical_domain()`, `gic_hppi()`, `gic_running_prio()`, `gicv5_update_irq_fiq()`.
  - PPI state/tracking: `gic_recalc_ppi_hppi()`, `gicv5_update_ppi_state()`, `ppi_*` register write handlers.
  - CPU interface register table: `gicv5_cpuif_reginfo[]`, installed by `define_gicv5_cpuif_regs()`.
- **Dependencies:** ARM cpreg framework (`ARMCPRegInfo`, `define_arm_cp_regs`), GICv5 stream/backend (`arm_gicv5_stream.h`), CPU interrupt signaling API, feature gating (`aa64_gcie`).
- **Integration role:** Connects guest-visible GICv5 sysregs to internal interrupt router state and QEMU CPU interrupt lines (`HARD`, `FIQ`, `NMI`).
- **Risks:** Current implementation is intentionally scoped (comments note EL1/non-secure assumptions and no preemptive-interrupt/FIQ path yet); expanding EL/security support will require revisiting routing and reevaluation triggers.
- **Study notes:** Good file for understanding new architectural model: sysreg writes become stream commands (`set_enabled`, `set_pending`, `activate/deactivate`) plus local PPI bookkeeping.

### `sources/virtualization-containers/qemu/target/arm/tcg/helper-a64-defs.h`
- **Purpose:** Declarative list of AArch64 TCG helpers (name/signature/call flags) used to auto-generate helper call metadata.
- **Important symbols/config:**
  - `DEF_HELPER*`/`DEF_HELPER_FLAGS_*` macros encode return/arg ABI and side-effect constraints (`TCG_CALL_NO_WG`, `NO_RWG_SE`, etc.).
  - Covers arithmetic, FP/AdvSIMD, PAC/MTE, MOPS (`set*`, `cpy*`), guarded-page/BTI helpers, gvec FP helpers, and exception return.
- **Dependencies:** Consumed by `exec/helper-info.c.inc` inclusion pattern in C helpers; must match concrete function definitions.
- **Integration role:** Contract layer between translator-emitted helper calls and actual helper implementations.
- **Risks:** Signature/flag drift against implementation can cause subtle runtime breakage or incorrect optimizer assumptions.
- **Study notes:** Treat as ABI manifest; when changing helper functions, update this first-class declaration in lockstep.

### `sources/virtualization-containers/qemu/target/arm/tcg/helper-a64.c`
- **Purpose:** Core AArch64 helper implementations for arithmetic edge cases, FP semantics, exception return, cache maintenance (`DC ZVA`), MOPS memory ops, and guarded-page/BTI checks.
- **Important symbols/config:**
  - Basic helpers: `udiv64/sdiv64/rbit64`, DAIF/SPSel setters, FP compare/minmax/reciprocal-step logic.
  - Exception-return path: `HELPER(exception_return)` enforces EL/width/security legality and PSTATE update rules.
  - MOPS engine: staged `setp/setm/sete` and `cpyp/cpym/cpye` families, with option-A behavior, page-chunk stepping, and MTE-aware probes.
  - Guarded page handling: `guarded_page_check`, `guarded_page_br`.
- **Dependencies:** CPU/MMU/TLB APIs, softfloat, MTE helpers, probe/load/store helpers, exception machinery, host memory fast paths (`tlb_vaddr_to_host` + `memset/memmove`).
- **Integration role:** Runtime semantic authority for many A64 instructions that are too complex/side-effectful for pure inline TCG lowering.
- **Risks:** Very high semantic complexity: EL transitions, debug interactions, MTE checks, and partial-progress register updates for fault restart must remain exact.
- **Study notes:** MOPS helpers are structured as prologue/main/epilogue with deliberate restart-safe register writes; this pattern is key for correctness under faults/watchpoints/interrupt exits.

