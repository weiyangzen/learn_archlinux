# Research: sources/virtualization-containers/qemu/target/ppc/helper_regs.h

Source group: `group-036744-418f87f22cf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/ppc/fpu_helper.c`

**Purpose**
- Implements PowerPC floating-point/SPE/VSX execution helpers used by translated code paths.
- Centralizes IEEE-754 behavior mapping into PowerPC-visible state (`FPSCR`, CR fields, deferred exceptions).

**Important symbols / configuration**
- Exception plumbing: `do_float_check_status`, `do_fpscr_check_status`, `float_invalid_op_*`, `float_zero_divide_excp`, `float_overflow_excp`, `float_underflow_excp`, `float_inexact_excp`.
- Status/register updates: `helper_compute_fprf_*`, `helper_store_fpscr`, `helper_fpscr_setbit/clrbit`.
- Scalar conversion helpers: `helper_todouble`, `helper_tosingle`, `helper_FR*`, `helper_FCTI*`, `helper_FCFI*`.
- Macro-generated instruction families: `FPU_HELPER`, `VSX_*` (`ADD_SUB`, `MUL`, `DIV`, `MADD`, `ROUND`, `CVT_*`, `CMP`, `TSTD*`, etc.).
- Endianness-independent bit-level NaN handling helpers (`*_snan_to_qnan`) and special-case operations (`helper_xscvdpspn`, `helper_XSCVSPDPN`, GER kernels).
- Build-time behavior split via `CONFIG_USER_ONLY` in `fp_exceptions_enabled`.

**Dependencies**
- Softfloat API (`fpu/softfloat.h`) for arithmetic, comparisons, conversion flags, rounding modes.
- PPC CPU state and exception interfaces (`cpu.h`, `internal.h`, `raise_exception_err_ra`, `env_cpu`).
- VSR/ACC data structures and bitfield macros (`VsrD/W/H`, `FIELD_EX/DP64`, `GETPC`, opcode bit extractors).

**Integration role**
- Called by generated TCG helpers for classic FPU, SPE, Altivec-adjacent FP, and modern VSX/quad-precision paths.
- Bridges softfloat exception flags to architectural PowerPC FPSCR/CR semantics, including deferred trap timing.
- Provides implementation for helper signatures declared in `helper.h`.

**Risks / sharp edges**
- Very macro-heavy; behavior differences across variants can hide subtle bugs (e.g., FI/FPRF updates, `round-to-odd` cases).
- Deferred exception ordering is critical; wrong ordering can break guest-visible architected behavior.
- Mixed precision/vector lane replication semantics (especially conversion helpers) are easy to regress.
- Some paths explicitly note TODO/simplifications (e.g., SPE compare comments), indicating possible spec gaps.

**Study notes**
- Start from exception flow (`do_float_check_status` + invalid-op helpers), then inspect one macro family at a time.
- Compare scalar FPU vs VSX variants to understand where `sfifprf`/lane loops alter semantics.
- Validate special NaN/sNaN paths and duplicated-word conversion behavior against ISA notes.

---

## `sources/virtualization-containers/qemu/target/ppc/gdbstub.c`

**Purpose**
- Implements PowerPC GDB register read/write adapters and feature registration for core/FPU/Altivec/SPE/VSX/SPR sets.

**Important symbols / configuration**
- Register sizing and legacy numbering: `ppc_gdb_register_len`, `ppc_cpu_gdb_read_register`, `ppc_cpu_gdb_write_register`.
- Endian adaptation for debugger wire format: `ppc_maybe_bswap_register` (system mode checks runtime LE/BE).
- Dynamic SPR feature XML generation (system mode): `gdb_gen_spr_feature`, `gdb_find_spr_idx`, `gdb_get_spr_reg`, `gdb_set_spr_reg`.
- Coprocessor feature hooks: `gdb_get/set_float_reg`, `gdb_get/set_avr_reg`, `gdb_get/set_spe_reg`, `gdb_get/set_vsx_reg`.
- Top-level setup: `ppc_gdb_init`, architecture selector `ppc_gdb_arch_name`.

**Dependencies**
- GDB stub framework (`exec/gdbstub.h`, `gdbstub/helpers.h`), CPU state (`cpu.h`, `internal.h`).
- SPR accessors and runtime helpers (`ppc_store_msr`, `ppc_get_cr`, `cpu_read_xer`, timer/decrementer loaders).

**Integration role**
- Connects QEMU PPC state layout to GDB’s expected register packets and XML descriptions.
- Handles runtime endianness and optional CPU-feature-dependent register blocks.

**Risks / sharp edges**
- Register index mapping is brittle (historical numbering and sparse IDs); off-by-one issues are high impact.
- Runtime byteswap behavior must stay consistent across read/write paths and register widths.
- Dynamic SPR XML order defines external IDs; changes can break debugger tooling assumptions.

