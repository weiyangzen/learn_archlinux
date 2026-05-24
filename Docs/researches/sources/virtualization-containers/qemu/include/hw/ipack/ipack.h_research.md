# Research: sources/virtualization-containers/qemu/include/hw/ipack/ipack.h

Source group: `group-036392-4bf9a273c174`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/ipack/ipack.h`

### Purpose
Defines the QEMU QOM/QDev interface for IndustryPack bus/device emulation: bus type, device class callbacks, device instance state, VMState hook, and helper APIs for bus init and slot lookup.

### Important symbols / configuration
- `TYPE_IPACK_BUS` / `IPACK_BUS`: QOM type declaration for the IndustryPack bus.
- `struct IPackBus`:
  - `n_slots`, `free_slot`: slot-capacity/allocation tracking.
  - `set_irq`: bus-level IRQ routing callback (`qemu_irq_handler`).
- `TYPE_IPACK_DEVICE` / `IPACK_DEVICE`: QOM type declaration for IndustryPack devices.
- `struct IPackDeviceClass`:
  - Lifecycle hooks: `realize`, `unrealize`.
  - Functional callback sets by address space/region:
    - `io_read`/`io_write`
    - `id_read`/`id_write`
    - `int_read`/`int_write`
    - `mem_read16`/`mem_write16`
    - `mem_read8`/`mem_write8`
- `struct IPackDevice`:
  - `slot` (signed 32-bit slot index/assignment state).
  - `irq[2]`: INT0#/INT1# IRQ objects.
- Migration hook:
  - `extern const VMStateDescription vmstate_ipack_device;`
  - `VMSTATE_IPACK_DEVICE(...)` macro wrapper.
- Utility APIs:
  - `ipack_device_find(IPackBus *bus, int32_t slot)`
  - `ipack_bus_init(..., uint8_t n_slots, qemu_irq_handler handler)`

### Dependencies
- `hw/core/qdev.h`: `DeviceState`, `BusState`, class hooks.
- `hw/core/irq.h`: IRQ types/handlers.
- `qom/object.h`: QOM type/object declaration macros.
- Implicit dependency on QEMU migration framework via `VMStateDescription`/`VMSTATE_STRUCT`.

### Integration role
Acts as the contract layer between:
1. IndustryPack bus implementation (slot/IRQ topology),
2. IndustryPack device implementations (per-region read/write behavior),
3. QEMU core object/device/migration infrastructure.
Device models must implement class callbacks to expose hardware behavior; board/platform code initializes the bus and IRQ handler.

### Risks / sharp edges
- Callback completeness: unimplemented function pointers can cause runtime failures if call sites do not guard nulls.
- Slot management ambiguity: `slot` is signed while `n_slots` is `uint8_t`; negative or out-of-range values require careful validation downstream.
- IRQ semantics are fixed to two lines (`irq[2]`), so device variants with different interrupt models need adaptation.
- Migration compatibility depends on stable `vmstate_ipack_device` layout/versioning in corresponding source definitions.

### Study notes
- Follow-up files to inspect for behavior details:
  - implementation of `ipack_bus_init` and `ipack_device_find`,
  - definitions/defaults for class callbacks,
  - call sites for `set_irq` and `irq[2]`,
  - `vmstate_ipack_device` field schema and version handling.
- Useful mental model: this header is interface-only; hardware semantics live in concrete device/bus `.c` files.

