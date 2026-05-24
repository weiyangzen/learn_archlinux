# Research: sources/virtualization-containers/qemu/include/hw/char/mchp_pfsoc_mmuart.h

Source group: `group-036376-37806b8eaf69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/char/avr_usart.h`
- **Purpose:** QOM/SysBus state definition for AVR USART peripheral model.
- **Important symbols/config:** Register offsets (`USART_DR`, `CSRA/B/C`, `BRRH/L`), status/control bit masks (`RXC`, `TXC`, `DRE`, enable/interrupt bits), `TYPE_AVR_USART`.
- **Dependencies:** `SysBusDevice`, `MemoryRegion`, `CharFrontend`, `qemu_irq`, QOM macros.
- **Integration role:** MMIO-backed UART endpoint bridged to QEMU chardev; exposes separate IRQ lines for RX complete, TX complete, and data-register-empty.
- **Risks:** Bit/offset correctness is critical; `enabled`, `data_valid`, and `char_mask` imply subtle state transitions that can desync guest-visible flags if mishandled.
- **Study notes:** Compare implementation against AVR datasheet behavior for 9-bit mode bits (`RXB8/TXB8`, `CSZ2..0`).

## `sources/virtualization-containers/qemu/include/hw/char/bcm2835_aux.h`
- **Purpose:** State for BCM2835 AUX (mini-UART) device.
- **Important symbols/config:** `BCM2835_AUX_RX_FIFO_LEN` fixed at 8; registers represented by `ier`/`iir`.
- **Dependencies:** SysBus + chardev frontend + single IRQ.
- **Integration role:** Raspberry Pi AUX serial backend with simple RX FIFO accounting (`read_pos`, `read_count`).
- **Risks:** Tiny FIFO makes overflow/interrupt timing sensitive.
- **Study notes:** Verify how `iir/ier` interact with FIFO thresholds in source `.c`.

## `sources/virtualization-containers/qemu/include/hw/char/cadence_uart.h`
- **Purpose:** Cadence UART model state.
- **Important symbols/config:** RX/TX FIFO sizes 16, register array `r[CADENCE_UART_R_MAX]`, `char_tx_time`, `fifo_trigger_handle`, `refclk`.
- **Dependencies:** `qdev-properties`, timers, clock framework, chardev.
- **Integration role:** Clock-aware UART with buffered TX/RX and deferred FIFO-trigger logic.
- **Risks:** Timer/clock coupling can cause guest timing regressions if char-time computation is off.
- **Study notes:** Inspect register index mapping (`0x48/4`) and IRQ generation conditions.

## `sources/virtualization-containers/qemu/include/hw/char/cmsdk-apb-uart.h`
- **Purpose:** ARM CMSDK APB UART peripheral state.
- **Important symbols/config:** No FIFO (1-byte TX/RX buffers), multiple IRQ outputs (`txint`, `rxint`, overflow, aggregate `uartint`), `pclk_frq`.
- **Dependencies:** SysBus, chardev, GLib watch tag.
- **Integration role:** Minimal APB UART used in Cortex-M style SoC models.
- **Risks:** Single-byte buffering means strict ordering/overrun handling requirements.
- **Study notes:** Track how `state/ctrl/intstatus/bauddiv` mirror hardware register semantics.

## `sources/virtualization-containers/qemu/include/hw/char/digic-uart.h`
- **Purpose:** Canon DIGIC UART declarations.
- **Important symbols/config:** Register enum (`R_TX`, `R_RX`, `R_ST`), state keeps `reg_rx` and `reg_st`.
- **Dependencies:** SysBus + chardev.
- **Integration role:** Compact UART block for DIGIC machine models.
- **Risks:** Sparse register model may intentionally omit unsupported behavior; guest driver assumptions may exceed model.
- **Study notes:** Confirm why TX register is not persisted in state struct.

## `sources/virtualization-containers/qemu/include/hw/char/escc.h`
- **Purpose:** ESCC dual-channel serial controller interface (serial/keyboard/mouse modes).
- **Important symbols/config:** Two channels (`ESCCChannelState`), per-channel regs (`wregs/rregs`), queue (`ESCCSERIOQueue`), input handler fields, mode flags.
- **Dependencies:** SysBus, chardev serial helpers, UI input subsystem.
- **Integration role:** Multi-function serial controller for platforms needing SCC plus Sun keyboard/mouse emulation.
- **Risks:** Complex cross-channel interrupt/service state (`otherchn`, `*_under_svc`) and input-mode multiplexing are bug-prone.
- **Study notes:** Map channel A/B MMIO addressing and IRQ bit shifting (`it_shift`, `bit_swap`).

