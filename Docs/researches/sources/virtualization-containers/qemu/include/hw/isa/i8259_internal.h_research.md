# Research: sources/virtualization-containers/qemu/include/hw/isa/i8259_internal.h

Source group: `group-036394-69da0b2ead8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/isa/apm.h`
- Purpose: Declares ISA APM/SMI control state and init API for the legacy APM control ports (`0xb2` command, status likely paired in impl).
- Important symbols/configuration:
  - `APM_CNT_IOPORT` and alias `ACPI_PORT_SMI_CMD` tie APM command writes to ACPI SMI command semantics.
  - `apm_ctrl_changed_t(uint32_t val, void *arg)` callback hook for control writes.
  - `APMState`: `apmc`, `apms`, callback context, and `MemoryRegion io`.
  - `apm_init(PCIDevice *dev, APMState *s, ...)` wires the device-side registration.
  - `vmstate_apm` indicates migration/VMState serialization support.
- Dependencies: `system/memory.h`; implicit dependency on `PCIDevice` type (from PCI headers/transitive includes in users).
- Integration role: Bridge from guest I/O port writes to board/chipset SMI handling via callback.
- Risks:
  - Tight coupling of legacy APM and ACPI SMI command path can hide board-specific differences.
  - Missing direct include for `PCIDevice` relies on include ordering in users.
- Study notes: Follow `apm_init` implementation and users of `vmstate_apm` to confirm exact port map, migration fields, and callback call sites.

## `sources/virtualization-containers/qemu/include/hw/isa/i8259_internal.h`
- Purpose: Internal object model and state layout for QEMU’s 8259 PIC emulation.
- Important symbols/configuration:
  - QOM type: `TYPE_PIC_COMMON`, `PICCommonState`, `PICCommonClass`.
  - Class hooks: `pre_save`, `post_load` for migration-time normalization.
  - Core PIC registers/flags in `PICCommonState`: `irr`, `imr`, `isr`, `priority_add`, `irq_base`, EOI/rotation flags, init flags, ELCR/trigger mode fields.
  - Output and mapping: `qemu_irq int_out[1]`, `master` mode marker, `iobase`, `elcr_addr`, `MemoryRegion` for base/ELCR I/O.
  - APIs: `pic_reset_common`, `i8259_init_chip`, `pic_stat_update_irq`.
- Dependencies: ISA bus/device (`hw/isa/isa.h`), interrupt controller interfaces (`hw/intc/*`), QOM.
- Integration role: Central state carrier used by concrete PIC devices (master/slave), IRQ routing endpoint for ISA IRQ lines, and migration boundary.
- Risks:
  - Many bitfield-like flags in plain bytes increase risk of subtle behavior regressions when changing init/EOI logic.
  - Save/load hooks suggest migration-sensitive derived state; missing hook updates can break live migration compatibility.
- Study notes: Read corresponding `.c` for command word decode paths and `pic_update_irq` behavior; verify ELCR handling differences between chipsets.

## `sources/virtualization-containers/qemu/include/hw/isa/isa.h`
- Purpose: Primary ISA bus/device interface for QEMU, including IRQ, I/O port registration, and ISA DMA abstraction.
- Important symbols/configuration:
  - Types: `ISADevice`, `ISABus`, `IsaDma` interface (`TYPE_ISADMA`), `ISA_NUM_IRQS=16`.
  - `IsaDmaTransferMode` and `IsaDmaTransferHandler` define DMA operation contract.
  - `IsaDmaClass` vtable: memory read/write, DREQ hold/release, scheduling, channel registration.
  - Bus fields: memory spaces (`address_space`, `address_space_io`), IRQ inputs, two DMA controllers.
  - Core APIs: bus creation/IRQ wiring (`isa_bus_new`, `isa_bus_register_input_irqs`), DMA attach/query, device create/realize helpers, IRQ getters/connectors, ISA I/O registration helpers.
- Dependencies: memory and I/O subsystems (`system/memory.h`, `system/ioport.h`), QDev/QOM core.
- Integration role: Foundation contract every ISA peripheral/chipset piece uses for instantiation, address-space mapping, and interrupt plumbing.
- Risks:
  - Convenience constructors (`isa_create_simple`) can hide error handling and lifecycle complexity.
  - `isa_register_portio_list` interleaving behavior is powerful but easy to misconfigure for overlapping ports.
