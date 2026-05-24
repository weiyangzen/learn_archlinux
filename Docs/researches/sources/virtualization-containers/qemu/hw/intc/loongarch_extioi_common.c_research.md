# Research: sources/virtualization-containers/qemu/hw/intc/loongarch_extioi_common.c

Source group: `group-036261-ee391c472aed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/intc/aspeed_intc.c`
- **Purpose:** Emulates ASPEED 2700 interrupt controllers (main INTC, INTCIO, SSP, TSP variants) with shared core logic and per-variant register maps.
- **Important symbols/config:** `AspeedINTCIRQ` tables define `(inpin,outpin,num_outpins,enable_reg,status_reg)` mapping; handlers split between single-output and multi-output paths (`aspeed_intc_set_irq_handler*`); enable/mask/pending arrays implement ISR-in-progress semantics.
- **Dependencies:** QOM/sysbus, GPIO (`qdev_init_gpio_in`, `sysbus_init_irq`), OR-gate child devices (`TYPE_OR_IRQ`), registerfield macros, tracepoints.
- **Integration role:** Bridges SoC source lines to firmware-visible status/enable registers and to outgoing IRQ pins; multiple concrete `TypeInfo` classes reuse one abstract base.
- **Risks:** `aspeed_intc_get_irq()` uses `g_assert_not_reached()` on unknown register mapping; `dc->vmsd = NULL` means no migration state; subtle mask/pending behavior can cause lost/duplicated interrupts if guest driver assumptions differ.
- **Study notes:** Read this with `aspeed_intc.h` to see state layout and `irq_table` contracts; tracepoints are key for debugging pending-vs-status transitions.

### `sources/virtualization-containers/qemu/hw/intc/aspeed_vic.c`
- **Purpose:** Emulates ASPEED “new” VIC register set, with compatibility handling for legacy offsets.
- **Important symbols/config:** `AVIC_NEW_BASE_OFFSET`, `AVIC_L_MASK`, `AVIC_H_MASK`; state fields `raw/enable/select/sense/dual_edge/event`; `aspeed_vic_set_irq()` models level vs edge and dual-edge behavior.
- **Dependencies:** SysBus MMIO, GPIO IRQ/FIQ outputs, VM migration (`vmstate_aspeed_vic`), bit helpers (`deposit64/extract64`).
- **Integration role:** Routes enabled raw interrupt bits into separate IRQ/FIQ outputs based on `select`.
- **Risks:** Software interrupt registers are logged as unimplemented; write/read-only violations are guest errors; upper register writes only accept 19 valid bits, easy source of guest confusion.
- **Study notes:** The offset remapping (`high` vs `low` 32-bit halves) is central; validate guest accesses against implemented registers before debugging IRQ logic.

### `sources/virtualization-containers/qemu/hw/intc/bcm2835_ic.c`
- **Purpose:** Emulates Raspberry Pi BCM2835 interrupt controller (GPU + ARM local IRQ inputs, IRQ/FIQ outputs).
- **Important symbols/config:** Register offsets (`IRQ_PENDING_*`, `FIQ_CONTROL`, enable/disable regs); duplicate basic-pending mapping via `irq_dups[]`; `gpu_irq_level/enable`, `arm_irq_level/enable`.
- **Dependencies:** SysBus, named GPIO inputs (`BCM2835_IC_GPU_IRQ`, `BCM2835_IC_ARM_IRQ`), VMState.
- **Integration role:** Aggregates GPU and ARM interrupt sources; provides Pi-compatible pending views and FIQ source selection.
- **Risks:** No strict access-size/endianness traps beyond 32-bit ops; invalid offsets only log errors; disable-register reads return inverted enable masks, which can surprise tooling.
- **Study notes:** Focus on `bcm2835_ic_update()` and how `FIQ_CONTROL` multiplexes ARM/GPU source space.