## `sources/virtualization-containers/qemu/include/hw/char/goldfish_tty.h`
- **Purpose:** Android Goldfish TTY device state.
- **Important symbols/config:** `GOLFISH_TTY_BUFFER_SIZE` (note spelling), guest buffer handshake fields (`data_len`, `data_ptr`), `int_enabled`, RX `Fifo8`.
- **Dependencies:** SysBus, chardev, FIFO helper.
- **Integration role:** Virtual TTY for Goldfish/Android guest communication.
- **Risks:** Guest pointer/length protocol misuse can break host-guest data transfer paths.
- **Study notes:** Verify typo constant usage (`GOLFISH` vs `GOLDFISH`) for consistency.

## `sources/virtualization-containers/qemu/include/hw/char/grlib_uart.h`
- **Purpose:** Minimal type declaration for GRLIB APB UART.
- **Important symbols/config:** `TYPE_GRLIB_APB_UART` only.
- **Dependencies:** None in this header besides preprocessor.
- **Integration role:** Public type ID for object creation/registration elsewhere.
- **Risks:** No struct/API here; consumers must rely on implementation-side definitions.
- **Study notes:** Locate corresponding `.c`/internal header for actual state/register model.

## `sources/virtualization-containers/qemu/include/hw/char/ibex_uart.h`
- **Purpose:** lowRISC Ibex UART state model.
- **Important symbols/config:** TX FIFO size 16, default clock macro 50MHz, many explicit register shadow fields, multiple IRQ lines (`tx_watermark`, `rx_watermark`, `tx_empty`, `rx_overflow`), timer + `char_tx_time`.
- **Dependencies:** SysBus, timer, clock, chardev.
- **Integration role:** RISC-V SoC UART with interrupt-rich behavior and FIFO watermark signaling.
- **Risks:** Register/IRQ matrix is dense; mismatch between `uart_*` fields and spec can cause driver issues.
- **Study notes:** Check relationship between `f_clk`, timeout control, and FIFO trigger timer.

## `sources/virtualization-containers/qemu/include/hw/char/imx_serial.h`
- **Purpose:** i.MX UART model definitions and bitfields.
- **Important symbols/config:** Extensive status/control bits (`USR1/USR2/UCR*`), FIFO size 32, timing constants (`BIT_TIME_NS`, `AGE_DURATION_NS`), `Fifo32 rx_fifo`, `ageing_timer`.
- **Dependencies:** SysBus, chardev, `fifo32`, QOM.
- **Integration role:** Featureful i.MX serial block with aging timer and interrupt/status emulation.
- **Risks:** Timing constants assume max baud; potential divergence from dynamic baud config if not reconciled in implementation.
- **Study notes:** Distinguish “implemented for visibility only” registers from behavior-driving registers.

## `sources/virtualization-containers/qemu/include/hw/char/max78000_uart.h`
- **Purpose:** MAX78000 UART register/state definition.
- **Important symbols/config:** Register offsets (`CTRL..WKFL`), key bit macros (`FLUSH_RX/TX`, `RX_THD`, `TX_HE`), RX FIFO length `0x100`.
- **Dependencies:** SysBus, chardev, `Fifo8`, QOM.
- **Integration role:** Memory-mapped UART model with explicit register image and single IRQ.
- **Risks:** Header guard footer comment says `STM32F2XX` (copy/paste artifact), potential maintenance confusion; interrupt flag/enable consistency is central.
- **Study notes:** Validate `UART_RX_LVL` macro semantics (shift value vs mask).

## `sources/virtualization-containers/qemu/include/hw/char/mchp_pfsoc_mmuart.h`
- **Purpose:** Microchip PolarFire SoC MMUART wrapper around 16550-like serial-mm.
- **Important symbols/config:** `SerialMM serial_mm` embedded, extra `reg[13]` storage, helper constructor `mchp_pfsoc_mmuart_create(...)`.
- **Dependencies:** SysBus + `serial-mm.h`.
- **Integration role:** Board-friendly creation path that exposes PolarFire-compatible MMUART mapping/IRQ wiring.
- **Risks:** Dual register ownership (`serial_mm` internals vs `reg[]`) can drift if synchronization is imperfect.
- **Study notes:** Inspect helper use in board files to understand default config and mapping expectations.

## `sources/virtualization-containers/qemu/include/hw/char/nrf51_uart.h`
- **Purpose:** nRF51 UART peripheral definition with registerfield macros.
- **Important symbols/config:** `REG32/FIELD` declarations for task/event/interrupt registers, FIFO length 6, MMIO size `0x1000`, runtime flags (`rx_started`, `tx_started`, `enabled`).
- **Dependencies:** SysBus, chardev, `registerfields.h`, QOM.
- **Integration role:** Nordic-style task/event UART (start/stop RX/TX, event-driven IRQ model).
- **Risks:** `reg[0x56C]` sizing is notable and potentially over-allocated versus byte offsets; careful index strategy required in `.c`.
- **Study notes:** Verify how INTEN/INTENSET/INTENCLR are normalized into interrupt state.

