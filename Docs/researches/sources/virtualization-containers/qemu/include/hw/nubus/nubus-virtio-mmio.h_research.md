# Research: sources/virtualization-containers/qemu/include/hw/nubus/nubus-virtio-mmio.h

Source group: `group-036404-b5a2feef7bdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/nubus/mac-nubus-bridge.h`

### Purpose
Defines the Mac-specific NuBus bridge device type that subclasses the generic `NubusBridge` and adds alias memory regions used for Macintosh NuBus slot mapping.

### Important symbols / configuration
- `MAC_NUBUS_FIRST_SLOT` = `0x9`
- `MAC_NUBUS_LAST_SLOT` = `0xe`
- `MAC_NUBUS_SLOT_NB` derived count (`6` slots)
- `TYPE_MAC_NUBUS_BRIDGE` (`"mac-nubus-bridge"`)
- `MacNubusBridge` struct:
  - `NubusBridge parent_obj`
  - `MemoryRegion super_slot_alias`
  - `MemoryRegion slot_alias`

These constants indicate Mac models expose a constrained NuBus slot range versus the full generic bus range.

### Dependencies
- `hw/nubus/nubus.h` for `NubusBridge` and NuBus core types
- `qom/object.h` for QOM type declaration macros (`OBJECT_DECLARE_SIMPLE_TYPE`)
- QEMU memory API via `MemoryRegion` (pulled through included headers)

### Integration role
Acts as a machine-level bridge specialization that adapts generic NuBus infrastructure to Macintosh address/slot layout, likely by aliasing generic NuBus windows into Mac-visible ranges.

### Risks / edge cases
- Slot-range mismatch risk between Mac constants (`0x9..0xe`) and generic NuBus constants (`0x0..0xf`) if callers assume full range.
- Alias region setup/order bugs can cause overlapping or incorrect address decoding.
- No API here for validation; correctness depends on implementation-side realize/init code.

### Study notes
Track where `TYPE_MAC_NUBUS_BRIDGE` is realized and how `super_slot_alias` / `slot_alias` are mapped into the machine memory map; that is where Mac-specific behavior is concretely enforced.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/nubus/nubus-virtio-mmio.h`

### Purpose
Declares a NuBus card device that hosts multiple VirtIO-MMIO endpoints for Macintosh NuBus systems.

### Important symbols / configuration
- `TYPE_NUBUS_VIRTIO_MMIO` (`"nubus-virtio-mmio"`)
- Custom class `NubusVirtioMMIODeviceClass`:
  - `DeviceClass parent_class`
  - `DeviceRealize parent_realize` (supports wrapping/chaining realize)
- `NUBUS_VIRTIO_MMIO_NUM_DEVICES` = `32`
- `NubusVirtioMMIO` struct:
  - `NubusDevice parent_obj`
  - `GoldfishPICState pic`
  - `VirtIOMMIOProxy virtio_mmio[32]`

### Dependencies
- `hw/nubus/nubus.h` for NuBus device base class
- `qom/object.h` for QOM type/class declaration
- `hw/intc/goldfish_pic.h` for embedded interrupt controller
- `hw/virtio/virtio-mmio.h` for `VirtIOMMIOProxy`

### Integration role
Bridges legacy NuBus environment to modern VirtIO by packaging many MMIO virtio transports behind one NuBus device and routing interrupts via an internal PIC.

### Risks / edge cases
- Fixed `32` device proxies may over-allocate or underfit intended usage.
- Interrupt fan-in/fan-out complexity (VirtIO device IRQs through `GoldfishPICState`) can produce misrouted IRQs if wiring is wrong.
- Realize chaining (`parent_realize`) must be correctly preserved to avoid skipped base initialization.
- Potential address-space pressure depending on how 32 MMIO windows are placed.

### Study notes
Inspect source implementing this header for:
- MMIO base/size assignment per proxy
- IRQ line mapping between `virtio_mmio[]`, PIC, and NuBus IRQs
- Whether all 32 proxies are always instantiated or conditionally enabled.

---

## FILE: `sources/virtualization-containers/qemu/include/hw/nubus/nubus.h`

### Purpose
Core NuBus subsystem header: defines bus/device/bridge QOM types, NuBus addressing constants, IRQ model, and key struct layouts shared by NuBus implementations.

### Important symbols / configuration
- Address map constants:
  - `NUBUS_SUPER_SLOT_SIZE = 0x10000000U`
  - `NUBUS_SUPER_SLOT_NB = 0xe`
  - `NUBUS_SLOT_BASE = SUPER_SLOT_SIZE * (SUPER_SLOT_NB + 1)`
  - `NUBUS_SLOT_SIZE = 0x01000000`
- Slot indexing:
  - `NUBUS_FIRST_SLOT = 0x0`, `NUBUS_LAST_SLOT = 0xf`, `NUBUS_SLOT_NB = 16`
- Interrupts:
  - `NUBUS_IRQS = 16`
- ROM declaration cap:
  - `NUBUS_DECL_ROM_MAX_SIZE = 1 * MiB`
- Types:
  - `TYPE_NUBUS_DEVICE`, `TYPE_NUBUS_BUS`, `TYPE_NUBUS_BRIDGE`
- API:
  - `void nubus_set_irq(NubusDevice *nd, int level);`

### Struct highlights
- `NubusBus`:
  - `AddressSpace nubus_as`, root `MemoryRegion nubus_mr`
  - `super_slot_io`, `slot_io` windows
  - `slot_available_mask`
  - `qemu_irq irqs[16]`
- `NubusDevice`:
  - `slot` selection
  - per-device memory regions (`super_slot_mem`, `slot_mem`)
  - ROM support (`romfile`, `decl_rom`)
- `NubusBridge`:
  - `SysBusDevice` + embedded `NubusBus`

### Dependencies
- QEMU core device/bus framework: `qdev-properties.h`, `sysbus.h`
- Address-space support: `system/address-spaces.h`
- QOM declarations: `qom/object.h`
- Units macro (`MiB`) from `qemu/units.h`

### Integration role
This is the contract layer for all NuBus components: bridges expose a NuBus bus, cards subclass `NubusDevice`, machine code wires bus memory regions/IRQs, and device models use shared constants for slot decoding and ROM behavior.

### Risks / edge cases
- Large fixed address constants can overflow if reused with wrong integer widths in implementation.
- `slot_available_mask` capacity vs slot count must stay consistent (currently 16 slots fits `uint16_t`).
- Device `slot` is `int32_t`; invalid values require implementation-side validation.
- ROM size limit exists but enforcement is outside this header.

### Study notes
Follow implementations of:
- NuBus bus initialization (`nubus_mr`, alias windows, address space creation)
- Slot assignment and conflict checks using `slot_available_mask`
- `nubus_set_irq()` routing semantics (edge/level behavior and IRQ index mapping).