### `sources/virtualization-containers/qemu/hw/intc/bcm2836_control.c`
- **Purpose:** Emulates BCM2836 local interrupt control block (core routing, mailboxes, local timer interrupt path).
- **Important symbols/config:** Routing regs (`REG_GPU_ROUTE`, `REG_LOCALTIMERROUTING`), per-core controls (`timercontrol`, `mailboxcontrol`), mailbox windows, local timer control bits (`LOCALTIMER_*`).
- **Dependencies:** Per-core GPIO lines, QEMU virtual timer (`timer_init_ns`), VM migration versioned state.
- **Integration role:** Routes upstream GPU IRQ/FIQ and per-core local interrupts to each CPU’s IRQ/FIQ lines; exposes mailbox IPC registers.
- **Risks:** Timer reload value `0` is treated as guest error and stops timer; wrapper IRQ handlers are explicit workaround (“kludgy” in comment), making refactors risky.
- **Study notes:** `bcm2836_control_update()` is the routing truth table; mailbox and timer paths both converge there.

### `sources/virtualization-containers/qemu/hw/intc/exynos4210_combiner.c`
- **Purpose:** Emulates Exynos4210 interrupt combiner that OR-combines multiple source lines into grouped outputs to GIC.
- **Important symbols/config:** Group state (`src_mask`, `src_pending`), quad register decoding (`IIESR/IIECR/IISTR/IIMSR`), `icipsr` pending summary registers.
- **Dependencies:** SysBus MMIO, many GPIO inputs (`IIC_NIRQ`), per-group IRQ outputs (`IIC_NGRP`), VMState.
- **Integration role:** Intermediate aggregation layer between peripheral IRQ sources and primary GIC.
- **Risks:** Many invalid accesses call `hw_error()` (fatal); comments note potential re-raise behavior on re-enable while pending.
- **Study notes:** Understand offset-to-group math (`req_quad_base_n`, `grp_quad_base_n`) before changing register handling.

### `sources/virtualization-containers/qemu/hw/intc/exynos4210_gic.c`
- **Purpose:** Exynos wrapper around `arm_gic`, with Exynos-specific extended MMIO alias layout per CPU.
- **Important symbols/config:** `EXYNOS4210_GIC_NIRQ=160`; per-CPU/dist alias offsets (`EXYNOS4210_EXT_GIC_*`); configurable `num-cpu` property.
- **Dependencies:** Child `arm_gic` device, sysbus pass-through IRQ, MMIO alias regions.
- **Integration role:** Adapts generic ARM GIC to Exynos memory map and board wiring expectations.
- **Risks:** Realize path uses `sysbus_realize_and_unref(...,&error_fatal)` for child; failures are fatal.
- **Study notes:** This file is mostly topology/wiring glue; core interrupt behavior lives in `arm_gic` implementation.

### `sources/virtualization-containers/qemu/hw/intc/gic_internal.h`
- **Purpose:** Internal helpers/macros/constants for ARM GICv1/v2 emulation internals.
- **Important symbols/config:** Distributor state macros (`GIC_DIST_*`), control register bit masks (`GICD_CTLR_*`, `GICC_CTLR_*`), virtualization LR field helpers (`GICH_*`), inline helpers for pending/active/group semantics.
- **Dependencies:** `arm_gic.h`, `registerfields.h`, `GICState` layout.
- **Integration role:** Shared logic contract for GIC implementation files; centralizes bit-level behavior.
- **Risks:** Macro-heavy API can hide side effects; assumptions like first matching LR in `gic_get_lr_entry()` intentionally choose deterministic behavior for otherwise UNPREDICTABLE cases.
- **Study notes:** Track virtual vs physical CPU paths (`gic_is_vcpu`) carefully; many helper semantics differ in virtualization mode.

### `sources/virtualization-containers/qemu/hw/intc/gicv3_internal.h`
- **Purpose:** Internal register map, bit definitions, and function contracts for GICv3/v4 emulation (dist/redist/cpuif/ITS).
- **Important symbols/config:** Large constant set for `GICD_*`, `GICR_*`, `ICC_*`, `ICH_*`, `GITS_*`; inline helpers (`gicv3_redist_size`, `gicv3_irq_group`, `gicv3_cache_target_cpustate`); prototypes for distributor/redistributor/ITS operations.
- **Dependencies:** `arm_gicv3_common.h`, registerfields macros, GICv3 state structs.
- **Integration role:** Shared internal ABI across GICv3 source modules, including virtualization and ITS command processing.
- **Risks:** Extremely broad surface area; wrong mask/shift usage causes architectural mismatches that are hard to detect.
- **Study notes:** Treat as authoritative spec map for QEMU’s GICv3 model; when debugging, start from these field macros before reading algorithmic code.

