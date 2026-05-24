# Research: sources/virtualization-containers/qemu/hw/ipack/meson.build

Source group: `group-036266-10b8117652c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/ipack/Kconfig`

- **Purpose**
  - Declares build-time feature flags for the IndustryPack subsystem (`IPACK`) and the TEWS carrier device (`TPCI200`).

- **Important symbols/configuration**
  - `config IPACK`: base boolean gate for shared IPack bus/device code.
  - `config TPCI200`: carrier device gate; `select IPACK` ensures core IPack code is included when carrier is enabled.
  - `default y if PCI_DEVICES` + `depends on PCI`: auto-enables on PCI-capable builds unless explicitly disabled.

- **Dependencies**
  - Kconfig dependency on `PCI`.
  - Logical dependency: carrier (`TPCI200`) requires core (`IPACK`).

- **Integration role**
  - Feeds Meson conditionals (`CONFIG_IPACK`, `CONFIG_TPCI200`) that compile `ipack.c` and `tpci200.c`.

- **Risks**
  - Implicit `default y` may pull this device into broad PCI builds unexpectedly.
  - If `PCI_DEVICES` policy changes globally, inclusion behavior changes here automatically.

- **Study notes**
  - This is a thin config layer; behavior is mostly in Meson + C source.

---

### `sources/virtualization-containers/qemu/hw/ipack/ipack.c`

- **Purpose**
  - Implements generic QEMU IndustryPack bus/device framework: slot management, IRQ wiring, and migration state for IPack child devices.

- **Important symbols/configuration**
  - `ipack_device_find(bus, slot)`: scans bus children and returns installed module by slot.
  - `ipack_bus_init(...)`: initializes `TYPE_IPACK_BUS`, slot count, and carrier-provided IRQ callback.
  - `ipack_device_realize(...)`:
    - auto-assigns slot from `bus->free_slot` if unset (`slot == -1`),
    - bounds-checks against `bus->n_slots`,
    - initializes two IRQ lines (`idev->irq[]`) routed to bus callback,
    - dispatches to subclass `k->realize`.
  - Property: `slot` (`DEFINE_PROP_INT32`, default `-1`).
  - VM migration: `vmstate_ipack_device` persists `slot`.
  - Type registration: abstract `TYPE_IPACK_DEVICE` + concrete `TYPE_IPACK_BUS`.

- **Dependencies**
  - QOM/qdev bus model, IRQ core (`qemu_init_irqs`), migration/vmstate, error API.
  - Requires subclass implementations via `IPackDeviceClass` hooks.

- **Integration role**
  - Shared infrastructure consumed by carrier implementations (e.g., `tpci200`) and module devices plugged onto IPack bus.

- **Risks**
  - `free_slot` monotonic increment can skip reusable slots after removals/hot-unplug patterns.
  - Slot collision prevention is minimal (no explicit duplicate-slot check besides assignment path).
  - `k->realize` is assumed non-null for concrete subclasses.

- **Study notes**
  - Key extension points are class callbacks (`realize`, `unrealize`, I/O methods defined in header/class).
  - Start with `hw/ipack/ipack.h` next for full class contract.

---

### `sources/virtualization-containers/qemu/hw/ipack/meson.build`

- **Purpose**
  - Build glue that conditionally compiles IPack sources into `system_ss`.

- **Important symbols/configuration**
  - `CONFIG_IPACK` → include `ipack.c`.
  - `CONFIG_TPCI200` → include `tpci200.c`.

- **Dependencies**
  - Consumes Kconfig-generated config symbols.

- **Integration role**
  - Enforces split between common subsystem code and specific carrier device code.

- **Risks**
  - If `CONFIG_TPCI200` is enabled but `CONFIG_IPACK` were ever not selected, link/build issues could appear; currently guarded by Kconfig `select IPACK`.

- **Study notes**
  - Simple and consistent with QEMU pattern of per-feature conditional compilation.

---

### `sources/virtualization-containers/qemu/hw/ipack/tpci200.c`

- **Purpose**
  - Emulates TEWS TPCI200 PCI IndustryPack carrier: PCI config space behavior, BAR-mapped local address spaces (LAS0-3), interrupt routing, and IP module access dispatch.

- **Important symbols/configuration**
  - `TPCI200State`: embeds `PCIDevice`, `IPackBus`, six `MemoryRegion`s (`mmio`, `io`, `las0-3`), endianness flags, per-slot control/status/IRQ latch.
  - Constants:
    - `N_MODULES=4` slot count.
    - Register/bit definitions for control/status handling (`CTRL_*`, `STATUS_*`, `REG_*`).
    - Address-space decoding masks for IP IO/ID/INT/MEM regions.
  - Endianness helpers:
    - `adjust_addr()` swaps odd/even for 8-bit big-endian accesses.
    - `adjust_value()` byte-swaps 16-bit values in big-endian mode.
  - IRQ path:
    - `tpci200_set_irq()` updates `status`, applies edge vs level policy from `ctrl[]`, and asserts/deasserts PCI IRQ.
  - Region handlers:
    - `tpci200_read/write_cfg`: local config register emulation + LAS endian bits.
    - `tpci200_read/write_las0`: board control/status regs.
    - `tpci200_read/write_las1`: per-module IO/ID/INT space dispatch via `IPackDeviceClass` callbacks.
    - `tpci200_read/write_las2`: per-module 16-bit MEM space.
    - `tpci200_read/write_las3`: per-module 8-bit MEM space.
  - Realize/class:
    - `tpci200_realize()` sets PCI IDs/caps, initializes BARs (0..5), initializes IPack bus with 4 slots and IRQ callback.
    - `tpci200_class_init()` sets vendor/device/class/subsystem IDs, description, and VMState.
  - Migration:
    - `vmstate_tpci200` persists PCI core state + endian flags + control/status/irq latch.

- **Dependencies**
  - QEMU PCI framework, MemoryRegion API, IPack core (`ipack_bus_init`, `ipack_device_find`), VM migration.
  - Relies on attached IPack child devices implementing class callbacks (`id_*`, `io_*`, `int_*`, `mem_*`).

- **Integration role**
  - Acts as concrete PCI carrier exposing IPack bus to guest software and forwarding guest accesses/interrupt semantics to attached emulated modules.

- **Risks**
  - Access-size constraints are strict per region; guest mis-sized accesses may trap/reject depending on memory API behavior.
  - Some functionality explicitly unimplemented (`REG_RESET` behavior; only logs).
  - IRQ behavior depends on subtle edge/level masking in `ctrl[]`; regressions likely if control-bit semantics change.
  - Endianness toggles are stored in local config register bits; mismatch with guest expectations can silently corrupt module register interpretation.

- **Study notes**
  - For behavioral validation, focus on LAS1/LAS2/LAS3 address decode and IRQ ACK paths (STATUS writes and INT-space reads).
  - Cross-check against `hw/ipack/ipack.h` for callback contracts and IRQ line count assumptions.

