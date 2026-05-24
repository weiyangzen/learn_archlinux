# Research: sources/virtualization-containers/qemu/hw/i2c/smbus_eeprom.c

Source group: `group-036247-df72d9f2b1a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/hw/i2c/pmbus_device.c`
- **Purpose:** Core PMBus-over-SMBus device framework for QEMU; implements common command decode, page handling, telemetry/limit checks, buffers, and class callbacks for concrete PMBus devices.
- **Important symbols/config:** `PMBusDevice`, `PMBusDeviceClass`, per-page `PMBusPage`, `page_flags` capability bits (`PB_HAS_*`), command codes (`PMBUS_*`), status bits (`PB_STATUS_*`), special page `PB_ALL_PAGES`, `SMBUS_DATA_MAX_LEN`.
- **Dependencies:** SMBus base device (`TYPE_SMBUS_DEVICE`), QOM type system, migration (`vmstate_pmbus_device`), QEMU logging (`qemu_log_mask`), math (`pow`) for PMBus direct/linear conversions.
- **Integration role:** Acts as an abstract superclass (`TYPE_PMBUS_DEVICE`) that wires `quick_cmd`, `write_data`, and `receive_byte` into SMBus event flow; concrete PMBus PSU/regulator models can override passthrough class handlers.
- **Risks/quirks:** Very large switch-based register map is error-prone; typo label `passthough`; some TODO/unimplemented behavior (PEC, coefficients, vmstate page info); recursion in `PB_ALL_PAGES` writes; conversion math may lose precision/overflow; at least one likely write-path bug (`PMBUS_STATUS_FANS_1_2/3_4` uses `pmbus_send8` in write handler instead of storing received byte).
- **Study notes:** Trace one full transaction through `pmbus_write_data`/`pmbus_receive_byte`; understand `out_buf` reverse-pop semantics; verify which registers are guarded by `page_flags`; compare migration fields vs runtime mutable page state.

### FILE: `sources/virtualization-containers/qemu/hw/i2c/ppc4xx_i2c.c`
- **Purpose:** Emulates IBM PPC4xx I2C controller MMIO registers and transfer engine for guest firmware/OS drivers.
- **Important symbols/config:** Register offsets (`IIC_*`), control/status bits (`IIC_CNTL_*`, `IIC_STS_*`, etc.), 4-byte master data FIFO (`mdata`, `mdidx`), IRQ mask/status behavior.
- **Dependencies:** QEMU I2C core (`i2c_start_transfer`, `i2c_send`, `i2c_recv`), SysBus/MMIO/IRQ framework, bitbang helper (`bitbang_i2c_*`) for direct-control mode.
- **Integration role:** Exposes `TYPE_PPC4xx_I2C` sysbus device with 18-byte MMIO window; drives attached QEMU I2C bus peripherals and raises interrupts to PPC4xx interrupt fabric.
- **Risks/quirks:** Partial feature support (7-bit only, slave mode unimplemented); some register semantics simplified; potential masking bug in `IIC_DIRECTCNTL` write (`IIC_DIRECTCNTL_SDAC & IIC_DIRECTCNTL_SCLC` equals 0 mask); transfer loop/stop conditions sensitive to guest programming.
- **Study notes:** Validate behavior against PPC405GP manual chapter 22; focus on `IIC_CNTL_PT` path, restart/CHT logic, and when IRQA is raised/cleared.

### FILE: `sources/virtualization-containers/qemu/hw/i2c/smbus_eeprom.c`
- **Purpose:** Simple 256-byte SMBus EEPROM model plus helpers to instantiate SPD EEPROMs for machine memory modules.
- **Important symbols/config:** `TYPE_SMBUS_EEPROM`, `SMBUS_EEPROM_SIZE` (256), `offset` auto-increment wraparound, `accessed` flag for conditional migration, `init_data` seed buffer.
- **Dependencies:** SMBus slave base class, QOM/qdev properties, migration vmstate, board-level helpers, SDRAM metadata enums (`sdram_type`) for SPD generation.
- **Integration role:** Used by machine code to populate addresses `0x50..0x57` with SPD-like EEPROM content (`smbus_eeprom_init`), enabling firmware RAM detection paths.
- **Risks/quirks:** Reset intentionally rewrites EEPROM from initial image (non-persistent, unlike real EEPROM); `realize` calls reset before null-checking `init_data`; helper allocates backing buffer without persistence/free path noted here.
- **Study notes:** Follow `smbus_eeprom_init_one` ownership/lifetime assumptions; verify SPD bytes generated in `spd_data_generate` match expected firmware parser requirements.

