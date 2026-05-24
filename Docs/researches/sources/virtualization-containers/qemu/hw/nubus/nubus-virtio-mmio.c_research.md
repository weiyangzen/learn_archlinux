# Research: sources/virtualization-containers/qemu/hw/nubus/nubus-virtio-mmio.c

Source group: `group-036294-b793248be6ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/nubus/Kconfig`
- **Purpose:** Defines `CONFIG_NUBUS` as a build-time boolean feature gate for Nubus support.
- **Important symbols/config:** `config NUBUS` (`bool`), no default or dependency declared here.
- **Dependencies:** Consumed by build logic (Meson) and higher-level machine configs that enable it.
- **Integration role:** Root toggle that controls whether Nubus subsystem objects are compiled/linked.
- **Risks:** With no explicit `depends on`, correctness relies on external Kconfig selections.
- **Study notes:** Track where `CONFIG_NUBUS`/`CONFIG_Q800` are selected to understand effective platform coverage.

### `sources/virtualization-containers/qemu/hw/nubus/mac-nubus-bridge.c`
- **Purpose:** Macintosh-specific Nubus bridge implementation that narrows exposed slot window and exports MMIO aliases.
- **Important symbols/config:** `TYPE_MAC_NUBUS_BRIDGE`, `mac_nubus_bridge_init()`, `MAC_NUBUS_FIRST_SLOT`, `MAC_NUBUS_SLOT_NB`, `NUBUS_SUPER_SLOT_SIZE`, `NUBUS_SLOT_SIZE`.
- **Dependencies:** QOM (`Object`, `TypeInfo`), SysBus MMIO registration, base `TYPE_NUBUS_BRIDGE`, Nubus memory regions from bus.
- **Integration role:** Specializes generic Nubus bridge for Mac slot layout (slots `0x9` to `0xe`), publishes two MMIO regions (`super-slot-alias`, `slot-alias`) for machine wiring.
- **Risks:** Slot mask/alias range must stay aligned with Mac constants; mismatch could expose wrong address ranges.
- **Study notes:** Compare with machine board memory map and `mac-nubus-bridge.h` constants to verify alias offsets.

### `sources/virtualization-containers/qemu/hw/nubus/meson.build`
- **Purpose:** Build manifest for Nubus subsystem sources.
- **Important symbols/config:** `nubus_ss` source set; unconditional files (`nubus-device.c`, `nubus-bus.c`, `nubus-bridge.c`, `nubus-virtio-mmio.c`); conditional `mac-nubus-bridge.c` on `CONFIG_Q800`; whole set enabled by `CONFIG_NUBUS`.
- **Dependencies:** Meson `source_set`/`system_ss`; Kconfig-generated config symbols.
- **Integration role:** Ensures generic Nubus code is compiled when Nubus is enabled, with Mac bridge only for Q800 machine target.
- **Risks:** Mis-set config symbols can silently drop required objects at link/runtime.
- **Study notes:** Validate platform expectations: `nubus-virtio-mmio.c` builds with Nubus globally, not only Mac.

### `sources/virtualization-containers/qemu/hw/nubus/nubus-bridge.c`
- **Purpose:** Defines generic Nubus bridge device type and basic bus-facing properties.
- **Important symbols/config:** `TYPE_NUBUS_BRIDGE`, `nubus_bridge_init()`, property `slot-available-mask` (`uint16`, default `0xffff`), `dc->fw_name = "nubus"`, `NUBUS_IRQS`.
- **Dependencies:** SysBus parent class, Nubus bus type (`TYPE_NUBUS_BUS`), QBus init, GPIO IRQ exports.
- **Integration role:** Creates and owns Nubus bus instance, exposes per-slot IRQ outputs to machine-level interrupt routing.
- **Risks:** Property width (`uint16`) assumes slot mask fits design; changes in slot count would require synchronized type changes.
- **Study notes:** Follow how machine code consumes `fw_name` and IRQ lines to connect Nubus interrupts.

### `sources/virtualization-containers/qemu/hw/nubus/nubus-bus.c`
- **Purpose:** Core Nubus bus implementation: memory map, bus lifecycle, slot allocation, addressing checks, and tracing of unmapped accesses.
- **Important symbols/config:**  
  - Bus init/lifecycle: `nubus_init()`, `nubus_realize()`, `nubus_unrealize()`.  
  - Regions: `nubus_mr` (4GB), `super_slot_io`, `slot_io`.  
  - Access handlers: `nubus_slot_*`, `nubus_super_slot_*` return `MEMTX_DECODE_ERROR`.  
  - Address policy: `nubus_check_address()` auto-assigns by `ctz32(slot_available_mask)` or validates explicit slot.  
  - Device path: `nubus_get_dev_path()`.
