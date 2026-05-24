# Research: sources/virtualization-containers/qemu/hw/isa/fdc37m81x-superio.c

Source group: `group-036268-6cd85b8d43e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/isa/Kconfig`
- **Purpose:** Declares ISA/southbridge-related build options and dependency graph.
- **Important config:** `ISA_BUS`, `ISA_SUPERIO`, `I82378`, `PIIX`, `VT82C686`, `LPC_ICH9`, plus Super I/O variants (`FDC37M81X`, `PC87312`, `SMC37C669`).
- **Dependency shape:** Uses `select` heavily to pull in PIC/PIT/DMA/RTC/IDE/USB/ACPI pieces.
- **Integration role:** Controls which ISA bridge/superio implementations become compilable and linkable.
- **Risks:** `select` can hide coupling and force-enable subsystems unexpectedly; comments note historical board-side creation for PIIX/ICH9 and partial `ISA_SUPERIO` usage.

### `sources/virtualization-containers/qemu/hw/isa/apm.c`
- **Purpose:** Emulates legacy APM control/status I/O (0xB2/0xB3).
- **Important symbols:** `APMState`, `apm_init()`, `apm_ioport_writeb/readb`, `vmstate_apm`.
- **Dependencies:** PCI I/O address space, migration (`VMSTATE_UINT8` for `apmc/apms`), tracepoints.
- **Integration role:** Reused by bridges (e.g., ICH9, VIA PM) to convert APM writes into ACPI/SMI behavior via callback.
- **Risks:** Byte-only semantics; callback side effects are external, so behavior depends on caller policy.

### `sources/virtualization-containers/qemu/hw/isa/fdc37m81x-superio.c`
- **Purpose:** Declares static Super I/O function counts for SMSC FDC37M81x.
- **Important symbols:** `TYPE_FDC37M81X_SUPERIO`, class init sets serial=2, parallel=1, floppy=1, ide=0.
- **Dependencies:** Generic `TYPE_ISA_SUPERIO`.
- **Integration role:** Thin specialization consumed by board/southbridge wiring.
- **Risks:** No runtime config logic; assumes fixed layout.

### `sources/virtualization-containers/qemu/hw/isa/i82378.c`
- **Purpose:** Intel 82378 PCI-to-ISA bridge emulation.
- **Important symbols:** `I82378State`, `i82378_realize`, PIC callbacks, `vmstate_i82378`.
- **Dependencies:** PCI core, ISA bus, i8259/i8254/i82374, PC speaker.
- **Integration role:** Creates ISA bus and core legacy controllers behind a PCI bridge.
- **Risks:** Minimal migrated state (mostly PCI config); correctness relies on child device migration ordering/behavior.

### `sources/virtualization-containers/qemu/hw/isa/isa-bus.c`
- **Purpose:** Core ISA bus infrastructure and helper APIs.
- **Important symbols:** global singleton `isabus`, `isa_bus_new`, `isa_bus_register_input_irqs`, `isa_register_ioport`, `isa_create_simple`, `isa_address_space(_io)`.
- **Dependencies:** qdev/qbus, memory regions, IRQ plumbing, VGA selection globals.
- **Integration role:** Shared substrate all ISA devices/bridges rely on for bus creation, IRQ routing, DMA registration, and fw path naming.
- **Risks:** Singleton bus (`Can't create a second ISA bus`) limits topology; many APIs assert on initialization ordering.

### `sources/virtualization-containers/qemu/hw/isa/isa-superio.c`
- **Purpose:** Generic Super I/O realization framework.
- **Important symbols:** `isa_superio_realize`, `ISASuperIOClass` function tables (`serial/parallel/floppy/ide`), `dc->user_creatable = false`.
- **Dependencies:** ISA child devices (serial/parallel/fdc/i8042/isa-ide), chardev globals, drive lookup, trace.
- **Integration role:** Instantiates and wires legacy peripherals according to chip-specific class callbacks/counts.
- **Risks:** Uses global legacy resources (`parallel_hds`, `serial_hd`, `drive_get`); not safe for multiple independent instances; runtime reconfiguration support is limited.

### `sources/virtualization-containers/qemu/hw/isa/lpc_ich9.c`
- **Purpose:** Full ICH9 LPC (PCI-ISA bridge) model with ACPI/SMI/IRQ routing.
- **Important symbols/config:**  
  - Chip-config block (`ich9_cc_*`) mapped via RCBA/RCRB.  
  - IRQ routing (`ich9_lpc_map_irq`, `ich9_route_intx_pin_to_irq`, PIC/APIC update paths).  
  - APM callback (`ich9_apm_ctrl_changed`) drives ACPI enable/disable + optional SMI broadcast.  
  - PMBASE/SCI handling (`ich9_lpc_pmbase_sci_update`), reset-control I/O (`ICH9_RST_CNT_IOPORT`).  
  - SMI feature negotiation via fw_cfg (`etc/smi/*`), with validation callback.
- **Dependencies:** PCI/ISA subsystems, ICH9 ACPI/PM modules, i8257, RTC, fw_cfg, AML interfaces, migration.
- **Integration role:** Central southbridge LPC function in Q35-style machines; exposes ISA bus, PM/SCI, hotplug hooks, AML, and IRQ routing contract for PCI bus.
- **Risks:** Complex routing semantics (noted PIC vs IOAPIC limitation in comments), many config-space-triggered side effects, migration subsections for optional state increase compatibility sensitivity.

