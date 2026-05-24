# Research: sources/virtualization-containers/qemu/hw/intc/loongarch_pic_common.c

Source group: `group-036262-5a3d0d82e49f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/intc/loongarch_pch_pic.c`
- **Purpose:** Concrete LoongArch PCH PIC device model (Loongson 7A1000) for IRQ routing/masking/trigger semantics, with split behavior for pure QEMU vs KVM in-kernel irqchip.
- **Important symbols/config:** `pch_pic_update_irq()`, `pch_pic_irq_handler()`, MMIO ops (`loongarch_pch_pic_ops`), register handlers for `PCH_PIC_INT_*`, `PCH_PIC_HTMSI_VEC*`, `PCH_PIC_ROUTE_ENTRY*`, and class hooks (`realize`, reset hold, migration pre/post).
- **Dependencies:** QOM/device core, GPIO IRQ APIs, KVM APIs (`kvm_irqchip_in_kernel`, `kvm_set_irq`, `kvm_pic_get/put/realize`), endian helpers (`ldq_le_p/stq_le_p`), tracepoints.
- **Integration role:** Child of `TYPE_LOONGARCH_PIC_COMMON`; exports GPIO inputs/outputs, provides MMIO only in non-KVM mode, delegates state sync to KVM in migration/reset paths.
- **Risks:** Edge/level logic is subtle (`intirr`, `intisr`, `last_intirr` coupling); only first set bit (`ctz64`) is serviced per update call; bad/unexpected guest accesses logged but mostly tolerated; duplicate `break;` in size=2 write case suggests minor code hygiene issue.
- **Study notes:** Track register-side effects on `int_mask` and `INT_CLEAR`; validate `htmsi_vector` indexing and parent IRQ fan-out; compare behavior with kernel device path for migration parity.

## FILE: `sources/virtualization-containers/qemu/hw/intc/loongarch_pic_common.c`
- **Purpose:** Abstract common base for LoongArch PCH PIC variants, defining reset defaults, property validation, and migration schema.
- **Important symbols/config:** `pch_pic_irq_num` property, `loongarch_pic_common_reset_hold()`, `vmstate_loongarch_pic_common`, class virtuals `pre_save/post_load` forwarding.
- **Dependencies:** QOM/class inheritance, VMState migration framework, error APIs.
- **Integration role:** Parent class (`TYPE_LOONGARCH_PIC_COMMON`) used by concrete PICs (e.g., `loongarch_pch_pic.c`) to share state layout and lifecycle behavior.
- **Risks:** Reset initializes route/vector arrays to fixed defaults; correctness depends on guest firmware reprogramming; `irq_num` must remain within `VIRT_PCH_PIC_IRQ_NUM` or realize fails.
- **Study notes:** Treat this as authoritative persisted state contract for live migration compatibility.

## FILE: `sources/virtualization-containers/qemu/hw/intc/loongarch_pic_kvm.c`
- **Purpose:** KVM backend glue for LoongArch PCH PIC register/state synchronization and device creation.
- **Important symbols/config:** `kvm_pch_pic_access_reg()`, `kvm_pic_get()/kvm_pic_put()`, `kvm_pic_realize()`, KVM groups `KVM_DEV_LOONGARCH_PCH_PIC_GRP_*`.
- **Dependencies:** KVM device-control ioctls via QEMU wrappers, LoongArch virt constants (`VIRT_PCH_REG_BASE`).
- **Integration role:** Called by PIC model when `kvm_irqchip_in_kernel()` is true; owns kernel fd and register mirror for migration/reset consistency.
- **Risks:** Uses `fd == 0` sentinel (unusual; valid fds are normally nonnegative); loops iterate bytewise over range constants, so correctness depends on register address definitions being byte-granular.
- **Study notes:** Verify kernel uAPI expectations for range endpoints (`*_END`) and per-byte register access semantics.

