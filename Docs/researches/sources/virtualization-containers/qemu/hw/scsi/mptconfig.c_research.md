# Research: sources/virtualization-containers/qemu/hw/scsi/mptconfig.c

Source group: `group-036319-6b9f30e7b507`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/scsi/mfi.h`
- **Purpose**: Protocol/spec header for MegaRAID Firmware Interface (MFI): MMIO register offsets, command/event/status enums, frame formats, and config/PD/LD data structures used by MegaRAID emulation paths.
- **Important symbols/config**:
  - Register map (`MFI_IMSG0`…`MFI_OQP`), firmware states (`MFI_FWSTATE_*`), init/control bits (`MFI_FWINIT_*`, `MFI_DIAG_*`).
  - Command spaces: `mfi_cmd_t`, `mfi_dcmd_t`, status codes `mfi_status_t`.
  - Wire structs: `mfi_frame_header`, `mfi_io_frame`, `mfi_dcmd_frame`, `mfi_ctrl_info`, `mfi_pd_info`, `mfi_ld_info`, etc., all `QEMU_PACKED`.
- **Dependencies**: QEMU fixed-width types and packing macros; consumed by MegaRAID/MFI implementation files.
- **Integration role**: Canonical ABI contract between guest driver expectations and emulated controller behavior.
- **Risks**:
  - Large packed-struct surface is fragile for alignment/endianness misuse.
  - Some legacy naming/typos in constants (e.g. misspellings) can propagate confusion.
  - Protocol drift risk if firmware/driver variants differ.
- **Study notes**: Treat as wire-format reference; verify every field access path for endian conversion and size assumptions.

---

### `sources/virtualization-containers/qemu/hw/scsi/mpi.h`
- **Purpose**: MPI (LSI Message Passing Interface) protocol definitions for MPT SAS/HBA emulation.
- **Important symbols/config**:
  - Function opcodes (`MPI_FUNCTION_*`), doorbell/register bitfields, SGE flags (`MPI_SGE_FLAGS_*`).
  - Common headers/replies: `MPIRequestHeader`, `MPIDefaultReply`.
  - Message families: SCSI I/O, task mgmt, IOC init/facts, port facts/enable, event notify/ack, config page requests.
  - IOC status/error taxonomy (`MPI_IOCSTATUS_*`), config page addressing macros.
- **Dependencies**: QEMU types/macros; consumed by `mptsas.c`, `mptconfig.c`, `mptendian.c`.
- **Integration role**: Shared protocol vocabulary and layout for request parsing/reply generation.
- **Risks**:
  - Very broad enum/macro namespace; easy to use wrong mask/shift.
  - Guest-visible ABI: field-size or packing mistakes become compatibility bugs.
- **Study notes**: Map each function code to handler implementation; keep this header and `mptendian.c` conversion logic in sync.

---

### `sources/virtualization-containers/qemu/hw/scsi/mptconfig.c`
- **Purpose**: Builds MPI config pages returned by the emulated LSI SAS1068 (`MPI_FUNCTION_CONFIG` handling).
- **Important symbols/config**:
  - Generic packers: `vfill`, `vpack`, `fill`, plus `MPTSAS_CONFIG_PACK(_EXT)` helpers writing MPI headers/lengths.
  - Page generators for manufacturing/IO unit/IOC/SAS IO unit/SAS PHY/SAS device pages.
  - Dispatch table `mptsas_config_pages[]` and lookup `mptsas_find_config_page`.
  - Entry point `mptsas_process_config`.
- **Dependencies**:
  - Uses `MPTSASState`, MPI types/constants, `scsi_device_find`, PCI DMA helpers (`pci_dma_write`).
  - Endian fixup via `mptsas_fix_config_endianness` and reply counterpart.
- **Integration role**: Supplies discovery/topology/config metadata to guest drivers during initialization and runtime queries.
- **Risks**:
  - Format-string pack DSL is compact but hard to audit; mismatch can silently corrupt page layout.
  - Mostly read-only emulation (`WRITE_*` returns `CONFIG_CANT_COMMIT`), which may surprise guests expecting writable NVRAM pages.
  - Page-address decoding errors return `-EINVAL/-ENOENT` paths; driver compatibility depends on exact status mapping.
- **Study notes**: Best entry tracing path: `mptsas_process_config` → page lookup → builder → DMA write; verify each page version/length against expected guest probes.

---

### `sources/virtualization-containers/qemu/hw/scsi/mptendian.c`
- **Purpose**: Centralized endian conversion for MPI request/reply structures in MPT SAS emulation.
- **Important symbols/config**:
  - SG conversion helpers: `mptsas_fix_sgentry_endianness(_reply)`.
  - Per-message fixers: SCSI I/O, task mgmt, IOC init/facts, config, port facts/enable, event notification.
- **Dependencies**: MPI structs (`mpi.h`), QEMU endian helpers (`le32_to_cpu`, `cpu_to_le32`, etc.).
- **Integration role**: Ensures guest little-endian wire format is correctly converted to host representation and back.
- **Risks**:
  - Missing a field conversion in any struct leads to subtle protocol breakage.
  - Event reply conversion currently applies generic per-dword conversion to `Data[]` independent of event subtype.
- **Study notes**: Cross-check every handler in `mptsas.c`/`mptconfig.c` calls correct fixer before and after processing.

---

### `sources/virtualization-containers/qemu/hw/scsi/mptsas.c`
- **Purpose**: Main PCI device emulation for LSI SAS1068 (request queues, doorbell/MMIO protocol, SCSI command execution, interrupts, migration state).
- **Important symbols/config**:
  - Queue macros (`MPTSAS_FIFO_*`) for request/reply rings.
  - Request lifecycle: `MPTSASRequest`, `mptsas_build_sgl`, `mptsas_process_scsi_io_request`, completion/cancel paths.
  - Control-plane handlers: IOC init/facts, port facts/enable, event notification, config dispatch.
  - Doorbell/handshake and MMIO register handlers.
  - VMState (`vmstate_mptsas`) and PCI class/type registration (`TYPE_MPTSAS1068`).
- **Dependencies**:
  - `mptsas.h`, `mpi.h`, `mptendian` fixers, `mptconfig` config handler.
  - QEMU PCI, DMA, MSI, BH, SCSI core, migration framework.
- **Integration role**: Core HBA backend bridging guest MPI protocol to QEMU SCSI bus operations and host memory DMA.
- **Risks**:
  - Queue exhaustion/fault behavior (`INSUFFICIENT_RESOURCES`) can deadlock guest if free/reply rings mismanaged.
  - SGL parsing/chaining correctness is critical for DMA safety.
  - Doorbell and FIFO paths diverge; correctness relies on consistent message handling across both.
- **Study notes**: Trace end-to-end flow: guest request post FIFO write → `mptsas_fetch_requests` → per-function handler → reply post/doorbell; then inspect migration invariants in `post_load`.

---

### `sources/virtualization-containers/qemu/hw/scsi/mptsas.h`
- **Purpose**: Public interface/state definition for MPT SAS1068 emulation.
- **Important symbols/config**:
  - Device constants (`MPTSAS_NUM_PORTS`, queue depths, chain depth).
  - `MPTSASState` fields: doorbell buffers/state, interrupt state, request/reply rings, IOC fact values, embedded `SCSIBus`.
  - Function prototypes for endian fixups, config processing, and reply posting.
- **Dependencies**: `mpi.h`, PCI device headers, QEMU memory/SCSI types.
- **Integration role**: Shared contract between `mptsas.c`, `mptconfig.c`, and `mptendian.c`.
- **Risks**:
  - State struct layout is migration-relevant; field changes require VMState updates.
  - Tight coupling means inconsistent assumptions across C files can break protocol behavior.
- **Study notes**: Use as map before reading implementation; relate each state member to specific MMIO/protocol behavior in `mptsas.c`.

---

### `sources/virtualization-containers/qemu/hw/scsi/ncr53c710.c`
- **Purpose**: SysBus emulation of NCR53C710 SCSI I/O processor, including register model, SCRIPTS engine execution, FIFO/parity handling, DMA, and SCSI bus interactions.
- **Important symbols/config**:
  - Extensive register/bit definitions and script interrupt/status code constants.
  - FIFO/parity pipeline (`ncr710_scsi_fifo_*`, parity helpers).
  - Script interpreter `ncr710_execute_script` (block move, I/O ops, transfer control, memory move).
  - Request lifecycle and async flows (`ncr710_transfer_data`, `ncr710_command_complete`, reselection timer callback).
  - Register accessors `ncr710_reg_readb` / `ncr710_reg_writeb`, MMIO wrappers, VMState definitions, type registration.
- **Dependencies**: `ncr53c710.h`, QEMU SCSI core, address-space DMA APIs, timers, VM migration, SysBus/QOM.
- **Integration role**: Provides legacy NCR710 controller model for machines using this SCSI IOP style rather than MPI/MPT.
- **Risks**:
  - Large hand-written script interpreter is complex; phase/state bugs are likely high-impact.
  - Mixed endianness semantics (internal LE regs vs BE script fetch) are subtle.
  - Interrupt-clear side effects in register reads/writes can create guest timing sensitivity.
  - Newer code (2025) may have lower burn-in than long-established controllers.
- **Study notes**: Debug by following script state transitions (`dsp/dsps`, `waiting`, `command_complete`) and matching them to SCSI phase changes and IRQ assertions.

---

### `sources/virtualization-containers/qemu/hw/scsi/ncr53c710.h`
- **Purpose**: Header for NCR53C710 SysBus device: register offsets, state structs, enums, and external API.
- **Important symbols/config**:
  - Register offset map (`NCR710_*_REG`), FIFO depth constants, host ID.
  - State enums (`NCR710WaitState`, `NCR710CommandState`, `NCR710MessageAction`).
  - Core structs: `NCR710_SCSI_FIFO`, `NCR710Request`, `NCR710State`, `SysBusNCR710State`.
  - Public functions for init/reset/register access/script/data paths.
- **Dependencies**: SysBus, SCSI, memory, IRQ, timers, QOM.
- **Integration role**: Shared ABI between controller implementation and machine code that instantiates/maps the device.
- **Risks**:
  - State and VMState coupling: adding/removing fields requires migration discipline.
  - Debug macro gating (`ENABLE_DEBUG`) can hide useful diagnostics in production builds.
- **Study notes**: Read alongside `ncr53c710.c`; header documents intended hardware model boundaries and exported entry points.

