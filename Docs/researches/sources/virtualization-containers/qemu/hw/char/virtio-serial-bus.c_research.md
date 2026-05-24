# Research: sources/virtualization-containers/qemu/hw/char/virtio-serial-bus.c

Source group: `group-036228-6d01adf728c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/char/pl011.c`
- **Purpose:** ARM PrimeCell PL011 UART device model with MMIO registers, RX/TX FIFOs, loopback, IRQ fan-out, and migration state.
- **Important symbols/config:** `PL011_FLAG_*`, `INT_*`, `LCR_*`, `CR_*`; `irqmask[]` maps interrupt causes to 6 output IRQ lines; IDs differ for ARM vs Luminary variants.
- **Dependencies:** QEMU sysbus/qdev, chardev frontend, clock framework (`qdev_init_clock_in`), migration VMState, tracing (`trace_pl011_*`).
- **Integration role:** Provides `pl011_create()` helper and two QOM types (`pl011`, `pl011_luminary`) used by ARM boards; routes host chardev bytes into guest-visible RX path and guest TX to backend.
- **Risks:** Known blocking writes (`qemu_chr_fe_write_all`) on TX path; UART enable bits are intentionally not strictly enforced for compatibility; DMA register exposed but unimplemented.
- **Study notes:** `pl011_set_read_trigger()` is hardwired to 1 (comment explains Linux behavior mismatch with spec); post-load has compatibility fixups for old FIFO-disabled layout.

### `sources/virtualization-containers/qemu/hw/char/renesas_sci.c`
- **Purpose:** Renesas SCI emulation (RX62N/RX621 style), byte-register MMIO, timed TX completion, RX error signaling.
- **Important symbols/config:** `REG8/FIELD` map for `SMR/BRR/SCR/TDR/SSR/RDR/SCMR/SEMR`; IRQ lines indexed as `RXI/TXI/TEI/ERI`; `input-freq` property required.
- **Dependencies:** registerfields helpers, chardev FE, virtual clock/timer for transfer-time (`trtime`) simulation, VMState migration.
- **Integration role:** Sysbus UART peripheral with 8-byte MMIO aperture and multiple IRQ outputs; model computes bit-time from baud config and raises/pulses IRQs per SCR enables.
- **Risks:** Receives `size > 1` as overrun path; no deep FIFO model; realize silently returns on missing `input-freq` after guest-error log.
- **Study notes:** Writes to `SMR/BRR` are ignored while TX/RX enabled (`sci_is_tr_enabled`), matching hardware-style “config while disabled”.

### `sources/virtualization-containers/qemu/hw/char/riscv_htif.c`
- **Purpose:** RISC-V HTIF emulation for legacy bbl/riscv-tests workflows (tohost/fromhost protocol, console, pass/fail exit, optional signature dump).
- **Important symbols/config:** Device/command encoding (`HTIF_DEV_SHIFT`, `HTIF_CMD_SHIFT`), global symbol addresses (`fromhost_addr`, `tohost_addr`, signature range), `sig_file`, `line_size`.
- **Dependencies:** chardev FE, DMA/physical memory access, runstate shutdown API, ELF-symbol callback plumbing (`htif_symbol_callback`).
- **Integration role:** Exposes minimal MMIO region around `tohost/fromhost`, decodes writes into console/syscall/exit semantics; used in RISC-V machine bring-up paths.
- **Risks:** Multiple TODOs: incomplete state machine and potential dropped input (`pending_read`/`fromhost` readiness not enforced); blocking chardev writes; many unsupported syscalls.
- **Study notes:** `custom_base` mode bypasses ELF symbol requirement by deriving `fromhost=base`, `tohost=base+8`.

### `sources/virtualization-containers/qemu/hw/char/sclpconsole-lm.c`
- **Purpose:** s390x SCLP line-mode operator console event device (input commands + message output with EBCDIC translation).
- **Important symbols/config:** `SCLPConsoleLM` buffer (`SIZE_CONSOLE_BUFFER`), `echo` property, SCLP send/receive masks, `write_errors` counter.
- **Dependencies:** SCLP/event-facility types, EBCDIC conversion helpers (`ebcdic_put`, `ascii_put`), chardev FE, migration VMState.
- **Integration role:** Participates in SCLP event pipeline via `read_event_data`/`write_event_data`; raises service interrupts when line input completes.
- **Risks:** Blocking backend writes; fixed-size line buffer truncates overlong input; only one LM console allowed (`static console_available`).
- **Study notes:** Input is accumulated until CR/LF, then delivered as structured Operations Command vectors (`MDMSU/...` fields built manually).