## FILE: `sources/virtualization-containers/qemu/hw/intc/loongson_ipi.c`
- **Purpose:** Concrete Loongson IPI device instantiation layer (CPU-local MMIO windows and GPIO outputs), built atop common IPI logic.
- **Important symbols/config:** `get_iocsr_as()`, `loongson_cpu_by_arch_id()`, `loongson_ipi_core_ops`, `num-cpu` property, realize/unrealize flow.
- **Dependencies:** MIPS CPU env (`target/mips/cpu.h`), common IPI class interfaces, sysbus/MMIO APIs.
- **Integration role:** Supplies platform-specific hooks (`get_iocsr_as`, CPU arch-id lookup) to `loongson_ipi_common` and creates per-CPU 0x48 MMIO slices.
- **Risks:** Memory ownership split (`cpu` array in common unrealize, `ipi_mmio_mem` here) requires lifecycle discipline; invalid `num-cpu` rejected at realize.
- **Study notes:** Pair this with `loongson_ipi_common.c` to follow full command path from MMIO write to target CPU state mutation.

## FILE: `sources/virtualization-containers/qemu/hw/intc/loongson_ipi_common.c`
- **Purpose:** Core Loongson IPI protocol implementation: per-core status/en/set/clear/buffer regs, IOCSR send paths, mailbox/any-send semantics, migration.
- **Important symbols/config:** `loongson_ipi_core_readl/writel`, `IOCSR_IPI_SEND`, `mail_send()`, `any_send()`, `send_ipi_data()`, `disable_reentrancy_guard` on IOCSR region.
- **Dependencies:** IRQ APIs, address-space loads/stores, class virtual hooks (`cpu_by_arch_id`, `get_iocsr_as`), trace and VMState.
- **Integration role:** Abstract base (`TYPE_LOONGSON_IPI_COMMON`) reused by architecture-specific frontends; provides common MMIO and save/restore behavior.
- **Risks:** Re-entrant IO intentionally enabled for ipi_send flow (easy to regress); requester-id bounds checks are critical; bitfield packing in 64-bit send commands is protocol-sensitive.
- **Study notes:** Understand distinction between core-local register writes and IOCSR-mediated cross-core writes; migration version is `2` for both core/common structures.

## FILE: `sources/virtualization-containers/qemu/hw/intc/loongson_liointc.c`
- **Purpose:** Loongson Local I/O interrupt controller (32 inputs) with mapper-driven fan-out to `(core,IP)` parent outputs.
- **Important symbols/config:** `NUM_IRQS=32`, `NUM_CORES=4`, `NUM_IPS=4`, `mapper[]`, `update_irq()`, per-core ISR window at `R_START..R_END`.
- **Dependencies:** SysBus/MMIO, GPIO in/out, logging.
- **Integration role:** Bridges external interrupt pins to up to 16 parent lines via configurable mapping bits (core mask in bits 0-3, IP mask in bits 4-7).
- **Risks:** Parent state toggling uses inversion (`!parent_state`) when condition changes; works as edge-flip but merits scrutiny; writes to per-core ISR region appear writable though semantically status-like.
- **Study notes:** Focus on mapper encoding and combined condition `per_core_isr[core] && per_ip_isr[ip]` that gates each parent line.

## FILE: `sources/virtualization-containers/qemu/hw/intc/m68k_irqc.c`
- **Purpose:** Simple 680x0 IRQ controller aggregating 7 interrupt levels and driving CPU IRQ level/autovector.
- **Important symbols/config:** `ipr` bitmap, `m68k_set_irq()`, NMI handler (`m68k_nmi` maps to level 7), interrupt statistics provider interface.
- **Dependencies:** M68K CPU APIs (`m68k_set_irq_level`), NMI framework, migration VMState, qdev link property (`m68k-cpu`).
- **Integration role:** SysBus device with GPIO inputs; provides runtime IRQ stats and monitor-print info.
- **Risks:** Assumes linked CPU object is valid; no explicit NULL guard before `M68K_CPU(s->cpu)` in IRQ path.
- **Study notes:** Useful reference for minimal priority scan pattern and stats-provider integration.