## `sources/virtualization-containers/qemu/include/hw/char/parallel-isa.h`
- **Purpose:** ISA parallel-port device wrapper declarations.
- **Important symbols/config:** `ISAParallelState` includes `ParallelState` core plus ISA metadata (`iobase`, `isairq`, `portio_list`), setters for I/O base and enable.
- **Dependencies:** ISA bus, ioport system, shared `parallel.h`.
- **Integration role:** Bridges generic parallel core into ISA device model and port I/O registration.
- **Risks:** Runtime reconfiguration (`set_iobase`, enable toggle) must preserve port-list consistency.
- **Study notes:** Follow call chain into `parallel.c` for IRQ and data/control register behavior.

## `sources/virtualization-containers/qemu/include/hw/char/parallel.h`
- **Purpose:** Core parallel port state/API shared by ISA and MMIO variants.
- **Important symbols/config:** `ParallelState` data/status/control regs, IRQ/pending flags, backend frontend, `it_shift` for MMIO register spacing.
- **Dependencies:** Memory, ISA, IRQ, chardev core/frontend.
- **Integration role:** Common logic container with init helpers (`parallel_hds_isa_init`, `parallel_mm_init`).
- **Risks:** Shared state used across bus variants can hide bus-specific assumptions.
- **Study notes:** Check how `hw_driver` and `epp_timeout` are used to emulate mode-specific behavior.

## `sources/virtualization-containers/qemu/include/hw/char/pl011.h`
- **Purpose:** ARM PL011 UART device state and creation API.
- **Important symbols/config:** FIFO depth 16, many standard PL011 regs, multi-IRQ array (`irq[6]`), optional clock migration flag, Rust-interop padding field.
- **Dependencies:** SysBus, chardev, clock/QOM.
- **Integration role:** Widely reused ARM UART model including luminary variant alias and board helper `pl011_create(...)`.
- **Risks:** Backward-compat struct layout constraints (`padding_for_rust`) make field changes sensitive.
- **Study notes:** Audit IRQ index mapping and migration semantics (`migrate_clk`).

## `sources/virtualization-containers/qemu/include/hw/char/renesas_sci.h`
- **Purpose:** Renesas SCI UART model state.
- **Important symbols/config:** 4 IRQ lines (`ERI/RXI/TXI/TEI`), timer-based transmission timing (`trtime`, `rx_next`), key SCI regs (`smr`, `brr`, `scr`, etc.).
- **Dependencies:** SysBus, chardev, timer, QOM checker macro pattern.
- **Integration role:** Renesas serial block with separate interrupt causes and baud/timing behavior.
- **Risks:** Multi-IRQ signaling plus temporal fields can produce race-like ordering bugs.
- **Study notes:** Confirm meaning of `read_ssr` latch behavior during status register reads.

## `sources/virtualization-containers/qemu/include/hw/char/riscv_htif.h`
- **Purpose:** Legacy/pre-QOM RISC-V HTIF UART-like host-target interface.
- **Important symbols/config:** `tohost/fromhost` mailboxes, symbol callback API, `htif_mm_init(...)`, globals `sig_file` and `line_size`.
- **Dependencies:** chardev core/frontend + memory region.
- **Integration role:** Firmware/test-environment communication channel, not a full UART peripheral.
- **Risks:** Global variables and legacy init path reduce encapsulation; symbol-resolution dependency can break with ELF/layout changes.
- **Study notes:** Treat as protocol mailbox device; analyze alongside RISC-V boot flow and bbl/pk expectations.

## `sources/virtualization-containers/qemu/include/hw/char/serial-isa.h`
- **Purpose:** ISA wrapper API for 16550A serial ports.
- **Important symbols/config:** `MAX_ISA_SERIAL_PORTS 4`, init helper over port range, setters for iobase and enable.
- **Dependencies:** ISA subsystem.
- **Integration role:** Board-level provisioning of classic PC COM ports via underlying serial core.
- **Risks:** Range-based init (`from`, `to`) needs validation to avoid overlapping allocations.
- **Study notes:** Pair with `serial.h`/`serial-mm.h` to understand shared UART core behavior.

