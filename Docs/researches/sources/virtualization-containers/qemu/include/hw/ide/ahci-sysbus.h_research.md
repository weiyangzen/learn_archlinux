# Research: sources/virtualization-containers/qemu/include/hw/ide/ahci-sysbus.h

Source group: `group-036389-8b156956850b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/ide/ahci-pci.h`
**Purpose**
Defines the QOM type and state container for PCI-mapped AHCI (`ich9-ahci`) in QEMU.

**Important symbols/config**
- `TYPE_ICH9_AHCI` / `OBJECT_DECLARE_SIMPLE_TYPE(AHCIPCIState, ICH9_AHCI)`
- `struct AHCIPCIState`: embeds `PCIDevice`, core `AHCIState`, and `IRQState irq`.

**Dependencies**
- QOM object model (`qom/object.h`)
- AHCI core state (`hw/ide/ahci.h`)
- PCI device base (`hw/pci/pci_device.h`)
- IRQ plumbing (`hw/core/irq.h`)

**Integration role**
Bridges generic AHCI logic (`AHCIState`) into a PCI device shell so board/chipset models can expose SATA AHCI via PCI.

**Risks**
- IRQ wiring mismatch between `IRQState` wrapper here and `qemu_irq` inside `AHCIState`.
- Migration/layout sensitivity from embedded struct composition.

**Study notes**
Trace corresponding `hw/ide/ahci*.c` realize/reset paths to confirm ownership of `ahci.irq` vs `irq`.

---

## `sources/virtualization-containers/qemu/include/hw/ide/ahci-sysbus.h`
**Purpose**
Declares MMIO/sysbus AHCI device forms, including a SoC-specific Allwinner variant.

**Important symbols/config**
- `TYPE_SYSBUS_AHCI`, `SysbusAHCIState` (`SysBusDevice` + `AHCIState`)
- `TYPE_ALLWINNER_AHCI`, `AllwinnerAHCIState`
- Allwinner window constants: `ALLWINNER_AHCI_MMIO_OFF` (`0x80`), `ALLWINNER_AHCI_MMIO_SIZE` (`0x80`)
- `regs[]` backing storage for Allwinner-specific register block.

**Dependencies**
- SysBus framework (`hw/core/sysbus.h`)
- AHCI core (`hw/ide/ahci.h`)
- QOM/object typing.

**Integration role**
Provides non-PCI attachment for embedded machines; Allwinner wrapper likely adds vendor register shim before/around standard AHCI MMIO.

**Risks**
- Offset/size constants are easy to break if implementation assumes different mapping.
- Vendor register emulation incompleteness can cause guest driver quirks.

**Study notes**
Inspect Allwinner read/write handlers to see which registers are pass-through vs synthetic.

---

## `sources/virtualization-containers/qemu/include/hw/ide/ahci.h`
**Purpose**
Core AHCI state definition shared by transport wrappers (PCI/sysbus).

**Important symbols/config**
- `AHCIControlRegs`: `cap`, `ghc`, `irqstatus`, `impl`, `version`
- `AHCIState`:
  - device pointer (`AHCIDevice *dev`)
  - MMIO region (`mem`)
  - index-data pair I/O port support (`idp`, `idp_offset`, `idp_index`)
  - port count (`ports`)
  - interrupt line (`qemu_irq irq`)
  - DMA address space (`AddressSpace *as`)
- API: `ahci_ide_create_devs(AHCIState *ahci, DriveInfo **hd)`.

**Dependencies**
- Memory API (`system/memory.h`)
- Forward-declared `DriveInfo`, `AHCIDevice`.

**Integration role**
Central AHCI controller model state consumed by multiple bus frontends; contains register model and memory/IRQ routing anchors.

**Risks**
- Two frontdoor styles (MMIO + IDP I/O) increase register consistency burden.
- `ports` and `impl` coherence likely critical for guest enumeration.

**Study notes**
Map this struct against AHCI spec sections (HBA global regs, Px regs likely elsewhere) and find VMState coverage.

