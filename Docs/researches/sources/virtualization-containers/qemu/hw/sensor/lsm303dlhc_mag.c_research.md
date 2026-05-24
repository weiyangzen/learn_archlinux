# Research: sources/virtualization-containers/qemu/hw/sensor/lsm303dlhc_mag.c

Source group: `group-036324-fc9647403a1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/sensor/Kconfig`
- **Purpose:** Build-time feature toggles for sensor/PMBus device models under `hw/sensor`.
- **Important symbols/config:** `TMP105`, `TMP421`, `DPS310`, `EMC141X`, `ADM1272`, `MAX34451`, `LSM303DLHC_MAG` depend on `I2C`; `ADM1266`, `ISL_PMBUS_VR`, `MAX31785` depend on `PMBUS`. Several default to `y` when their subsystem (`I2C_DEVICES`/`PMBUS`) is enabled.
- **Dependencies:** QEMU Kconfig graph for `I2C` and `PMBUS`.
- **Integration role:** Drives which C files are compiled and linked (paired with `meson.build`).
- **Risks:** Mixed default policy (some defaults on, some off) can surprise downstream builds if they assume uniform behavior.
- **Study notes:** Track each symbol into `meson.build` and `-device` availability to map runtime exposure.

### `sources/virtualization-containers/qemu/hw/sensor/adm1266.c`
- **Purpose:** PMBus emulation for Analog Devices ADM1266 sequencer/supervisor with 17 pages.
- **Important symbols/config:** `ADM1266_NUM_PAGES`, PMBus command constants (`PMBUS_MFR_*`, `PMBUS_IC_DEVICE_*`, `ADM1266_SET_RTC`), defaults for capability/revision/manufacturer strings.
- **Dependencies:** `pmbus_device.h` APIs (`pmbus_send*`, `pmbus_receive_block`, `pmbus_page_config`, conversion helpers), QOM reset/class/type registration, VM migration.
- **Integration role:** Registers `TYPE_ADM1266`, exposes per-page `vout[*]` QOM property, participates in migration via `VMSTATE_PMBUS_DEVICE`.
- **Risks:** Large command surface is mostly unimplemented (logs `LOG_UNIMP` and returns `0xFF`); behavior is minimal versus datasheet. Reset code repeats revision assignment; minor maintainability noise.
- **Study notes:** Compare implemented PMBus commands vs datasheet command matrix to identify missing functionality priority.

### `sources/virtualization-containers/qemu/hw/sensor/adm1272.c`
- **Purpose:** PMBus model of ADM1272 hot-swap controller/power monitor with direct-mode telemetry conversion.
- **Important symbols/config:** Manufacturer command map (`0xCC`..`0xF6`), coefficient table `adm1272_coefficients`, conversion helpers between mV/mA/W and PMBus direct format, peak trackers.
- **Dependencies:** PMBus core + limit checker, QOM property visitor API, reset/migration framework.
- **Integration role:** Single-page PMBus device exposing QOM properties `vin`, `vout`, `iout`, `pin`; guest register writes can trigger `device_cold_reset`.
- **Risks:** Duplicate macro definition `ADM1272_IOUT_OFFSET`; several status fields are 8-bit but sent as 16-bit in read path; command coverage is partial.
- **Study notes:** Validate direct-mode coefficient/scaling assumptions against datasheet (especially shunt scaling and units).

### `sources/virtualization-containers/qemu/hw/sensor/dps310.c`
- **Purpose:** I2C model of Infineon DPS310 using a fixed register image and limited writable control registers.
- **Important symbols/config:** `NUM_REGISTERS=0x33`, register map constants, reset magic `DPS310_RESET_MAGIC`, ready bits in `DPS310_MEAS_CFG`.
- **Dependencies:** Generic I2C slave hooks (`event/send/recv`), VMState serialization.
- **Integration role:** Lightweight register-level emulation for firmware expecting DPS310 identity/config register behavior.
- **Risks:** No real measurement pipeline; many registers are read-only/static; unimplemented accesses return `0xFF` and log. Sequence validity is strict (`len==1` on read).
- **Study notes:** Good baseline for boot compatibility; not suitable for high-fidelity sensor dynamics without extending conversion/timing logic.