- **Dependencies:** QOM/QBus, memory API, address space API, error API, trace events, `TYPE_NUBUS_BUS`.
- **Integration role:** Central fabric that Nubus devices attach to; enforces “single Nubus bus instance” and slot ownership semantics.
- **Risks:**  
  - `nubus_find()` logic depends on object resolution semantics; comment and condition look counterintuitive and merit re-check.  
  - Unmapped reads/writes always decode-error; acceptable for strict emulation but may surprise software expecting floating bus behavior.  
  - Slot bookkeeping correctness is critical for hotplug/multi-device scenarios.
- **Study notes:** Reconcile `nubus_find()` + realize error path with QOM API docs; inspect call sites to confirm intended one-bus constraint behavior.

### `sources/virtualization-containers/qemu/hw/nubus/nubus-device.c`
- **Purpose:** Abstract base behavior for Nubus cards: IRQ raising, slot region instantiation, optional declaration ROM loading/mapping.
- **Important symbols/config:** `TYPE_NUBUS_DEVICE` (abstract), properties `slot` (default `-1`) and `romfile`, `nubus_set_irq()`, `nubus_device_realize()`, `NUBUS_DECL_ROM_MAX_SIZE`.
- **Dependencies:** Parent Nubus bus, memory region APIs, loader APIs (`get_image_size`, `load_image_size`, `qemu_find_file`), target page size alignment helpers.
- **Integration role:** Shared realize flow used by concrete Nubus devices; creates per-device super-slot and slot subregions and maps ROM at top of slot space.
- **Risks:**  
  - ROM load path and file discovery failures are runtime-fatal for device realize.  
  - ROM mapping aligns to target page size; wrong assumptions on declaration ROM placement could break guest probing.  
  - Slot range check uses `NUBUS_SLOT_NB`; machine-specific slot masks still enforced separately by bus check.
- **Study notes:** Confirm declaration ROM end-placement matches Nubus/Mac probing conventions and existing guest firmware expectations.

### `sources/virtualization-containers/qemu/hw/nubus/nubus-virtio-mmio.c`
- **Purpose:** Concrete Nubus card that hosts a Goldfish PIC plus multiple `virtio-mmio` devices behind Nubus slot MMIO space.
- **Important symbols/config:** `TYPE_NUBUS_VIRTIO_MMIO`, offsets `NUBUS_VIRTIO_MMIO_PIC_OFFSET` (`0`) and `NUBUS_VIRTIO_MMIO_DEV_OFFSET` (`0x200`), `NUBUS_VIRTIO_MMIO_NUM_DEVICES`, GPIO input `"pic-input-irq"`.
- **Dependencies:** Inherits `TYPE_NUBUS_DEVICE`; child devices `TYPE_GOLDFISH_PIC` and `TYPE_VIRTIO_MMIO`; sysbus realize/connect helpers; parent realize chaining (`device_class_set_parent_realize`).
- **Integration role:** Bridges modern virtio-mmio transport into Nubus address/IRQ model for guests using Mac Nubus environment.
- **Risks:**  
  - Hardcoded spacing (`0x200` stride) assumes per-device MMIO size/layout compatibility.  
  - IRQ fan-in through PIC is single path; miswiring breaks all virtio interrupts.  
  - Forces non-legacy virtio mode (`force-legacy=false`), requiring guest support.
- **Study notes:** Verify slot memory map capacity versus `NUM_DEVICES * 0x200 + PIC`; cross-check guest driver expectations for modern virtio-mmio.

### `sources/virtualization-containers/qemu/hw/nubus/trace-events`
- **Purpose:** Tracepoint declarations for unassigned Nubus reads/writes.
- **Important symbols/config:** `nubus_slot_read/write`, `nubus_super_slot_read/write` format strings.
- **Dependencies:** QEMU tracing infrastructure (`docs/devel/tracing.rst`), generated trace headers.
- **Integration role:** Provides observability for invalid/unmapped bus accesses during debug and bring-up.
- **Risks:** High-frequency invalid accesses can create verbose logs/perf overhead when tracing enabled.
- **Study notes:** Useful first probe when debugging missing device mappings or slot offset errors.

### `sources/virtualization-containers/qemu/hw/nubus/trace.h`
- **Purpose:** Local trace include shim for Nubus sources.
- **Important symbols/config:** Includes generated header `trace/trace-hw_nubus.h`.
- **Dependencies:** Build-time trace code generation from `trace-events`.
- **Integration role:** Standard QEMU pattern to expose typed trace callsites in Nubus C files.
- **Risks:** Build breaks if trace generation path or naming drifts from conventions.
- **Study notes:** Minimal file; trace behavior is defined in `trace-events` and tracing backend config.

