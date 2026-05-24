# Research: sources/virtualization-containers/qemu/hw/dma/xilinx_axidma.c

Source group: `group-036240-9efaa3df8c2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/dma/Kconfig`
- **Purpose:** Declares DMA-related QEMU config symbols used to include/exclude DMA device models at build time.
- **Key symbols/config:** `RC4030`, `PL080`, `PL330`, `I82374`, `I8257`, `ZYNQ_DEVCFG`, `XLNX_ZDMA`, `STP2000`, `SIFIVE_PDMA`, `XLNX_CSU_DMA`; `I82374` selects `I8257`; `ZYNQ_DEVCFG` and `XLNX_CSU_DMA` select `REGISTER`.
- **Dependencies/integration:** Consumed by Meson (`hw/dma/meson.build`) via `CONFIG_*` guards.
- **Risks:** Hidden `bool` symbols can be silently omitted unless selected by machine/SoC configs; linkage between `I82374` and `I8257` is important for ISA DMA availability.
- **Study notes:** Track which machine Kconfig paths select these symbols to understand runtime device availability.

## `sources/virtualization-containers/qemu/hw/dma/bcm2835_dma.c`
- **Purpose:** Raspberry Pi BCM2835 DMA controller model (16 channels with split MMIO mapping for channel 15).
- **Key symbols/config:** `BCM2708_DMA_*` register/bit definitions; `bcm2835_dma_update()` executes control blocks; global regs at `INT_STATUS`/`ENABLE`; migration via `vmstate_bcm2835_dma*`.
- **Dependencies:** Uses QEMU physical memory helpers (`ldl_le_phys`, `stl_le_phys`), `AddressSpace` link `"dma-mr"`, sysbus IRQ/MMIO.
- **Integration role:** Machine links DMA to a memory region; guest programs CB chains; model raises per-channel IRQs and global status.
- **Risks:** Simplified behavior (abort no-op, immediate run-to-completion, limited DREQ/width semantics) can diverge from hardware timing/flow-control behavior.
- **Study notes:** Start with `bcm2835_dma_write(CS)` active-bit transition and follow into `bcm2835_dma_update()` loop/CB chaining.

## `sources/virtualization-containers/qemu/hw/dma/i82374.c`
- **Purpose:** Intel 82374 “enhanced DMA” ISA device wrapper around legacy i8257 DMA.
- **Key symbols/config:** `TYPE_I82374`; IO port map `i82374_portio_list`; `i82374_realize()` initializes i8257 via `i8257_dma_init(..., true)`.
- **Dependencies:** ISA bus DMA API (`isa_bus_get_dma`), i8257 backend, port I/O framework, VMState for `commands[]`.
- **Integration role:** Ensures a single DMA controller stack is attached on ISA bus and exposes extra 82374-ish ports.
- **Risks:** Most 82374-specific handlers are stubs/logging (`BADF`), so behavior is intentionally incomplete.
- **Study notes:** Treat this file as a bus glue layer; functional DMA logic lives in `i8257.c`.

## `sources/virtualization-containers/qemu/hw/dma/i8257.c`
- **Purpose:** Core emulation of Intel 8257-compatible ISA DMA controllers (two cascaded controllers via `i8257_dma_init`).
- **Key symbols/config:** Channel/page registers, controller commands/masks/modes, `i8257_dma_run()`, `IsaDmaClass` ops (`read_memory`, `write_memory`, DREQ hold/release, channel registration).
- **Dependencies:** ISA framework, CPU physical memory access, BH scheduling (`qemu_bh_*`), migration state.
- **Integration role:** Provides DMA engine used by ISA peripherals; exports `isa_bus_dma(...)` hookup of low/high channels.
- **Risks:** Several command bits unsupported (`LOG_UNIMP`), tricky flip-flop/address semantics, partial reverse-mode handling, and deferred BH scheduling can affect timing-sensitive guests.
- **Study notes:** Read in order: register access paths -> `i8257_dma_run` arbitration -> memory transfer functions.

## `sources/virtualization-containers/qemu/hw/dma/meson.build`
- **Purpose:** Build wiring for DMA source files.
- **Key symbols/config:** `system_ss.add(when: 'CONFIG_*', if_true: files(...))`; `CONFIG_RASPI -> bcm2835_dma.c`, `CONFIG_OMAP -> omap_dma.c,soc_dma.c`, etc.
- **Dependencies:** Mirrors Kconfig symbols and SoC/machine feature configs.
- **Integration role:** Final gate deciding which DMA models compile into a target build.
- **Risks:** Missing/incorrect `CONFIG_*` mapping yields absent devices at runtime despite source presence.
- **Study notes:** Cross-check with `Kconfig` when debugging “unknown device type” or missing DMA behavior.

