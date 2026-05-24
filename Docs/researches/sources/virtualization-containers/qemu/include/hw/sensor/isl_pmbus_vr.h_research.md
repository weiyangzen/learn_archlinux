# Research: sources/virtualization-containers/qemu/include/hw/sensor/isl_pmbus_vr.h

Source group: `group-036419-eb747e4c4390`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/sensor/emc141x_regs.h`

**Purpose**
Defines fixed register addresses and identity constants for the SMSC/Microchip EMC141x temperature sensor family, used by emulation code as a register map contract.

**Important symbols/configuration**
- Device IDs: `EMC1413_DEVICE_ID` (`0x21`), `EMC1414_DEVICE_ID` (`0x25`)
- Vendor/revision identity: `MANUFACTURER_ID` (`0x5d`), `REVISION` (`0x04`)
- Register map constants:
  - Temperature readings: `EMC141X_TEMP_HIGH0/1/2/3`
  - Per-channel min/max thresholds: `TEMP_MAX_HIGH*`, `TEMP_MIN_HIGH*`
  - Identity registers: `EMC141X_DEVICE_ID` (`0xfd`), `...MANUFACTURER_ID` (`0xfe`), `...REVISION` (`0xff`)

**Dependencies**
- No includes; standalone macro header.
- Depends semantically on the external datasheet’s register layout.

**Integration role**
- Shared by device model implementation(s) to decode I2C/SMBus register accesses consistently.
- Centralizes magic numbers to keep behavior aligned across read/write handlers and tests.

**Risks**
- Register/address mistakes here propagate globally to all emulation behavior.
- Similar naming (`MANUFACTURER_ID` vs `EMC141X_MANUFACTURER_ID`) can cause accidental misuse in broader include scopes.
- No type safety or namespace isolation beyond macro prefixes.

**Study notes**
- Verify how high/low bytes and channel indexing are handled in the corresponding `.c` model.
- Check whether unsupported channels (1413 vs 1414) are gated by device ID at runtime.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/sensor/isl_pmbus_vr.h`

**Purpose**
Declares QEMU PMBus VR device type identifiers and the base state/default PMBus values for Renesas multiphase regulators (`isl69259`, `isl69260`, `raa228000`, `raa229004`).

**Important symbols/configuration**
- QOM type strings: `TYPE_ISL69259`, `TYPE_ISL69260`, `TYPE_RAA228000`, `TYPE_RAA229004`
- State object:
  - `struct ISLState { PMBusDevice parent; uint8_t ic_device_id[16]; uint8_t ic_device_id_len; }`
  - `OBJECT_DECLARE_SIMPLE_TYPE(ISLState, ISL69260)` exposes cast/type helpers.
- Default PMBus behavior/config constants:
  - Control/capability: `ISL_CAPABILITY_DEFAULT`, `ISL_OPERATION_DEFAULT`, `ISL_ON_OFF_CONFIG_DEFAULT`
  - Voltage programming/limits: `ISL_VOUT_*`
  - Fault/warn thresholds: `ISL_VOUT_OV_FAULT_LIMIT_DEFAULT`, `ISL_OT_*`, `ISL_VIN_*`, `ISL_IIN_OC_*`
  - Timing/revision/telemetry defaults: `ISL_TON_*`, `ISL_TOFF_*`, `ISL_REVISION_DEFAULT`, `ISL_READ_*`

**Dependencies**
- `hw/i2c/pmbus_device.h` for PMBus base class/protocol behavior.
- `qom/object.h` for QEMU object model macros/types.

**Integration role**
- Acts as the interface between PMBus core emulation and ISL/RAA-specific models.
- Default constants likely seed PMBus command responses and initial register state.

**Risks**
- Hardcoded defaults can diverge from real silicon variants; may affect guest power-management expectations.
- `OBJECT_DECLARE_SIMPLE_TYPE(..., ISL69260)` alongside multiple type macros suggests one primary class name; variant handling must be validated in implementation.
- Mixed units/encodings (linear PMBus formats vs plain integers) are easy to mishandle.

**Study notes**
- Cross-check how each `ISL_READ_*_DEFAULT` is encoded on the wire (raw vs converted PMBus format).
- Inspect implementation for per-device overrides vs shared defaults.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/sensor/tmp105.h`

**Purpose**
Declares the TMP105 I2C temperature sensor device state (`TMP105State`) and QOM type for QEMU emulation.

**Important symbols/configuration**
- Type/QOM: `TYPE_TMP105`, `OBJECT_DECLARE_SIMPLE_TYPE(TMP105State, TMP105)`
- Inheritance: `I2CSlave i2c` as embedded base object.
- Bus/protocol state: `len`, `buf[2]`, `pointer`
- Device runtime state:
  - `config` (precision control via bits 5/6, per comment)
  - `temperature`
  - Thresholds: `limit[2]` (low/high)
  - Alert behavior: `faults`, `alarm`, `detect_falling`
- Interrupt output: `qemu_irq pin`

**Dependencies**
- `hw/i2c/i2c.h` for I2C device base.
- `hw/sensor/tmp105_regs.h` for register enum contract.
- `qom/object.h` for object macros.

**Integration role**
- Core state container used by TMP105 emulation handlers for I2C transactions, temperature conversion, threshold/alarm logic, and IRQ signaling.

**Risks**
- Temperature/limit fields are `int16_t`; encoding/precision conversions must match TMP105 format or alarms will be wrong.
- Stateful hysteresis logic (`detect_falling`) can introduce edge-case bugs if transitions are not synchronized with register writes.
- `buf[2]` implies fixed 2-byte transfers; incorrect handling of partial/extra bytes can desync pointer/register behavior.

**Study notes**
- Review how `config` resolution bits affect conversion/rounding in implementation.
- Verify alarm clear/set semantics against TMP105 comparator/interrupt modes.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/sensor/tmp105_regs.h`

**Purpose**
Defines TMP105-compatible register indices as an enum for temperature/config/threshold register selection in I2C protocol handling.

**Important symbols/configuration**
- `typedef enum TMP105Reg`:
  - `TMP105_REG_TEMPERATURE = 0`
  - `TMP105_REG_CONFIG = 1`
  - `TMP105_REG_T_LOW = 2`
  - `TMP105_REG_T_HIGH = 3`
- Documentation lists many TMP105-register-compatible sensors (LM75/TMP100 family, etc.), signaling reuse potential.

**Dependencies**
- Standalone enum header, consumed by TMP105-like sensor implementations.

**Integration role**
- Provides canonical register IDs used by pointer register logic and read/write dispatch in TMP105-family emulations.

**Risks**
- Any mismatch with device datasheet register order breaks compatibility across all TMP105-derived models.
- Compatibility list in comments is informational only; actual emulation compatibility depends on each model’s behavior beyond register numbering.

**Study notes**
- Confirm whether all listed compatible devices are implemented via shared TMP105 logic or separate models with partial overlap.
- Trace where `TMP105Reg` values are decoded to ensure register pointer wrap/validation rules are enforced.

