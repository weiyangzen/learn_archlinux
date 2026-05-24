# Research: sources/virtualization-containers/qemu/hw/block/fdc-internal.h

Source group: `group-036224-1e86d89683dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/block/Kconfig`
- **Purpose:** Defines build-time feature switches for `hw/block` devices (FDC variants, pflash, SPI NOR, virtio block).
- **Important config symbols:** `FDC`, `FDC_ISA` (`depends on ISA_BUS`), `FDC_SYSBUS`, `SSI_M25P80`, `PFLASH_CFI01`, `PFLASH_CFI02`, `VIRTIO_BLK`, `VHOST_USER_BLK`, `SWIM`.
- **Dependency shape:** `FDC_ISA`/`FDC_SYSBUS` both `select FDC`; `VIRTIO_BLK` depends on `VIRTIO`; `VHOST_USER_BLK` depends on `VIRTIO && VHOST_USER && LINUX` and defaults on with `VIRTIO_PCI`.
- **Integration role:** Drives which C files are compiled/enabled (paired with `meson.build` conditionals).
- **Risks:** Kconfig/meson conditional drift can silently remove device implementations from builds.

## FILE: `sources/virtualization-containers/qemu/hw/block/block.c`
- **Purpose:** Shared helpers for block-backed device models (size checking, bulk read, backend option normalization).
- **Important symbols:** `blk_pread_nonzeroes()`, `blk_check_size_and_read_all()`, `blkconf_blocksizes()`, `blkconf_apply_backend_options()`, `blkconf_geometry()`.
- **Key behavior:** Skips reading zero extents via `bdrv_block_status`; enforces exact backend size for persistence-style devices; validates logical/physical/min/opt/discard sizing constraints.
- **Dependencies:** `BlockBackend`, `BlockDriverState`, qdev/device naming APIs, block accounting, migration CPR (`cpr_is_incoming()` short-circuit).
- **Integration role:** Used by SPI flash/pflash/floppy-like models to standardize backend perms and geometry handling.
- **Risks:** Hard `assert(size <= BDRV_REQUEST_MAX_BYTES)` for full-image reads; geometry/block-size validation failures can be user-config sharp edges.
- **Study notes:** This is the canonical “backend policy” layer for many hw/block devices.

## FILE: `sources/virtualization-containers/qemu/hw/block/cdrom.c`
- **Purpose:** ATAPI CD-ROM TOC construction helpers.
- **Important symbols:** `lba_to_msf()`, `cdrom_read_toc()`, `cdrom_read_toc_raw()`.
- **Key behavior:** Converts LBA to MSF with +150 frame offset; emits standard and raw TOC layouts; supports `msf` or LBA output encoding.
- **Dependencies:** endian helpers (`stw_be_p`, `stl_be_p`), minimal SCSI include.
- **Integration role:** Utility functions consumed by ATAPI/IDE emulation paths.
- **Risks:** Buffer length is caller-managed; legacy comments indicate ATAPI logic is split with `ide.c`, so behavior is historically coupled.
- **Study notes:** Narrow utility module, but compatibility-sensitive due to guest TOC expectations.

## FILE: `sources/virtualization-containers/qemu/hw/block/fdc-internal.h`
- **Purpose:** Internal data model and API surface for Intel 82078 floppy controller core.
- **Important symbols:** `FDrive`, `FDCtrl`, `FDFormat`, `FDriveRate`, `FDriveSize`, `fd_formats[]`, `vmstate_fdc`, `fdctrl_read/write/reset/realize_common`, `fdctrl_transfer_handler`.
- **Dependencies:** `hw/block/block.h`, public `fdc.h`, block QAPI types.
- **Integration role:** Shared contract between core (`fdc.c`) and bus frontends (`fdc-isa.c`, `fdc-sysbus.c`).
- **Risks:** Struct layout/fields are migration-critical; many bit-level status fields increase regression risk during refactors.
- **Study notes:** Read this first to map controller/drive state before diving into `fdc.c`.

