# Research: sources/virtualization-containers/qemu/hw/i2c/i2c_mux_pca954x.c

Source group: `group-036246-eb08a4cf694a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/i2c/Kconfig`
- **Purpose:** Defines build-time feature flags for I2C/SMBus controllers and devices in QEMU.
- **Important symbols/config:** `I2C` base switch; `SMBUS` selects `I2C`; controller/device flags like `ALLWINNER_I2C`, `IMX_I2C`, `MPC_I2C`, `PCA954X`, `BCM2835_I2C`, `PMBUS`.
- **Dependencies:** Mostly `select` chains (for example `SMBUS_EEPROM -> SMBUS -> I2C`, `ARM_SBCON_I2C -> BITBANG_I2C -> I2C`).
- **Integration role:** Drives which source files are compiled via Meson conditionals and machine configs.
- **Risks:** Mis-set `select`/symbol wiring can silently include/exclude whole emulation blocks.

## `sources/virtualization-containers/qemu/hw/i2c/allwinner-i2c.c`
- **Purpose:** Emulates Allwinner TWI/I2C controller MMIO registers, master transfers, IRQ behavior, and migration state.
- **Important symbols/config:** Register map (`TWI_*`), status enum (`STAT_*`), `irq_clear_inverted` quirk (SUN6I subtype), `allwinner_i2c_raise_interrupt()`.
- **Dependencies:** Uses core I2C API (`i2c_start_transfer`, `i2c_send`, `i2c_recv`, `i2c_end_transfer`), SysBus MMIO/IRQ, VMState.
- **Integration role:** Provides `TYPE_AW_I2C` and `TYPE_AW_I2C_SUN6I` devices with board-pluggable I2C bus.
- **Risks:** Only master flow appears implemented; register writes are masked to 8-bit globally; migration fields omit some runtime state (`stat`), so in-flight transaction fidelity may be limited.
- **Study notes:** Interrupt clear semantics differ by variant (`irq_clear_inverted`), and status transitions are tightly coupled to read/write side effects.

## `sources/virtualization-containers/qemu/hw/i2c/arm_sbcon_i2c.c`
- **Purpose:** Emulates ARM SBCon/Versatile-style I2C via bit-banged SCL/SDA control registers.
- **Important symbols/config:** `CONTROL_SET`/`CONTROL_CLR`, `SCL`/`SDA` bits, `arm_sbcon_i2c_read/write`.
- **Dependencies:** `bitbang_i2c` helper, SysBus MMIO, I2C core bus creation.
- **Integration role:** Thin SoC-facing MMIO shim that translates register bit toggles into generic bitbang I2C transactions.
- **Risks:** Very minimal register model; behavior correctness heavily depends on `bitbang_i2c` state machine.

## `sources/virtualization-containers/qemu/hw/i2c/aspeed_i2c.c`
- **Purpose:** Large multi-generation Aspeed I2C controller family emulation (AST2400/2500/2600/1030/2700), including per-bus subdevices, DMA/buffer modes, packet-mode hooks, and slave path.
- **Important symbols/config:** Old/new mode split, `AspeedI2CClass` feature flags (`has_dma`, `has_dma64`, `has_share_pool`, layout sizes), `pending_intr_sts` interrupt re-fire preservation, per-generation `TypeInfo` class init.
- **Dependencies:** I2C core API, SysBus/MMIO, child object realization, memory/address-space DMA access (`dram` link), VMState versioning.
- **Integration role:** SoC-level I2C fabric implementation with many buses, each exposing its own I2C bus and pooled buffers.
- **Risks:** High complexity and variant-specific paths; partial/unimplemented paths are logged (`LOG_UNIMP`, packet/slave DMA TX areas); command/IRQ race handling is subtle and easy to regress.
- **Study notes:** Key architecture is controller-global region + N bus regions + optional shared pool; understand `aspeed_i2c_bus_handle_cmd()` and interrupt masking first.

## `sources/virtualization-containers/qemu/hw/i2c/bcm2835_i2c.c`
- **Purpose:** Emulates Broadcom BSC (BCM2835 I2C controller) register behavior and interrupt generation.
- **Important symbols/config:** Control/status bits (`BCM2835_I2C_C_*`, `BCM2835_I2C_S_*`), `bcm2835_i2c_begin_transfer()`, `bcm2835_i2c_finish_transfer()`.
- **Dependencies:** Core I2C send/recv/start/end, SysBus MMIO+IRQ, VMState.
- **Integration role:** Raspberry Pi-style controller model for guest drivers expecting BSC registers.
- **Risks:** FIFO is not modeled as real FIFO (direct send/recv path); repeated-start timing behavior explicitly not emulated.
- **Study notes:** `DLEN` countdown drives stop/done semantics; `DONE` clear restores `dlen` from `last_dlen` for driver compatibility.