### `sources/virtualization-containers/qemu/hw/intc/goldfish_pic.c`
- **Purpose:** Emulates Goldfish PIC with pending/enabled masks and interrupt statistics exposure.
- **Important symbols/config:** Registers `REG_STATUS/IRQ_PENDING/ENABLE/DISABLE`; per-line stats `stats_irq_count[]`; `index` property for multiple PIC instances.
- **Dependencies:** SysBus MMIO, GPIO inputs, `InterruptStatsProvider` interface, VMState.
- **Integration role:** Android/Goldfish-style interrupt aggregation and observability (stats + info dump).
- **Risks:** `REG_IRQ_DISABLE_ALL` clears both enabled and pending (state-destructive); unknown accesses are `LOG_UNIMP` only.
- **Study notes:** `goldfish_pic_update()` is minimal (`pending & enabled`); most behavior is register-side effects.

### `sources/virtualization-containers/qemu/hw/intc/grlib_irqmp.c`
- **Purpose:** Emulates GRLIB IRQMP multiprocessor interrupt controller (extended interrupts explicitly unsupported).
- **Important symbols/config:** Global regs (`LEVEL/PENDING/FORCE/CLEAR/MP_STATUS/BROADCAST`), per-CPU `mask/force/extended`; `ncpus` property.
- **Dependencies:** SysBus, per-CPU IRQ outputs, start-signal outputs, tracepoints.
- **Integration role:** Handles PIL routing, per-CPU masking/forcing, broadcast IRQ behavior, and CPU start signaling.
- **Risks:** Uses big-endian MMIO; `ncpus` bounds enforced only at realize; extended registers are stored but not functionally implemented.
- **Study notes:** `grlib_irqmp_check_irqs()` priority behavior (`level1` before `level0`) drives delivered signal level values.

### `sources/virtualization-containers/qemu/hw/intc/heathrow_pic.c`
- **Purpose:** Emulates dual-bank Heathrow PIC used by OldWorld PowerMac.
- **Important symbols/config:** Two `HeathrowPICState` banks (`events/mask/levels/level_triggered`), IRQ check formula combines edge events and level-triggered active levels.
- **Dependencies:** SysBus MMIO, GPIO inputs for `HEATHROW_NUM_IRQS`, single CPU IRQ output, VMState.
- **Integration role:** Legacy PowerMac interrupt controller feeding one CPU IRQ line.
- **Risks:** Limited register handling; unsupported offsets silently return default values; careful with bank select math from address bits.
- **Study notes:** Reset sets only `level_triggered` masks, not full runtime state; migration state includes both banks.

### `sources/virtualization-containers/qemu/hw/intc/i8259.c`
- **Purpose:** Full emulation of ISA 8259 PIC pair (master/slave) including command words, priority rotation, poll mode, and EOI flows.
- **Important symbols/config:** Core functions `pic_get_irq`, `pic_set_irq`, `pic_intack`, `pic_read_irq`; globals `isa_pic` and `slave_pic`; class type `isa-i8259`.
- **Dependencies:** `PICCommonState` from common layer, ISA bus glue, GPIO wiring, ELCR state, traces.
- **Integration role:** Classic x86 interrupt front-end, including slave cascade on IRQ2.
- **Risks:** Subtle mode combinations (`special_mask`, `special_fully_nested_mode`, `auto_eoi`) can be regression-prone; shared global state means ordering assumptions matter.
- **Study notes:** Follow ICW/OCW state machine in `pic_ioport_write()` to understand guest programming sequences.

### `sources/virtualization-containers/qemu/hw/intc/i8259_common.c`
- **Purpose:** Shared infrastructure for emulated and accelerator-backed i8259 implementations (state, VM migration, properties, stats).
- **Important symbols/config:** `pic_reset_common()`, `i8259_init_chip()`, vmstate with optional `ltim` subsection, static IRQ counters.
- **Dependencies:** ISA registration helpers, `InterruptStatsProvider`, QOM properties (`iobase`, `elcr_addr`, `master`).
- **Integration role:** Base class `TYPE_PIC_COMMON` used by concrete i8259 device; centralizes serialization and common lifecycle.
- **Risks:** Global `irq_level/irq_count` arrays are process-wide stats, not per-machine isolation.
- **Study notes:** Pre-save/post-load dispatch hooks allow subclasses to sync external state; check those when integrating KVM PIC paths.

