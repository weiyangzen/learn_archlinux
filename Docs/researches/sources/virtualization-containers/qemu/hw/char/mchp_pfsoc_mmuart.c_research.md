# Research: sources/virtualization-containers/qemu/hw/char/mchp_pfsoc_mmuart.c

Source group: `group-036227-a16acc888aec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/char/Kconfig`
- **Purpose:** Declares build-time feature switches for QEMU character/serial-related devices in `hw/char`.
- **Important symbols/configuration:** `PL011` conditionally selects `PL011_C` vs `X_PL011_RUST` based on `HAVE_RUST`; `SERIAL_*` variants (`ISA/MM/PCI/PCI_MULTI`) funnel into shared `SERIAL`; defaults enable common buses (`PARALLEL`, `SERIAL_ISA`, `VIRTIO_SERIAL`, etc.) when deps exist.
- **Dependencies:** Gated by platform/bus symbols like `ISA_BUS`, `PCI`, `VIRTIO`, `IPACK`.
- **Integration role:** Drives which device models are compiled and exposed to board/machine code.
- **Risks:** Mis-set dependencies can silently exclude expected devices; dual implementation selection (`PL011`) can change runtime behavior across toolchains.
- **Study notes:** Cross-check with `hw/char/meson.build` and target configs to confirm effective inclusion.

## `sources/virtualization-containers/qemu/hw/char/avr_usart.c`
- **Purpose:** AVR USART SysBus MMIO UART model with RX/TX IRQs and chardev frontend.
- **Important symbols/configuration:** Register handlers for `USART_DR/CSRA/CSRB/CSRC/BRRL/BRRH`; `update_char_mask()` enforces character size mask; `enabled` GPIO input (`avr_usart_pr`) hard-disables/resets.
- **Dependencies:** QEMU char frontend (`qemu_chr_fe_*`), IRQ core, QOM type registration, sysbus MMIO.
- **Integration role:** Emulates AVR console/serial peripheral behavior for guest firmware/software.
- **Risks:** 9-bit mode explicitly unsupported (forced to 8-bit); several invalid mode/parity combos only logged; TX path uses blocking `qemu_chr_fe_write_all`.
- **Study notes:** Verify header constants (`hw/char/avr_usart.h`) for bit semantics; inspect interrupt-clear behavior around `TXC/DRE/RXC` against AVR datasheet.

## `sources/virtualization-containers/qemu/hw/char/bcm2835_aux.c`
- **Purpose:** Raspberry Pi AUX block partial model focused on mini UART data path.
- **Important symbols/configuration:** Register map `AUX_*`; IRQ logic in `bcm2835_aux_update()` from `ier/iir/read_count`; fixed assumptions (UART always enabled, TX FIFO effectively always drains).
- **Dependencies:** Char frontend, VM migration state (`read_fifo`, positions, ier/iir), sysbus MMIO/IRQ.
- **Integration role:** Provides guest-visible mini UART for RPi machine models.
- **Risks:** Many registers/features are NYI (line/modem control, baud, SPI); blocking TX write; spec ambiguity for simultaneous RX/TX interrupt handled by model-specific priority.
- **Study notes:** Compare against BCM2835 AUX docs for guest compatibility edge cases (especially IIR semantics and control bits).

## `sources/virtualization-containers/qemu/hw/char/cadence_uart.c`
- **Purpose:** Full-featured Cadence/Xilinx UART model with FIFOs, interrupts, timing, clocked baud.
- **Important symbols/configuration:** Extensive register set (`R_CR..R_TTRIG`), status/interrupt bit mapping, channel modes (normal/echo/loopbacks), timeout timer (`fifo_trigger_handle`), clock input `refclk`.
- **Dependencies:** Clock framework (`qdev-clock`), timers, char frontend (async TX via `qemu_chr_fe_write` + watch), VM migration with pre/post load validation.
- **Integration role:** UART backend for Zynq-like SoCs and boards requiring realistic mode/interrupt behavior.
- **Risks:** Potential divide-by-zero mitigated by forcing speed=1; guest errors logged for TX overflow; behavior in reset/unclocked state returns `MEMTX_ERROR`; some UART features not modeled.
- **Study notes:** Validate baud formula and trigger semantics against TRM; inspect migration version compatibility (`version_id 3`, `minimum_version_id 2`).

