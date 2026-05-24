# Research: sources/virtualization-containers/qemu/include/hw/i2c/i2c_mux_pca954x.h

Source group: `group-036386-0ea7a6304f14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/i2c/allwinner-i2c.h`
- **Purpose**: QOM/sysbus state definition for Allwinner sun6i+ I2C controller emulation.
- **Important symbols/config**: `TYPE_AW_I2C`, `TYPE_AW_I2C_SUN6I`, `AW_I2C_MEM_SIZE` (`0x24`), `AWI2CState` register mirrors (`addr/xaddr/data/cntr/stat/ccr/srst/efr/lcr`), `irq_clear_inverted`.
- **Dependencies**: QEMU `SysBusDevice`, QOM, and generic `I2CBus`.
- **Integration role**: Header contract consumed by device implementation to expose MMIO, IRQ, and bus wiring for Allwinner machine models.
- **Risks**: Small register set with many raw bytes; correctness depends on exact bit semantics in `.c`. `irq_clear_inverted` implies SoC-variant IRQ behavior that is easy to mishandle.
- **Study notes**: Compare with `imx_i2c` lineage (file comment says derived) to understand reused state-machine assumptions.

## `sources/virtualization-containers/qemu/include/hw/i2c/arm_sbcon_i2c.h`
- **Purpose**: State for ARM SBCon / Versatile bitbanged I2C controller.
- **Important symbols/config**: `TYPE_ARM_SBCON_I2C`, `ArmSbconI2CState` with `bitbang_i2c_interface`, `in/out` line latches, MMIO region.
- **Dependencies**: `bitbang_i2c.h`, sysbus/QOM.
- **Integration role**: Bridges register writes/reads to line-level bitbang engine instead of full HW FIFO controller model.
- **Risks**: Timing and edge detection fidelity constrained by bitbang abstraction; behavior may differ from cycle-accurate silicon.
- **Study notes**: Read alongside `bitbang_i2c_set()` implementation to understand how `in/out` fields drive SDA/SCL transitions.

## `sources/virtualization-containers/qemu/include/hw/i2c/aspeed_i2c.h`
- **Purpose**: Main contract for ASPEED multi-bus I2C controllers (AST2400/2500/2600/1030/2700), including old/new register modes.
- **Important symbols/config**:  
  - Types: `TYPE_ASPEED_*`, `AspeedI2CState`, `AspeedI2CBus`, class `AspeedI2CClass`.  
  - Scale constants: `ASPEED_I2C_NR_BUSSES=16`, shared/bus pool sizes, `ASPEED_I2C_NEW_NUM_REG`.  
  - Huge register/bitfield map via `REG32/FIELD/SHARED_FIELD`.  
  - Inline mode helpers (`aspeed_i2c_is_new_mode`, `*_offset`, `*_is_master`, `*_is_enabled`).
- **Dependencies**: I2C core, sysbus/QOM, registerfield macros, memory/address-space APIs.
- **Integration role**: Central abstraction for per-bus MMIO windows, interrupt routing, optional DMA/SRAM/shared-pool behavior, and SoC-specific class polymorphism.
- **Risks**: Very high complexity and variant surface; offset-selection bugs between old/new mode are plausible. DMA64 + shared pool + per-SoC gaps increase migration/compat risk.
- **Study notes**: Start with class fields (`has_dma`, `has_share_pool`, `mem_size`, `reg_gap_size`) to map each SoC variant before reading bus command paths.

## `sources/virtualization-containers/qemu/include/hw/i2c/bcm2835_i2c.h`
- **Purpose**: Broadcom BSC (Raspberry Pi-style) I2C controller state and register definitions.
- **Important symbols/config**: Register offsets (`C/S/DLEN/A/FIFO/DIV/DEL/CLKT`), control/status bit masks (`I2CEN`, `ST`, `READ`, `DONE`, `TA`, error bits), `BCM2835I2CState` shadow registers.
- **Dependencies**: Sysbus, I2C core, QOM.
- **Integration role**: MMIO-facing controller that translates BSC programming model to QEMU `I2CBus`.
- **Risks**: FIFO semantics are represented via scalar state here; implementation must emulate thresholds/interrupt timing carefully to satisfy Linux driver expectations.
- **Study notes**: Track how `last_dlen` is used; likely required for transfer completion and repeated transactions.