### FILE: `sources/virtualization-containers/qemu/hw/i2c/smbus_ich9.c`
- **Purpose:** PCI ICH9 SMBus host bridge device wrapping `PMSMBus` core and exposing ACPI-visible SMBus bus on Q35.
- **Important symbols/config:** `ICH9SMBState`, PCI config byte `ICH9_SMB_HOSTC` bits (`HST_EN`, `I2C_EN`, `SSRESET`), BAR registration for SMBus I/O space, `irq_enabled`.
- **Dependencies:** PCI core, PM SMBus core (`pm_smbus_init`), migration vmstate, ACPI AML interface (`AcpiDevAmlIf`, `qbus_build_aml`), ICH9 constants.
- **Integration role:** Southbridge component (`user_creatable=false`) initialized by machine setup; config writes toggle SMBus IO region and reset; IRQs propagated via PCI INTx.
- **Risks/quirks:** BAR64 and some chipset integration fields are TODO; behavior depends on hostc bit transitions and firmware programming order.
- **Study notes:** Track config-write side effects carefully; map this wrapper to underlying `PMSMBus` transaction engine when debugging guest SMBus failures.

### FILE: `sources/virtualization-containers/qemu/hw/i2c/smbus_master.c`
- **Purpose:** SMBus master-side helper library: translates SMBus protocol operations into low-level QEMU I2C bus transactions.
- **Important symbols/config:** Transaction helpers (`smbus_quick_command`, byte/word/block read/write), block options (`recv_len`, `send_cmd`, `send_len`), 32-byte block cap on writes.
- **Dependencies:** QEMU I2C bus API (`i2c_start_send/recv`, `i2c_send/recv`, `i2c_nack`, `i2c_end_transfer`).
- **Integration role:** Reused by host-controller emulations or board code that need SMBus protocol behavior without reimplementing transfer sequences.
- **Risks/quirks:** Limited validation (read-block overlength collapses to zero-length result); no PEC support; most `i2c_send` return values ignored after start.
- **Study notes:** Good reference for canonical SMBus-over-I2C sequence patterns (command phase + repeated start + receive phase).

### FILE: `sources/virtualization-containers/qemu/hw/i2c/smbus_slave.c`
- **Purpose:** SMBus slave-side protocol adapter atop generic `I2CSlave`; converts I2C events into SMBus device class callbacks.
- **Important symbols/config:** State machine (`SMBUS_IDLE/WRITE_DATA/READ_DATA/DONE/CONFUSED`), buffered write payload (`data_buf`, `data_len`), callbacks (`quick_cmd`, `write_data`, `receive_byte`).
- **Dependencies:** I2C slave event hooks, SMBus class hierarchy, migration vmstate for in-flight protocol state.
- **Integration role:** Base abstract type (`TYPE_SMBUS_DEVICE`) used by concrete SMBus devices (EEPROM, PMBus wrappers, etc.).
- **Risks/quirks:** Protocol misuse can push state to `SMBUS_CONFUSED`; `BADF` in non-debug only logs (no hard stop), so guests can continue after malformed sequences; TODO notes missing PEC.
- **Study notes:** Essential file for understanding how repeated-start read-after-write is handled (`I2C_START_RECV` while in `SMBUS_WRITE_DATA`).

### FILE: `sources/virtualization-containers/qemu/hw/i2c/trace-events`
- **Purpose:** Tracepoint definitions for I2C/SMBus subsystem and multiple controller/device implementations.
- **Important symbols/config:** Event groups for `bitbang_i2c`, generic `core.c` I2C transfers, `pm_smbus`, and SoC-specific controllers (allwinner/aspeed/mpc/npcm7xx/imx/pca954x).
- **Dependencies:** QEMU tracing infrastructure (`trace/` codegen from this file).
- **Integration role:** Central observability surface for runtime debugging and performance/event sequencing analysis across I2C stack.
- **Risks/quirks:** Coverage is uneven by device; missing events in some paths can limit diagnosis; verbose traces may affect runtime if heavily enabled.
- **Study notes:** Correlate `i2c_event/send/recv` with device-specific traces to reconstruct transaction timelines.

### FILE: `sources/virtualization-containers/qemu/hw/i2c/trace.h`
- **Purpose:** Local trace include shim for hw/i2c sources.
- **Important symbols/config:** Single include of generated header `trace/trace-hw_i2c.h`.
- **Dependencies:** Build-time trace event generation from `trace-events`.
- **Integration role:** Gives I2C source files access to typed `trace_*` helpers without direct generated-path usage.
- **Risks/quirks:** Minimal logic; failures usually indicate trace generation/build configuration issues.
- **Study notes:** If trace calls fail to compile, verify `trace-events` parsing and generated header presence first.

