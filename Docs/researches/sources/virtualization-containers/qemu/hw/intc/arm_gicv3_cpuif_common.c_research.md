# Research: sources/virtualization-containers/qemu/hw/intc/arm_gicv3_cpuif_common.c

Source group: `group-036259-dd3ed703824d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_cpuif.c`

- **Purpose:** Implements the GICv3 CPU interface system-register model, covering both physical (`ICC_*`) and virtualized (`ICV_*`/`ICH_*`) interrupt paths, including priority/preemption logic, EOI/deactivate handling, trap routing, and cpreg registration.
- **Important symbols/config:** `gicv3_cpuif_update()`, `gicv3_cpuif_virt_update()`, `hppvi_index()`, `icc_hppi_can_preempt()`, `icv_hppi_can_preempt()`, `icc_reset()`, `gicv3_init_cpuif()`, large `ARMCPRegInfo` tables for EL1/EL2/EL3 registers.
- **Dependencies:** `gicv3_internal.h` state/layout/macros; ARM privilege/security helpers (`arm_current_el`, `arm_is_secure_*`, `arm_hcr_el2_eff`); IRQ wiring via `qemu_set_irq`; redistributor/distributor helpers (`gicv3_redist_*`, `gicv3_update`).
- **Integration role:** Central decision engine for when IRQ/FIQ/NMI lines are asserted to the virtual CPU and how guest-visible GIC registers map to internal interrupt state across security states and virtualization levels.
- **Risks:** Very high complexity and many architecture corner cases (`UNPREDICTABLE` handling choices). Recursive update path warning is explicit. Security-banked register behavior is subtle. Some conditions look typo-prone and merit audit (for example mixed VENG0/VENG1 checks, EL3 alias construction).
- **Study notes:** Trace the end-to-end flow for one interrupt (`pending -> IAR read -> APR update -> EOIR/DIR -> deactivate`) separately for ICC and ICV paths; then verify trap routing (`HCR_*`, `SCR_*`, `ICH_HCR_EL2_*`) and bank selection logic.

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_cpuif_common.c`

- **Purpose:** Tiny bridge that stores a `GICv3CPUState*` into `CPUARMState`.
- **Important symbols/config:** `gicv3_set_gicv3state()`, field `env->gicv3state`.
- **Dependencies:** `target/arm/cpu.h`, `gicv3_internal.h`.
- **Integration role:** Enables cpreg callbacks and CPU-side helpers to find per-CPU GIC state quickly.
- **Risks:** Low; only pointer wiring.
- **Study notes:** Confirm call sites during GIC realize/init to ensure every CPU gets mapped once.

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_dist.c`

- **Purpose:** Emulates GICv3 Distributor MMIO register behavior (security filtering, group/enable/pending/active/priority/config/route registers, access-size legality).
- **Important symbols/config:** `mask_group_and_nsacr()`, `gicd_read*()/write*()`, `gicv3_dist_read()/write()`, `gicv3_dist_set_irq()`.
- **Dependencies:** bitmap helpers (`gic_bmp_ptr32`, group/pending/active bitmaps), security attrs (`MemTxAttrs.secure`), global update functions (`gicv3_update`, `gicv3_full_update`), logging/tracing.
- **Integration role:** Front door for external SPI control and guest distributor register programming; enforces architectural RAZ/WI semantics without causing guest aborts.
- **Risks:** Security gating is dense; mistakes can leak secure interrupt state to NS world. Half-shuffle/unshuffle config encoding is easy to break. Reserved/WO/RO handling is intentionally permissive and must stay consistent with spec.
- **Study notes:** Review register families by pattern (bitmap set/clear/read, priority bytes, ICFGR packing, IROUTER 64-bit split access) rather than one-off offsets.

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_hvf.c`

- **Purpose:** HVF-backed GICv3 implementation that syncs QEMU state <-> Apple Hypervisor vGIC state, handles realize/reset integration, and adds migration support via opaque HVF blob.
- **Important symbols/config:** `hvf_gicv3_put()/get()`, `hvf_gicv3_put_cpu()/get_cpu()`, `hvf_gicv3_realize()`, `vmstate_gicv3_hvf`, `hvf_gic_opaque_state_save/restore`.
- **Dependencies:** HVF APIs (`hv_gic_*`), QEMU run-on-CPU callbacks, common GICv3 state (`GICv3State`, `GICv3CPUState`), migration VMState hooks.
- **Integration role:** Alternative accelerator backend for arm-gicv3 when IRQ chip lives in hypervisor; preserves guest-visible interrupt controller state across reset/migration.
- **Risks:** Backend sync correctness is fragile. The LR/APR loops and register programming patterns should be audited carefully for index/offset mistakes. Security/NMI not supported by backend and explicitly rejected at realize.
- **Study notes:** Validate save/restore symmetry (`put` vs `get`) field-by-field; verify ordering dependencies (targets/config before pending/active) and nested-virt conditional paths (`maint_irq`).

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_hvf_stub.c`