---

## `sources/virtualization-containers/qemu/include/hw/ide/ide-bus.h`
**Purpose**
Defines the IDE bus object and core bus-level helpers.

**Important symbols/config**
- `struct IDEBus`:
  - QOM bus base (`BusState qbus`)
  - two attached devices (`master`, `slave`) and runtime states `ifs[2]`
  - bus command/irq/dma fields (`cmd`, `irq`, `dma`)
  - retry/migration support fields
  - `PortioList` mappings and VM-change hook.
- Type macro: `TYPE_IDE_BUS`
- APIs:
  - `ide_bus_init(...)`
  - `ide_bus_create_drive(...)`
  - geometry/BIOS translation helpers.

**Dependencies**
- I/O port infra (`system/ioport.h`)
- device-level IDE definitions (`ide-dev.h`)
- DMA abstraction (`ide-dma.h`)

**Integration role**
Shared foundation for ISA, PCI IDE, MMIO IDE, and AHCI-backed IDE drive objects.

**Risks**
- Retry/error state split between bus and controller wrappers can drift.
- Hotplug/state transitions interact with `vmstate` and BH scheduling.

**Study notes**
Follow `ide_bus_init` callers to compare how each controller configures `max_units`, IRQ, and DMA backend.

---

## `sources/virtualization-containers/qemu/include/hw/ide/ide-dev.h`
**Purpose**
Primary per-drive IDE/ATAPI model definitions and IDE device class/property schema.

**Important symbols/config**
- `IDEDriveKind` (`IDE_HD`, `IDE_CD`, `IDE_CFATA`)
- `enum ide_dma_cmd` includes read/write/trim/atapi.
- `struct IDEState`: large runtime state machine:
  - ATA taskfile regs + HOB fields (LBA48)
  - geometry/identify metadata
  - ATAPI event/sense/tray state
  - async I/O (`BlockAIOCB`, `QEMUIOVector`, SG list)
  - PIO buffer/transfer callbacks
  - SMART fields
  - AHCI-related `ncq_queues`
- `IDEDevice` / `IDEDeviceClass` QOM layer and user-visible properties (`serial`, `model`, `wwn`, `rotation_rate`, etc.)
- Property macro `DEFINE_IDE_DEV_PROPERTIES()`
- APIs: `ide_dev_initfn`, `ide_drive_get`.

**Dependencies**
- DMA (`system/dma.h`)
- qdev properties
- block backend layer (`hw/block/block.h`)

**Integration role**
Back-end drive logic reused by all IDE-family controllers; couples guest protocol state to QEMU block layer.

**Risks**
- High state complexity: reset/migration corner cases likely.
- Mixed ATA/ATAPI/CFATA behavior in one struct invites feature interaction bugs.
- Async I/O + timers + callbacks can create reentrancy hazards.

**Study notes**
Prioritize VMState definitions and reset paths; verify which fields are migration-stable vs transient.

---

## `sources/virtualization-containers/qemu/include/hw/ide/ide-dma.h`
**Purpose**
Abstract interface for IDE DMA engines, decoupling drive logic from controller-specific DMA mechanics.

**Important symbols/config**
- Function typedefs for DMA lifecycle (`start_dma`, `prepare_buf`, `rw_buf`, `set_inactive`, `cmd_done`, etc.)
- `IDEDMAOps` vtable
- `IDEDMA` runtime holder (`ops`, `qiov`, `aiocb`).

**Dependencies**
- AIO callback types (`qemu/aiocb.h`)
- vector I/O (`qemu/iov.h`)
- forward declarations to avoid circular includes.

**Integration role**
Allows PCI BMDMA and potentially other DMA engines to plug into common IDE command execution paths.

**Risks**
- Contract clarity between `prepare_buf/commit_buf/rw_buf` is crucial; misuse can corrupt transfers.
- Stop/reset ordering bugs may leak async requests.

**Study notes**
Read concrete ops implementations (e.g., BMDMA in `pci` path) to document expected sequencing.

