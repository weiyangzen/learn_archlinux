# Research: sources/virtualization-containers/qemu/hw/ide/ahci-allwinner.c

Source group: `group-036255-a9bb59d4cfa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/ide/Kconfig`
- **Purpose:** Build-time feature graph for IDE/AHCI components in QEMU (`IDE_CORE`, bus/device layers, PCI/ISA/sysbus variants, specific controllers).
- **Important symbols/config:**  
  `IDE_BUS -> IDE_CORE`; `IDE_DEV` depends on `IDE_BUS`; `IDE_PCI/IDE_ISA` select bus+dev; `AHCI` selects IDE bus/dev; `AHCI_ICH9` depends on PCI and defaults on with `PCI_DEVICES`; `IDE_CF` defaults on if `IDE_BUS`.
- **Dependencies:** Kconfig dependencies on top-level `PCI`, `ISA_BUS`, `PCI_DEVICES`.
- **Integration role:** Controls which source files/types are compiled and exposed to machine models.
- **Risks:** Broad `select` chains can pull in more than expected; default-enabled options (`AHCI_ICH9`, `IDE_CF`) may affect footprint/test matrix.
- **Study notes:** Start here to map which controller backends are intended for which bus families before diving into C code paths.

## `sources/virtualization-containers/qemu/hw/ide/ahci-allwinner.c`
- **Purpose:** Vendor-specific wrapper for Allwinner AHCI on top of generic sysbus AHCI.
- **Important symbols/config:** `AllwinnerAHCIState`, extra MMIO register window (`ALLWINNER_AHCI_MMIO_*`), per-register quirks in `allwinner_ahci_mem_read()`.
- **Dependencies:** `hw/ide/ahci-sysbus.h`, VM migration (`vmstate_allwinner_ahci`), QEMU memory region APIs.
- **Integration role:** Adds SoC-specific register block as subregion of generic AHCI memory region; preserves vendor regs across migration.
- **Risks:** No bounds checks on `a->regs[addr/4]` in shown handlers; duplicate offset defines (`IDR` and `RWCR` both 0xfc) need careful interpretation against hardware docs.
- **Study notes:** Compare this file with generic `ahci.c` MMIO to understand what is emulated as true behavior vs compatibility stubs.

## `sources/virtualization-containers/qemu/hw/ide/ahci-internal.h`
- **Purpose:** Internal AHCI contract: register enums, bitfields, constants, wire structs, AHCI/NCQ state structs, core function prototypes.
- **Important symbols/config:**  
  Limits (`AHCI_MAX_PORTS`, `AHCI_MAX_CMDS`, `AHCI_MAX_SG`), host/port register enums, IRQ bit enums, FIS offsets/types, `AHCIDevice`, `NCQTransferState`, `NCQFrame`.
- **Dependencies:** Public `hw/ide/ahci.h`, shared IDE internals (`ide-internal.h`), migration macros.
- **Integration role:** Single source of truth for ahci core + PCI/sysbus backends and migration layout.
- **Risks:** Many protocol constants are fragile; mismatches with SATA/AHCI specs can break guest drivers subtly.
- **Study notes:** Keep this open while reading `ahci.c`; most magic values there map directly to these symbols.

## `sources/virtualization-containers/qemu/hw/ide/ahci-sysbus.c`
- **Purpose:** SysBus device wrapper around generic `AHCIState`.
- **Important symbols/config:** `TYPE_SYSBUS_AHCI`, property `num-ports` (default 1), vmstate wrapper (`VMSTATE_AHCI`), reset/realize hooks.
- **Dependencies:** `address_space_memory`, `ahci_init/realize/reset`.
- **Integration role:** Exposes AHCI as MMIO+IRQ sysbus device for non-PCI machine models; parent type for Allwinner variant.
- **Risks:** Minimal policy here; correctness mostly delegated to `ahci.c`, so port-count/property validation is key.
- **Study notes:** Good entry point for understanding object model layering before PCI-specific wrappers.

