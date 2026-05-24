# Research: sources/virtualization-containers/qemu/hw/intc/arm_gicv3_redist.c

Source group: `group-036260-bc00f67ab242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_kvm.c`

- **Purpose**
  - KVM-backed GICv3 device model glue: creates/configures in-kernel VGICv3 and synchronizes kernel IRQ state with QEMU state for reset/migration.
- **Important symbols/config**
  - `TYPE_KVM_ARM_GICV3`, `KVMARMGICv3Class`, `gicv3_cpuif_reginfo`.
  - Register encoding helpers: `KVM_DEV_ARM_VGIC_SYSREG(...)`, `ICC_*` sysreg IDs.
  - State sync entrypoints: `kvm_arm_gicv3_get()` (kernel -> QEMU), `kvm_arm_gicv3_put()` (QEMU -> kernel).
  - Capability/host checks in `kvm_arm_gicv3_realize()` (security extn off, no NMI, redist-region support, migration attrs).
- **Dependencies**
  - KVM device API (`kvm_device_access`, `kvm_create_device`, `kvm_device_check_attr`), ARM GICv3 common/internal headers, migration blocker/notifier APIs.
- **Integration role**
  - Hooks into `ARMGICv3CommonClass` (`pre_save`, `post_load`) and reset phases.
  - Registers dist/redist MMIO into KVM (`kvm_arm_register_device`) and optional GSI routes.
  - Flushes pending LPI tables on stop/migration-done (`KVM_DEV_ARM_VGIC_SAVE_PENDING_TABLES`).
- **Risks**
  - Heavy dependence on host kernel VGIC feature matrix; missing attrs disable migration or abort realize.
  - Uses `abort()` for some failure paths (strict fail-fast behavior).
  - Ordering-sensitive restore logic (config/targets before pending) is easy to regress.
- **Study notes**
  - Key nuance: affinity routing always enabled in KVM GICv3, so many dist register ranges for SGI/PPI are intentionally skipped (RAZ/WI handling mirrored in loops).

---

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_redist.c`

- **Purpose**
  - Emulates per-CPU GICv3 Redistributor register frame and LPI/vLPI pending/priority behavior.
- **Important symbols/config**
  - Access handlers: `gicv3_redist_read/write`, plus size-specific `gicr_read{b,l,ll}` / `gicr_write{b,l,ll}`.
  - Security filtering helpers: `mask_group()`, `gicr_read/write_ipriorityr()`, `gicr_ns_access()`.
  - LPI/vLPI core flows: `update_for_one_lpi`, `update_for_all_lpis`, `set_pending_table_bit`.
  - Residency/doorbell path: `vcpu_resident`, `gicv3_redist_process_vlpi`.
- **Dependencies**
  - `gicv3_internal.h` state machine hooks (`gicv3_redist_update`, `gicv3_cpuif_virt_irq_fiq_update`), DMA guest-memory access via `address_space_read/write`.
- **Integration role**
  - Frontline MMIO behavioral model for redistributor pages; drives pending/active/enable/prio recalculation and CPU interface signal updates.
  - Implements architectural RAZ/WI behavior by security state and by unsupported/RO register cases.
- **Risks**
  - Potential bug in `gicv3_redist_mov_vlpi()`: final call passes `irq` as `level` argument (`gicv3_redist_process_vlpi(..., doorbell, irq)`), which appears inconsistent with boolean level semantics.
  - Full-table rescans (`update_for_all_lpis`) are O(table-size); can be hot with large ID ranges.
  - Memory transaction failures mostly logged, often continuing execution.
- **Study notes**
  - Good file to trace architecture-to-emulation mapping for LPIs (pending table + config table) and secure/non-secure access filtering.

---

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_whpx.c`

- **Purpose**
  - WHPX-backed ARM GICv3 integration shim (Windows Hypervisor Platform path), modeled after KVM wiring but currently minimal.
- **Important symbols/config**
  - `WHPXARMGICv3Class`, `OBJECT_DECLARE_TYPE(..., WHPX_GICV3)`.
  - IRQ injection via `WHvRequestInterrupt` in `whpx_gicv3_set_irq()`.
  - CPU redistributor base programmed via `WHvArm64RegisterGicrBaseGpa`.
  - Migration is explicitly blocked (`s->migration_blocker`).
- **Dependencies**
  - WHPX APIs (`winhvplatform.h`, dispatch table `whp_dispatch`), QEMU ARM GIC common framework.
- **Integration role**
  - Alternative accelerator backend to KVM for ARM GICv3 bring-up on WHPX.
  - Reuses GICv3 common IRQ/MMIO init and CPU cpreg reset hook mechanism.
- **Risks**
  - Save/restore is TODO (`whpx_gicv3_get/put` mostly empty), so no live migration.
  - Limited feature support (no nested virtualization maintenance IRQ path, single redist region only).
  - IRQ bounds check uses `if (irq > s->num_irq)` (likely should be `>=`), risking off-by-one acceptance.