### `sources/virtualization-containers/qemu/hw/intc/imx_avic.c`
- **Purpose:** Emulates i.MX31 AVIC (Freescale custom VIC) with IRQ/FIQ split and priority-based IRQ masking.
- **Important symbols/config:** 64-bit `pending/enabled/is_fiq`; `intmask` threshold; priority words via `prio[]`; NIVECSR/FIVECSR read side effects clear pending source.
- **Dependencies:** SysBus MMIO, GPIO IRQ inputs, IRQ/FIQ outputs, VMState.
- **Integration role:** Primary interrupt controller model for i.MX boards using AVIC.
- **Risks:** Vector registers mostly unimplemented (`LOG_UNIMP`); read of vector/status consumes interrupt (can surprise tests); default logging for bad offsets.
- **Study notes:** `imx_avic_update()` plus `imx_avic_prio()` defines whether normal IRQ line is asserted under `NIMASK`.

### `sources/virtualization-containers/qemu/hw/intc/imx_gpcv2.c`
- **Purpose:** Minimal emulation of i.MX7 GPCv2 power control register block.
- **Important symbols/config:** Backing array `regs[]`; special handling for `GPC_PU_PGC_SW_PUP_REQ` and `_PDN_REQ` auto-clearing specific PHY request bits.
- **Dependencies:** SysBus MMIO, VMState.
- **Integration role:** Provides register-level behavior needed by firmware/kernel power-domain code paths.
- **Risks:** Functional model is shallow (mostly raw register storage); behavior beyond explicitly auto-cleared bits is not modeled.
- **Study notes:** Access constraints enforce aligned 4-byte operations; unaligned guest access is intentionally unsupported.

### `sources/virtualization-containers/qemu/hw/intc/intc.c`
- **Purpose:** Registers `TYPE_INTERRUPT_STATS_PROVIDER` interface type.
- **Important symbols/config:** `InterruptStatsProviderClass` interface registration only.
- **Dependencies:** QOM type system.
- **Integration role:** Common interface used by PIC/IOAPIC/Goldfish for introspection and stats reporting.
- **Risks:** No runtime logic; risks are integration-level (implementers may provide incomplete stats).
- **Study notes:** Acts as interface anchor; inspect concrete implementations for actual data.

### `sources/virtualization-containers/qemu/hw/intc/ioapic-stub.c`
- **Purpose:** Stub implementation of `ioapic_eoi_broadcast()` for builds/configs without full IOAPIC backend.
- **Important symbols/config:** Empty function body.
- **Dependencies:** `ioapic.h` symbol contract.
- **Integration role:** Satisfies linker/ABI when IOAPIC behavior is unavailable.
- **Risks:** No-op EOI broadcast can hide behavioral gaps if mistakenly used in contexts expecting full IOAPIC semantics.
- **Study notes:** Check build configuration and symbol resolution to know whether real or stub path is active.

### `sources/virtualization-containers/qemu/hw/intc/ioapic.c`
- **Purpose:** Full userspace IOAPIC model for x86, including redirection table handling, EOI broadcast, split-irqchip/KVM route integration.
- **Important symbols/config:** `ioapic_entry_parse`, `ioapic_service`, `ioapic_set_irq`, `ioapic_eoi_broadcast`; delayed reassert timer for interrupt storms; version property (`0x11`/`0x20`).
- **Dependencies:** APIC/MSI/x86 machine address space, i8259 (for ExtINT), KVM/MSHV/split irqchip hooks, IOMMU IEC notifier.
- **Integration role:** Converts GSI pin activity into APIC/MSI deliveries according to IOREDTBL entries.
- **Risks:** Complex race-prone behavior around level-triggered `REMOTE_IRR`, coalescing, and split-irqchip paths; wrong EOI behavior can deadlock interrupts.
- **Study notes:** Distinguish register emulation path (`IOREGSEL/IOWIN`) from runtime delivery path (`ioapic_service`); both affect correctness.

