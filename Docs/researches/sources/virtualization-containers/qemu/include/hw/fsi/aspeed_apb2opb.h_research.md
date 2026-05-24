# Research: sources/virtualization-containers/qemu/include/hw/fsi/aspeed_apb2opb.h

Source group: `group-036383-ec00436ce04e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/fsi/aspeed_apb2opb.h`
- **Purpose:** Declares the ASPEED APB-to-OPB bridge model and its internal OPB bus abstraction for QEMU’s FSI stack.
- **Important symbols/config:**
  - `TYPE_FSI_OPB`, `TYPE_OP_BUS`, `OPBus` (`BusState` + `MemoryRegion` + `AddressSpace`).
  - `TYPE_ASPEED_APB2OPB`, `AspeedAPB2OPBState`.
  - `ASPEED_APB2OPB_NR_REGS` sized from `0xe8` register window; `ASPEED_FSI_NUM` fixed at `2`.
  - State includes `regs[]`, one IRQ, `opb[2]`, and `fsi[2]` (`FSIMasterState` instances).
- **Dependencies:** `system/memory.h`, `hw/fsi/fsi-master.h`, `hw/core/sysbus.h`.
- **Integration role:** SysBus device that exposes APB-side MMIO and fans out into two OPB/FSI channels, acting as SoC glue between ASPEED host bus and IBM-style FSI master blocks.
- **Risks:** Hardcoded channel count (`2`) and register span may mismatch future SoCs; embedded `FSIMasterState` array implies tight composition coupling and potential reset/init ordering sensitivity.
- **Study notes:** Follow implementation for `iomem` ops, IRQ conditions, OPBus address-space wiring, and how each `fsi[i]` is realized/registered.

---

### `sources/virtualization-containers/qemu/include/hw/fsi/cfam.h`
- **Purpose:** Declares CFAM (Common FRU Access Macro) as an FSI slave endpoint with config space and local bus devices.
- **Important symbols/config:**
  - `TYPE_FSI_CFAM`, `FSI_CFAM(obj)`.
  - `CFAM_CONFIG_NR_REGS` = `0x28` (“P9-ism” platform-specific sizing note).
  - `FSICFAMState`: inherits `FSISlaveState`, includes `config_iomem`, main `mr`, `FSILBus lbus`, `FSIScratchPad scratchpad`.
- **Dependencies:** `system/memory.h`, `hw/fsi/fsi.h`, `hw/fsi/lbus.h`.
- **Integration role:** Concrete FSI slave device that hosts CFAM config region and an internal local bus/scratchpad peripheral.
- **Risks:** Architecture-specific assumptions (“P9-ism”) may limit portability; dual memory regions (`config_iomem` and `mr`) can cause mapping confusion if boundaries are unclear.
- **Study notes:** Verify address map split between slave control regs vs CFAM config regs; inspect how `lbus` and scratchpad are attached and accessed.

---

### `sources/virtualization-containers/qemu/include/hw/fsi/fsi-master.h`
- **Purpose:** Defines the FSI master device model, including its MMIO blocks and downstream FSI bus.
- **Important symbols/config:**
  - `TYPE_FSI_MASTER`, `FSIMasterState`.
  - `FSI_MASTER_NR_REGS` from `0x2e0` register space.
  - State members: `iomem`, `opb2fsi` memory regions, `FSIBus bus`, `regs[]`, embedded `FSICFAMState cfam`.
- **Dependencies:** `system/memory.h`, `hw/core/qdev.h`, `hw/fsi/fsi.h`, `hw/fsi/cfam.h`.
- **Integration role:** Central controller translating host-side accesses (including OPB2FSI window) into FSI transactions and exposing at least one default CFAM-attached slave structure.
- **Risks:** Embedded `cfam` suggests fixed topology; may constrain modeling of multiple/dynamic slaves. Register-size macro correctness is critical for MMIO bounds.
- **Study notes:** Confirm separation of `iomem` vs `opb2fsi` semantics and whether `FSIBus` supports additional child devices beyond embedded CFAM.

---

### `sources/virtualization-containers/qemu/include/hw/fsi/fsi.h`
- **Purpose:** Core FSI type definitions: bus and generic slave control block.
- **Important symbols/config:**
  - `BE_GENMASK(hb, lb)` for word-level bit masking via `MAKE_64BIT_MASK`.
  - `TYPE_FSI_BUS`/`FSIBus`, `TYPE_FSI_SLAVE`/`FSISlaveState`.
  - `FSI_SLAVE_CONTROL_NR_REGS` from `0x40` control register area.
  - `FSISlaveState`: `DeviceState`, `iomem`, `regs[]`.
- **Dependencies:** `system/memory.h`, `hw/core/qdev.h`, `hw/fsi/lbus.h`, `qemu/bitops.h`.
- **Integration role:** Base contracts used by master/slave concrete models (`cfam`, bridge integration).
- **Risks:** Endianness-sensitive bitmask macro usage can be misapplied if callers assume LE conventions; base slave struct is minimal and relies on subclasses for safety checks.
- **Study notes:** Track where `BE_GENMASK` is consumed and verify register bitfield definitions align with protocol spec wording.

---

### `sources/virtualization-containers/qemu/include/hw/fsi/lbus.h`
- **Purpose:** Defines local bus abstractions and a scratchpad device connected to FSI subsystems.
- **Important symbols/config:**
  - `TYPE_FSI_LBUS_DEVICE`/`FSILBusDevice` (`DeviceState` + `iomem`).
  - `TYPE_FSI_LBUS`/`FSILBus` (`BusState` + `mr`).
  - `TYPE_FSI_SCRATCHPAD`, `FSI_SCRATCHPAD_NR_REGS` = `4`, `FSIScratchPad` with `regs[4]`.
- **Dependencies:** `hw/core/qdev.h`, `qemu/units.h`, `system/memory.h`.
- **Integration role:** Provides intra-CFAM peripheral bus model and a simple register-backed peripheral used by CFAM state.
- **Risks:** Very small fixed scratchpad register file may invite out-of-range access bugs if ops are lax; unclear from header whether `qemu/units.h` constants are actually required.
- **Study notes:** Inspect implementation for LBus address decoding, device attachment API, and scratchpad read/write/reset behavior.