### `sources/virtualization-containers/qemu/hw/char/sclpconsole.c`
- **Purpose:** s390x VT220-style ASCII SCLP console event implementation.
- **Important symbols/config:** `SIZE_BUFFER_VT220`, ring-like offsets (`iov_sclp`, `iov_bs`, `iov_sclp_rest`), `notify` flag for backpressure recovery.
- **Dependencies:** SCLP/event-facility, chardev FE, VMState.
- **Integration role:** Bridges host char stream to guest SCLP ASCII event buffers and vice versa; signals SCLP service interrupts on new input.
- **Risks:** Blocking writes to backend; single static console instance; no explicit framing beyond SCLP buffer boundaries.
- **Study notes:** Adds leading `0x00` marker byte on guest-read payloads, and supports partial draining when SCCB space is insufficient.

### `sources/virtualization-containers/qemu/hw/char/serial-isa.c`
- **Purpose:** ISA wrapper for generic 16550A `SerialState`, including default COM port/IRQ mapping and ACPI AML exposure.
- **Important symbols/config:** defaults arrays `isa_serial_io[]`/`isa_serial_irq[]`; properties `index`, `iobase`, `irq`.
- **Dependencies:** ISA bus APIs, `serial_io_ops` from core serial model, ACPI AML interface, VMState.
- **Integration role:** Instantiates child `TYPE_SERIAL`, maps IO ports, wires ISA IRQ, emits AML (`PNP0501`) for firmware/OS discovery.
- **Risks:** Uses static auto-incrementing `index` in realize; misconfiguration can exceed max ports; mostly thin wrapper (core behavior elsewhere).
- **Study notes:** Helper `serial_hds_isa_init()` auto-creates ports for configured `serial_hd(i)` backends.

### `sources/virtualization-containers/qemu/hw/char/serial-mm.c`
- **Purpose:** Memory-mapped wrapper around generic 16550A serial core with configurable register spacing and endianness.
- **Important symbols/config:** `regshift`, `endianness` properties; MMIO size `8 << regshift`; `serial_mm_ops[]` variants per endianness.
- **Dependencies:** `serial_io_ops`, sysbus, VMState, qdev properties.
- **Integration role:** Allows SoC/board code to place 16550-compatible UART on MMIO buses instead of ISA/PCI.
- **Risks:** All accesses are forwarded as byte register ops regardless of wider guest transaction size; correctness depends on caller-selected `regshift`.
- **Study notes:** Convenience API `serial_mm_init()` realizes and maps device directly into a given `MemoryRegion`.

### `sources/virtualization-containers/qemu/hw/char/serial-pci-multi.c`
- **Purpose:** Multiport PCI serial devices (2x/4x 16550A) using one PCI function with multiple 8-byte IO subregions.
- **Important symbols/config:** `PCIMultiSerialState`, per-port `SerialState state[]`, IRQ mux (`multi_serial_irq_mux`), properties `chardev1..4`.
- **Dependencies:** PCI core, serial core, child IRQ framework, VMState.
- **Integration role:** Exposes Red Hat vendor IDs for 2-port and 4-port devices; multiplexes child UART interrupt levels onto one PCI INTx.
- **Risks:** Partial realize failure requires explicit cleanup path; fixed device IDs determine port count.
- **Study notes:** `multi_serial_get_port_count()` keys directly off `PCIDeviceClass.device_id`.

### `sources/virtualization-containers/qemu/hw/char/serial-pci.c`
- **Purpose:** Single-port PCI 16550A device model.
- **Important symbols/config:** `PCISerialState` with embedded `SerialState`; uses IO BAR0 (8 bytes), Red Hat PCI IDs.
- **Dependencies:** PCI core, serial core, VMState.
- **Integration role:** Standard PCI serial endpoint for guests expecting 16550-compatible PCI comm controller.
- **Risks:** Thin wrapper inherits core serial limitations; transmit path behavior controlled by `serial.c`.
- **Study notes:** `qdev_alias_all_properties()` in init exposes child serial properties at PCI device level.

### `sources/virtualization-containers/qemu/hw/char/serial.c`
- **Purpose:** Core 16550A UART emulation (register behavior, FIFOs, interrupts, modem control, timing, migration).
- **Important symbols/config:** Full UART bitfield constants (`LCR/IER/IIR/MCR/MSR/LSR/FCR`), FIFO trigger logic, timers (`fifo_timeout_timer`, `modem_status_poll`), `MAX_XMIT_RETRY`.
- **Dependencies:** chardev serial ioctls, FIFO8 helpers, timers/main-loop watch callbacks, migration subsections, reset/runstate hooks, tracing.
- **Integration role:** Foundational serial engine reused by ISA/MMIO/PCI wrappers and machine-specific devices.
- **Risks:** Complex compatibility-driven interrupt semantics (THRE, timeout, MSI polling); async retry state (`tsr_retry/watch_tag`) is migration-sensitive.
- **Study notes:** Unlike many other UART models here, this one already uses nonblocking `qemu_chr_fe_write` + watch retry path instead of unconditional blocking writes.