### `sources/virtualization-containers/qemu/hw/intc/ioapic_common.c`
- **Purpose:** Shared base for IOAPIC implementations (userspace and accelerator-backed), with reset/vmstate/stats and realize scaffolding.
- **Important symbols/config:** Global `ioapic_no` instance counter; common VMState (`id/ioregsel/irr/ioredtbl`); interrupt statistics arrays.
- **Dependencies:** SysBus, `InterruptStatsProvider`, subclass hooks (`realize`, `pre_save`, `post_load`).
- **Integration role:** Ensures consistent serialization and board MMIO exposure across IOAPIC variants.
- **Risks:** Hard `MAX_IOAPICS` limit; global instance counter can affect multi-device initialization order.
- **Study notes:** Post-load hook is critical for KVM route refresh; see subclass in `ioapic.c`.

### `sources/virtualization-containers/qemu/hw/intc/ioapic_internal.h`
- **Purpose:** Internal constants, bit definitions, and shared state/class declarations for IOAPIC implementation files.
- **Important symbols/config:** LVT field shifts/masks, trigger/delivery mode enums, register indices, `IOAPICCommonState`/`IOAPICCommonClass`.
- **Dependencies:** QOM/sysbus/memory/notify subsystems.
- **Integration role:** Structural contract for `ioapic.c` and `ioapic_common.c`.
- **Risks:** Misuse of RO/RW bit masks (`IOAPIC_RO_BITS`, `IOAPIC_RW_BITS`) easily causes guest-visible spec violations.
- **Study notes:** Use this header as decoding reference for redirection table bitfields and register offsets.

### `sources/virtualization-containers/qemu/hw/intc/kvm_irqcount.c`
- **Purpose:** Tracks cumulative delivered IRQ count for KVM PIC-related tracing/inspection.
- **Important symbols/config:** Global `kvm_irq_delivered`; APIs `kvm_report_irq_delivered`, `kvm_reset_irq_delivered`, `kvm_get_irq_delivered`.
- **Dependencies:** Tracepoints.
- **Integration role:** Lightweight accounting utility used by KVM interrupt paths.
- **Risks:** Global mutable counter is not scoped per VM; intended as diagnostic metric.
- **Study notes:** Reset uses local volatile copy as an instrumentation workaround (documented in comment).

### `sources/virtualization-containers/qemu/hw/intc/loongarch_dintc.c`
- **Purpose:** Emulates LoongArch direct interrupt controller that injects MSI-like messages directly into vCPU message interrupt state.
- **Important symbols/config:** Message address fields (`IRQ_NUM`, `CPU_NUM`), async CPU callback `do_set_vcpu_dintc_irq()` setting `CSR_MSGIS`, `VIRT_DINTC_*` MMIO region.
- **Dependencies:** LoongArch CPU internals, hotplug handler interface, sysbus MMIO, MSI global flag (`msi_nonbroken`).
- **Integration role:** Receives memory writes and turns them into per-CPU direct interrupt assertions; supports CPU hotplug wiring.
- **Risks:** `cpu_by_arch_id()` result is used without null-check in write path; potential crash if invalid CPU id is targeted.
- **Study notes:** Realize allocates per-CPU descriptors from `possible_cpu_arch_ids`; hotplug reconnects GPIO output to `INT_DMSI`.

### `sources/virtualization-containers/qemu/hw/intc/loongarch_extioi.c`
- **Purpose:** Emulates LoongArch external interrupt controller routing, with optional virtualization extension and KVM-backed alternative.
- **Important symbols/config:** Register windows (`NODETYPE/IPMAP/ENABLE/BOUNCE/COREISR/COREMAP`), software routing caches (`sw_ipmap`, `sw_coremap`), per-CPU `sw_isr` bitmaps, virt config registers.
- **Dependencies:** ExtIOI common base, KVM hooks, sysbus IRQ/MMIO, MemTx attrs (`requester_id` for COREISR cpu context), bit operations.
- **Integration role:** Main external IRQ fan-out from device interrupt lines to CPU IP lines according to programmable mapping.
- **Risks:** Routing depends on correct arch-id ↔ cpu index mapping; writes silently ignore many invalid patterns; behavior differs significantly between KVM and TCG paths.
- **Study notes:** `extioi_update_irq()` is core; understand enable + coremap + ipmap interaction before touching migration or virtualization bits.