## FILE: `sources/virtualization-containers/qemu/hw/block/fdc-isa.c`
- **Purpose:** ISA bus wrapper for FDC core, including I/O port mapping, DMA hookup, ACPI AML generation.
- **Important symbols:** `FDCtrlISABus`, `isabus_fdc_realize()`, `fdc_portio_list`, `build_fdc_aml()`, `vmstate_isa_fdc`, `isa_fdc_properties`.
- **Dependencies:** ISA bus APIs, `IsaDmaClass`, ACPI AML interface, migration vmstate, FDC core internals.
- **Integration role:** Exposes `TYPE_ISA_FDC` device with configurable `iobase/irq/dma/fdtypeA/fdtypeB/fallback`.
- **Risks:** Fails realize if ISA DMA controller unavailable when DMA requested; ACPI floppy descriptors rely on format-table assumptions.
- **Study notes:** AML helpers (`_FDI`, `_FDE`) are compatibility glue with firmware/guest expectations.

## FILE: `sources/virtualization-containers/qemu/hw/block/fdc-sysbus.c`
- **Purpose:** SysBus variants of FDC (`sysbus-fdc`, `sun-fdtwo`) with MMIO register exposure.
- **Important symbols:** `FDCtrlSysBus`, `fdctrl_mem_ops`, `fdctrl_mem_strict_ops`, `fdctrl_init_sysbus()`, `sun4m_fdctrl_init()`.
- **Dependencies:** SysBus/MMIO APIs, FDC core, vmstate, trace.
- **Integration role:** Board-level attachment path for non-ISA machines; `sun-fdtwo` uses strict 1-byte I/O access policy.
- **Risks:** DMA intentionally unsupported (`dma_chann = -1`); board code must handle terminal count GPIO semantics explicitly.
- **Study notes:** Class hierarchy cleanly separates common sysbus core from sun4m-specific strict-I/O behavior.

## FILE: `sources/virtualization-containers/qemu/hw/block/fdc.c`
- **Purpose:** Main Intel 82078 FDC emulation: drive/media modeling, command parser, transfer engine, migration state.
- **Important symbols/config:** `fd_formats[]`, command/status enums, phase machine (`FD_PHASE_*`), command table `handlers[]`, `command_to_handler[]`, `vmstate_fdc`.
- **Key behavior:** Implements DMA and non-DMA read/write/scan/seek flows, media revalidation, geometry autodetect/fallback, IRQ signaling, register-level behavior.
- **Dependencies:** ISA DMA class, block backend ops, timers, qdev bus/device framework, migration vmstate subsections.
- **Integration role:** Core shared by ISA and sysbus wrappers; also defines `floppy` child device and `floppy-bus`.
- **Risks:** Large compatibility surface; legacy hacks (`fd_empty_seek_hack`, nonstandard defaults, unimplemented deleted-data paths) and migration ABI constraints make refactors high-risk.
- **Study notes:** Start from phase transitions and `fdctrl_write_data()` command execution path; then trace into transfer handlers.

## FILE: `sources/virtualization-containers/qemu/hw/block/hd-geometry.c`
- **Purpose:** Disk CHS/LCHS geometry guessing utilities.
- **Important symbols:** `guess_disk_lchs()`, `guess_chs_for_size()`, `hd_geometry_guess()`, `hd_bios_chs_auto_trans()`.
- **Dependencies:** block backend geometry/probe/read APIs, MBR parsing, trace hooks.
- **Integration role:** Called by generic block config (`blkconf_geometry`) for legacy BIOS-visible geometry.
- **Risks:** Heuristic inference from DOS partition table can misrepresent unusual layouts; translation auto-selection can affect guest boot/partition interpretation.
- **Study notes:** Behavior branches by probe success, partition-derived LCHS, then fallback 16x63 geometry.