## `sources/virtualization-containers/qemu/hw/i2c/bitbang_i2c.c`
- **Purpose:** Generic bit-level I2C line emulation plus optional GPIO-to-I2C bridge device.
- **Important symbols/config:** `bitbang_i2c_state` state machine (`STOPPED`, send/recv bit phases, ACK/NACK), `bitbang_i2c_set()`.
- **Dependencies:** I2C core transfer primitives, SysBus/GPIO framework, tracing.
- **Integration role:** Reusable low-level engine for controllers that expose SCL/SDA toggling instead of buffered registers.
- **Risks:** Protocol timing/electrical nuances are abstracted; behavior is logical state-based, not cycle-accurate.
- **Study notes:** START/STOP detection is edge-based on SDA while SCL high; return value models wired-AND line behavior.

## `sources/virtualization-containers/qemu/hw/i2c/core.c`
- **Purpose:** Core QEMU I2C bus/slave framework: bus creation, slave matching, transaction lifecycle, broadcast, async master scheduling, migration hooks.
- **Important symbols/config:** `i2c_do_start_transfer()`, `i2c_end_transfer()`, `i2c_send/recv`, `i2c_scan_bus()`, pending-master queue (`i2c_bus_master`/`i2c_schedule_pending_master`).
- **Dependencies:** QOM/qdev bus model, VMState, bottom halves (`QEMUBH`), trace.
- **Integration role:** Shared substrate used by all controller and slave implementations in this directory.
- **Risks:** Repeated-start and broadcast semantics rely on correct `current_devs` list management; async helper assumes expected callback support.
- **Study notes:** `match_and_add` is polymorphic, enabling mux devices (like PCA954x) to recursively expose downstream buses.

## `sources/virtualization-containers/qemu/hw/i2c/exynos4210_i2c.c`
- **Purpose:** Emulates Exynos4210 I2C controller MMIO state, master send/receive flow, and IRQ behavior.
- **Important symbols/config:** Registers `I2CCON/I2CSTAT/I2CDS`, flags like `I2CCON_INT_PEND`, `I2CSTAT_START_BUSY`, `scl_free` flow guard.
- **Dependencies:** Core I2C API, SysBus MMIO/IRQ, VMState.
- **Integration role:** Samsung SoC-specific controller device used by Exynos machine models.
- **Risks:** Slave mode is effectively not implemented; behavior is event-driven by register accesses (not detailed clock/timing model).
- **Study notes:** Clearing `INT_PEND` drives next transfer step; read/write of `I2CDS` has side effects that advance RX/TX.

## `sources/virtualization-containers/qemu/hw/i2c/i2c_mux_pca954x.c`
- **Purpose:** Emulates PCA954x family SMBus-controlled I2C mux/switch, including downstream channel buses.
- **Important symbols/config:** `pca954x_match()` recursive downstream discovery, `control` byte channel mask, class field `nchans` (`PCA9546`=4, `PCA9548`=8).
- **Dependencies:** I2C core scan/match model, SMBus device base class, QOM properties/reset.
- **Integration role:** Acts as topology-expanding slave on an upstream bus; selectively exposes child buses based on control register.
- **Risks:** Channel visibility depends entirely on `enabled[]`; guest misprogramming can hide all downstream devices.
- **Study notes:** This file is a key example of custom `match_and_add` overriding standard direct-address slave matching.

## `sources/virtualization-containers/qemu/hw/i2c/imx_i2c.c`
- **Purpose:** Emulates NXP i.MX I2C controller registers and master-mode transfer behavior.
- **Important symbols/config:** `I2CR/I2SR/I2DR` handling, soft reset on clearing `IEN` (preserving `IADR`), `address` sentinel (`ADDR_RESET`).
- **Dependencies:** Core I2C API, SysBus IRQ/MMIO, VMState.
- **Integration role:** SoC controller implementation used by i.MX machine/device models.
- **Risks:** Slave mode explicitly unimplemented; timing/frequency registers are stored but not deeply modeled.
- **Study notes:** First write to `I2DR` in master mode is treated as address phase, subsequent writes as data phase.

## `sources/virtualization-containers/qemu/hw/i2c/meson.build`
- **Purpose:** Build composition for `hw/i2c` sources based on config flags.
- **Important symbols/config:** `i2c_ss` source set with `when: 'CONFIG_*'` gates; `system_ss.add_all(when: 'CONFIG_I2C', ...)`.
- **Dependencies:** Kconfig symbols and machine/target config generation.
- **Integration role:** Connects feature toggles to actual compilation units.
- **Risks:** Build-time omissions if config symbols are not selected transitively as intended.