### `sources/virtualization-containers/qemu/hw/intc/loongarch_extioi_common.c`
- **Purpose:** Common base for LoongArch ExtIOI variants: CPU inventory, hotplug wiring, reset, vmstate, and feature property handling.
- **Important symbols/config:** `has-virtualization-extension` property, per-core state (`coreisr`), vmstate version `3`, parent pre/post save hooks.
- **Dependencies:** LoongArch CPU class (`get_arch_id`), hotplug handler, resettable phases, SysBus.
- **Integration role:** Provides lifecycle/state framework used by concrete ExtIOI implementations (TCG/KVM).
- **Risks:** Reset clears extensive routing/state arrays; any field missed in vmstate or reset can desync migration/hotplug behavior.
- **Study notes:** CPU mapping uses machine `possible_cpu_arch_ids`; sorting/lookup assumptions are in concrete layers, not here.

### `sources/virtualization-containers/qemu/hw/intc/loongarch_extioi_kvm.c`
- **Purpose:** Synchronizes ExtIOI state with kernel KVM LoongArch EIOINTC device.
- **Important symbols/config:** KVM device groups (`REGS`, `SW_STATUS`, `CTRL`), helpers `kvm_extioi_access_*`, `kvm_extioi_get/put`, `LOAD_FINISHED` control.
- **Dependencies:** `kvm_device_access`, KVM LoongArch device type constants.
- **Integration role:** Backend bridge for migration/save-restore and initialization when irqchip runs in kernel.
- **Risks:** Uses `error_abort`/`abort` on failures; runtime failures are fatal; assumes kernel interface compatibility.
- **Study notes:** `kvm_extioi_put()` no-ops when `dev_fd==0`, which protects pre-realize/reset paths.

### `sources/virtualization-containers/qemu/hw/intc/loongarch_ipi.c`
- **Purpose:** LoongArch IPI controller integration layer with CPU lookup, hotplug, reset, and optional KVM backing.
- **Important symbols/config:** Sorted/bsearch arch-id lookup (`loongarch_ipi_cmp`, `cpu_by_arch_id`), per-core registers (`status/en/set/clear/buf`), iocsr address-space accessor.
- **Dependencies:** `LoongsonIPICommonState`, hotplug handler, resettable phases, KVM hooks.
- **Integration role:** Connects IPI device outputs to CPU `IRQ_IPI` lines and coordinates state save/load with KVM path.
- **Risks:** Correctness depends on `cpu` array ordering for bsearch; stale/null CPU pointers can make access return `MEMTX_ERROR`.
- **Study notes:** Realize initializes one GPIO output per CPU; reset path also pushes state to KVM if active.

### `sources/virtualization-containers/qemu/hw/intc/loongarch_ipi_kvm.c`
- **Purpose:** KVM state transfer layer for LoongArch IPI device.
- **Important symbols/config:** Per-CPU register attrs (`CORE_STATUS_OFF`, `CORE_EN_OFF`, `CORE_SET_OFF`, `CORE_CLEAR_OFF`, buffer offsets); `kvm_ipi_get/put`.
- **Dependencies:** KVM device access API and LoongArch KVM IPI device type.
- **Integration role:** Reads/writes IPI core register state between QEMU and kernel device for migration/reset consistency.
- **Risks:** Skips cores with `cpu == NULL`; if CPU hotplug state and KVM state diverge, some core registers may be unsynchronized.
- **Study notes:** `kvm_ipi_realize()` is minimal (device creation only); most behavior lives in common IPI logic plus these sync calls.

### `sources/virtualization-containers/qemu/hw/intc/loongarch_pch_msi.c`
- **Purpose:** Emulates Loongson PCH MSI receive block, converting MSI writes into IRQ lines (or passing through to KVM).
- **Important symbols/config:** Properties `msi_irq_base` and `msi_irq_num`; MMIO write computes `irq_num = (data & 0xff) - irq_base`; `msi_nonbroken = true`.
- **Dependencies:** SysBus MMIO, KVM MSI send path, GPIO outputs for vectors.
- **Integration role:** Entry point for PCI MSI delivery into LoongArch interrupt pipeline (typically onward to ExtIOI/PIC).
- **Risks:** Uses `assert(irq_num < s->irq_num)` with no lower-bound check; malformed data can trip asserts.
- **Study notes:** In KVM mode, device does not decode vector locally and delegates to `kvm_irqchip_send_msi()`.