- **Study notes**
  - Treat as scaffold/early backend: verify parity against KVM backend before relying on advanced functionality.

---

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv5.c`

- **Purpose**
  - Main GICv5 IRS emulation: IRQ state/config management, IRS config-frame MMIO behavior, HPPI calculation/forwarding.
- **Important symbols/config**
  - Extensive `REG32/REG64` + `FIELD` definitions for IRS register map.
  - Core state APIs: `gicv5_set_priority/enabled/pending/handling/target`, `gicv5_activate/deactivate`, `gicv5_request_config`.
  - LPI IST helpers: `get_l2_iste_addr`, `get_l2_iste`, `put_l2_iste`, LPI pending cache (`GHashTable`).
  - HPPI routing: `irs_recalc_hppi`, `irs_recalc_hppi_all_cpus`, `gicv5_forward_interrupt`.
- **Dependencies**
  - `arm_gicv5_common.*`, `arm_gicv5_stream.*`, QEMU memory API for table reads/writes, migration blocker API.
- **Integration role**
  - Concrete device implementation on top of abstract/common GICv5 class.
  - Provides per-domain IRS config frame ops and SPI input line handling callback.
- **Risks**
  - `gicv5_set_enabled()` and `gicv5_set_pending()` ignore input booleans for SPI path (`spi->enabled = true`, `spi->pending = true`), likely logic defects.
  - Virtualization features declared but mostly unimplemented (IDR3/IDR4 zeroed; many virtual paths log errors).
  - Frequent full scans for HPPI recomputation may become expensive with high IRQ/LPI counts.
- **Study notes**
  - Key architectural simplification: synchronous CPUIF interaction (no asynchronous stream protocol state machine).

---

### FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv5_common.c`

- **Purpose**
  - Abstract base/device plumbing for GICv5 IRS: property validation, DMA setup, SPI array allocation, MMIO frame initialization.
- **Important symbols/config**
  - `OBJECT_DEFINE_ABSTRACT_TYPE(GICv5Common, ...)`.
  - Public helper: `gicv5_common_init_irqs_and_mmio(...)`.
  - Validation-heavy `gicv5_common_realize()` (CPU count, IAFFID mapping, SPI ranges/base, sysmem link).
  - Reset behavior in `gicv5_common_reset_hold()` initializes per-domain regs and SPI defaults.
- **Dependencies**
  - QOM/sysbus, qdev array/link properties, ARM CPU capability hook `gicv5_set_gicv5state()`.
- **Integration role**
  - Shared foundation for concrete GICv5 implementations; ensures consistent MMIO slot ordering even for unimplemented domains (`bad_frame_ops` decode error behavior).
- **Risks**
  - Misconfigured board properties fail realize hard; many constraints are strict and interdependent.
  - Domain implementation mask affects runtime behavior; incorrect mask can create silent “bad frame” decode paths.
- **Study notes**
  - Good entry point for understanding required board wiring (`cpus`, `cpu-iaffids`, `sysmem`, SPI ranges).

---

### FILE: `sources/virtualization-containers/qemu/hw/intc/armv7m_nvic.c`

- **Purpose**
  - Full Cortex-M NVIC + related system control register emulation (exception priority, pending/active state, security banking, MMIO interface, migration state).
- **Important symbols/config**
  - Core scheduling state: `vectpending`, `vectpending_prio`, `exception_prio`.
  - Priority/pending engine: `nvic_recompute_state{,_secure}`, `nvic_exec_prio`, `nvic_irq_update`.
  - Exception transitions: `armv7m_nvic_set_pending*`, `armv7m_nvic_acknowledge_irq`, `armv7m_nvic_complete_irq`.
  - MMIO handlers: `nvic_sysreg_read/write`, plus large register decode in `nvic_readl/nvic_writel`.
  - Migration: `vmstate_nvic`, `vmstate_nvic_security`.
- **Dependencies**
  - ARM CPU model/state (`CPUARMState`, feature bits), QEMU IRQ/timer/sysbus infra, TCG hflags rebuild path.
- **Integration role**
  - Central interrupt controller for M-profile machine models; mediates external IRQ lines, SysTick/NMI inputs, privilege/security access rules, and CPU exception delivery.
- **Risks**
  - Very stateful and feature-conditional logic; easy to introduce regressions in security-banked vs non-banked exception paths.
  - Possible defect in `nvic_writel` at `0xde8` (SFAR write): assigns to `sfsr` instead of `sfar`.
  - Behavioral approximations called out in comments (eg lockup handling via `cpu_abort`, deep sleep/cache maintenance as NOP/RAZ-WI).
- **Study notes**
  - The file’s internal comments are high value: they encode architectural tie-break rules and escalation semantics; use them as the primary map when debugging exception-ordering bugs.

