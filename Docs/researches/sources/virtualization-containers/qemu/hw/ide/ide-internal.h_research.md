# Research: sources/virtualization-containers/qemu/hw/ide/ide-internal.h

Source group: `group-036256-1646bf91e9f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/ide/ide-internal.h`
- **Purpose:** Internal contract for QEMU IDE subsystem (`hw/ide/*`), centralizing ATA/ATAPI constants, retry semantics, VMState macros, and cross-file function prototypes.
- **Important symbols/config:** Large opcode maps (`WIN_*`, `GPCMD_*`), register/status bits (`BUSY_STAT`, `DRQ_STAT`, `IDE_CTRL_*`), DMA sizing (`IDE_DMA_BUF_SECTORS=256`, `MAX_MULT_SECTORS=16`), retry flags (`IDE_RETRY_*`), and `ide_dma_cmd_to_retry()`.
- **Dependencies:** Pulls `hw/ide/ide-bus.h`; references QEMU block/migration/MemoryRegion APIs via declarations and types (`IDEState`, `IDEBus`, `VMStateDescription`, `MemoryRegionPortio`).
- **Integration role:** Glue layer between core IDE logic (`core.c`, `atapi.c`) and transport/controller frontends (ISA/MMIO/PCI/MacIO/SATA wrapper).
- **Risks:** Header is easy to drift from spec due to many legacy/obsolete opcodes; duplicate macro define (`WIN_SET_MAX_EXT`) and overlapped values (intentional aliases) can confuse audits.
- **Study notes:** Start from retry pipeline (`ide_dma_cmd_to_retry` + `IDEBus.error_status`) and port I/O entrypoints (`ide_ioport_*`, `ide_data_*`) to understand runtime control flow.

## `sources/virtualization-containers/qemu/hw/ide/ioport.c`
- **Purpose:** Minimal helper to register IDE primary/control port I/O regions on ISA-style spaces.
- **Important symbols/config:** `ide_init_ioport()` registers `ide_portio_list` at `iobase`, optional `ide_portio2_list` at `iobase2`.
- **Dependencies:** `isa_register_portio_list`, `ide_portio_list`, `ide_portio2_list`.
- **Integration role:** Shared by ISA and PIIX legacy-path init to wire common port handlers without duplicating registration code.
- **Risks:** Assumes PCI-ISA bridge/ISA exposure is already correct; missing checks beyond return code.
- **Study notes:** Treat this file as wiring-only; semantics live in `core.c` port callbacks declared in internal header.

## `sources/virtualization-containers/qemu/hw/ide/isa.c`
- **Purpose:** Implements ISA IDE device type (`TYPE_ISA_IDE`) with migration/reset and optional two-drive attachment.
- **Important symbols/config:** `ISAIDEState` (`bus`, `iobase`, `iobase2`, `irqnum`), defaults `0x1f0/0x3f6/14`, `vmstate_ide_isa`.
- **Dependencies:** QOM/qdev ISA framework, VMState, `ide_bus_*`, `ide_init_ioport`, `ide_bus_create_drive`.
- **Integration role:** Classic PC-compatible ISA IDE endpoint used by machine models needing non-PCI IDE.
- **Risks:** `ide_init_ioport()` return value is ignored in realize path here, so port registration failures may not surface cleanly.
- **Study notes:** Lifecycle is straightforward: `ide_bus_init` -> register ports/IRQ -> VMState -> restart callback.

## `sources/virtualization-containers/qemu/hw/ide/macio.c`
- **Purpose:** PowerMac MacIO IDE backend with DBDMA-based transfer engine and MMIO register emulation.
- **Important symbols/config:** `pmac_ide_transfer_cb`, `pmac_ide_atapi_transfer_cb`, `pmac_ide_read/write`, `dbdma_ops`, `irq_reg` behavior at offset `0x30`.
- **Dependencies:** Mac DBDMA (`hw/ppc/mac_dbdma.h`), QEMU DMA/block accounting APIs, IDE core transfer/error helpers.
- **Integration role:** Bridges IDE core to Apple-style DMA channel + MacIO MMIO programming model.
- **Risks:** Async callback state (`dma_active`, `io->processing`) is subtle; incorrect restart/length handling can deadlock guest I/O. IRQ latch semantics are OS-visible.
- **Study notes:** Trace path: DBDMA kick -> callback loops -> `dma_blk_*`/trim -> completion (`ide_atapi_cmd_ok` or IRQ/status set).

## `sources/virtualization-containers/qemu/hw/ide/meson.build`
- **Purpose:** Build-time feature gating for IDE-family controllers and shared components.
- **Important symbols/config:** Conditional inclusion via `CONFIG_IDE_*`, `CONFIG_AHCI*`; `ioport.c` reused by ISA and PIIX.
- **Dependencies:** Meson feature symbols from QEMU config system.
- **Integration role:** Defines which controller variants enter `system_ss`; controls binary footprint and target hardware support.
- **Risks:** Mis-set config flags can silently omit controllers or duplicate assumptions about shared files.
- **Study notes:** Useful map of module boundaries before diving into implementation files.

## `sources/virtualization-containers/qemu/hw/ide/mmio.c`
- **Purpose:** SysBus MMIO IDE adapter for embedded-style direct CPU-bus-attached IDE.
- **Important symbols/config:** `MMIOIDEState` (`shift`, `iomem1`, `iomem2`), register decoding by shifted address, separate status/control region.
- **Dependencies:** SysBus, MemoryRegion ops, IDE core port/data/control callbacks, VMState.
- **Integration role:** Presents legacy IDE register model through MMIO windows instead of ISA/PCI I/O ports.
- **Risks:** Address-shift property can mis-map guest register layout if board config is wrong; no strict access-size validation.
- **Study notes:** `addr & 7` split is key: data register vs command block registers.