---

## `sources/virtualization-containers/qemu/include/hw/ide/isa.h`
**Purpose**
Public entrypoint for ISA IDE controller instantiation.

**Important symbols/config**
- `TYPE_ISA_IDE`
- `isa_ide_init(ISABus *bus, int iobase, int iobase2, int irqnum, DriveInfo *hd0, DriveInfo *hd1)`

**Dependencies**
- QOM object typing; relies on ISA bus/device types from included headers transitively in implementation.

**Integration role**
Machine code can create classic ISA IDE channels by passing I/O port bases and IRQ.

**Risks**
- Hardcoded resource values (I/O base/IRQ) prone to conflicts if misconfigured by board code.

**Study notes**
Find standard PC machine callers to confirm legacy defaults (`0x1f0/0x3f6`, IRQ14 style patterns).

---

## `sources/virtualization-containers/qemu/include/hw/ide/mmio.h`
**Purpose**
Declares embedded-oriented MMIO IDE device interface.

**Important symbols/config**
- `TYPE_MMIO_IDE`
- Interface contract in comments:
  - sysbus IRQ 0 = IDE channel interrupt
  - MMIO region 0 = data regs
  - MMIO region 1 = status/control regs
- `mmio_ide_init_drives(DeviceState *dev, DriveInfo *hd0, DriveInfo *hd1)`

**Dependencies**
- QOM object base; implementation ties into sysbus/MMIO frameworks.

**Integration role**
Non-PCI/non-ISA exposure of IDE for SoC-style boards.

**Risks**
- Dual-region mapping means guest-visible register placement must match platform expectations exactly.

**Study notes**
Check implementation for endianness handling and region sizing compared with guest bindings.

---

## `sources/virtualization-containers/qemu/include/hw/ide/pci.h`
**Purpose**
Defines PCI IDE controller core and Bus Master DMA state/API.

**Important symbols/config**
- BMDMA status/cmd bit masks:
  - `BM_STATUS_DMAING`, `BM_STATUS_ERROR`, `BM_STATUS_INT`
  - `BM_CMD_START`, `BM_CMD_READ`
- `BMDMAState`:
  - `IDEDMA dma`
  - command/status/address regs
  - PRD traversal state (`cur_prd_*`)
  - I/O regions and IRQ
  - migration compatibility fields
  - backlink to `PCIIDEState`
- `PCIIDEState`:
  - `PCIDevice` base
  - two IDE channels (`bus[2]`)
  - two BMDMA engines (`bmdma[2]`)
  - ISA IRQ outputs, BAR regions (`bmdma_bar`, `cmd_bar`, `data_bar`)
- APIs: `bmdma_init`, register writes, `pci_ide_create_devs`, `pci_ide_update_mode`
- Externs: memory ops and VMState descriptors.

**Dependencies**
- IDE bus/DMA stack
- PCI framework
- QOM + memory region ops.

**Integration role**
Main PCI IDE implementation used by chipset devices; connects guest PCI programming model to IDE command engine and DMA.

**Risks**
- PRD parser/state bugs can cause DMA bounds issues.
- Legacy ISA IRQ compatibility plus PCI IRQ routing can desync.
- Migration fields imply historical compat behavior; easy to regress.

**Study notes**
Audit `bmdma_addr_ioport_ops` handlers and VMState serialization for status/error bit packing.

---

## `sources/virtualization-containers/qemu/include/hw/ide/piix.h`
**Purpose**
Minimal type-name declarations for Intel PIIX IDE variants.

**Important symbols/config**
- `TYPE_PIIX3_IDE`
- `TYPE_PIIX4_IDE`

**Dependencies**
No direct includes; consumed where concrete classes are defined/registered.

**Integration role**
Provides stable QOM type strings for chipset modeling and machine compatibility.

**Risks**
- Header is intentionally thin; drift risk is mainly mismatch with registration names in implementation.

**Study notes**
Locate class init/registration sites to confirm both types map to expected PCI IDs/features.