- Study notes: Track call graph from machine init to `isa_bus_new` and `isa_register_ioport` to understand ownership and realize order constraints.

## `sources/virtualization-containers/qemu/include/hw/isa/pc87312.h`
- Purpose: State declaration for National Semiconductor PC87312 Super I/O device model.
- Important symbols/configuration:
  - QOM type `TYPE_PC87312`, state `PC87312State` extends `ISASuperIODevice`.
  - Config/control: `iobase`, `config`, `read_id_step`, `selected_index`, `regs[3]`.
  - Child linkage: embedded `ide.dev` pointer.
  - Port exposure via `MemoryRegion io`.
- Dependencies: generic Super I/O base (`hw/isa/superio.h`) and QOM.
- Integration role: Concrete Super I/O implementation using shared ISA Super I/O framework, likely responsible for enabling/routing internal legacy functions.
- Risks:
  - Small register array and index-driven access imply strict register protocol; off-by-one or reset mismatches can break guest probing.
  - Child device pointer management (`ide.dev`) must align with realize/reset lifecycles.
- Study notes: Inspect model implementation for index/data port protocol, function enable bits, and how it populates inherited `parallel/serial/floppy/kbc/ide` slots.

## `sources/virtualization-containers/qemu/include/hw/isa/superio.h`
- Purpose: Generic ISA Super I/O framework for devices that multiplex legacy peripherals (serial, parallel, floppy, IDE, etc.).
- Important symbols/configuration:
  - QOM type `TYPE_ISA_SUPERIO`; base device `ISASuperIODevice` extends `ISADevice`.
  - Child device slots: `parallel[]`, `serial[]`, `floppy`, `kbc`, `ide`.
  - `ISASuperIOFuncs` callback set: per-function `is_enabled`, `get_iobase`, `get_irq`, `get_dma`, with `count`.
  - `ISASuperIOClass` exposes callback groups for `parallel`, `serial`, `floppy`, `ide`, plus `parent_realize`.
  - Named concrete types advertised: `fdc37m81x-superio`, `smc37c669-superio`.
- Dependencies: system core, ISA core, QOM.
- Integration role: Reusable abstraction layer so specific Super I/O chips only provide configuration decoding and resource routing callbacks.
- Risks:
  - Callback-driven resource reporting means incomplete callback coverage can silently disable internal functions.
  - Shared slot arrays require careful synchronization with concrete chip register model.
- Study notes: Compare concrete subclasses to see expected callback semantics (when disabled, what iobase/irq/dma values are returned).

## `sources/virtualization-containers/qemu/include/hw/isa/vt82c686.h`
- Purpose: Declarations for VIA southbridge-related device types, especially AC97 audio state and IRQ helper.
- Important symbols/configuration:
  - Type names: `vt82c686b-isa`, `vt82c686b-usb-uhci`, `vt8231-isa`, `via-ac97`, `via-ide`, `via-mc97`.
  - `ViaAC97SGDChannel`: scatter-gather DMA channel bookkeeping (`stat/type/base/curr/addr/clen`).
  - `ViaAC97State` (PCI device): audio backend handle, MMIO/IO regions (`sgd`, `fm`, `midi`), output voice, one `aur` channel, codec register array (`codec_regs[128]`), `ac97_cmd`.
  - `via_isa_set_irq(PCIDevice *d, int n, int level)` for IRQ routing.
- Dependencies: PCI device framework and audio subsystem (`qemu/audio.h`).
- Integration role: Connects emulated southbridge audio/legacy functions to QEMU PCI and host audio backends; exposes IRQ control utility for ISA-side signaling.
- Risks:
  - Audio/DMA state is timing-sensitive; incorrect `SGD` progression fields can cause underrun/guest driver issues.
  - Multiple functional type IDs in one header increases coupling across southbridge subdevices.
- Study notes: Review implementation for register map coverage (`codec_regs`, `ac97_cmd`) and how `via_isa_set_irq` bridges PCI interrupt lines to chipset logic.