### `sources/virtualization-containers/qemu/hw/sensor/emc141x.c`
- **Purpose:** I2C temperature sensor family model for EMC1413/EMC1414 (3 or 4 channels).
- **Important symbols/config:** Abstract `TYPE_EMC141X` with class fields `model` and `sensors_count`; per-sensor min/current/max bytes; register constants from `emc141x_regs.h`; QOM properties `temperature0..3`.
- **Dependencies:** I2C slave framework, QOM class hierarchy, VMState.
- **Integration role:** Shared core with two concrete types (`emc1413`, `emc1414`) selected by class init.
- **Risks:** VMState omits `sensor[]` values (temperature/min/max), so those runtime values won’t migrate; out-of-range register reads silently return `0`.
- **Study notes:** If migration fidelity matters, add sensor arrays to VMState and gate property visibility by `sensors_count`.

### `sources/virtualization-containers/qemu/hw/sensor/isl_pmbus_vr.c`
- **Purpose:** Common PMBus framework for several Renesas/ISL VR devices (`isl69259`, `isl69260`, `raa228000`, `raa229004`).
- **Important symbols/config:** Reset initializers (`isl_pmbus_vr_exit_reset`, variant overrides), dynamic per-page flag setup, optional `PMBUS_IC_DEVICE_ID` response via `ISLState.ic_device_id`.
- **Dependencies:** PMBus infrastructure, shared defaults/macros from `isl_pmbus_vr.h`, QOM class/type system.
- **Integration role:** Provides multi-page PMBus device templates with telemetry exposed as QOM properties (`vin[*]`, `vout[*]`, etc.).
- **Risks:** Write path is intentionally unsupported; read path supports almost only `IC_DEVICE_ID`; functional behavior is largely synthetic defaults.
- **Study notes:** Treat this as a structural/device-ID compatibility model unless command handlers are expanded.

### `sources/virtualization-containers/qemu/hw/sensor/lsm303dlhc_mag.c`
- **Purpose:** I2C magnetometer model for LSM303DLHC with axis/temperature properties and register-accurate read sequencing.
- **Important symbols/config:** Register enum, gain tables `xy_gain[]`/`z_gain[]`, lock semantics (`*_lock`, SR LOCK/DRDY bits), pointer auto-increment/wrap behavior, QOM properties `mag-x/y/z` and `temperature`.
- **Dependencies:** I2C event/send/recv callbacks, visitor-based property conversion, VMState migration.
- **Integration role:** Emulates sensor register behavior plus external control via QOM for test/board injection.
- **Risks:** Simplified behavior (no true sampling cadence/noise); many unsupported registers return zero rather than faulting, which may hide guest bugs.
- **Study notes:** The lock-on-read pattern is a key correctness point for consistent multi-byte axis reads.

### `sources/virtualization-containers/qemu/hw/sensor/max31785.c`
- **Purpose:** PMBus model for MAX31785 fan controller across 23 logical pages (fan, temp, voltage monitoring domains).
- **Important symbols/config:** Page ranges (`0..5` fan, `6..16` temp, `17..22` ADC voltage), many `MFR_*` registers, per-page state arrays in `MAX31785State`, reset defaults and fan RPM scaling logic.
- **Dependencies:** PMBus core, QOM reset/type, VMState for large per-page state persistence.
- **Integration role:** Multi-function PMBus endpoint for fan control + telemetry + manufacturer metadata.
- **Risks:** Command implementation is selective; some IDs/revision handling is hardcoded and variant handling is minimal; return value from read callback is always `0xFF` despite successful sends (worth validating against PMBus core expectations).
- **Study notes:** Focus review on page gating correctness and overflow/precision in fan PWM→RPM formula.

