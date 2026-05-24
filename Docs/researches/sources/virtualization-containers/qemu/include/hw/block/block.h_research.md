# Research: sources/virtualization-containers/qemu/include/hw/block/block.h

Source group: `group-036375-dfa9ba260391`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/block/block.h`

- **Purpose**: Shared block-device configuration and helper interface for QEMU hardware models; centralizes common drive properties, error policy, geometry/block-size validation, and backend option application.
- **Important symbols/config**:
  - `BlockConf`: core per-device block config (`blk`, block sizes, CHS/LCHS geometry, cache/error/accounting options, discard granularity, stats intervals, `bootindex`).
  - `DEFAULT_BLOCK_CONF`: default initializer (`bootindex=-1`, auto backend/cache/accounting/error behavior).
  - Property macros: `DEFINE_BLOCK_PROPERTIES_BASE`, `DEFINE_BLOCK_PROPERTIES`, `DEFINE_BLOCK_CHS_PROPERTIES`, `DEFINE_BLOCK_ERROR_PROPERTIES` wire `BlockConf` fields into QOM/qdev properties.
  - `get_physical_block_exp()`: computes log2 ratio between physical and logical block size by right-shifting.
- **Dependencies**: `exec/hwaddr.h`, block QAPI enums/types from `qapi-types-block-core.h`, and qdev property system (`qdev-properties-system.h`).
- **Integration role**: Acts as the common contract between block-capable device models and QEMU’s object/property system; downstream device headers/sources embed `BlockConf` and call `blkconf_*` helpers during realize/init.
- **Risks/edge cases**:
  - `get_physical_block_exp()` assumes sane power-of-two-like relationship; no explicit validation in this inline helper.
  - Misconfigured `logical/physical/min/opt` sizes can cause guest-visible behavior issues if `blkconf_blocksizes()` is skipped/ignored.
  - `stats_intervals` is pointer-based and paired with count; lifecycle/ownership mistakes can cause memory bugs.
  - `discard_granularity` default uses `-1` into `uint32_t` (sentinel pattern) and relies on downstream interpretation.
- **Study notes**: Follow implementations of `blkconf_geometry`, `blkconf_blocksizes`, and `blkconf_apply_backend_options` to understand enforcement order and how readonly/resizable flags map to backend settings.

## `sources/virtualization-containers/qemu/include/hw/block/fdc.h`

- **Purpose**: Public interface for floppy disk controller setup/access across ISA, sysbus, and sun4m variants.
- **Important symbols/config**:
  - `MAX_FD=2`: hard limit of floppy drives handled by this interface.
  - `TYPE_ISA_FDC`: QOM type string for ISA FDC device.
  - Init/config APIs: `isa_fdc_init_drives`, `fdctrl_init_sysbus`, `sun4m_fdctrl_init`, plus `isa_fdc_set_iobase` and `isa_fdc_set_enabled`.
  - Type helpers: `isa_fdc_get_drive_type`, `cmos_get_fd_drive_type`.
- **Dependencies**: `exec/hwaddr.h` for address types, `qapi-types-block.h` for `FloppyDriveType`; uses `ISADevice`, `DriveInfo`, `qemu_irq` from broader QEMU headers.
- **Integration role**: Bridge between machine-specific board init code and FDC emulation internals, including CMOS-visible floppy type reporting.
- **Risks/edge cases**:
  - Interface assumes fixed two-drive topology (`MAX_FD`), which constrains extensibility.
  - `DriveInfo **fds` ownership/lifetime expectations are not documented here; misuse can cause dangling references.
  - Separate init paths (ISA/sysbus/sun4m) increase risk of behavior divergence across machines.
- **Study notes**: Inspect `fdc.c` for IRQ semantics, register map differences by init path, and when CMOS type conversion is applied.

## `sources/virtualization-containers/qemu/include/hw/block/flash.h`

- **Purpose**: Header contract for NOR/SPI flash device models and registration helpers (`pflash_cfi01`, `pflash_cfi02`, `m25p80`).
- **Important symbols/config**:
  - QOM types: `TYPE_PFLASH_CFI01`, `TYPE_PFLASH_CFI02`, `TYPE_M25P80`.
  - Constructors: `pflash_cfi01_register(...)`, `pflash_cfi02_register(...)` expose base address, size, block backend, sector geometry, bus width, JEDEC-like IDs, and endianness/unlock params.
  - Accessors/helpers: `pflash_cfi01_get_blk`, `pflash_cfi01_get_memory`, legacy bridge `pflash_cfi01_legacy_drive`.
  - `m25p80_get_blk(DeviceState *dev)` for backend retrieval.
- **Dependencies**: `exec/hwaddr.h`, `qom/object.h`, plus block/QEMU core types (`BlockBackend`, `MemoryRegion`, `DriveInfo`, `DeviceState`).
- **Integration role**: Used by board/machine init code to instantiate flash mappings and connect persistent storage backends; also supports legacy `DriveInfo` path.
- **Risks/edge cases**:
  - Many low-level parameters (IDs, unlock addresses, width, endianness) are caller-supplied; incorrect values can break probe/command behavior.
  - Legacy API (`_legacy_drive`) suggests compatibility pathways that may differ from modern block backend flow.
  - Mapping count (`nb_mappings`) and region sizing errors can cause overlap or incomplete address coverage.
- **Study notes**: Read `pflash_cfi01.c`, `pflash_cfi02.c`, `m25p80.c` for command-state machines, migration/state serialization, and how `BlockBackend` I/O is synchronized with MMIO operations.

## `sources/virtualization-containers/qemu/include/hw/block/swim.h`

- **Purpose**: Data structures and QOM type declarations for Macintosh SWIM floppy controller emulation, including controller, bus, and drive device models.
- **Important symbols/config**:
  - Limits/types: `SWIM_MAX_FD=2`, `TYPE_SWIM`, `TYPE_SWIM_BUS`, `TYPE_SWIM_DRIVE`.
  - `SWIMDrive`: per-drive `DeviceState` with `unit` and embedded `BlockConf`.
  - `SWIMBus`: bus object linking back to controller.
  - `FDrive`: runtime linkage (`SWIMCtrl*`, `BlockBackend*`, `BlockConf*`).
  - `SWIMCtrl`: core controller state with three `MemoryRegion`s (`swim/iwm/ism`), per-drive array, mode registers/latches, PRAM fields, and bus instance.
  - `Swim`: sysbus wrapper containing `SWIMCtrl`.
- **Dependencies**: Reuses shared block config via `hw/block/block.h`; also depends on sysbus/QOM (`hw/core/sysbus.h`, `qom/object.h`).
- **Integration role**: Defines object layout consumed by SWIM implementation source and machine wiring; integrates floppy media configuration with generic block property framework.
- **Risks/edge cases**:
  - Multiple mode/register banks (`IWM` vs `SWIM`/`ISM`) imply complex state transitions; invalid mode handling is a likely bug surface.
  - Raw register arrays and indices (`iwmregs`, `ismregs`, `pram_idx`) need strict bounds discipline.
  - `FDrive` keeps pointers to external config/backend objects; initialization ordering and lifetime consistency are critical.
- **Study notes**: Next step is the SWIM source implementation to map register semantics, mode-switch rules, reset behavior, and how `BlockConf` properties are exposed/validated during realize.