## FILE: `sources/virtualization-containers/qemu/hw/intc/meson.build`
- **Purpose:** Build wiring for interrupt-controller sources across generic, target-specific, and accelerator-specific (`KVM/WHPX/HVF`) variants.
- **Important symbols/config:** `system_ss`, `specific_ss`, `arm_common_ss`, condition flags (`CONFIG_LOONGARCH_PCH_PIC`, `CONFIG_LOONGSON_IPI*`, `CONFIG_M68K_IRQC`, etc.).
- **Dependencies:** Meson config keys from target/device Kconfig pipeline.
- **Integration role:** Determines which controller implementations are compiled/linked per machine/target configuration.
- **Risks:** Mis-set config flags silently exclude needed files; multi-condition gates (e.g., `['CONFIG_KVM','CONFIG_LOONGARCH_PCH_PIC']`) can create backend/frontend mismatch.
- **Study notes:** For feature triage, first confirm the relevant `CONFIG_*` path here before debugging runtime behavior.

## FILE: `sources/virtualization-containers/qemu/hw/intc/mips_gic.c`
- **Purpose:** MIPS GIC model covering shared IRQ routing/masking/mapping, per-VP local/other registers, and GIC timer integration.
- **Important symbols/config:** `gic_read()/gic_write()`, `gic_read_vp()/gic_write_vp()`, `mips_gic_set_vp_irq()`, wedge register handling, `OFFSET_CHECK` guard pattern.
- **Dependencies:** MIPS GIC timer subsystem (`mips_gictimer_*`), CPU env IRQ outputs, qdev GPIO inputs, reset registration.
- **Integration role:** Central interrupt distributor for MIPS multiprocessor guests with programmable source->VP/pin mapping and local compare interrupt support.
- **Risks:** Heavy reliance on `current_cpu` for VP-local accesses; malformed map-vp values are only partially validated (`ctz64(data)` behavior when `data==0` should be watched); many register regions log-and-continue on unknown access.
- **Study notes:** Follow lifecycle: realize allocates VP/IRQ arrays and timer, reset seeds maps/masks, runtime updates pin-level OR trees per VP.

## FILE: `sources/virtualization-containers/qemu/hw/intc/omap_intc.c`
- **Purpose:** TI OMAP interrupt controller with banked IRQ state, IRQ/FIQ split, dynamic priority arbitration, and software interrupt support.
- **Important symbols/config:** bank struct fields (`irqs`, `mask`, `fiq`, `sens_edge`, `priority[]`), `omap_inth_sir_update()`, `CONTROL_REG` new-IRQ-ack flow via `new_agr[]`.
- **Dependencies:** OMAP helper macros (`OMAP_BAD_REG`, etc.), sysbus/MMIO, GPIO in/out, clock pointer wiring (`iclk`, `fclk`).
- **Integration role:** Delivers two parent lines (IRQ/FIQ) and per-line ILR programmability; supports multiple banks (array size 3, `nbanks` runtime).
- **Risks:** Device is not user-creatable due to raw pointer clock property; edge vs level clearing rules are nuanced and can desync if guest uses atypical sequences.
- **Study notes:** Key behavior is arbitration by smallest dynamic priority value; default priority tie-break favors higher IRQ numbers.

## FILE: `sources/virtualization-containers/qemu/hw/intc/ompic.c`
- **Purpose:** OpenRISC SMP on-chip message PIC (OMPIC) for CPU-to-CPU interrupt generation/acknowledgement.
- **Important symbols/config:** control bits `OMPIC_CTRL_IRQ_GEN/ACK`, status composition `OMPIC_STATUS_*`, per-CPU `status/control`, big-endian MMIO.
- **Dependencies:** SysBus, qdev properties (`num-cpus`), migration VMState.
- **Integration role:** Exposes per-CPU register slots; write to source CPU control can raise target CPU IRQ and populate target status metadata.
- **Risks:** Fixed storage `OMPIC_MAX_CPUS=4`; address-decoding macros use mask `0x4f` (unusual), so correctness depends on constrained address map usage.
- **Study notes:** Simple model: only control is writable; status is effectively write-produced/read-consumed and IRQ cleared on ACK.