## `sources/virtualization-containers/qemu/hw/dma/omap_dma.c`
- **Purpose:** OMAP DMA “gigacell” controller model with channel/LCD paths and OMAP 3.1 vs 3.2 mapping modes.
- **Key symbols/config:** Large `omap_dma_channel_s` state, `omap_dma_transfer_setup()`, `omap_dma_transfer_generic()`, mapping toggles via `DMA_GSCR`, LCD register handlers for 3.1/3.2.
- **Dependencies:** OMAP MPU/clock abstractions, `soc_dma` framework, CPU physical memory helpers, IRQ lines.
- **Integration role:** Converts MMIO programming into `soc_dma` channel requests/transfers; drives OMAP peripheral sync/interrupt model.
- **Risks:** Multiple TODOs/approximations, conditional behavior by model/mapping mode, and complex sync/packet/frame logic make regressions likely.
- **Study notes:** Focus first on channel lifecycle: load -> enable/activate -> transfer setup -> interrupt/status transitions.

## `sources/virtualization-containers/qemu/hw/dma/pl080.c`
- **Purpose:** Arm PrimeCell PL080/PL081 DMA model (PL081 as 2-channel variant).
- **Key symbols/config:** `PL080_CCONF_*`, `PL080_CCTRL_*`; `pl080_run()` transfer loop; linked-list item (LLI) chaining; ID registers (`pl080_id`/`pl081_id`).
- **Dependencies:** SysBus MMIO/IRQ, downstream `MemoryRegion` link for DMA accesses, VMState migration.
- **Integration role:** Generic ARM DMA engine used by SoC boards expecting PL080/PL081 programming model.
- **Risks:** Explicitly unimplemented areas (peripheral flow control, soft DMA, big-endian mode), and VMState field duplication (`tc_int` repeated) are red flags for fidelity/migration correctness.
- **Study notes:** Validate guest usage against implemented flow modes (0–3) and width constraints before blaming peripherals.

## `sources/virtualization-containers/qemu/hw/dma/pl330.c`
- **Purpose:** ARM PL330 DMA controller with instruction interpreter, per-channel state machines, MFIFO, read/write queues, and debug-instruction path.
- **Key symbols/config:** Fault flags (`PL330_FAULT_*`), channel states, instruction tables (`insn_desc`, `debug_insn_desc`), queue/fifo helpers, `pl330_exec()` engine.
- **Dependencies:** SysBus/IRQ/timer, DMA API (`dma_memory_read/write`), trace events, configurable properties (`num_chnls`, `num_events`, widths/queue depths, security bits).
- **Integration role:** Emulates microcoded DMA programs; acts as a programmable DMA processor for ARM SoCs.
- **Risks:** High complexity, deadlock/watchdog fault behavior, security checks (`INS`/`PNS`) and queue sequencing can produce subtle guest-visible failures.
- **Study notes:** Trace-driven debugging is valuable here; follow one instruction stream end-to-end with `trace_pl330_*`.

## `sources/virtualization-containers/qemu/hw/dma/rc4030.c`
- **Purpose:** MIPS JAZZ RC4030 chipset subset: DMA channels, DMA IOMMU translation, timer, and Jazz local-bus interrupt logic.
- **Key symbols/config:** DMA regs/flags (`DMA_FLAG_*`), `rc4030_dma_translate()` page-table walk, `rc4030_do_dma()`, MMIO blocks (`chipset` and `jazzio`), periodic timer.
- **Dependencies:** SysBus, IOMMU memory region API, address-space accesses, timers, IRQs.
- **Integration role:** Platform chipset glue for JAZZ machines, providing DMA address translation and interrupt/timer behavior.
- **Risks:** Contains hardware-specific hacks and permissive behavior; translation validity is minimal (page-table read success => RW), so error modeling is limited.
- **Study notes:** Map guest-visible DMA behavior through `dma_regs[n][ENABLE/COUNT/ADDRESS]` plus translation table base/limit.

## `sources/virtualization-containers/qemu/hw/dma/sifive_pdma.c`
- **Purpose:** SiFive Platform DMA model (multi-channel memory-copy engine with 32/64-bit register access).
- **Key symbols/config:** `DMA_CONTROL`, `DMA_NEXT_*`, `DMA_EXEC_*`, interrupt enable/status bits, `CONFIG_REPEAT`, transfer size fields (`WRSZ/RDSZ`).
- **Dependencies:** SysBus MMIO/IRQ, CPU physical memory access, device header constants (`SIFIVE_PDMA_CHANS/IRQS`).
- **Integration role:** Simple programmed DMA for FU540/FU740-class systems.
- **Risks:** Synchronous run model (no timing), rejects mismatched read/write sizes, and sets channel state to IDLE during IRQ update, which may hide intermediate states.
- **Study notes:** Control-claim/run semantics are central; channel must be claimed before `RUN` produces work.