## `sources/virtualization-containers/qemu/include/hw/char/serial-mm.h`
- **Purpose:** Memory-mapped wrapper for 16550A serial core.
- **Important symbols/config:** `SerialMM` embeds `SerialState`, adds `regshift` and `endianness`, helper `serial_mm_init(...)`.
- **Dependencies:** `serial.h`, SysBus/QOM, memory API, chardev core.
- **Integration role:** Reuses canonical UART logic on MMIO buses with configurable register stride/endian.
- **Risks:** Incorrect `regshift`/endianness parameters lead to silent guest-driver incompatibility.
- **Study notes:** Check where wrappers (like PolarFire MMUART) override/augment this behavior.

## `sources/virtualization-containers/qemu/include/hw/char/serial.h`
- **Purpose:** Canonical 16550A UART state definition.
- **Important symbols/config:** Core UART regs (`rbr/thr/ier/iir/...`), FIFOs (`recv_fifo`, `xmit_fifo`), timers (`fifo_timeout_timer`, modem poll), timing (`char_transmit_time`), VMState and MMIO ops externs.
- **Dependencies:** QDev, chardev frontend, memory, FIFO8, QOM.
- **Integration role:** Base serial engine reused by ISA and MMIO variants.
- **Risks:** Hidden interrupt bookkeeping (`thr_ipending`, `timeout_ipending`) is subtle; migration correctness depends on vmstate coverage.
- **Study notes:** Use as reference when debugging all 16550-derived devices.

## `sources/virtualization-containers/qemu/include/hw/char/shakti_uart.h`
- **Purpose:** SHAKTI UART register/state declaration.
- **Important symbols/config:** Register offsets, status bits, default baud/control constants, object macro via `OBJECT_CHECK`.
- **Dependencies:** SysBus + chardev (QOM object macro indirectly used).
- **Integration role:** Lightweight UART model for SHAKTI platform.
- **Risks:** No IRQ line in struct suggests polling or incomplete interrupt modeling; verify in implementation.
- **Study notes:** Confirm whether `uart_interrupt` field maps to enable, pending, or both.

## `sources/virtualization-containers/qemu/include/hw/char/sifive_uart.h`
- **Purpose:** SiFive UART model interface.
- **Important symbols/config:** Register offsets/enums, watermark interrupt bits (`IE/IP TXWM/RXWM`), TX/RX enable/count macros, 8-byte RX/TX FIFO sizes, create helper.
- **Dependencies:** SysBus, qdev properties, chardev, FIFO8, timer, QOM.
- **Integration role:** RISC-V UART with watermark-driven interrupts and buffered TX handling.
- **Risks:** Watermark/count macro interpretation can cause off-by-one interrupt behavior.
- **Study notes:** Inspect `fifo_trigger_handle` logic for deferred TX notifications.

## `sources/virtualization-containers/qemu/include/hw/char/stm32f2xx_usart.h`
- **Purpose:** STM32F2 USART state/bit definitions.
- **Important symbols/config:** Register offsets, reset/status bits (`TXE`, `TC`, `RXNE`), CR1 enable/interrupt bits (`UE`, `TE`, `RE`, `*IE`).
- **Dependencies:** SysBus, chardev, QOM.
- **Integration role:** Baseline STM32 USART model used by STM32 machine/peripheral trees.
- **Risks:** Header explicitly notes reference-manual reset-value discrepancy; model must follow hardware behavior, not ambiguous doc text.
- **Study notes:** Compare with STM32L4 model for evolution of register set and clear semantics.

## `sources/virtualization-containers/qemu/include/hw/char/stm32l4x5_usart.h`
- **Purpose:** STM32L4x5 USART/UART/LPUART class hierarchy and base state.
- **Important symbols/config:** Multiple type IDs, `OBJECT_DECLARE_TYPE` with custom class carrying `Stm32l4x5UsartType`, extended register set (`rtor`, `rdr/tdr`, `isr/icr` split), clock pointer and watch tag.
- **Dependencies:** SysBus, chardev, clock/QOM.
- **Integration role:** Polymorphic base for related STM32L4 serial IP variants under one implementation family.
- **Risks:** Variant-specific behavior encoded in class `type`; wrong class wiring can produce subtle register/clock mismatches.
- **Study notes:** Track write-only/clear-register semantics (`rqr`, `icr`) in implementation.

## `sources/virtualization-containers/qemu/include/hw/char/xilinx_uartlite.h`
- **Purpose:** Minimal QOM type declaration for Xilinx UARTLite.
- **Important symbols/config:** `TYPE_XILINX_UARTLITE`, simple type macro.
- **Dependencies:** QOM object headers only.
- **Integration role:** Public identifier for UARTLite device registration/instantiation elsewhere.
- **Risks:** No visible state/API here; all behavioral understanding must come from implementation source.
- **Study notes:** Locate corresponding source to map register model and IRQ behavior.

