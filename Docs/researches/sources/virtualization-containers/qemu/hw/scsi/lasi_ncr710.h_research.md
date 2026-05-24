# Research: sources/virtualization-containers/qemu/hw/scsi/lasi_ncr710.h

Source group: `group-036318-28638a0b82bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/scsi/Kconfig`
- **Purpose:** Declares build-time feature switches for QEMU SCSI host adapters and related virtio/vhost SCSI backends.
- **Important symbols/config:** `SCSI` is the umbrella bool; controller flags include `LSI_SCSI_PCI`, `NCR710_SCSI`, `MPTSAS_SCSI_PCI`, `MEGASAS_SCSI_PCI`, `VMW_PVSCSI_SCSI_PCI`, `ESP`, `ESP_PCI`; platform/backends include `SPAPR_VSCSI`, `VIRTIO_SCSI`, `VHOST_SCSI_COMMON`, `VHOST_SCSI`, `VHOST_USER_SCSI`.
- **Dependencies:** Mostly `depends on PCI` for PCI HBAs; `NCR710_SCSI` defaults with `LASI`; `SPAPR_VSCSI` depends on `PSERIES`; vhost options depend on `VIRTIO` plus `VHOST_KERNEL` or `VHOST_USER && LINUX`.
- **Integration role:** Drives which SCSI source files are compiled (paired with `meson.build`) and which device models are exposed on a target build.
- **Risks:** Default-`y` settings can unintentionally increase device surface area; subtle enablement differences (`select` vs `depends on`) can cause surprising transitive inclusion.
- **Study notes:** Track each symbol to `hw/scsi/meson.build` `when: CONFIG_*` clauses to understand actual compilation effects.

## FILE: `sources/virtualization-containers/qemu/hw/scsi/emulation.c`
- **Purpose:** Builds SCSI Block Limits VPD page payload from `SCSIBlockLimits`.
- **Important symbols/config:** `scsi_emulate_block_limits()`, fixed output size `0x3c`, fields like `wsnz`, `max_io_sectors`, `min_io_size`, `opt_io_size`, unmap-related limits.
- **Dependencies:** Uses QEMU endian helpers (`stw_be_p`, `stl_be_p`) and `MIN`; depends on struct definition from `hw/scsi/emulation.h`.
- **Integration role:** Shared utility likely used by SCSI device emulations when answering INQUIRY/VPD block-limits requests.
- **Risks:** Correctness depends on caller-provided `SCSIBlockLimits`; if `max_io_sectors==0`, max transfer length field is left zero while other fields still set, which guests may interpret differently.
- **Study notes:** Compare offsets with SBC block limits VPD format to validate field layout and semantics for discard/write-same reporting.

## FILE: `sources/virtualization-containers/qemu/hw/scsi/esp-pci.c`
- **Purpose:** PCI wrapper for ESP/NCR53C9x SCSI core, emulating AMD Am53c974 and Tekram DC-390 behavior.
- **Important symbols/config:** `PCIESPState`, DMA registers (`DMA_CMD`, `DMA_STAT`, etc.), command handlers (`idle/blast/abort/start`), I/O ops (`esp_pci_io_read/write`), DMA engine (`esp_pci_dma_memory_rw`), type names `am53c974` and `dc390`.
- **Dependencies:** `ESPState` core from `esp.c`; PCI framework; EEPROM93xx for DC-390 config emulation; migration via `vmstate_esp_pci_scsi`.
- **Integration role:** Connects guest PCI register/DMA behavior to generic ESP command/data flow; exposes conventional PCI SCSI adapters and optional EEPROM-backed variant.
- **Risks:** Several behaviors intentionally unimplemented (`BLAST`, MDL mode); partial-width MMIO access is emulated via read-modify-write and may hide guest quirks; IRQ timing is carefully patched for Linux expectations.
- **Study notes:** Focus on DMA command sequencing and the irq path (`esp_irq_handler` + `esp_pci_update_irq`) to understand guest-visible completion ordering.

## FILE: `sources/virtualization-containers/qemu/hw/scsi/esp.c`
- **Purpose:** Core emulation of ESP/NCR53C9x SCSI controller logic, used by sysbus and PCI frontends.
- **Important symbols/config:** Phase/state machinery (`STAT_*`, `esp_set_phase`), command execution (`esp_run_cmd`), DMA/non-DMA transfer engines (`esp_do_dma`, `esp_do_nodma`), FIFO handling, IRQ/DRQ signaling, migration (`vmstate_esp` versioned up to 8).
- **Dependencies:** QEMU SCSI layer (`scsi_req_*`), FIFO utilities, IRQ/gpio/sysbus, `trace`, vmstate migration framework.
- **Integration role:** Central protocol engine that handles SCSI command phases and data movement; frontends supply bus wiring and DMA callbacks.
- **Risks:** Complex async state transitions between guest command writes, DMA enable gating, and SCSI callbacks are bug-prone; compatibility hacks for old guests are intentionally preserved; migration compatibility branches add maintenance risk.
- **Study notes:** Read in order: register read/write paths, command dispatch, transfer callbacks (`esp_transfer_data`, `esp_command_complete`), then migration conversion logic (`esp_post_load`).