### `sources/virtualization-containers/qemu/hw/isa/meson.build`
- **Purpose:** Build-unit registration for ISA sources.
- **Important config linkage:** `system_ss.add(when: 'CONFIG_*')`; `lpc_ich9.c` is in `specific_ss`.
- **Integration role:** Ties Kconfig symbols to compilation units.
- **Risks:** Mis-synced Kconfig/meson conditions can silently drop device models.

### `sources/virtualization-containers/qemu/hw/isa/pc87312.c`
- **Purpose:** National Semiconductor PC87312 Super I/O model with config registers.
- **Important symbols/config:** `REG_FER/FAR/PTR`, enable/address bits, index/data I/O protocol, `pc87312_soft_reset()` tables keyed by `config`.
- **Dependencies:** `TYPE_ISA_SUPERIO` callbacks, qdev properties (`iobase`, `config`), migration, trace.
- **Integration role:** Supplies dynamic enable/base/IRQ decisions for parallel/UART/FDC/IDE through superclass realization.
- **Risks:** Writes that change config call `reconfigure_devices()` which only reports “unsupported device reconfiguration”; runtime reprogramming is largely non-functional despite register emulation.

### `sources/virtualization-containers/qemu/hw/isa/piix.c`
- **Purpose:** PIIX3/PIIX4 PCI-ISA bridge and southbridge function assembly.
- **Important symbols:** `pci_piix_realize`, IRQ routing (`piix_set_pci_irq_level`, `piix_route_intx_pin_to_irq`), RCR reset port, `vmstate_piix3/piix4`.
- **Dependencies:** ISA bus, i8259/i8254/i8257, RTC, IDE, UHCI, optional PIIX4 PM, AML interface.
- **Integration role:** Legacy PC chipset backbone for PIIX machines; fans out multiple child functions and IRQ routing into ISA PIC.
- **Risks:** Migration ordering hacks (`post_load` path avoids raising IRQ too early); routing changes require bitmap rebuild and can be fragile with guest-written PIRQ config.

### `sources/virtualization-containers/qemu/hw/isa/smc37c669-superio.c`
- **Purpose:** Static SMC37C669 Super I/O profile.
- **Important symbols:** fixed `get_*_iobase/get_*_irq/get_*_dma`; class sets parallel=1, serial=2, floppy=1, ide=0.
- **Dependencies:** Generic `ISA_SUPERIO`.
- **Integration role:** Plug-in Super I/O variant for boards needing this fixed mapping.
- **Risks:** No dynamic config emulation; pure fixed-function behavior.

### `sources/virtualization-containers/qemu/hw/isa/trace-events`
- **Purpose:** Declares tracepoints for ISA subsystem files.
- **Important events:** Super I/O child creation, `pc87312` I/O, `apm` I/O, VIA ISA/PM/SuperIO accesses, ICH9 chip-config reads/writes.
- **Integration role:** Observability hooks used by `trace.h` and `trace_*` calls in C sources.
- **Risks:** Coverage is selective; missing traces in some critical branches can hinder debugging.

### `sources/virtualization-containers/qemu/hw/isa/trace.h`
- **Purpose:** Includes generated trace header for this directory (`trace/trace-hw_isa.h`).
- **Integration role:** Single include point enabling compile-time trace call bindings.
- **Risks:** Depends on build-generated trace artifacts being up to date.

### `sources/virtualization-containers/qemu/hw/isa/vt82c686.c`
- **Purpose:** VIA VT82C686B/VT8231 southbridge family emulation (ISA bridge + PM + Super I/O + integrated functions).
- **Important symbols/config:**  
  - `ViaPMState`: PM I/O/SMBus windows, ACPI regs/timer, embedded `APMState`.  
  - `ViaSuperIOState`: indexed config registers at 0x3F0/0x3F1 with device enable/base programming.  
  - `ViaISAState`: multifunction PCI function composition (PIC/PIT/DMA/RTC/IDE/UHCI/PM/AC97/MC97), IRQ fan-in bookkeeping (`irq_state`).
- **Dependencies:** Extensive: PCI core, ISA core, i8259/i8254/i8257, RTC, IDE/UHCI, ACPI helpers, SMBus, Super I/O helpers, trace/migration.
- **Integration role:** Provides full VIA southbridge stack and variants (82C686B vs 8231), including config-space-controlled Super I/O enable.
- **Risks:** Large multi-function coupling; IRQ source bookkeeping and config-register side effects are complex; some behavior intentionally deviates from datasheet for guest compatibility (documented in comments).

### Study Notes (cross-file)
- ISA stack layers: `isa-bus.c` (bus primitives) -> bridge models (`i82378`, `piix`, `lpc_ich9`, `vt82c686`) -> optional Super I/O families (`isa-superio` + chip subclasses) -> utility endpoints (`apm`).
- Migration focus: `vmstate_*` coverage differs by device; review subsections/`post_load` hooks when studying compatibility.
- Interrupt-routing focus area: compare PIIX vs ICH9 vs VIA mapping logic; each has distinct PIC/APIC and config-space routing behavior.