## FILE: `sources/virtualization-containers/qemu/hw/block/m25p80.c`
- **Purpose:** SPI NOR flash family emulator (many vendor chips) with command/state-machine emulation and optional backend persistence.
- **Important symbols:** `FlashPartInfo`, massive `known_devices[]`, `FlashCMD`, `CMDState`, `Flash` struct, `decode_new_cmd()`, `m25p80_transfer8()`, `reset_memory()`.
- **Dependencies:** SSI peripheral framework, block backend APIs, shared block helper `blk_check_size_and_read_all()`, SFDP readers from `m25p80_sfdp.c`.
- **Integration role:** Registers one QOM type per known chip model; behaves as SPI slave with `WP#` GPIO input and CS-driven transaction boundaries.
- **Risks:** Protocol timing/dummy-cycle behavior is approximated; state-machine complexity across manufacturers is error-prone; write-protect and block-protect interactions are subtle.
- **Study notes:** Understand flow as: command decode -> collect addr/data -> execute op -> optional async page/area sync to backend.

## FILE: `sources/virtualization-containers/qemu/hw/block/m25p80_sfdp.c`
- **Purpose:** Static SFDP byte tables plus per-model byte-read callbacks.
- **Important symbols:** `define_sfdp_read(model)` macro, `sfdp_*` arrays, `m25p80_sfdp_*()` functions.
- **Dependencies:** `is_power_of_2()` assertion helper; header declarations.
- **Integration role:** Supplies `RDSFDP` data for specific chips via function pointers in `known_devices[]`.
- **Risks:** Static snapshots can diverge from real silicon revisions; wraparound addressing (`addr & (size-1)`) depends on power-of-two table sizes.
- **Study notes:** Pure data module; correctness mostly equals table fidelity.

## FILE: `sources/virtualization-containers/qemu/hw/block/m25p80_sfdp.h`
- **Purpose:** Public declarations for SFDP helper functions and SFDP address-space constant.
- **Important symbols:** `M25P80_SFDP_MAX_SIZE` (24-bit address space), per-model `m25p80_sfdp_*` prototypes.
- **Integration role:** Contract between SFDP data module and main SPI NOR emulator.
- **Risks:** Adding/removing SFDP-backed models requires synchronized updates across header, source, and `known_devices[]`.
- **Study notes:** Small but central for compile-time linkage of SFDP support.

## FILE: `sources/virtualization-containers/qemu/hw/block/meson.build`
- **Purpose:** Build wiring for block hardware sources.
- **Important config mapping:** Unconditional `block.c/cdrom.c/hd-geometry.c`; conditional FDC, pflash, m25p80(+sfdp), swim, xen-block, virtio-blk, vhost-user-blk.
- **Integration role:** Concrete realization of Kconfig symbols into compiled objects.
- **Risks:** Duplicate/shared object inclusion patterns (`virtio-blk-common.c` under two features) must stay intentional; condition mismatch with Kconfig causes missing device code.
- **Study notes:** Useful cross-check when a device appears disabled at runtime due to build configuration.

## FILE: `sources/virtualization-containers/qemu/hw/block/pflash_cfi01.c`
- **Purpose:** CFI parallel flash (Intel command set) emulator as SysBus ROM-device with optional backend.
- **Important symbols:** `PFlashCFI01` state, `pflash_read()/pflash_write()` command-cycle FSM, `pflash_cfi_query()`, `pflash_devid_query()`, `pflash_cfi01_fill_cfi_table()`.
- **Dependencies:** block backend, memory region ROM-device APIs, vmstate, runstate callbacks, shared `blk_check_size_and_read_all()`.
- **Integration role:** Exposes `TYPE_PFLASH_CFI01`; supports legacy registration helper `pflash_cfi01_register()` and legacy `-drive if=pflash` bridge.
- **Risks:** Model intentionally incomplete (timing/interleaving/protection features); non-standard internal use of `cmd=0x00` for read-array compatibility; complex width/device-width/max-width semantics are easy to misconfigure.
- **Study notes:** Pay attention to block-write buffer path (`0xe8`) and migration/postload writeback behavior (`postload_update_cb`).