## `sources/virtualization-containers/qemu/hw/char/cmsdk-apb-uart.c`
- **Purpose:** ARM CMSDK APB UART model (single-byte RX/TX buffers, programmable baud, multiple IRQ lines).
- **Important symbols/configuration:** `REG32/FIELD` macro-defined registers; overrun and interrupt coupling in `cmsdk_apb_uart_update()`; required `pclk-frq` property.
- **Dependencies:** Char frontend with nonblocking TX callback/watch, sysbus MMIO + five IRQ outputs, vmstate post-load retransmit handling.
- **Integration role:** UART peripheral for Cortex-M CMSDK platform emulation.
- **Risks:** Minimal buffering (no deep FIFO); if `pclk-frq` unset, realize fails; backend absence causes silent drop behavior after fallback drain.
- **Study notes:** Check interrupt W1C paths (`STATE`, `INTSTATUS`) and whether guest drivers depend on stricter timing.

## `sources/virtualization-containers/qemu/hw/char/debugcon.c`
- **Purpose:** Bochs-style debug console (`port 0xE9`) ISA device.
- **Important symbols/configuration:** `iobase` property default `0xe9`; `readback` property controls read value; single-byte I/O region.
- **Dependencies:** ISA bus, char frontend, QOM type `isa-debugcon`.
- **Integration role:** Lightweight debugging output channel for BIOS/bootloader/guest diagnostics.
- **Risks:** Realize fails without connected chardev; TX path is blocking (`qemu_chr_fe_write_all`).
- **Study notes:** Useful to trace very-early guest boot; confirm machine setup passes chardev.

## `sources/virtualization-containers/qemu/hw/char/digic-uart.c`
- **Purpose:** Canon DIGIC UART model with minimal RX/TX/status behavior.
- **Important symbols/configuration:** Registers `R_RX/R_TX/R_ST`; status bits `ST_RX_RDY/ST_TX_RDY`; writes to status intentionally ignored.
- **Dependencies:** SysBus MMIO, char frontend, vmstate for `reg_rx/reg_st`.
- **Integration role:** Supports DIGIC-based firmware emulation with basic serial I/O.
- **Risks:** Simplified register semantics; blocking TX; unknown register accesses only logged `LOG_UNIMP`.
- **Study notes:** Compare with reverse-engineered docs if more status/control bits are needed by newer guests.

## `sources/virtualization-containers/qemu/hw/char/diva-gsp.c`
- **Purpose:** HP Diva GSP PCI multi-UART card emulation plus separate AUX PCI function.
- **Important symbols/configuration:** `diva_get_diva_info()` maps subsystem IDs to port count/offset mask; aggregates per-port serial IRQs via `multi_serial_irq_mux`; BAR0 serial window and BAR1 mailbox region.
- **Dependencies:** PCI device framework, `SerialState` child devices (`TYPE_SERIAL`), serial IO ops, vmstate including PCI core and per-port serial state.
- **Integration role:** Emulates management card serial topology for PA-RISC-related machines.
- **Risks:** Subsystem ID mapping must match target hardware variants; mailbox BAR is allocated but behavior not modeled; dynamic child realize failure path must clean up correctly.
- **Study notes:** Check board code for selecting subsystem IDs; verify expected port offsets for each card generation.

## `sources/virtualization-containers/qemu/hw/char/escc.c`
- **Purpose:** Complex dual-channel Zilog ESCC/SCC emulation used for serial, Sun keyboard, and Sun mouse paths.
- **Important symbols/configuration:** Large W/R register map; interrupt service (`set_rxint/set_txint/clr_*`, `R_IVEC`/`R_INTR`), mode/baud updates from BRG registers, keyboard layout DIP mapping, input handlers (`sunkbd_handler`, `sunmouse_handler`).
- **Dependencies:** SysBus, char frontend, QEMU input subsystem, vmstate per channel, tracing.
- **Integration role:** Critical legacy serial/input device for SPARC/PowerMac-style systems.
- **Risks:** Highly stateful interrupt prioritization; some documented hardware differences/daisy-chaining only partially modeled; TX uses blocking write-all.
- **Study notes:** Focus on reset semantics and interrupt vector behavior when debugging guest boot hangs.