### `sources/virtualization-containers/qemu/hw/char/sh_serial.c`
- **Purpose:** SuperH SCI/SCIF serial emulation with optional SCIF-specific FIFO/flags/registers.
- **Important symbols/config:** feature flag `SH_SERIAL_FEAT_SCIF`, status flags `SH_SERIAL_FLAG_*`, RX FIFO (`SH_RX_FIFO_LENGTH`), trigger `rtrg`.
- **Dependencies:** sysbus, chardev FE, timers, SH headers, tracepoints.
- **Integration role:** SoC-integrated UART with multiple discrete IRQ outputs (`eri/rxi/txi/tei/bri`) for SH machines.
- **Risks:** Manual FIFO bookkeeping; several registers unimplemented/ignored; blocking TX write path.
- **Study notes:** Reset keeps TX “enabled” (`scr` bit set) intentionally so early printk works.

### `sources/virtualization-containers/qemu/hw/char/shakti_uart.c`
- **Purpose:** Simple SHAKTI UART MMIO model with basic RX/TX/status/control registers.
- **Important symbols/config:** register offsets/macros from `shakti_uart.h`; status bit `SHAKTI_UART_STATUS_RX_NOT_EMPTY`; properties include `chardev`.
- **Dependencies:** sysbus MMIO, chardev FE, qdev props, logging.
- **Integration role:** Lightweight UART peripheral for SHAKTI-based RISC-V platforms.
- **Risks:** No IRQ line handling despite interrupt-enable register fields; blocking TX write; minimal protocol/timing fidelity.
- **Study notes:** RX path is single-byte holding register only (`can_receive` gates on RX-not-empty bit).

### `sources/virtualization-containers/qemu/hw/char/sifive_uart.c`
- **Purpose:** SiFive E/U-series UART model with TX/RX watermarks, FIFOs, interrupt pending logic, and MMIO registers.
- **Important symbols/config:** `sifive_uart_ip()`, `TX_INTERRUPT_TRIGGER_DELAY_NS`, `txctrl/rxctrl/ie/ip/div`, TX FIFO (`fifo8`) + RX byte array.
- **Dependencies:** chardev FE, FIFO8, timers/watch callbacks, VMState.
- **Integration role:** Sysbus UART used by RISC-V SiFive machine models; also has helper `sifive_uart_create()`.
- **Risks:** RX overflow prints warning and drops bytes; RX FIFO modeled as simple array+memmove; timer allocated but not explicitly freed in unrealize.
- **Study notes:** TX interrupt behavior is watermark-based and delayed via timer to emulate non-instant drain behavior.

### `sources/virtualization-containers/qemu/hw/char/spapr_vty.c`
- **Purpose:** pSeries virtual terminal (vty) over spapr-vio with hypercalls `H_PUT_TERM_CHAR` / `H_GET_TERM_CHAR`.
- **Important symbols/config:** circular buffer `VTERM_BUFSIZE`, `in/out` indices, default-vty selection by lowest `reg`.
- **Dependencies:** spapr VIO framework, chardev FE, migration VMState, hypercall registration.
- **Integration role:** Guest sees hvterm-compatible serial endpoint; host chardev traffic mapped to/from hypervisor calls.
- **Risks:** Tiny input buffer can drop chars (single warning); outbound uses blocking write; unaligned casting on 64-bit char packing assumptions.
- **Study notes:** Includes compatibility workaround to avoid outputting `\0` right after `\r` because older PowerVM guests strip that pattern.

### `sources/virtualization-containers/qemu/hw/char/stm32f2xx_usart.c`
- **Purpose:** STM32F2 USART MMIO peripheral model (status/control/data/baud registers, RXNE/TXE/TC IRQ behavior).
- **Important symbols/config:** `USART_SR_*`, `USART_CR1_*` (from header), IRQ condition uses `usart_sr & usart_cr1`.
- **Dependencies:** sysbus IRQ/MMIO, chardev FE, tracepoints.
- **Integration role:** MCU UART device for STM32F2 machine/peripheral composition.
- **Risks:** TX path synchronous (`write_all`) so transient hardware states are not observable; feature coverage is limited to core register subset.
- **Study notes:** RX input is dropped unless both `UE` and `RE` are set, unlike some permissive models in this directory.