## FILE: `sources/virtualization-containers/qemu/hw/intc/openpic.c`
- **Purpose:** Full software OpenPIC/MPIC emulation (Freescale and KeyLargo variants) including source routing, priorities, timers, MSI, IPIs, and CPU interfaces.
- **Important symbols/config:** IRQ pipeline (`openpic_update_irq`, `IRQQueue`, `IRQ_local_pipe`), register helpers (`write_IRQreg_*`), model init paths (`fsl_common_init`, `openpic_realize`), extensive VMState with post-load reconstitution.
- **Dependencies:** PPC/OpenPIC headers, MSI framework, timers, bitmap/bitops, sysbus/qdev, migration.
- **Integration role:** Main non-KVM PIC backend for PPC platforms; exports multiple output lines per CPU (`INT/CINT/MCK/RESET`) and rich MMIO subregions.
- **Risks:** Complex priority/servicing state machine is regression-prone; model-specific semantics (critical interrupts, masking differences by MPIC version) require careful preservation; many partial/unimplemented areas (summary regs, some modes).
- **Study notes:** Read in layers: source state machine, CPU ack/eoi path, timer/MSI side paths, then model-specific realize/reset defaults.

## FILE: `sources/virtualization-containers/qemu/hw/intc/openpic_kvm.c`
- **Purpose:** KVM-backed OpenPIC device frontend using kernel MPIC device attributes and MMIO trapping.
- **Important symbols/config:** `kvm_openpic_setup()`, `kvm_openpic_mem_ops`, memory listener (`region_add/del`) for base-address programming, VMFD change notifier re-creation path.
- **Dependencies:** KVM device control API (`KVM_CREATE_DEVICE`, `KVM_{GET,SET}_DEVICE_ATTR`), IRQ routing APIs, PPC MPIC capability (`KVM_CAP_IRQ_MPIC`).
- **Integration role:** Alternative to software `openpic.c` when kernel irqchip is used; sets global KVM IRQ routing/flags and connects vCPUs.
- **Risks:** Mapping can only be set once per lifecycle path (secondary maps ignored); errors during notifier rebind can leave partial reconfiguration; relies on kernel extension availability.
- **Study notes:** Critical to understand interaction between memory listener mapping and `kvm_vcpu_enable_cap` during vmfd churn (migration/restart contexts).

## FILE: `sources/virtualization-containers/qemu/hw/intc/pl190.c`
- **Purpose:** ARM PrimeCell PL190 VIC emulation with vectored IRQ priorities and separate IRQ/FIQ outputs.
- **Important symbols/config:** `pl190_update_vectors()`, `prio_mask[]`, `priority`/`prev_prio[]` stack-like ISR nesting, vector registers (`vect_addr`, `vect_control`), soft interrupt registers.
- **Dependencies:** SysBus/MMIO, GPIO, VMState migration.
- **Integration role:** Classic ARM VIC component for older ARM boards; computes active IRQ/FIQ and supports vectored ISR entry/exit protocol via `VECTADDR` reads/writes.
- **Risks:** Priority transitions depend on guest correctly writing `VECTADDR` on EOI; protection/test modes largely unimplemented.
- **Study notes:** Good reference for hardware-like vectored interrupt nesting behavior in a compact model.

## FILE: `sources/virtualization-containers/qemu/hw/intc/pnv_xive.c`
- **Purpose:** PowerNV XIVE (P9) interrupt controller model implementing router/presenter/notifier behavior, VST table mechanics, ESB/END handling, and multi-region MMIO/XSCOM programming.
- **Important symbols/config:** VST address resolution (`pnv_xive_vst_addr_*`), routing hooks (`get_eas/get_end/get_nvt`, `end_notify`, `notify`), IC/VC/PC/TM MMIO ops, EDT-driven VC layout (`pnv_xive_edt_*`), thread-enable checks.
- **Dependencies:** PowerNV chip/core/cpu models, XIVE core types (`XiveRouter`, `XiveSource`, `XiveENDSource`, `XiveTCTX`), DMA/address-space APIs, FDT/XSCOM integration.
- **Integration role:** Central interrupt fabric for PowerNV machines; binds firmware-configured BARs/tables to runtime interrupt delivery and context management.
- **Risks:** Very configuration-sensitive: invalid/partial VST/EDT programming can break delivery paths; remote forwarding and indirect table logic are intricate; several features intentionally not modeled (LSI pages, some sync/overflow semantics), so guest expectations must match.
- **Study notes:** Study order: BAR/MMIO bring-up, VST/EDT configuration flow, source->EAS->END pipeline, then presenter/TIMA paths (direct and indirect).