## `sources/virtualization-containers/qemu/hw/i2c/microbit_i2c.c`
- **Purpose:** Stub nRF51 TWI device for micro:bit firmware compatibility (probe succeeds without full peripheral emulation).
- **Important symbols/config:** Hardcoded `twi_read_sequence` (`0x5A, 0x5A, 0x40`), always-ready event register reads, `read_idx`.
- **Dependencies:** SysBus MMIO + VMState; no real I2C bus usage.
- **Integration role:** Minimal behavioral shim to prevent guest panic during startup hardware probing.
- **Risks:** Not a real controller model; software relying on full TWI semantics will not behave accurately.
- **Study notes:** Logs mostly as `LOG_UNIMP`, useful to identify guest accesses that exceed stub assumptions.

## `sources/virtualization-containers/qemu/hw/i2c/mpc_i2c.c`
- **Purpose:** Emulates Freescale/NXP MPC I2C controller (IMX-derived logic) with register and IRQ behavior.
- **Important symbols/config:** Control/status bits (`CCR_*`, `CSR_*`), `CYCLE_RESET` sentinel, address/data send/receive helpers.
- **Dependencies:** Core I2C API, SysBus MMIO/IRQ, VMState.
- **Integration role:** PowerPC/embedded board controller model for MPC-family guests.
- **Risks:** Behavior is mostly master-centric; edge cases around status register writes/interrupt clearing are easy to mis-handle.
- **Study notes:** Similar structure to `imx_i2c.c`, so comparative reading is efficient for understanding shared assumptions.

## `sources/virtualization-containers/qemu/hw/i2c/npcm7xx_smbus.c`
- **Purpose:** Emulates Nuvoton NPCM7xx SMBus module, including banked register sets, FIFO mode, IRQ logic, and transaction state machine.
- **Important symbols/config:** Extensive bitfield macros (`ST/CST/CTL/FIFO`), state enum usage (`status`), bank select via `CTL3.BNK_SEL`, reset defaults, `npcm7xx_smbus_update_irq()`.
- **Dependencies:** Core I2C API, SysBus MMIO/IRQ, VMState, trace/log.
- **Integration role:** BMC SoC SMBus host block for NPCM7xx machine models.
- **Risks:** Complex W1C/keep-old-bit semantics; FIFO threshold handling and stop/last-byte states are subtle and regression-prone.
- **Study notes:** Start with write handlers (`*_write_ctl1/st/sda`) to understand command sequencing before diving into banked register map.

## `sources/virtualization-containers/qemu/hw/i2c/omap_i2c.c`
- **Purpose:** Emulates TI OMAP on-chip I2C controller (“new I2C” mode), including FIFO, interrupts, DMA request lines, and revision-specific register behavior.
- **Important symbols/config:** `omap_i2c_fifo_run()`, `control/stat/mask/dma/count` fields, revision gates (`OMAP2_INTR_REV`, `OMAP2_GC_REV`).
- **Dependencies:** Core I2C API, SysBus IRQ/MMIO, OMAP clock hookups (`iclk`, `fclk`), qdev properties.
- **Integration role:** Controller backend for OMAP SoC emulation with clock-linked realize constraints.
- **Risks:** Unsupported features logged (`slave mode`, `10-bit addr`, `system test`); many side effects depend on exact register access width/order.
- **Study notes:** Data path differs for 8-bit vs 16-bit writes to FIFO register and affects `txlen/rxlen` bookkeeping.

## `sources/virtualization-containers/qemu/hw/i2c/pm_smbus.c`
- **Purpose:** PC SMBus host controller logic (ACPI/PM SMBus), implementing SMBus protocol transactions and byte/block progress semantics.
- **Important symbols/config:** Host regs (`SMBHST*`), status/control bits (`STS_*`, `CTL_*`), protocol selector (`PROT_*`), `smb_transaction()` dispatcher.
- **Dependencies:** SMBus master helpers (`smbus_*`), direct core I2C calls for I2C block read path, VMState.
- **Integration role:** Reusable SMBus engine used by PC chipset models (for example ACPI/ICH integrations).
- **Risks:** Byte-by-byte and delayed-start compatibility logic is nuanced; protocol errors mostly collapse into status bits, not full bus-fault modeling.
- **Study notes:** Important BIOS workaround: with interrupts disabled, transaction execution is deferred until status read to mimic hardware quirks.