## `sources/virtualization-containers/qemu/hw/char/exynos4210_uart.c`
- **Purpose:** Samsung Exynos4210 UART with RX/TX FIFOs, timeout timer, DMA-busy signaling, and interrupt logic.
- **Important symbols/configuration:** Register table with reset values; FIFO trigger calculations vary by channel (`exynos4210_uart_FIFO_trigger_level`); interrupts from `UINTSP/UINTM/UINTP`; `exynos4210_uart_create()` helper for board wiring.
- **Dependencies:** SysBus MMIO/IRQ, char frontend, timers, vmstate for FIFO+registers.
- **Integration role:** UART peripheral used by Exynos ARM machine models.
- **Risks:** TX uses blocking write-all; DMA behavior is simplified (“busy if enabled and RX empty”); baud derivation fixed to `uclk_rate=24MHz`.
- **Study notes:** Validate timeout and trigger behavior against SoC docs for channel-specific FIFO depth differences.

## `sources/virtualization-containers/qemu/hw/char/goldfish_tty.c`
- **Purpose:** Goldfish Android-emulator TTY device with register commands and DMA-backed buffered transfers.
- **Important symbols/configuration:** Commands `CMD_INT_ENABLE/DISABLE/WRITE_BUFFER/READ_BUFFER`; `data_ptr` low/high + `data_len`; internal `fifo8` RX buffer and interrupt enable latch.
- **Dependencies:** SysBus device, char frontend, global memory DMA helpers (`dma_memory_*`), vmstate including FIFO.
- **Integration role:** Guest-console transport for Goldfish-based virtual platforms.
- **Risks:** Command path writes synchronously to chardev (`write_all`); no explicit bounds check on guest-provided DMA target besides loop chunking.
- **Study notes:** Inspect guest driver expectations for partial reads/writes and interrupt deassert timing after `CMD_READ_BUFFER`.

## `sources/virtualization-containers/qemu/hw/char/grlib_apbuart.c`
- **Purpose:** GRLIB APB UART model with simple FIFO buffer and APB register interface.
- **Important symbols/configuration:** `status/control` bits modeled, FIFO length 1024, big-endian register access, property `chrdev`.
- **Dependencies:** SysBus, char frontend, IRQ pulse behavior on RX/TX interrupts.
- **Integration role:** UART for LEON/GRLIB-based systems.
- **Risks:** Unsupported scaler/debug registers; RX overflow path calls `abort()` in `uart_add_to_fifo` if exceeded; TX write path blocking.
- **Study notes:** Overflow behavior is harsh for fuzz/robustness; worth replacing `abort()` with status/overrun emulation.

## `sources/virtualization-containers/qemu/hw/char/ibex_uart.c`
- **Purpose:** lowRISC/OpenTitan-style UART model with interrupt lines split by type.
- **Important symbols/configuration:** Register fields via `REG32`; separate IRQ outputs (`tx_watermark`, `rx_watermark`, `tx_empty`, `rx_overflow`); TX FIFO/timer-driven transmit; clock input `f_clock` and NCO-derived baud.
- **Dependencies:** SysBus, clock framework, char frontend async TX, timer, vmstate.
- **Integration role:** Serial IP model for Ibex/OpenTitan platforms.
- **Risks:** RX FIFO not fully implemented (effectively single-byte semantics with counters); several control bits logged unimplemented; potential division-by-zero if NCO/baud misconfigured.
- **Study notes:** Cross-check with OpenTitan UART spec for FIFO and timeout features currently stubbed/logged.

