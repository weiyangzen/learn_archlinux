# Research: sources/virtualization-containers/qemu/hw/intc/xlnx-pmu-iomod-intc.c

Source group: `group-036265-796767ed9151`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/intc/xive.c`

- **Purpose:** Core POWER9-era XIVE model glue for QEMU: thread context/TIMA handling, source ESB state machine, END/EAS routing/escalation, and object/type registration (`XiveTCTX`, `XiveSource`, `XiveRouter`, `XiveENDSource`, interfaces).
- **Important symbols/configuration:**  
  `xive_tctx_accept`, `xive_tctx_pipr_set`, `xive_tctx_tm_{read,write}` drive TIMA behavior; `xive_tm_operations` vs `xive2_tm_operations` dispatch by presenter config; access-control tables `xive_tm_*_view` gate raw register visibility; ESB helpers `xive_esb_trigger/eoi`; router flow `xive_router_notify -> xive_router_end_notify`; properties like source `shift`, `flags`, `reset-pq`, `nr-irqs`.
- **Dependencies:** QEMU IRQ/GPIO, memory regions/MMIO ops, DMA (`dma_memory_*`), migration VMState, PPC CPU model, optional KVM XIVE sync hooks (`kvmppc_xive_cpu_*`), and class vfuncs from `XiveNotifier/Presenter/Router/Fabric`.
- **Integration role:** Acts as shared interrupt-dispatch substrate between guest MMIO register accesses and machine-specific backends via class callbacks (`get_end/get_nvt/get_eas/...`), including migration-safe state serialization.
- **Risks/limitations:** Multiple `TODO/XXX/UNIMP` paths (no LSI mode in NSR exception decode, limited logical-server mode support, no auto-EOI path); heavy use of `g_assert*` means malformed state may abort in debug builds; subtle privilege/page access semantics in TIMA maps are easy to regress.
- **Study notes:** Trace main flows separately: (1) TIMA CPPR/ACK/push-pull lifecycle, (2) ESB P/Q transitions, (3) END notification/backlog/escalation; keep `xive_regs.h` bitfields open while reading.

## `sources/virtualization-containers/qemu/hw/intc/xive2.c`

- **Purpose:** POWER10 XIVE2 extensions over base XIVE: VP group/crowd matching, NVG/NVC backlog counters, NVP save/restore checkout, enhanced END/EAS escalation behavior, and XIVE2 END-source MMIO.
- **Important symbols/configuration:**  
  `xive2_router_end_notify` is the central routing pipeline; `xive2_tctx_process_pending` merges local IPB and group backlog; `xive2_tctx_save_ctx/restore_ctx` implement VP S&R; backlog ops via `xive2_presenter_nvgc_backlog_op`/`xive2_presenter_nvp_backlog_op`; config-sensitive behavior from `xive2_router_get_config` flags (`XIVE2_VP_SAVE_RESTORE`, `XIVE2_GEN1_TIMA_OS`, VP priority/group options).
- **Dependencies:** Reuses base XIVE helpers/types (`xive_tctx_*`, ESB helpers, presenter match entrypoint), plus XIVE2 register layouts (`xive2_regs.h`) and router class methods (`get_nvp/get_nvgc/write_*`).
- **Integration role:** Implements gen2 semantics while still plugging into common notifier/presenter interfaces; used when presenter/router config selects gen2 behavior.
- **Risks/limitations:** Explicit unimplemented paths (`EAS resume`, hard push/pull nuances, TODO comments on exact semantics); complex group/crowd encoding and mask math is error-prone; some duplicated trace/log paths suggest maintenance risk; escalation/backlog interactions are subtle.
- **Study notes:** Start with notification lifecycle (`xive2_notify` -> `xive2_router_end_notify`), then study group backlog scan/decrement and redistribution (`xive2_redistribute`) to understand preclusion handling.

## `sources/virtualization-containers/qemu/hw/intc/xlnx-pmu-iomod-intc.c`

- **Purpose:** QEMU model of Xilinx PMU I/O module interrupt controller, with register-mapped status/mask/ack logic and GPIO input/output wiring.
- **Important symbols/configuration:**  
  Register map defined via `REG32/FIELD`; effective IRQ logic in `xlnx_pmu_io_irq_update` (`IRQ_PENDING = IRQ_STATUS & IRQ_ENABLE`); ack behavior in `xlnx_pmu_io_irq_ack_postw`; input edge/level handling in `irq_handler`; properties: `intc-intr-size`, `intc-level-edge`, `intc-positive`.
- **Dependencies:** QEMU register framework (`register_init_block32`), SysBus/MMIO, GPIO IRQ APIs, VMState migration.
- **Integration role:** Aggregates internal + external PMU-related interrupt lines into one parent IRQ for SoC integration.
- **Risks/limitations:** `realize` mutates configured polarity/trigger masks by forcing internal 16 lines (can surprise users if properties are misunderstood); PIT/GPI registers are modeled as storage/status only here (no timer engine in this file); behavior relies on correct `cfg.*` bit layout alignment.
- **Study notes:** Verify board wiring for IRQ index mapping (internal first, then external), and confirm which interrupts are level vs edge through `cfg.level_edge`.

## `sources/virtualization-containers/qemu/hw/intc/xlnx-zynqmp-ipi.c`

- **Purpose:** QEMU model of ZynqMP IPI block: trigger pulses to peers, observe inbound lines, interrupt status/masking to a local IRQ output.
- **Important symbols/configuration:**  
  `xlnx_zynqmp_ipi_set_trig` drives outbound trigger lines; `xlnx_zynqmp_ipi_handler` sets ISR on inbound IPI; mask control via `IPI_IER/IDR` pre-write callbacks modifying `IMR`; `xlnx_zynqmp_ipi_update_irq` computes pending (`ISR & ~IMR`); fixed routing tables `index_array`/`index_array_names`.
- **Dependencies:** QEMU register framework, SysBus/MMIO, named GPIO in/out banks (`IPI_INPUTS`, `OBS_INPUTS`, per-peer TRIG/OBS outputs), VMState migration.
- **Integration role:** Inter-processor signaling hub between APU/RPU/PMU/PL agents in the SoC model; converts register writes into wire pulses and inbound wires into masked IRQ signaling.
- **Risks/limitations:** Hard-coded bit mapping arrays are global mutable data (not `static const`), increasing accidental modification risk; trigger is pulse-emulated by immediate post-write clear (timing-sensitive software assumptions may differ); reserve/RO masks drop unsupported bits silently.
- **Study notes:** Track three planes separately: TRIG pulse outputs, OBS mirror outputs, and local IRQ generation from ISR/IMR.