## `sources/virtualization-containers/qemu/include/hw/i2c/bitbang_i2c.h`
- **Purpose**: Generic line-level I2C bitbang engine used by multiple controllers.
- **Important symbols/config**: `bitbang_i2c_state` FSM (`SENDING_BIT7..SENT_NACK`), line IDs (`BITBANG_I2C_SDA/SCL`), interface fields (`last_data/last_clock/buffer/current_addr`), APIs `bitbang_i2c_init`, `bitbang_i2c_set`.
- **Dependencies**: Core `I2CBus`.
- **Integration role**: Reusable software I2C finite-state machine behind simple GPIO-like toggling.
- **Risks**: Edge-order bugs (SDA vs SCL transitions) can silently break ACK/NACK behavior; no explicit timing model.
- **Study notes**: Validate controller callers set both lines consistently; missing transitions can stall FSM in ACK/receive states.

## `sources/virtualization-containers/qemu/include/hw/i2c/i2c.h`
- **Purpose**: Core QEMU I2C bus/slave API and data structures.
- **Important symbols/config**:  
  - Events: `I2C_START_RECV/SEND/SEND_ASYNC`, `I2C_FINISH`, `I2C_NACK`.  
  - Classes: `I2CSlaveClass` callbacks (`send`, `send_async`, `recv`, `event`, `match_and_add`).  
  - Runtime state: `I2CBus` (`current_devs`, pending masters, broadcast, arbitration BH).  
  - Transfer APIs: `i2c_start_*`, `i2c_send/recv`, `i2c_end_transfer`, bus master scheduling, scan, slave creation/realization helpers.
- **Dependencies**: QOM/qdev core.
- **Integration role**: Foundation used by all controller and SMBus/PMBus devices in this group.
- **Risks**: Explicitly documents limitation: only immediate/simple transfers; deferred response models are unsupported except async send pattern. Misuse of realize/unref helpers can break refcounting.
- **Study notes**: Understand `match_and_add` and broadcast handling for multi-target semantics; important for SMBus and mux behavior.

## `sources/virtualization-containers/qemu/include/hw/i2c/i2c_mux_pca954x.h`
- **Purpose**: Minimal public API for PCA9546/PCA9548 I2C mux devices.
- **Important symbols/config**: `TYPE_PCA9546`, `TYPE_PCA9548`, `pca954x_i2c_get_bus(mux, channel)`.
- **Dependencies**: Core I2C slave/bus types.
- **Integration role**: Allows board code/devices to obtain per-channel downstream bus handles from mux slave instance.
- **Risks**: Channel validation and active-channel policy are not described here; caller assumptions must match implementation.
- **Study notes**: Inspect implementation for how disabled/unselected channels are handled and whether channel count differs by type.

## `sources/virtualization-containers/qemu/include/hw/i2c/imx_i2c.h`
- **Purpose**: i.MX I2C controller register map and state.
- **Important symbols/config**: `IMX_I2C_MEM_SIZE=0x14`, register offsets (`IADR/IFDR/I2CR/I2SR/I2DR`), masks/resets, control/status bits (`IEN`, `MSTA`, `RXAK`, etc.), `IMXI2CState`.
- **Dependencies**: Sysbus/QOM and `I2CBus`.
- **Integration role**: Canonical Freescale/NXP-style MMIO I2C model; reused conceptually by derivative models.
- **Risks**: Mixed 16-bit internal fields for nominal 8-bit registers can hide masking bugs; address/reset handling (`ADDR_RESET=0xFF00`) deserves careful migration checks.
- **Study notes**: Verify how `i2dr_read` vs `i2dr_write` are sequenced in transaction phase transitions.