## `sources/virtualization-containers/qemu/hw/ide/pci.c`
- **Purpose:** Shared PCI IDE logic: native/legacy mode switching and generic Bus Master DMA (BMDMA) engine with migration support.
- **Important symbols/config:** `pci_ide_update_mode`, `BMDMAState` ops (`start_dma`, `prepare_buf`, `rw_buf`, `set_inactive`, `restart_dma`, `reset`), `vmstate_bmdma`, compat bits `BM_MIGRATION_COMPAT_STATUS_BITS`.
- **Dependencies:** PCI config/IO infra, PCI DMA helpers, IDE bus/core callbacks, migration VMState framework.
- **Integration role:** Base implementation reused by PIIX/VIA/SiI3112 classes; provides common DMA semantics and retry-state migration glue.
- **Risks:** PRD walking has safety cap (one page of descriptors) but malformed guest tables still stress edge paths; migration compatibility logic is nontrivial and easy to regress.
- **Study notes:** Understand BMDMA by following `bmdma_cmd_writeb` start/stop transitions plus pre/post-load compatibility restoration.

## `sources/virtualization-containers/qemu/hw/ide/piix.c`
- **Purpose:** Intel PIIX3/PIIX4 PCI IDE controller implementation on top of shared PCI IDE + BMDMA.
- **Important symbols/config:** `piix_bmdma_ops`, `bmdma_setup_bar` (BAR4 layout), hardcoded legacy channels/IRQs in `pci_piix_init_bus`, class IDs/vendor IDs.
- **Dependencies:** PCI core, ISA IRQ helpers, shared `pci.c` helpers (`bmdma_init`, VMState).
- **Integration role:** Main PC chipset IDE controller path for many x86 machine models.
- **Risks:** Hardcoded legacy assumptions limit flexibility; port registration errors are handled, but mixed legacy/native transitions are largely outside this file.
- **Study notes:** Good reference for minimal PCI IDE realize flow using common primitives.

## `sources/virtualization-containers/qemu/hw/ide/sii3112.c`
- **Purpose:** Emulates SiI3112A PCI SATA/RAID controller by wrapping IDE/BMDMA channels behind a BAR5 MMIO register model plus BAR aliases.
- **Important symbols/config:** `SiI3112Regs` (`confstat`, `scontrol`, `sien`, `swdata`), `sii3112_reg_read/write`, IRQ OR-combine logic, PCI IDs `0x1095:0x3112`.
- **Dependencies:** Shared PCI IDE/BMDMA ops, PCI BAR aliasing, GPIO IRQ wiring.
- **Integration role:** SATA-like controller facade over IDE core, exposing controller-specific register behavior expected by guests/drivers.
- **Risks:** Many register behaviors are partial/approximate; undocumented/unused offsets return zero, which may miss edge-driver expectations.
- **Study notes:** Start with BAR mapping comments and `0x80/0xc0` passthrough to `pci_ide_*_ops` to see IDE core reuse points.

## `sources/virtualization-containers/qemu/hw/ide/trace-events`
- **Purpose:** Tracepoint schema for IDE/AHCI paths, including PIO, DMA, reset, ATAPI command flow, and controller-specific BMDMA accesses.
- **Important symbols/config:** Event groups by source file (`core.c`, `pci.c`, `piix.c`, `sii3112.c`, `via.c`, `atapi.c`, `ahci.c`); some marked verbose.
- **Dependencies:** QEMU trace generator/tooling (`trace.h` inclusion output).
- **Integration role:** Primary observability surface for debugging protocol/state-machine issues without invasive logging.
- **Risks:** Verbose events (data path dumps) can heavily impact log volume/perf when enabled.
- **Study notes:** Enable targeted subsets (`ide_*`, `bmdma_*`) first; avoid verbose packet/data events unless reproducing tricky corruption/state bugs.

## `sources/virtualization-containers/qemu/hw/ide/trace.h`
- **Purpose:** Thin include wrapper binding this directory to generated tracing header.
- **Important symbols/config:** `#include "trace/trace-hw_ide.h"`.
- **Dependencies:** Build-generated trace header from `trace-events`.
- **Integration role:** Normalizes trace include path across IDE sources.
- **Risks:** Build break if trace generation is misconfigured; otherwise trivial.
- **Study notes:** No runtime logic here.

## `sources/virtualization-containers/qemu/hw/ide/via.c`
- **Purpose:** VIA82C686B PCI IDE controller emulation with VIA-specific config-space semantics and BMDMA BAR wiring.
- **Important symbols/config:** `via_ide_reset` seeds chipset config registers (`0x40..0x68`, etc.), `via_ide_cfg_read` legacy BAR masking behavior, `via_ide_set_irq` mirrors per-channel IRQ in config bytes `0x70+`.
- **Dependencies:** PCI core, range helpers, shared PCI IDE/BMDMA ops, VIA southbridge context (`hw/isa/vt82c686.h`).
- **Integration role:** Southbridge-coupled IDE function (`user_creatable = false`) for VIA platform models.
- **Risks:** Custom config read/write behavior is guest-driver visible; regressions here can break legacy probing/mode switches. IRQ mirror bits must stay consistent with line state.
- **Study notes:** Compare with `piix.c` to isolate what is truly VIA-specific: config-space side effects and legacy BAR presentation quirks.