## `sources/virtualization-containers/qemu/hw/char/imx_serial.c`
- **Purpose:** i.MX UART model with RX FIFO (`fifo32`), ageing timer interrupt, and partial control register handling.
- **Important symbols/configuration:** IRQ decision in `imx_update()` combining `USR1/USR2` masks; FIFO threshold from `UFCR`; boot reset enables UART TX for early logs.
- **Dependencies:** SysBus, char frontend, vmstate (FIFO + timer + registers), virtual timer.
- **Integration role:** Default serial console path for i.MX machine emulation.
- **Risks:** Known TODOs: full FIFO semantics, DMA, accurate baud/modem behavior; TX uses blocking write-all; some registers are placeholders.
- **Study notes:** Good candidate for conformance work around FIFO/DMA if guest UART drivers use advanced features.

## `sources/virtualization-containers/qemu/hw/char/ipoctal232.c`
- **Purpose:** GE IP-Octal 232 IndustryPack 8-channel serial card emulation (SCC2698-like blocks/channels).
- **Important symbols/configuration:** 8 channels / 4 blocks, per-block ISR/IMR with shared interrupt lines, MR/SR/CR/THR/RHR handling, ID PROM data and IRQ vector write behavior.
- **Dependencies:** IPack bus interface methods (`io/id/int/mem` read/write), char frontend per channel, vmstate for channels/blocks/device.
- **Integration role:** Multiport serial expansion for IPack-capable machine models.
- **Risks:** Many registers/commands unsupported or simplified; TX blocking write; tiny RX FIFO (3 bytes) may diverge from some software assumptions.
- **Study notes:** Review interrupt-ack semantics (`int_read`) and block pairing (A/B on INT0, C/D on INT1) when debugging routing issues.

## `sources/virtualization-containers/qemu/hw/char/max78000_uart.c`
- **Purpose:** MAX78000 UART model with FIFO8 RX, interrupt enable/flag registers, and basic control/status.
- **Important symbols/configuration:** RX threshold from low bits of `ctrl`; clock enable bits (`UART_BCLKEN/BCLKRDY`) gate RX acceptance; resettable class uses `hold` phase.
- **Dependencies:** SysBus MMIO/IRQ, char frontend, vmstate with FIFO8.
- **Integration role:** UART peripheral for MAX78000 MCU emulation.
- **Risks:** DMA/flow-control behavior not implemented; TX path blocking; status synthesized partially from FIFO instead of full hardware pipeline.
- **Study notes:** Confirm register bit definitions in header for threshold and interrupt flags to ensure guest driver compatibility.

## `sources/virtualization-containers/qemu/hw/char/mcf_uart.c`
- **Purpose:** ColdFire UART emulation with small RX FIFO and command-driven TX/RX enable/reset semantics.
- **Important symbols/configuration:** Mode/status/interrupt registers (`mr/sr/isr/imr`), command decoder `mcf_do_command()`, FIFO depth fixed at 4.
- **Dependencies:** SysBus MMIO/IRQ, char frontend, QOM type `mcf-uart`.
- **Integration role:** Serial peripheral for m68k/ColdFire boards.
- **Risks:** Limited FIFO depth/model fidelity; TX uses blocking write-all; some registers/features ignored (CSR/ACR/IPCR details).
- **Study notes:** Check command sequencing in guest firmware because reset/enable commands directly mutate TX/RX readiness flags.

## `sources/virtualization-containers/qemu/hw/char/mchp_pfsoc_mmuart.c`
- **Purpose:** PolarFire SoC MMUART wrapper combining a `serial-mm` child with extra MMUART register window.
- **Important symbols/configuration:** Child `TYPE_SERIAL_MM` configured with `regshift=2`, `baudbase=399193`; parent exposes container MMIO with child at offset 0 and private regs from `0x20`.
- **Dependencies:** QOM child object init/alias (`chardev`), sysbus IRQ pass-through, vmstate for extra reg array.
- **Integration role:** Adapts generic serial-mm to PolarFire MMUART layout.
- **Risks:** Extra register block currently just read/write storage (no behavior); correctness depends on chosen `baudbase` and register mapping assumptions.
- **Study notes:** Compare hardware docs for offset/behavior gaps in non-serial-mm registers.

