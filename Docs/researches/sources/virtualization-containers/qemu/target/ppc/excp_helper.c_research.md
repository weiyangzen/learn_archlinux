# Research: sources/virtualization-containers/qemu/target/ppc/excp_helper.c

Source group: `group-036743-29857e8069bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/ppc/dfp_helper.c`

**Purpose**
- Implements PowerPC Decimal Floating Point (DFP) instruction helpers in QEMU using `libdecnumber` for decimal64/decimal128 semantics.
- Bridges PPC register formats (`ppc_fprp_t`/`ppc_vsr_t`) with `decNumber`, executes arithmetic/tests/conversions, then writes back architected results and flags.

**Important symbols/configuration**
- `struct PPC_DFP`: per-operation working state (`env`, decoded operands/results, `decContext`, condition result `crbf`).
- Prep/finalize pipeline:
  - `dfp_prepare_decimal64/128`, `dfp_finalize_decimal64/128`
  - `get_dfp*` / `set_dfp*` register packing helpers.
- Rounding control:
  - `dfp_prepare_rounding_mode` (from `FPSCR[DRN]`)
  - `dfp_set_round_mode_from_immediate` (instruction immediate override).
- FPSCR/CR updates:
  - `dfp_set_FPSCR_flag`, `dfp_set_FPRF_from_FRT*`, `dfp_set_FPCC_from_CRBF`
  - fine-grained exception mapping helpers (`*_OX`, `*_UX`, `*_XX`, `*_VX...`).
- Macro-generated helper families:
  - Arithmetic/compare/test (`DFP_HELPER_TAB`, `DFP_HELPER_BF_AB`, `..._TST*`)
  - Quantize/reround/rint, convert-to/from integer, BCD/DPD/exponent/shift operations.

**Dependencies**
- QEMU PPC CPU state and FPSCR/MSR bit definitions (`cpu.h`, helper proto layer).
- `libdecnumber` (`decContext`, `decNumber`, decimal32/64/128 DPD converters).

**Integration role**
- Called by translated PPC instruction helpers; directly mutates `env->fpscr` and produces FPR/VR/AVR outputs matching ISA-visible DFP behavior.

**Risks**
- Heavy macro expansion makes behavior auditing hard and increases regression risk.
- Multiple bit-level packing/unpacking paths are endianness/layout sensitive.
- Flag-setting correctness is subtle; several helpers depend on precise `decContext.status`.
- Existing TODO in `dfp_invalid_op_vxcvi_*` indicates known FPSCR-save concerns.
- Boundary logic (NaN class handling, exponent limits, reround magnitude carry) is easy to break.

**Study notes**
- Verify each helper family against Power ISA pseudocode, especially invalid-operation subclasses.
- Focus tests on edge cases: sNaN/qNaN propagation, infinities, overflow/underflow/inexact combos, exponent extremes, BCD nibble validation.
- Track where `dfp_set_FPRF_from_FRT_short/long` is intentionally used versus full-context FPRF.

---

## `sources/virtualization-containers/qemu/target/ppc/excp_helper.c`

**Purpose**
- Core PowerPC system-mode exception and interrupt delivery engine for QEMU.
- Selects model-specific exception behavior, saves architectural state (SRR/HSRR/etc.), updates MSR/NIP, and dispatches vectors.

**Important symbols/configuration**
- Dispatcher entry points:
  - `powerpc_excp()`, `ppc_cpu_do_interrupt()`, `ppc_cpu_exec_interrupt()`.
- State transition helpers:
  - `powerpc_set_excp_state()`, `powerpc_reset_excp_state()`, `ppc_maybe_interrupt()`.
- Model-specific exception handlers:
  - `powerpc_excp_40x`, `6xx`, `7xx`, `74xx`, `booke`, `books` (POWER7+), `ppe42`.
- Interrupt selection/delivery:
  - `ppc_next_unmasked_interrupt()` plus P7/P8/P9 and PPE42 specializations.
  - `ppc_deliver_interrupt()` plus P7/P8/P9 delivery specializations.
- PPC64 advanced behavior:
  - Power-save wakeup (`powerpc_reset_wakeup`)
  - AIL/HAIL vector+MSR transform (`ppc_excp_apply_ail`)
  - nested virtualization/vhyp routing helpers
  - prefixed-instruction exception tagging (`is_prefix_insn_excp`).

**Dependencies**
- QEMU CPU core/runloop/logging/TCG/memory subsystems.
- PPC SPR/MSR/LPCR/PSSCR definitions and helper utilities from PPC target code.
- Optional plugin callbacks (`qemu_plugin_vcpu_*`) and vhyp integration.

**Integration role**
- Sits on the critical execution path between pending interrupt bits and architected exception delivery.
- Ensures architectural side effects (SRR writes, MSR masking, endian mode, RI/HV handling, vector selection) are consistent per CPU family.

**Risks**
- Large duplicated switch logic across CPU families can drift and diverge subtly.
- Very stateful masking rules (`MSR`, `LPCR`, `PSSCR`, halt/power-save) are fragile.
- Mixed TCG/KVM behavior paths (e.g., prefix-insn handling, injected exceptions) can mismatch.
- Nested virtualization and HV escalation paths are complex and easy to regress.
- Many `cpu_abort` “not implemented” branches; unsupported exceptions can terminate emulation.

**Study notes**
- Build a matrix of exception model × exception code × SRR target × MSR mutations.
- Trace pending interrupt lifecycle (set/clear-on-delivery differences by interrupt type/model).
- Validate power-save wake paths (`resume_as_sreset`) against has_work logic to avoid false wake/resume behavior.
- Prioritize tests around BOOKS HV/AIL/scv, vhyp nested flows, and endian/MSR transitions.

