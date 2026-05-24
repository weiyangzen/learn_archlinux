# Research: sources/virtualization-containers/qemu/include/hw/i3c/mock-i3c-target.h

Source group: `group-036388-4efe98cff456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/i3c/aspeed_i3c.h`
- **Purpose**: Declares the ASPEED I3C controller QOM type (`TYPE_ASPEED_I3C`) as a `SysBusDevice` wrapper that hosts multiple internal DesignWare I3C instances.
- **Important symbols/config**:
  - `ASPEED_I3C_NR_REGS` (`0x70 >> 2`): register array size for top-level ASPEED block.
  - `ASPEED_I3C_NR_DEVICES` (`6`): fixed number of embedded `DWI3C` controllers.
  - `AspeedI3CState`: contains MMIO regions (`iomem`, `iomem_container`), IRQ, top-level regs, `devices[]`, and controller `id`.
  - `aspeed_i3c_get_bus(...)`: exported accessor for a child I3C bus by index.
- **Dependencies**: Directly depends on `dw-i3c.h` (embedded controller model) and QEMU sysbus APIs.
- **Integration role**: Board/machine code can instantiate one ASPEED block and then route per-bus devices via `aspeed_i3c_get_bus`, rather than instantiating 6 standalone DW controllers manually.
- **Risks**:
  - Hard-coded `6` child devices may diverge from specific SoC variants.
  - Bus index bounds/validation is not visible in header; callers must assume implementation checks.
- **Study notes**: Follow implementation of `aspeed_i3c_get_bus` and MMIO subregion mapping to confirm how each `DWI3C` instance is exposed in address space and IRQ routing.

### `sources/virtualization-containers/qemu/include/hw/i3c/dw-i3c.h`
- **Purpose**: Defines the core DesignWare I3C controller model state, register/queue abstractions, command formats, transfer enums, and migration-visible structure.
- **Important symbols/config**:
  - `DW_I3C_NR_REGS` (`0x1000 >> 2`): large register backing store including device tables.
  - Command attribute constants (`DW_I3C_CMD_ATTR_*`) define interpretation of command-queue words.
  - Enums:
    - `DWI3CRespQueueErr`: response error codes exposed to software.
    - `DWI3CTransferState` and `DWI3CTransferStatus`: internal/on-wire transaction phases and status categories.
  - Bitfield structs for 32-bit queue entries (`DWI3CTransferCmd`, `DWI3CTransferArg`, `DWI3CShortArg`, `DWI3CAddrAssignCmd`) unified via `DWI3CCmdQueueData`.
  - `DWI3CIBIData`: temporary IBI handling state including intermediate FIFO and DISEC behavior flags.
  - `DWI3C` state: MMIO/IRQ/bus plus FIFOs (`cmd/resp/tx/rx/ibi`), config metadata (`cfg`), and `regs`.
  - `extern const VMStateDescription vmstate_dw_i3c;`: migration compatibility contract.
- **Dependencies**: `qemu/fifo32.h`, `hw/i3c/i3c.h`, `hw/core/sysbus.h`; integrates with QOM/sysbus and I3C bus layer.
- **Integration role**: Serves as reusable I3C controller core used directly or embedded by SoC wrappers (like ASPEED). It bridges guest register programming to bus-level I3C operations and IBI/queue semantics.
- **Risks**:
  - C bitfield layout can be compiler/endianness sensitive; correctness depends on explicit pack/serialization logic elsewhere.
  - Queue capacity/config (`cfg.*_capacity_bytes`) must stay consistent with FIFO sizing to avoid overflow/behavior mismatch.
  - Typo in enum constant `DW_I3C_TRANSFER_STATUS_BROACAST_CCC` can propagate API awkwardness.
- **Study notes**: Inspect source for command decode path and queue push/pop ordering, plus VMState fields to assess migration stability when adding/changing registers or FIFOs.

### `sources/virtualization-containers/qemu/include/hw/i3c/i3c.h`
- **Purpose**: Defines QEMU’s generic I3C bus/target object model, CCC identifiers, bus transfer APIs, IBI hooks, and legacy-I2C bridge helpers.
- **Important symbols/config**:
  - QOM types: `TYPE_I3C_TARGET`, `TYPE_I3C_BUS`.
  - Protocol enums:
    - `I3CEvent` (start/stop/nack lifecycle notifications).
    - `I3CCCC` with broadcast and direct CCC opcodes.
  - Macros/constants: `CCC_IS_DIRECT`, `I3C_BROADCAST (0x7e)`, `I3C_HJ_ADDR (0x02)`, `I3C_ENTDAA_SIZE (8)`.
  - `I3CTargetClass` callbacks define target behavior (`send`, `recv`, CCC handlers, matching logic, event handling).
  - `I3CTarget` state includes addressing and CCC state; PID comment clarifies required stored byte order for ENTDAA wire order.
  - `I3CBus` tracks current matched devices, CCC/ENTDAA state, and attached legacy `I2CBus`.
  - API surface includes transfer primitives, ENTDAA scan, IBI sending, and target creation/realization helpers.
- **Dependencies**: QOM/QDev (`qdev.h`, `object.h`) plus legacy I2C subsystem (`hw/i2c/i2c.h`).
- **Integration role**: Central abstraction that controller models (e.g., DW I3C) call into; target device models implement `I3CTargetClass` to participate in protocol operations.
- **Risks**:
  - Many stateful flags (`in_ccc`, `in_entdaa`, `saved_address`, per-target CCC state) imply high regression risk if transfer start/stop paths miss cleanup.
  - Mixed I3C + legacy I2C operation paths can create subtle behavior differences vs pure-I3C flows.
  - PID storage convention is non-obvious; misconfigured targets can break ENTDAA interoperability.
- **Study notes**: Prioritize `core.c` (or equivalent) for state-machine transitions: start/stop, CCC routing, ENTDAA candidate matching, and how broadcast/current device lists are maintained.

### `sources/virtualization-containers/qemu/include/hw/i3c/mock-i3c-target.h`
- **Purpose**: Declares a mock I3C target device used for testing/prototyping, with EEPROM-like private transfers, CCC handling, and delayed IBI trigger behavior.
- **Important symbols/config**:
  - `TYPE_MOCK_I3C_TARGET` QOM type.
  - `MockI3cTargetState` extends `I3CTarget` with:
    - Buffer model (`buf`, `cfg.buf_size`, `p_buf` reset-on-STOP behavior implied by comment).
    - IBI facilities (`can_ibi`, `cfg.ibi_magic`, `QEMUTimer qtimer` for delayed interrupt).
    - CCC tracking (`in_ccc`, `curr_ccc`, `ccc_byte_offset`).
- **Dependencies**: `qemu/osdep.h`, `qemu/timer.h`, and the generic I3C interface in `i3c.h`.
- **Integration role**: Test fixture target for validating controller behavior across private transfers, selected CCC probes, and IBI flows without requiring hardware-accurate target models.
- **Risks**:
  - Timer-driven IBI introduces async behavior; tests can become flaky if timing assumptions are tight.
  - Buffer pointer and size management are potential bounds-check hotspots.
  - Duplicated CCC state exists both in `I3CTarget` base and mock state; divergence bugs are possible if both are used inconsistently.
- **Study notes**: Review implementation for property registration (`ibi-magic-num`, buffer size), STOP event reset logic, and deterministic test hooks for the 1-second IBI delay.

