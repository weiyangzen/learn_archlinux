## `sources/virtualization-containers/qemu/target/arm/helper.c` (chunk `...00002-of-00002`)

### Purpose
This chunk is the core of ARM system-register registration and exception/state-transition machinery in QEMU’s ARM target. It:
- Instantiates CP/system registers based on CPU features (AArch32/AArch64, ELs, PMSA/VMSA, timers, MTE, RME, NV2, etc.).
- Builds register lookup tables with aliasing/banking/redirection semantics.
- Implements CPSR read/write, mode switching, AArch32/AArch64 sync, and exception entry paths.
- Computes MMU/VA parameters (TCR-derived) and EL/MMU index/security-space decisions.

### Important symbols and configuration
- Register-definition pipeline:
  - `define_one_arm_cp_reg()`, `define_arm_cp_regs_len()`, `modify_arm_cp_regs_with_len()`
  - `add_cpreg_to_hashtable()`, `_aa32()`, `_aa64()`, `alloc_cpreg()`
- Key behaviors in register setup:
  - Wildcards (`CP_ANY`) expansion.
  - AArch32/AArch64 dual-view handling (`ARM_CP_STATE_BOTH`).
  - Banking/secure-state split (`ARM_CP_SECSTATE_*`), alias tagging for migration/GDB visibility.
  - VHE and NV2 redirection handling (`vhe_redir_to_el2`, `vhe_redir_to_el01`, `nv2_redirect_offset`).
  - EL filtering and RES0 conversion when EL2/EL3 combinations require it.
- Exception/mode functions:
  - `cpsr_read()`, `cpsr_write()`, `bad_mode_switch()`, `switch_mode()`
  - `arm_cpu_do_interrupt()`, `arm_cpu_do_interrupt_aarch32[_hyp]()`, `arm_cpu_do_interrupt_aarch64()`
  - `arm_phys_excp_target_el()` with `target_el_table`.
- State sync:
  - `aarch64_sync_32_to_64()`, `aarch64_sync_64_to_32()`
- MMU/VA:
  - `aa64_va_parameters()`, `sanitize_gran_size()`, `arm_mmu_idx_el()`
- Feature/security helpers:
  - `fp_exception_el()`, `aarch64_sve_change_el()`, `arm_security_space()`.

Compile-time gates materially change behavior:
- `#ifdef CONFIG_USER_ONLY` (stubbed/simplified exception and mode handling)
- `#ifdef CONFIG_TCG` (semihosting path).

### Dependencies
- QEMU/ARM internals: `CPUARMState`, `ARMCPU`, CP encoding macros, syndrome helpers, feature probes (`arm_feature`, `cpu_isar_feature`), MMU regime helpers, EL/HCR/SCR/SCTLR accessors.
- GLib: hash table and allocation/utilities (`g_hash_table_*`, `g_malloc`, `g_strdup_printf`, patterns).
- Logging/plugins/hooks: `qemu_log_mask`, `qemu_plugin_*`, EL-change hooks, PSCI handling.

### Integration role
This code is central infrastructure used by:
- CPU init/reset paths to expose architectural and implementation-defined registers.
- Instruction emulation paths doing sysreg access/traps.
- Interrupt/exception delivery and world/EL transitions.
- MMU translation setup (VA sizing, granule, tagging, hierarchical permission behavior).
- Migration/debug/user-mode exposure rules via alias/const transforms.

### Risks and sharp edges
- High combinatorial complexity from feature gating and EL/security combinations.
- Alias/banked migration semantics are subtle; wrong `ARM_CP_ALIAS`/offset handling risks migration or raw-access bugs.
- Wildcard register expansion can accidentally create overlapping definitions without proper `ARM_CP_OVERRIDE`.
- Exception syndrome rewriting (AArch32 trap → AArch64 ESR fields) is easy to get wrong.
- `sanitize_gran_size()` fallback (smallest supported granule) is architectural-legal but can hide guest misconfiguration symptoms.
- CPSR mode-switch rules differ across v7/v8 and security/virtualization settings; regressions are easy around illegal transitions and IL/PAN/SSBS/NMI bits.

### Study notes
- Trace registration flow in order: `define_one_arm_cp_reg()` → wildcard instantiation → aa32/aa64 hashtable insertion → alias/redirection transforms.
- Pay special attention to:
  - VHE alias creation (`*_EL12`) and access stripping.
  - EL2-missing-with-EL3 RES0 conversion logic in `define_one_arm_cp_reg()`.
  - AArch32/AArch64 bank mapping tables in sync functions.
- For exception behavior, read `arm_cpu_do_interrupt()` as dispatcher, then study AArch32 vs AArch64 entry routines separately.
- For MMU, focus on `aa64_va_parameters()` decision tree (range select, TCR fields, LPA2/DS, PIE/AIE, TBI/TBID).