## `sources/virtualization-containers/qemu/hw/ide/ahci.c`
- **Purpose:** Core AHCI HBA emulation: MMIO register handling, command processing, NCQ, DMA/PIO data paths, IRQs, reset, migration state.
- **Important symbols/config:**  
  `ahci_mem_read/write`, `ahci_port_read/write`, `check_cmd/handle_cmd`, `process_ncq_command`, `ahci_populate_sglist`, `ahci_cmd_done`, `vmstate_ahci*`, post-load rebind logic.
- **Dependencies:** IDE core (`ide-internal.h` command execution + DMA callbacks), block layer (`dma_blk_read/write`), QEMU IRQ/memory/migration APIs.
- **Integration role:** Central bridge between guest AHCI register semantics and backend IDE/block execution.
- **Risks:**  
  Uses guest-provided DMA pointers/PRDTs heavily; malformed tables drive many error paths.  
  Known simplifications/hacks are documented in comments (e.g., initial D2H handling, BAR sizing).  
  Migration post-load must reconstruct mapped buffers and halted NCQ state correctly.
- **Study notes:** Tracepoints are extensive; use them to follow PxCI/PxSACT/FIS/IRQ ordering for hard bugs.

## `sources/virtualization-containers/qemu/hw/ide/atapi.c`
- **Purpose:** ATAPI packet-command layer (mostly CD/DVD behavior) over IDE state machine.
- **Important symbols/config:** Command handlers (`cmd_inquiry`, `cmd_read_cd`, `cmd_mode_sense`, etc.), command table with flags (`ALLOW_UA`, `CHECK_READY`, `NONDATA`, `CONDDATA`), transfer orchestration in `ide_atapi_cmd_reply_end`.
- **Dependencies:** SCSI/MMC constants, block backend I/O, IDE transport callbacks (`ide_transfer_start`, DMA hooks).
- **Integration role:** Converts ATAPI CDBs into data/status/sense responses while honoring IDE DRQ/IRQ/BCL behavior.
- **Risks:** Many protocol corner cases; several TODO/FIXME comments indicate partial feature coverage (DVD structures, async GESN mode, BCL defaults).
- **Study notes:** For guest compatibility issues, inspect command flag gating + UNIT ATTENTION flow first.

## `sources/virtualization-containers/qemu/hw/ide/cf.c`
- **Purpose:** Registers `ide-cf` device type (CompactFlash/CF-ATA personality).
- **Important symbols/config:** `ide_cf_realize` calls `ide_dev_initfn(..., IDE_CFATA)`, CHS and BIOS translation properties.
- **Dependencies:** Generic IDE device framework (`ide-dev.h`), block CHS property helpers.
- **Integration role:** Thin type layer selecting CF behavior implemented mostly in `core.c`/`ide-dev.c`.
- **Risks:** Minimal local logic; behavior risk mostly from shared CF command handling in core.
- **Study notes:** Use together with CF branches in `core.c` (`ide_cfata_identify`, metadata commands).

## `sources/virtualization-containers/qemu/hw/ide/cmd646.c`
- **Purpose:** PCI IDE controller emulation for CMD646 (dual channel, bus-master DMA with controller-specific regs).
- **Important symbols/config:** PCI config regs (`CFR`, `MRDMODE`, `ARTTIM23`, `UDIDETCR*`), custom BMDMA ops, channel IRQ aggregation/masking, optional `secondary` property.
- **Dependencies:** PCI core, generic PCI-IDE/BMDMA helpers, IDE bus core.
- **Integration role:** Hardware-facing wrapper translating controller register behavior into shared IDE bus/DMA machinery.
- **Risks:** Interrupt state is mirrored across multiple status regs; desync bugs are possible if write semantics differ from silicon.
- **Study notes:** Validate IRQ behavior by tracking `cmd646_update_{dma,udma}_interrupts()` and W1C masks together.

