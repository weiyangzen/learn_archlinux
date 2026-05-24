# Research: sources/virtualization-containers/qemu/target/riscv/crypto_helper.c

Source group: `group-036752-96469fa1a0e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/riscv/cpu_helper.c`

- **Purpose:** Core RISC-V CPU runtime helper layer for system emulation in QEMU: privilege/MMU index derivation, page-table walking, PMP enforcement, interrupt/trap routing, hypervisor register swapping, RNMI handling, CTR trace recording, and TLB fill/exception glue.
- **Important symbols/configuration:** `riscv_env_mmu_index`, `get_physical_address`, `riscv_cpu_tlb_fill`, `riscv_cpu_do_interrupt`, `riscv_cpu_local_irq_pending`, `riscv_cpu_swap_hypervisor_regs`, `riscv_pm_get_pmm`, `riscv_ctr_add_entry`; heavy use of CSR bitfields (`mstatus`, `vsstatus`, `hstatus`, `satp/vsatp/hgatp`, `mip/mie`, deleg regs), extension gates (`RVH`, `Smrnmi`, `Ssdbltrp`, `Smctr/Ssctr`, `Svnapot`, `Svpbmt`, `Svadu/Svade`, `zicfilp`, `zicfiss`), and `#ifndef CONFIG_USER_ONLY` split.
- **Dependencies:** Internal RISC-V headers (`cpu.h`, `internals.h`, `cpu_bits.h`, `pmp.h`, `pmu.h`, `debug.h`), QEMU exec/memory subsystems (`cputlb`, `page-protection`, `memory`, `icount`), TCG helpers, logging/trace/plugin callbacks, semihosting, atomic RAM updates (`qatomic_cmpxchg`) for A/D-bit PTE writes.
- **Integration role:** Central bridge between translated execution and architectural state transitions; called on memory access slow-path, interrupt delivery, and trap entry; enforces spec-visible behavior across M/HS/VS/VU/U contexts including two-stage translation and delegated interrupts.
- **Risks/hotspots:** Very high branch complexity and extension interaction matrix; subtle correctness risks around two-stage walk fault attribution (`guest_phys_fault_addr`, `htval/mtval2`), virtual interrupt bit remapping, shadow-stack special cases (`MMU_IDX_SS_WRITE`), and trap delegation/double-trap paths. Concurrency-sensitive regions rely on BQL/atomic update assumptions.
- **Study notes:** Read in slices: (1) privilege/MMU helpers, (2) interrupt pending/priority selection, (3) address translation + PMP + AD update path, (4) trap entry state machine. Cross-check with RISC-V Privileged Spec + AIA + hypervisor chapters to validate delegation and cause rewriting.

### `sources/virtualization-containers/qemu/target/riscv/cpu_user.h`

- **Purpose:** Small ABI register index map for user-mode RISC-V target code.
- **Important symbols/configuration:** Defines GPR indices (`xRA`, `xSP`, `xGP`, `xTP`, `xA0..xA7`, `xT0`, `xT2`) and notes syscall conventions (`xA7` for RVI ABI syscall number, `xT0` for RVE ABI).
- **Dependencies:** Pure macro header; consumed by user-mode syscall/emulation paths that index `gpr[]`.
- **Integration role:** Prevents magic numbers in user emulation code; anchors argument/return/syscall register handling.
- **Risks/hotspots:** Low complexity, but wrong indices would silently corrupt syscall ABI behavior.
- **Study notes:** Verify call sites distinguish RVI vs RVE syscall number register usage.

### `sources/virtualization-containers/qemu/target/riscv/cpu_vendorid.h`

- **Purpose:** Central constants for known RISC-V vendor/implementation IDs used by CPU model identification.
- **Important symbols/configuration:** `THEAD_VENDOR_ID`, `MIPS_VENDOR_ID`, `TENSTORRENT_VENDOR_ID`, and specific Veyron V1 IDs (`MARCHID`, `MIMPID`, `MVENDORID`).
- **Dependencies:** Header-only constants; used by CPU model setup/CSR identity exposure paths.
- **Integration role:** Keeps vendor-identification values canonical and reusable across model definitions.
- **Risks/hotspots:** Stale/incorrect IDs can break guest software feature detection or platform matching.
- **Study notes:** Cross-check against upstream/vendor specs when adding new cores.

### `sources/virtualization-containers/qemu/target/riscv/crypto_helper.c`

- **Purpose:** Implements helper functions for RISC-V crypto ISA instructions (AES32/AES64 and SM4 ops) used by translated execution.
- **Important symbols/configuration:** `HELPER(aes32*)`, `HELPER(aes64*)`, `HELPER(sm4ed)`, `HELPER(sm4ks)`; shared `aes32_operation`; sign-extension macro `sext32_xlen`; round constants for `aes64ks1i`; endian-aware state packing via `HOST_BIG_ENDIAN`.
- **Dependencies:** QEMU crypto primitives/tables (`crypto/aes.h`, `aes-round.h`, `sm4.h`), helper ABI (`exec/helper-proto.h`), bit-ops (`rol32`, `ror32`, byte selects).
- **Integration role:** Backend execution semantics for crypto instructions emitted by decoder/translator; returns architecturally-correct transformed values for register writeback.
- **Risks/hotspots:** Endianness handling in `AESState` lane placement, rotation/shift correctness, and round-constant indexing (`rnum` assumptions) are key correctness points; crypto helpers are deterministic but easy to regress with subtle bit-level mistakes.
- **Study notes:** Validate against RISC-V crypto extension pseudocode/tests; focus on `aes64ks1i` special `rnum==0xA` path and 32-bit sign-extension behavior in AES32/SM4 helpers.