**Study notes**
- Trace one register class end-to-end (feature registration -> get/set callbacks -> byteswap).
- Pay attention to system-only SPR special cases not backed directly by `env->spr[]`.

---

## `sources/virtualization-containers/qemu/target/ppc/helper.h`

**Purpose**
- Declares TCG helper interfaces (`DEF_HELPER*`) for the PPC target: scalar core ops, MMU/SPR/timer, FP/VSX/SPE/Altivec, decimal FP, and matrix/GER instructions.

**Important symbols / configuration**
- `DEF_HELPER`, `DEF_HELPER_FLAGS_*` macros define helper name, signature, and side-effect flags (`TCG_CALL_NO_RWG`, `NO_WG`, etc.).
- Type aliases for pointer-like helper args: `avr`, `vsr`, `acc`, `fprp`.
- Large blocks grouped by subsystem:
  - core/control exceptions/MSR/MMU/TLB,
  - classic FPU and FPSCR,
  - VSX/quad precision,
  - SPE and Altivec,
  - decimal floating-point,
  - newer matrix GER helper exports.

**Dependencies**
- Consumed by TCG translation/dispatch machinery and implemented across helper source files (notably `fpu_helper.c`, register/MMU helpers, vector helpers).

**Integration role**
- Contract layer between translated PPC instructions and C helper implementations.
- Flags drive optimizer/scheduler assumptions around memory/global state effects.

**Risks / sharp edges**
- Signature or flag mismatch vs implementation can cause silent runtime miscompilation.
- Sheer breadth increases maintenance risk when adding ISA features (must keep declaration/implementation/translator aligned).

**Study notes**
- Treat as API surface map: when debugging an opcode, locate its `DEF_HELPER` entry first, then implementation.
- Audit `TCG_CALL_*` flags carefully for correctness when modifying helpers.

---

## `sources/virtualization-containers/qemu/target/ppc/helper_regs.c`

**Purpose**
- Implements privileged register/hflags management and SPR registration utilities for PPC CPU models.

**Important symbols / configuration**
- MSR/hflags logic: `hreg_store_msr`, `hreg_compute_hflags_value`, `hreg_compute_hflags`, `hreg_update_pmu_hflags`.
- PMU-specific hflags and BHRB enable checks: `hreg_compute_pmu_hflags_value/mask`, `hreg_check_bhrb_enable` (PPC64).
- TB consistency path: `ppc_get_tb_cpu_state` (with debug rebuild assertion).
- TLB/exit handling: `cpu_interrupt_exittb`, `check_tlb_flush`.
- SPR registry core: `_spr_register`, plus structured registration helpers (`register_generic_sprs`, BAT/TLB/SDR1/non-embedded/thermal/usprg*).

**Dependencies**
- CPU model/state headers, PMU and SPR helpers (`power8-pmu.h`, `spr_common.h`, `cpu-models.h`), TCG/KVM/system interfaces.
- Conditional compilation for `CONFIG_USER_ONLY`, `CONFIG_TCG`, `CONFIG_KVM`, `TARGET_PPC64`.

**Integration role**
- Defines runtime execution mode bits used in translation block keys (`hflags`) and interrupt/MMU behavior.
- Initializes CPU-visible SPR catalog and callbacks, including KVM one-reg IDs where available.

**Risks / sharp edges**
- hflags must match architectural state exactly; mismatch can produce stale/incorrect translated execution.
- MSR write side effects are complex (HV/guest constraints, TGPR swap, IR/DR/EP changes, PR implications).
- Conditional compilation paths can diverge between user/system/KVM/TCG builds.

**Study notes**
- Start with `hreg_store_msr` and `hreg_compute_hflags_value`; they explain most execution-mode transitions.
- Use SPR registration helpers to understand per-model register availability and access restrictions.

---

## `sources/virtualization-containers/qemu/target/ppc/helper_regs.h`

**Purpose**
- Public header for register-helper entry points used by other PPC target modules.

**Important symbols / configuration**
- Exposes: `hreg_swap_gpr_tgpr`, `hreg_compute_hflags`, `hreg_update_pmu_hflags`, `cpu_interrupt_exittb`, `hreg_store_msr`, `check_tlb_flush`.
- `check_tlb_flush` becomes no-op inline under `CONFIG_USER_ONLY`.

**Dependencies**
- Includes `target/ppc/cpu.h` for `CPUPPCState`/`CPUState` types.

**Integration role**
- Narrow interface boundary for MSR/hflags/TLB-flush related coordination.

**Risks / sharp edges**
- Behavior differs by build mode (`CONFIG_USER_ONLY`); callers must not assume system-mode side effects exist in user-mode builds.

**Study notes**
- Keep this header and `helper_regs.c` synchronized; mismatches here break cross-module compile/link flow.