- **Purpose:** Non-HVF stub that exports a compatible `vmstate_gicv3_hvf` symbol but marks it never needed.
- **Important symbols/config:** `needed_never()`, `vmstate_gicv3_hvf`.
- **Dependencies:** VMState framework headers.
- **Integration role:** Build/link fallback for configurations without HVF support.
- **Risks:** Minimal; mostly ABI/symbol compatibility.
- **Study notes:** Ensure real HVF object and stub are mutually exclusive in build config.

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_its.c`

- **Purpose:** Software ITS emulation (command queue, translation tables, physical and virtual LPI workflows, ITS MMIO control/translation frames).
- **Important symbols/config:** table helpers (`extract_table_params`, `table_entry_addr`, `get_*te`, `update_*te`), command engine (`process_cmdq`, `process_map*`, `process_v*`, `process_inv*`, `do_process_its_cmd`), MMIO ops (`gicv3_its_read/write`, translation write path).
- **Dependencies:** DMA `AddressSpace` access, redistributor LPI/vLPI helpers (`gicv3_redist_*`), GIC revision/feature bits, trace/log subsystem.
- **Integration role:** Implements MSI-to-LPI translation and vLPI management for GICv3/v4 guests when not offloaded to kernel/hypervisor.
- **Risks:** Command error policy (`STALL` vs continue) can leave queue stalled until guest recovery. Table format/indirect-L2 handling and bounds checks are correctness-critical. Virtual command paths rely on strict feature gating.
- **Study notes:** Follow one command end-to-end (`MAPD/MAPTI/INT`, then `INV/MOVI`) and separately the virtual set (`VMAPTI/VMOVI/VMOVP`) to understand state moved between ITS tables and redistributors.

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_its_common.c`

- **Purpose:** Base ITS class shared by software and KVM ITS variants: reset baseline, VMState hooks, MMIO region assembly, default translation write behavior via class callback.
- **Important symbols/config:** `vmstate_its`, `gicv3_its_init_mmio()`, `gicv3_its_trans_write()`, `its_class_name()`.
- **Dependencies:** SysBus/MMIO framework, migration framework, MSI path, KVM detection.
- **Integration role:** Provides common device skeleton and migration plumbing; backend subclasses fill in command execution strategy and `send_msi`.
- **Risks:** Translation write path depends on subclass `send_msi`; failures are logged but can be silent to guest software behavior-wise.
- **Study notes:** Compare this class’s responsibilities against `its.c` and `its_kvm.c` to separate generic device lifecycle from backend-specific implementation.

## FILE: `sources/virtualization-containers/qemu/hw/intc/arm_gicv3_its_kvm.c`

- **Purpose:** KVM in-kernel ITS backend: device creation, MSI injection via `KVM_SIGNAL_MSI`, register save/restore, table save/restore coordination with VM state transitions.
- **Important symbols/config:** `kvm_arm_its_realize()`, `kvm_its_send_msi()`, `vm_change_state_handler()`, `kvm_arm_its_pre_save()`, `kvm_arm_its_post_load()`, `kvm_arm_its_reset_hold()`.
- **Dependencies:** KVM device ioctls/groups (`KVM_DEV_ARM_VGIC_*`), migration blocker API, common ITS base class.
- **Integration role:** Offloads ITS emulation to kernel while preserving QEMU migration/reset lifecycle semantics.
- **Risks:** Migration depends on host kernel feature availability; blocker path prevents unsafe migration. Ordering constraints in restore path are strict (`CBASER` before `CREADR`, tables restore before `CTLR` enable).
- **Study notes:** Focus on kernel capability probes and fallback behavior (full reset attr absence, migration support absence) to understand portability limits across host kernels.