## `sources/virtualization-containers/qemu/hw/dma/soc_dma.c`
- **Purpose:** Generic on-chip DMA framework used by SoC-specific controllers (notably OMAP here).
- **Key symbols/config:** `soc_dma_s`/`soc_dma_ch_s` execution scheduling, memory/fifo transfer specializations, virtual-port memmap and lookup, request enable mask/frequency sharing.
- **Dependencies:** QEMU timers, memory mapping registration APIs (`soc_dma_port_add_*`), caller-provided setup/transfer callbacks.
- **Integration role:** Provides reusable scheduling and transfer plumbing while SoC frontends implement policy/register models.
- **Risks:** Collision checks call `exit(-1)` (hard fail), global fifo scratch buffer, and simplistic frequency model ignore priorities.
- **Study notes:** Understand `soc_dma_ch_update()` path selection to see when fast-path memcpy/fifo handlers apply.

## `sources/virtualization-containers/qemu/hw/dma/sparc32_dma.c`
- **Purpose:** SPARC32 STP2000/NCR DMA block modeling for ESP SCSI DMA and LANCE Ethernet DMA wrappers.
- **Key symbols/config:** CSR bits (`DMA_INTR`, `DMA_INTREN`, `DMA_EN`, etc.), `espdma_memory_*`, `ledma_memory_*`, abstract/base and concrete child device types.
- **Dependencies:** Sun4m IOMMU (`iommu_as`), SysBus child-device composition, GPIO lines for reset/DMA-enable signaling, VMState.
- **Integration role:** Aggregates espdma+ledma under one DMA container and wires them to their peripherals/IRQs.
- **Risks:** Hardware quirks and aliasing workarounds (Solaris ledma alias) indicate compatibility-sensitive behavior; endian/bus-swap handling is easy to regress.
- **Study notes:** Device graph/wiring in `sparc32_dma_realize()` is as important as register logic.

## `sources/virtualization-containers/qemu/hw/dma/trace-events`
- **Purpose:** Tracepoint definitions for DMA subsystem files in this directory.
- **Key symbols/config:** Events for `rc4030`, `sparc32_dma`, `i8257`, `pl330`, and `xilinx_axidma_loading_desc_fail`.
- **Dependencies:** Generated trace backend (`trace/trace-hw_dma.h`) and callsites in C files.
- **Integration role:** Runtime observability for transfer flow, IRQ edges, faults, and descriptor issues.
- **Risks:** Coverage is uneven across models; some complex paths rely on logs instead of tracepoints.
- **Study notes:** Enable PL330 traces for instruction-level debugging; use rc4030/sparc traces for MMIO+IRQ sequencing.

## `sources/virtualization-containers/qemu/hw/dma/trace.h`
- **Purpose:** Local trace include shim.
- **Key symbols/config:** Includes generated header `trace/trace-hw_dma.h`.
- **Dependencies:** QEMU trace generation pipeline from `trace-events`.
- **Integration role:** Standardizes trace macro availability across DMA source files.
- **Risks:** Minimal; breakage usually indicates trace generation/build issues.
- **Study notes:** If trace macros fail, verify trace-events parsing and build config.

## `sources/virtualization-containers/qemu/hw/dma/xilinx_axidma.c`
- **Purpose:** Xilinx AXI-DMA model with two streams (MM2S and S2MM), descriptor rings, stream-sink interfaces, and IRQ/timer threshold logic.
- **Key symbols/config:** Registers `DMACR/DMASR/CURDESC/TAILDESC`; descriptor format `SDesc`; stream processing functions `stream_process_mem2s` and `stream_process_s2mem`.
- **Dependencies:** SysBus, AddressSpace, ptimer, stream framework (`TYPE_STREAM_SINK`), optional linked DMA memory region.
- **Integration role:** Bridges memory and AXI-stream endpoints; can emit/consume data and control sideband payloads.
- **Risks:** Descriptor error handling halts channels; synchronous loop processing may differ from hardware pacing; reset/tail-pointer semantics are subtle.
- **Study notes:** Distinguish channel 0 (MM2S transmit) vs channel 1 (S2MM receive) paths and their IRQ masks.

## `sources/virtualization-containers/qemu/hw/dma/xlnx-zdma.c`
- **Purpose:** ZynqMP generic DMA (ZDMA) model with register-framework-backed MMIO, descriptor fetch/advance, and source/destination accounting IRQs.
- **Key symbols/config:** Extensive `REG32/FIELD` map; state machine (`DISABLED/ENABLED/PAUSED` via `ZDMA_CH_STATUS.STATE`), descriptor types (`LINEAR/LINKED`), modes (`RW/RO/WO`), commands (`HALT/STOP`).
- **Dependencies:** QEMU register API (`RegisterInfo`, `register_read/write`), AddressSpace for descriptor/data transactions, VMState migration, SysBus IRQ.
- **Integration role:** DMA engine for Xilinx SoCs with programmable descriptor-driven copies and interrupt masking (`ISR/IMR/IEN/IDS`).
- **Risks:** Model constrains some hardware combinations (e.g., non-simple mode burst/mode expectations), alignment errors force device error state, and behavior depends heavily on control bit interactions (`CONT`, `CONT_ADDR`, `CTRL2.EN`).
- **Study notes:** Follow the run path: enable -> descriptor pointer init -> `zdma_load_src_descriptor` -> `zdma_process_descr` -> state/IRQ updates.