## `sources/virtualization-containers/qemu/include/hw/i2c/microbit_i2c.h`
- **Purpose**: Stub Nordic nRF51 TWI peripheral model used by micro:bit emulation.
- **Important symbols/config**: Task/event/register offsets (`STARTRX`, `STARTTX`, `STOP`, `RXDREADY`, etc.), `MICROBIT_I2C_NREGS`, state with flat `regs[]` and `read_idx`.
- **Dependencies**: `hw/arm/nrf51.h` (`NRF51_PERIPHERAL_SIZE`), sysbus/QOM.
- **Integration role**: Lightweight peripheral placeholder likely aimed at firmware compatibility more than full bus-accurate behavior.
- **Risks**: Explicitly a stub; functional gaps vs real TWI expected, especially around interrupts and bus interaction.
- **Study notes**: Check whether it actually attaches an `I2CBus`; absence in state suggests limited/no real downstream device interaction.

## `sources/virtualization-containers/qemu/include/hw/i2c/npcm7xx_smbus.h`
- **Purpose**: Nuvoton NPCM7xx SMBus controller state definition.
- **Important symbols/config**: `NPCM7XX_SMBUS_NR_ADDRS=10`, FIFO size 16, status enum (`IDLE/SENDING/RECEIVING/...`), detailed byte-wide register mirrors, RX FIFO and cursor.
- **Dependencies**: Memory API, IRQ/sysbus, core I2C.
- **Integration role**: BMC-oriented SMBus host/slave-capable block feeding guest-visible register behavior and interrupts.
- **Risks**: Many tightly-coupled status/control bytes and FIFO states; easy to desync IRQ flags vs internal `status`.
- **Study notes**: Versioning note on address count ties into migration (`vmstate version_id` in source); preserve layout stability.

## `sources/virtualization-containers/qemu/include/hw/i2c/pm_smbus.h`
- **Purpose**: Generic PM SMBus host-controller helper state/API used by chipset models.
- **Important symbols/config**: `PMSMBus` register cache (`smb_*` fields), data buffer (`PM_SMBUS_MAX_MSG_SIZE=32`), hooks (`reset`, `set_irq`, `i2c_enable`), internal flags for block-read quirks, `pm_smbus_init`.
- **Dependencies**: `smbus_master.h`, MemoryRegion, DeviceState.
- **Integration role**: Reusable logic layer for ACPI/PCI southbridge SMBus emulations rather than a single SoC device.
- **Risks**: BIOS compatibility quirk flag (`start_transaction_on_status_read`) indicates fragile real-world behavior dependencies.
- **Study notes**: Distinguish “set by pm_smbus.c” vs “set by user” fields when integrating into a host bridge model.

## `sources/virtualization-containers/qemu/include/hw/i2c/pmbus_device.h`
- **Purpose**: Full PMBus-over-SMBus device framework, register catalog, per-page state model, and helper APIs.
- **Important symbols/config**:  
  - Massive `enum pmbus_registers` command map.  
  - Status/operation bit macros (`PB_STATUS_*`, `PB_OP_*`).  
  - Feature flags (`PB_HAS_*`) for page capability gating.  
  - `PMBusDeviceClass` extension hooks (`quick_cmd`, `write_data`, `receive_byte`).  
  - `PMBusPage` (large per-page register backing store) and `PMBusDevice` runtime buffers/page selection.  
  - Conversion and transport helpers (`pmbus_data2direct_mode`, `pmbus_send*`, `pmbus_receive*`, `pmbus_page_config`, `pmbus_check_limits`, `pmbus_idle`).
- **Dependencies**: `smbus_slave.h`, bitops, VMState.
- **Integration role**: Base class for PSU/regulator emulation with realistic PMBus command behavior and telemetry/status management.
- **Risks**: Large state surface increases migration and bounds-safety risk; page/flag misconfiguration can expose unsupported commands silently.
- **Study notes**: Start from `pmbus_page_config` and `PB_HAS_*` to understand which commands are intentionally active per device/page.