## FILE: `sources/virtualization-containers/qemu/hw/scsi/lasi_ncr710.c`
- **Purpose:** HP PARISC LASI wrapper around NCR53C710 core, presenting LASI-specific register map and forwarding to NCR710 implementation.
- **Important symbols/config:** LASI identity/version constants, MMIO translation (`addr >= 0x100` forwarded), byte-lane XOR for 1-byte access, bus callbacks forwarding to `ncr710_*`, `lasi_ncr710_handle_legacy_cmdline`.
- **Dependencies:** `ncr53c710` core state and VMState, sysbus device framework, global memory address space, SCSI bus, timers.
- **Integration role:** Adapts platform MMIO semantics and IRQ wiring for PARISC machines while reusing generic NCR710 command/data logic.
- **Risks:** Endianness and byte-lane translation (`ncr_addr ^= 3` for byte accesses) is subtle and easy to regress; wrapper duplicates some multi-byte composition logic that must stay aligned with core register semantics.
- **Study notes:** Validate LASI-visible offsets (`0x00`, `0x08`, `0x100+`) against machine model docs; test byte/word/dword reads across forwarded register boundaries.

## FILE: `sources/virtualization-containers/qemu/hw/scsi/lasi_ncr710.h`
- **Purpose:** Public interface and constants for LASI NCR710 wrapper state.
- **Important symbols/config:** `TYPE_LASI_NCR710`, `LasiNCR710State` embedding `NCR710State`, LASI offsets/constants, exported APIs `lasi_ncr710_init()` and `lasi_ncr710_handle_legacy_cmdline()`.
- **Dependencies:** SysBus base types, SCSI/NCR710 headers, memory attribute headers.
- **Integration role:** Defines structure contract used by machine code and wrapper implementation.
- **Risks:** Constant definitions for register bits/offsets must stay synchronized with both wrapper logic and NCR710 expectations.
- **Study notes:** Use this header as a map when reading `lasi_ncr710.c`; identify which macros are currently active vs future-facing placeholders.

## FILE: `sources/virtualization-containers/qemu/hw/scsi/lsi53c895a.c`
- **Purpose:** Full emulation of LSI53C895A/53C810 PCI SCSI HBA including SCRIPTS processor, register model, DMA, reselection, and SCSI phase/message handling.
- **Important symbols/config:** Large `LSIState` register/state struct; SCRIPTS interpreter (`lsi_execute_script`); request queueing (`lsi_request` list, pending/reselect flow); register MMIO/IO handlers; migration state `vmstate_lsi_scsi`; two types `lsi53c895a` and `lsi53c810`.
- **Dependencies:** PCI device framework, QEMU SCSI core, DMA helpers/address spaces, timers, migration, tracing.
- **Integration role:** Provides a widely used legacy PCI SCSI HBA with substantial guest-driver compatibility behavior (Linux/Windows/FreeBSD notes in code).
- **Risks:** Very high complexity state machine; known limitations/unimplemented features (target mode, some queueing modes, timers); anti-reentrancy safeguards indicate historical vulnerability/perf issues; LUN support marked buggy (`max_lun = 0`).
- **Study notes:** Prioritize understanding interrupt/update path, SCRIPTS execution loop limits (`LSI_MAX_INSN`, reentrancy cap), and request lifecycle (`new -> queue -> transfer -> complete/orphan`).

## FILE: `sources/virtualization-containers/qemu/hw/scsi/megasas.c`
- **Purpose:** Emulates LSI MegaRAID SAS controllers (gen1/gen2) with MFI frame processing, RAID/JBOD semantics, SCSI passthrough, DCMD control plane, and MSI/MSI-X/INTx notification.
- **Important symbols/config:** `MegasasState`, `MegasasCmd`, frame queue management, SGL mapping (`megasas_map_sgl`), command dispatch (`megasas_handle_frame`), many DCMD handlers (controller info, PD/LD list/info, config read, events), properties (`max_sge`, `max_cmds`, `use_jbod`, `msi`, `msix`), device variants `megasas` and `megasas-gen2`.
- **Dependencies:** PCI + MSI/MSI-X, QEMU SCSI bus and SG helpers, DMA mapping/read-write helpers, MFI protocol structs from `mfi.h`, migration.
- **Integration role:** High-level RAID HBA model translating guest MFI firmware commands into QEMU SCSI operations and synthetic firmware metadata.
- **Risks:** Many DCMDs are stubs/dummies; frame mapping/queue accounting errors can break guest driver flow; asynchronous internal DCMD chains (inquiry-based PD/LD info) are stateful and sensitive; reset/interrupt handling differs across INTx/MSI/MSI-X paths.
- **Study notes:** Start with frame lifecycle (`enqueue -> dispatch -> complete`), then DCMD table coverage, then SCSI I/O path (`handle_scsi`/`handle_io` + completion callbacks).

## FILE: `sources/virtualization-containers/qemu/hw/scsi/meson.build`
- **Purpose:** Build graph for SCSI subsystem sources and conditional inclusion by config symbols.
- **Important symbols/config:** Source sets `scsi_ss`, `specific_scsi_ss`, `virtio_scsi_ss`; `when: CONFIG_*` gates matching Kconfig; unconditional base files include `emulation.c`, `scsi-bus.c`, `scsi-disk.c`, `scsi-generic.c`.
- **Dependencies:** Consumes Kconfig-generated config symbols (`CONFIG_ESP`, `CONFIG_LSI_SCSI_PCI`, etc.) and feeds `system_ss`/`specific_ss`.
- **Integration role:** Concrete link between configuration and compilation; determines which controller emulations end up in binaries.
- **Risks:** Mismatch between Kconfig and meson gates can silently omit/over-include devices; virtio/vhost layering depends on `add_all` ordering and common source inclusion.
- **Study notes:** Cross-check every `CONFIG_*` here against `hw/scsi/Kconfig` to verify no orphaned or dead feature flags.