## `sources/virtualization-containers/qemu/hw/char/meson.build`
- **Purpose:** Build-system wiring mapping `CONFIG_*` symbols to `hw/char` source files.
- **Important symbols/configuration:** `system_ss.add(when: 'CONFIG_X', if_true: files(...))`; this file links Kconfig feature decisions to compilation units.
- **Dependencies:** Meson object groups (`system_ss`, `specific_ss`) and generated config headers.
- **Integration role:** Ensures only selected UART/parallel/console models are compiled per target config.
- **Risks:** Config-source mismatches (symbol exists in Kconfig but missing here, or vice versa) can cause build or missing-device issues.
- **Study notes:** Keep synchronized with `Kconfig`; verify new devices are added to both places.

## `sources/virtualization-containers/qemu/hw/char/nrf51_uart.c`
- **Purpose:** nRF51 UART peripheral model with task/event-style registers and RX FIFO.
- **Important symbols/configuration:** Event/interrupt bits (`RXDRDY/TXDRDY/ERROR/RXTO`), control tasks (`STARTTX/STARTRX/STOP*`), enable register expects value `4`.
- **Dependencies:** SysBus, char frontend with async TX watch, vmstate including large register array and FIFO state.
- **Integration role:** UART support for Nordic nRF51 SoC emulation.
- **Risks:** FIFO overflow handling is minimal; baudrate register is mostly stored not used for timing; TX silently drops when backend unavailable.
- **Study notes:** Validate task/event behavior against Nordic spec, especially interrupt clear and `ENABLE` semantics.

## `sources/virtualization-containers/qemu/hw/char/omap_uart.c`
- **Purpose:** Thin OMAP UART wrapper around generic `serial-mm`.
- **Important symbols/configuration:** `omap_uart_init()` instantiates `serial_mm_init(..., regshift=2, baudbase=fclk/16)` and stores extra OMAP-specific side registers (`eblr/syscontrol/...`) locally.
- **Dependencies:** OMAP clock API, system memory, generic serial-mm device, chardev backend.
- **Integration role:** Provides OMAP board integration point without fully custom UART register emulation.
- **Risks:** Marked TODO (`SerialMM *serial; /* TODO */`); many OMAP-specific behaviors are likely unmodeled.
- **Study notes:** If guest depends on advanced OMAP UART features, this wrapper may be insufficient; inspect serial-mm behavior vs OMAP TRM.

## `sources/virtualization-containers/qemu/hw/char/parallel-isa.c`
- **Purpose:** ISA helper layer for creating/configuring parallel port devices.
- **Important symbols/configuration:** `parallel_hds_isa_init()` instantiates up to `MAX_PARALLEL_PORTS`; runtime helpers `isa_parallel_set_iobase()` and `isa_parallel_set_enabled()`.
- **Dependencies:** ISA bus/device framework, `parallel` core model, global `parallel_hds[]`.
- **Integration role:** Glue used by machine init paths, including builds where full parallel support may differ.
- **Risks:** Assumes external configuration of `parallel_hds`; bad index/iobase setup can break port mapping.
- **Study notes:** Use alongside `parallel.c` to understand full lifecycle (creation vs behavior).

## `sources/virtualization-containers/qemu/hw/char/parallel.c`
- **Purpose:** Full ISA + MMIO parallel port emulation (software and hardware-backed modes, EPP/ECP hooks, ACPI AML exposure).
- **Important symbols/configuration:** Data/status/control regs (`PARA_REG_*`, `PARA_STS_*`, `PARA_CTR_*`); dual backend paths (`*_sw` vs `*_hw` with `CHR_IOCTL_PP_*`); ISA device properties (`index`, `iobase`, `irq`, `chardev`).
- **Dependencies:** ISA framework, char-parallel ioctls, reset subsystem, vmstate, ACPI AML interface.
- **Integration role:** Emulates LPT behavior for guests and can proxy to host parallel hardware where supported.
- **Risks:** Multiple blocking writes in software path; mixed mode complexity (EPP/ECP/control signaling) can create subtle compatibility issues; hardware mode depends on host backend ioctl support.
- **Study notes:** Key debugging split is whether `hw_driver` is active; interrupt behavior differs between handshake-emulated software mode and hardware ioctl mode.