## `sources/virtualization-containers/qemu/include/hw/i2c/pnv_i2c_regs.h`
- **Purpose**: Register/bit definitions for PowerNV I2C controller model.
- **Important symbols/config**: Command/mode/interrupt/status/ext-status/residual registers; dual-use addresses for mask vs condition (`0x9/0xa` read/write semantics); `I2C_MAX_TFR_LEN`, `PNV_I2C_FIFO_SIZE`, `PNV_I2C_MAX_BUSSES`.
- **Dependencies**: PPC bit macros (`PPC_BIT`, `PPC_BITMASK`) from surrounding PowerPC headers.
- **Integration role**: Shared constants driving decode/encode of register behavior in PowerNV controller implementation.
- **Risks**: Overloaded register offsets and mixed bit domains (status vs interrupt shifted forms) are error-prone.
- **Study notes**: Pay attention to `I2C_INTR_ACTIVE` composition and pseudo-timeout status bit (`BIT(63)`) usage paths.

## `sources/virtualization-containers/qemu/include/hw/i2c/ppc4xx_i2c.h`
- **Purpose**: PPC4xx I2C controller state declaration.
- **Important symbols/config**: `TYPE_PPC4xx_I2C`, embedded `bitbang_i2c_interface`, controller register shadow bytes (`cntl`, `mdcntl`, `sts`, `clkdiv`, etc.), small `mdata[4]` buffer and index.
- **Dependencies**: Sysbus/QOM, bitbang I2C engine.
- **Integration role**: Implements PPC4xx MMIO behavior on top of generic bitbang state transitions.
- **Risks**: Byte-oriented shadow fields and tiny staging buffer can be brittle for multi-byte transaction corner cases.
- **Study notes**: Trace `mdidx/mdata` flow in implementation to understand command/data window behavior.

## `sources/virtualization-containers/qemu/include/hw/i2c/smbus_eeprom.h`
- **Purpose**: API for creating SMBus EEPROM/SPD devices and generating SPD payloads.
- **Important symbols/config**: `smbus_eeprom_init_one`, `smbus_eeprom_init` (multiple EEPROMs from SPD blob), `enum sdram_type {SDR, DDR, DDR2}`, `spd_data_generate`.
- **Dependencies**: Core I2C bus, RAM size type.
- **Integration role**: Convenience utilities for machine models needing DIMM SPD EEPROM presence.
- **Risks**: `enum sdram_type` is limited to older memory generations; newer DDR types likely unsupported by this helper.
- **Study notes**: Confirm ownership/lifetime of returned/generated SPD buffers in caller code.

## `sources/virtualization-containers/qemu/include/hw/i2c/smbus_master.h`
- **Purpose**: SMBus host/master transaction helper API layered on I2C.
- **Important symbols/config**: Quick/byte/word ops and block read/write with options (`recv_len`, `send_cmd`, `send_len`).
- **Dependencies**: Core `I2CBus`.
- **Integration role**: Shared procedural API used by host controller emulations (including `pm_smbus`) to perform SMBus protocol transactions.
- **Risks**: Return types are `int` for both data/error contexts in some functions; callers must interpret negative error values correctly.
- **Study notes**: Block transfer options encode protocol variants; verify host model chooses flags matching guest controller spec.

## `sources/virtualization-containers/qemu/include/hw/i2c/smbus_slave.h`
- **Purpose**: SMBus slave device base class built atop `I2CSlave`.
- **Important symbols/config**: `SMBusDeviceClass` callbacks (`quick_cmd`, `write_data`, `receive_byte`), internal `SMBusDevice` mode/data buffer (`SMBUS_DATA_MAX_LEN=34`), vmstate helpers, `smbus_vmstate_needed`.
- **Dependencies**: I2C core + QOM.
- **Integration role**: Common substrate for SMBus-aware peripherals (including PMBus devices).
- **Risks**: API intentionally blurs exact SMBus op type for some transactions (word vs block-len=1); device implementations must disambiguate robustly.
- **Study notes**: Default behaviors for NULL callbacks (ignore writes, return `0xff` on reads) matter for compatibility/testing expectations.