### `sources/virtualization-containers/qemu/hw/char/stm32l4x5_usart.c`
- **Purpose:** Rich STM32L4x5 USART/UART/LPUART base model with detailed register map (`CR1..TDR`), clock-driven baud setup, IRQ matrix, and migration.
- **Important symbols/config:** extensive `REG32/FIELD` definitions; IRQ logic in `stm32l4x5_update_irq`; transmit retry via `qemu_chr_fe_write` + watch; requires wired `clk`.
- **Dependencies:** registerfields, chardev serial ioctls, qdev clock input, sysbus IRQ/MMIO, VMState, resettable phases, tracing.
- **Integration role:** Abstract base type plus concrete USART/UART/LPUART subclasses for STM32L4 SoC composition.
- **Risks:** Many advanced features are placeholders/unimplemented (fractional stop bits, partial error modes); ICR clear behavior is coarse (`isr &= ~value`).
- **Study notes:** Realize fails if clock source missing; post-load recomputes backend serial params from migrated registers.

### `sources/virtualization-containers/qemu/hw/char/terminal3270.c`
- **Purpose:** TN3270 terminal backend for s390x CCW 3270 device emulation (handshake, payload read/write, telnet framing).
- **Important symbols/config:** `INPUT_BUFFER_SIZE`, `OUTPUT_BUFFER_SIZE`, handshake state `handshake_done`, periodic timing-mark timer, IAC escaping.
- **Dependencies:** emulated CCW 3270 framework, chardev FE, CSS interrupt signaling, GLib timers.
- **Integration role:** Converts between guest 3270 datastream and telnet/TN3270 chardev transport; triggers unsolicited device-end/attention interrupts.
- **Risks:** Single supported terminal instance; “Reset key” multi-command packets trigger disconnect; uses blocking writes in some paths.
- **Study notes:** Device is explicitly unmigratable (`.unmigratable = 1`).

### `sources/virtualization-containers/qemu/hw/char/trace-events`
- **Purpose:** Tracepoint declarations for `hw/char` devices (serial, pl011, virtio-console/serial, SoC UARTs, etc.).
- **Important symbols/config:** Event names correspond to `trace_*` calls in C files; format strings encode key runtime observability points (register reads/writes, IRQ transitions, RX/TX flows).
- **Dependencies:** QEMU tracing backend generation pipeline (`trace/trace-hw_char.h`).
- **Integration role:** Central observability contract for this subsystem.
- **Risks:** Missing trace events for some models can hinder debugging; format/argument mismatch would fail build.
- **Study notes:** Good map for targeted debugging: e.g., `pl011_*`, `serial_*`, `stm32l4x5_usart_*`, `virtio_serial_*`.

### `sources/virtualization-containers/qemu/hw/char/trace.h`
- **Purpose:** Local trace include shim for hw/char sources.
- **Important symbols/config:** single include `trace/trace-hw_char.h`.
- **Dependencies:** generated trace header from `trace-events`.
- **Integration role:** Normalizes trace include path across files in this directory.
- **Risks:** None beyond generated-header availability during build.
- **Study notes:** Minimal but required glue in QEMU trace architecture.

### `sources/virtualization-containers/qemu/hw/char/virtio-console.c`
- **Purpose:** Virtio serial-port frontend that binds a `VirtIOSerialPort` to a host chardev (`virtconsole` / `virtserialport` behavior).
- **Important symbols/config:** `flush_buf()` guest->host path, throttling/watch logic, `set_guest_connected`, backend enable/disable hooks.
- **Dependencies:** virtio-serial bus API, chardev FE, QAPI event `VSERPORT_CHANGE`, tracepoints.
- **Integration role:** Device-side policy layer for reliability vs console compatibility (console ports avoid throttling due guest kernel lock behavior concerns).
- **Risks:** Partial write handling intentionally drops data for console ports under pressure; behavior differs between console and non-console ports.
- **Study notes:** Port 0 is reserved for console compatibility; non-console type enforces this at realize.

### `sources/virtualization-containers/qemu/hw/char/virtio-serial-bus.c`
- **Purpose:** Core virtio-serial bus/device implementation: queue wiring, control protocol, hotplug, migration, throttling, and port lifecycle.
- **Important symbols/config:** port lookup helpers; control events (`PORT_ADD/OPEN/NAME/...`), per-port `ivq/ovq`, `ports_map`, `max_ports` property.
- **Dependencies:** virtio core APIs, queues/iov helpers, bus/hotplug framework, timers/BH, migration file ops, tracing.
- **Integration role:** Central transport for all virtio serial/console ports; manages host↔guest data flow and control-plane negotiation.
- **Risks:** Complex state interactions (throttle + migration + reconnect); strict port-map consistency required for migration; control-queue buffer sizing TODO noted.
- **Study notes:** Maintains backward compatibility by reserving port ID 0 and handling non-multiport guest semantics specially.

