# Research: sources/virtualization-containers/qemu/target/riscv/debug.c

Source group: `group-036753-cd1dc78d60c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/riscv/csr.c`

- **Purpose:** Central CSR engine for QEMU RISC-V target. It defines CSR predicates, read/write/RMW handlers, privilege checks, exception semantics, and the global `csr_ops` dispatch table mapping CSR numbers to behavior.
- **Important symbols/configuration:**  
  - `riscv_csr_operations csr_ops[CSR_TABLE_SIZE]`: canonical CSR registry (name, predicate, read/write/op, min priv-spec version).  
  - `riscv_csrrw_check()`, `riscv_csrrw_do64()`, `riscv_csrrw_do128()`, `riscv_csrr[w]_i128()`: common access pipeline and validation.  
  - Predicate families (`fs`, `vs`, `ctr`, `smode`, `hmode`, `aia_*`, `csrind_*`, `sstc`, `satp`, `pmp`, etc.) gate CSR existence and access faults by extension, privilege, and virtualization state.  
  - Heavy feature gating via `riscv_cpu_cfg(env)->ext_*` and `env->priv_ver`; many CSRs are WARL and mask unsupported bits.  
  - `#if !defined(CONFIG_USER_ONLY)` split: system emulation implements full privileged CSR behavior; user-only has simplified timer/counter behavior.
- **Dependencies:** Uses CPU/env state (`CPURISCVState`), PMU/timer/TLB/icount subsystems, exception codes, AIA virtualization logic, and debug-trigger helpers (`tselect_csr_*`, `tdata_*`, `tinfo_csr_read`, `tdata_available`) implemented in debug support.
- **Integration role:** This is the choke point for decoded CSR instructions and debugger CSR accesses. It coordinates with interrupt/timer/PMU logic, virtualization (HS/VS), and extension-specific semantics, so incorrect behavior here affects architectural correctness across the whole target.
- **Risks:**  
  - Very high complexity and broad surface area; easy to introduce privilege/virtualization regressions.  
  - 32-bit high-half CSR paths duplicate logic and can drift from 64-bit paths.  
  - Many alias/merge paths (`mip/mvip/sip/vsip/hvip`) are subtle and exception-type sensitive (`ILLEGAL_INST` vs `VIRT_INSTRUCTION_FAULT`).  
  - Some RMW read paths appear to mutate state while masking (e.g., `rmw_cd_ctr_cfg` uses assignment in read branch), worth extra scrutiny.
- **Study notes:**  
  - Read in layers: `riscv_csrrw_check` -> `riscv_csrrw_do*` -> predicate groups -> handler families.  
  - Use `csr_ops` table as index of implemented CSRs and extension gating.  
  - Trace one domain at a time (PMU, AIA, stateen, envcfg, timers) because cross-domain coupling is dense.

## `sources/virtualization-containers/qemu/target/riscv/debug.c`

- **Purpose:** Implements RISC-V native trigger-module debug support (tselect/tdata1-3/tinfo), including address/data match triggers and instruction-count triggers, plus integration with QEMU breakpoints/watchpoints.
- **Important symbols/configuration:**  
  - `tdata_mapping`: per-trigger-type availability of `tdata1/2/3`.  
  - Trigger type helpers: `extract_trigger_type`, `get_trigger_type`, `build_tdata1`, `tdata1_validate`, `textra_validate`.  
  - Type-2 and type-6 trigger handlers: validation, install/remove breakpoints/watchpoints, CSR write behavior.  
  - Icount trigger flow: `riscv_itrigger_enabled`, `helper_itrigger_match`, `riscv_itrigger_update_count`, timer callback and per-trigger `itrigger_timer[]`.  
  - Entry points consumed elsewhere: `tselect_csr_read/write`, `tdata_csr_read/write`, `tinfo_csr_read`, `tdata_available`, debug check/exception handlers.
- **Dependencies:** CPU debug/watchpoint APIs (`cpu_breakpoint_insert`, `cpu_watchpoint_insert`), virtual clock timers, icount execution accounting, exception injection (`riscv_raise_exception`), and QEMU logging/trace.
- **Integration role:** Serves as backend for debug-related CSRs wired from `csr.c`, and runtime trigger matching during execution and memory/instruction debug events.
- **Risks:**  
  - Many trigger spec features are explicitly unsupported (`LOG_UNIMP`), so guest expectations may diverge from full spec.  
  - Privilege/virtualization matching logic is nuanced; mistakes can silently disable/over-enable triggers.  
  - Icount-trigger correctness depends on timer scheduling and privilege transitions; off-by-one behavior is possible around `count` decrement/update timing.
- **Study notes:**  
  - Follow one trigger type end-to-end (`tdata write` -> validation -> BP/WP insertion -> runtime check/action).  
  - Compare type-2 vs type-6 privilege bits and size encoding paths.  
  - For icount mode, focus on how `last_icount`, timers, and privilege checks synchronize count updates.