## `sources/virtualization-containers/qemu/hw/ide/core.c`
- **Purpose:** Main IDE engine: ATA command decode/dispatch, PIO/DMA data paths, IDENTIFY data synthesis, SMART/CF extensions, reset/error/retry logic, migration state.
- **Important symbols/config:**  
  `ide_cmd_table` + per-command handlers, `ide_bus_exec_cmd`, `ide_transfer_*`, `ide_dma_cb`, `ide_handle_rw_error`, `ide_reset`, `ide_init_drive`, VMState blocks (`vmstate_ide_drive`, `vmstate_ide_bus`).
- **Dependencies:** Block backend APIs, timers/BH/coroutines, IDE DMA provider interface, ATAPI sublayer.
- **Integration role:** Core protocol implementation used by all frontends (PCI IDE, AHCI, ISA, CF, ATAPI).
- **Risks:**  
  Large state machine with async callbacks and retries (`IDE_RETRY_*`) is migration- and reentrancy-sensitive.  
  Legacy compatibility hacks (e.g., Win2k timer delay) can affect timing-dependent guests.  
  Feature toggles (write cache, LBA48, TRIM) update identify data and runtime paths and must stay coherent.
- **Study notes:** Build a mental model around `status/error/DRQ/BUSY` transitions; most bugs are ordering/state bugs, not pure I/O bugs.

## `sources/virtualization-containers/qemu/hw/ide/ich.c`
- **Purpose:** Intel ICH9 AHCI PCI device model using generic AHCI core.
- **Important symbols/config:** BAR layout (`IDP` BAR4, AHCI mem BAR5), MSI capability, SATA capability block, fixed 6 ports, device IDs/class codes.
- **Dependencies:** PCI/MSI framework, `ahci.c` core, `ahci-pci.h`.
- **Integration role:** Presents widely expected AHCI PCI identity/behavior for x86 guests while delegating command engine to AHCI core.
- **Risks:** Capability ordering and offsets are intentionally hardware-specific; guest drivers can be sensitive to deviation.
- **Study notes:** Compare realized config space values with comments/lspci dump to debug guest probe issues.

## `sources/virtualization-containers/qemu/hw/ide/ide-bus.c`
- **Purpose:** QOM bus-level glue for IDE: bus type registration, lifecycle hooks, firmware path generation, drive creation helper.
- **Important symbols/config:** `TYPE_IDE_BUS`, `ide_bus_init`, `ide_bus_create_drive`, `idebus_get_fw_dev_path`, geometry query helpers.
- **Dependencies:** QOM bus framework, block/legacy drive plumbing.
- **Integration role:** Connects controller devices to child IDE devices (`ide-hd`/`ide-cd`) and boot firmware paths.
- **Risks:** Unrealize must unregister vmstate handler (`ibus->vmstate`) to avoid stale callbacks.
- **Study notes:** Good place to understand how legacy `DriveInfo` gets turned into qdev children.

## `sources/virtualization-containers/qemu/hw/ide/ide-dev.c`
- **Purpose:** IDE device object layer: realize-time unit allocation, backend validation, and specific `ide-hd`/`ide-cd`/base class registration.
- **Important symbols/config:** `ide_qdev_realize`, `ide_dev_initfn`, properties (`unit`, `win2k-install-hack`, CHS, bootindex, rotation_rate), bus slot ownership (`master`/`slave`).
- **Dependencies:** Block config helpers (`blkconf_*`), bootindex/fw registration, IDE core init (`ide_init_drive`).
- **Integration role:** Entry path from machine/qdev config to initialized `IDEState`.
- **Risks:** Strict constraints (logical block size must be 512; discard granularity effectively fixed) can fail user configs; unit collision handling is explicit and fatal for duplicates.
- **Study notes:** For startup errors, check this file first; most user-facing validation and error messages originate here.