### `sources/virtualization-containers/qemu/hw/sensor/max34451.c`
- **Purpose:** PMBus model for MAX34451 multi-channel voltage/current monitor and sequencer/marginer.
- **Important symbols/config:** 21-page topology, extensive manufacturer command set, peak/min trackers (`max34451_check_limits`), large state arrays for per-channel sequencing/fault configs.
- **Dependencies:** PMBus device helpers, QOM properties (`vout[*]`, `temperature[*]`), VMState migration.
- **Integration role:** Aggregates PSU, margining, and thermal channels into one PMBus device used by firmware expecting MAX34451 semantics.
- **Risks:** Several width mismatches between stored type and send function (`send32` for some 16-bit fields); many commands are stubs or relaxed fallbacks; comment block has encoding artifact (documentation quality issue).
- **Study notes:** Prioritize auditing register width/encoding correctness and read-only vs writable command enforcement.

### `sources/virtualization-containers/qemu/hw/sensor/meson.build`
- **Purpose:** Build wiring from config symbols to source files.
- **Important symbols/config:** `system_ss.add(when: 'CONFIG_*', if_true: files('*.c'))` for each sensor model.
- **Dependencies:** Meson build graph + Kconfig-generated `CONFIG_*`.
- **Integration role:** Ensures only enabled device models are compiled into system emulation.
- **Risks:** Missing entry here would silently disable a model even if Kconfig symbol exists.
- **Study notes:** Keep in lockstep with `Kconfig` additions/removals to avoid dead config symbols.

### `sources/virtualization-containers/qemu/hw/sensor/tmp105.c`
- **Purpose:** I2C emulation of TMP105 temperature sensor with alert IRQ behavior and thermostat/comparator modes.
- **Important symbols/config:** Config bitfields via `FIELD()` macros, alarm/IRQ update logic (`tmp105_alarm_update`, `tmp105_interrupt_update`), fault-queue lookup, threshold registers (`T_LOW/T_HIGH`), optional migrated subsection `detect_falling`.
- **Dependencies:** I2C slave API, GPIO IRQ output, QOM property for temperature, tracing (`trace-events`).
- **Integration role:** Provides both register protocol and interrupt pin semantics expected by guests.
- **Risks:** Fault-queue behavior is simplified (no full conversion-count timing model); write/read sequencing is byte-count-sensitive.
- **Study notes:** Migration handling is careful (post-load recompute + optional subsection), making this a good reference for backward-compatible device-state evolution.

### `sources/virtualization-containers/qemu/hw/sensor/tmp421.c`
- **Purpose:** Generic + derived models for TMP421/TMP422/TMP423 multi-channel temperature sensors.
- **Important symbols/config:** Per-model IDs via `DeviceInfo`, config/rate/status registers, temperature MSB/LSB register map, extended-range conversion offset logic, QOM properties `temperature0..3`.
- **Dependencies:** I2C/QOM framework, VMState serialization.
- **Integration role:** Abstract base (`tmp421-generic`) with concrete type registration for three variants.
- **Risks:** Several datasheet behaviors are marked FIXME/unimplemented (channel enable checks); unknown register reads do not explicitly error and may return stale/implicit data patterns.
- **Study notes:** Class-data pattern (`class_data = &devices[i]`) is the key mechanism binding IDs and reset defaults per variant.

### `sources/virtualization-containers/qemu/hw/sensor/trace-events`
- **Purpose:** Tracepoint declarations for TMP105 operations.
- **Important symbols/config:** `tmp105_read`, `tmp105_write`, `tmp105_write_shutdown`.
- **Dependencies:** QEMU tracing subsystem generation (`trace/trace-hw_sensor.h`).
- **Integration role:** Enables low-overhead observability of TMP105 register traffic and shutdown writes.
- **Risks:** Coverage is limited to TMP105; other sensor models lack equivalent traces in this directory.
- **Study notes:** Add tracepoints in other complex PMBus models when debugging command/page interactions.

### `sources/virtualization-containers/qemu/hw/sensor/trace.h`
- **Purpose:** Local trace include bridge for this directory.
- **Important symbols/config:** Includes generated `trace/trace-hw_sensor.h`.
- **Dependencies:** Build-time trace code generation.
- **Integration role:** Standard per-directory hook so C files can call `trace_*` macros.
- **Risks:** None substantive; correctness depends on matching `trace-events` entries.
- **Study notes:** Minimal boilerplate, but required for compile-time trace symbol resolution.

