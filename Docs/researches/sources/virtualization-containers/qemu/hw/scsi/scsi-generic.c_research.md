# Research: sources/virtualization-containers/qemu/hw/scsi/scsi-generic.c

Source group: `group-036320-8d9b0b411353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/scsi/scsi-bus.c`

**Purpose**
- Core SCSI bus/request framework shared by HBAs and device models.
- Handles device lookup/addressing, request lifecycle, CDB parsing, transfer mode/length derivation, sense/UA management, cancellation, draining, and migration of in-flight requests.

**Important symbols / configuration**
- Bus/device discovery and addressing: `do_scsi_device_find()`, `scsi_bus_check_address()`, `scsi_qdev_realize()`.
- Request lifecycle: `scsi_req_new()`, `scsi_req_alloc()`, `scsi_req_enqueue()`, `scsi_req_continue()`, `scsi_req_complete()`, `scsi_req_cancel[_async]()`.
- Request ops variants:
  - `reqops_invalid_opcode`, `reqops_invalid_field`
  - `reqops_unit_attention`
  - `reqops_target_command` (REPORT LUNS / non-matching LUN emulation).
- Transfer sizing/parsing: `scsi_req_parse_cdb()`, `scsi_req_xfer()`, `scsi_cmd_xfer_mode()`.
- Async request traversal for drain/restart/purge across AioContexts: `scsi_device_for_each_req_async()`.
- Migration: `vmstate_scsi_device`, request list save/load via `vmstate_info_scsi_requests`.
- QOM registration: `TYPE_SCSI_BUS`, `TYPE_SCSI_DEVICE`, properties `channel`, `scsi-id`, `lun`.

**Dependencies**
- QEMU object model (`qdev`, `BusClass`, `TypeInfo`), block layer (`BlockBackend`, drain/in-flight), DMA helpers, migration VMState, runstate/main-thread APIs, SCSI constants/helpers.

**Integration role**
- Serves as the contract point between:
  - HBA implementations (`SCSIBusInfo` callbacks: `transfer_data`, `complete`, `cancel`, etc.),
  - SCSI device models (`SCSIDeviceClass` callbacks: `alloc_req`, `parse_cdb`, `realize`, `unit_attention_reported`).
- `scsi-disk.c`, `scsi-generic.c`, and `spapr_vscsi.c` all depend on this behavior.

**Risks / edge cases**
- Concurrency is non-trivial: request lists touched under locks + RCU + per-AioContext BH scheduling.
- UA clearing behavior includes an explicit SAM-5 FIXME (`UA_INTLCK_CTRL` semantics approximated).
- Complex command-length rules can regress silently if new opcodes are added without updating xfer/mode logic.
- Request migration restore uses full CDB buffer; correctness depends on downstream `load_request`/`alloc_req` behavior.

**Study notes**
- Read in this order: `scsi_req_new()` -> `scsi_req_enqueue()` -> device reqops callbacks -> `scsi_req_data()/continue()` -> `scsi_req_complete()`.
- Track ownership/refcounts (`scsi_req_ref/unref`) and bus/device callback boundaries carefully.
- For suspend/migration/drain behavior, focus on `scsi_device_for_each_req_{sync,async}` and `scsi_device_purge_requests()`.

---

## `sources/virtualization-containers/qemu/hw/scsi/scsi-disk.c`

**Purpose**
- Emulated SCSI disk/CD device implementation (`scsi-hd`, `scsi-cd`) plus Linux `scsi-block` passthrough mode.
- Implements command emulation, DMA read/write pipeline, mode/inquiry VPD pages, media/tray events, UNMAP/WRITE SAME, error-policy mapping, and VM migration of request state.

**Important symbols / configuration**
- Core state/types: `SCSIDiskState`, `SCSIDiskReq`, `SCSIDiskClass`.
- Reqops split:
  - `scsi_disk_emulate_reqops` for non-streaming/metadata commands.
  - `scsi_disk_dma_reqops` for read/write data commands.
  - Dispatch table `scsi_disk_reqops_dispatch[256]`.
- Error handling: `scsi_handle_rw_error()` maps backend/passthrough outcomes into sense/status and block error policies.
- Key emulations:
  - INQUIRY/VPD (`scsi_disk_emulate_inquiry()`, `scsi_disk_emulate_vpd_page()`),
  - MODE SENSE/SELECT,
  - GET CONFIGURATION / event notification / DVD structure / TOC,
  - UNMAP, WRITE SAME, VERIFY, READ CAPACITY(10/16).
- Device realization paths: `scsi_hd_realize()`, `scsi_cd_realize()`, Linux-only `scsi_block_realize()`.
- Properties: serial/vendor/product/device_id, `max_unmap_size`, `max_io_size`, `rotation_rate`, quirks, `scsi_version`, migration toggles.
- Linux passthrough (`__linux__`): `SCSIBlockReq`, SG_IO path, PR migration notifier and state restore.

**Dependencies**
- Builds on `scsi-bus.c` request lifecycle + callbacks.
- Heavy use of block backend async APIs (`blk_aio_preadv/pwritev/flush/pdiscard/pwrite_zeroes`), block accounting, and SG_IO on Linux.
- Uses `hw/scsi/emulation.h` helpers for standard page/data generation.

**Integration role**
- Main virtual block target for most virtual SCSI HBAs.
- Chooses between pure emulation and passthrough-like data paths per command.
- Exposes device personality through QOM types: `scsi-hd`, `scsi-cd`, and Linux `scsi-block`.

**Risks / edge cases**
- Large command surface; subtle spec quirks handled via flags (`quirks`) and version checks.
- Emulation vs passthrough split can diverge in behavior (sense data, capability bits, FUA semantics).
- Migration compatibility depends on `migrate_emulated_scsi_request` and Linux PR subsection correctness.
- Range checks and transfer sizes are safety-critical (`check_lba_range`, max allocation length caps).

**Study notes**
- Start with `scsi_new_request()` dispatch and follow each reqops path.
- Compare emulated command handling (`scsi_disk_emulate_command`) vs DMA command path (`scsi_disk_dma_command`).
- For Linux passthrough, study how `scsi_block_is_passthrough()` routes commands and how SG_IO completion rewrites status/sense.

---

## `sources/virtualization-containers/qemu/hw/scsi/scsi-generic.c`

**Purpose**
- Linux-only generic SCSI passthrough device (`scsi-generic`, usually `/dev/sg*`).
- Sends guest CDBs via SG_IO, relays status/sense, and patches selected replies for virtualization compatibility.

**Important symbols / configuration**
- Request type: `SCSIGenericReq` (SG IO header + dynamic buffer).
- SG_IO execution paths: `execute_command()`, `scsi_send_command()`, `scsi_read_data()`, `scsi_write_data()`.
- Completion handling: `scsi_command_complete_noio()`, `scsi_read_complete()`, `scsi_write_complete()`.
- Inquiry/feature patching:
  - `scsi_handle_inquiry_reply()` (scsi_version tracking, VPD page edits),
  - `scsi_generic_emulate_block_limits()` and `needs_vpd_bl_emulation`.
- Persistent reservation support for migration continuity:
  - snooping PRO/PRI, maintaining `SCSIPRState`,
  - `scsi_generic_pr_state_preempt()` to re-register/preempt on destination.
- Sync helper API reused elsewhere: `scsi_SG_IO()`.

**Dependencies**
- Linux SG interface (`<scsi/sg.h>`), QEMU block ioctl/aio ioctl path, SCSI emulation helpers, shared `SCSIDevice`/`SCSIRequest` framework.

**Integration role**
- Alternative backend when real SCSI target passthrough is desired.
- Also reused by `scsi-block` logic for some passthrough operations and PR migration helpers.

**Risks / edge cases**
- Host SG behavior differences (status/driver_status/host_status interpretation).
- Buffer sizing and transfer limits tied to raw `cmd.xfer`.
- Reply patching (VPD block limits, PR capability bits) can mask hardware behavior; correctness depends on spec assumptions.
- PR migration path has stale-state heuristics and warning-driven fallback.

**Study notes**
- Follow lifecycle: `scsi_send_command()` -> SG_IO -> completion -> `scsi_req_data/complete`.
- Pay attention to when code treats errors as host transport vs SCSI CHECK CONDITION.
- PR-related functions are key if studying migration correctness under clustered storage.

---

## `sources/virtualization-containers/qemu/hw/scsi/spapr_vscsi.c`

**Purpose**
- sPAPR (pSeries) virtual SCSI HBA implementation using VIOSRP/SRP over VIO CRQ.
- Bridges guest SRP protocol requests to QEMU SCSI bus/device requests.

**Important symbols / configuration**
- Device/state: `VSCSIState` with `SCSIBus` and fixed request pool `VSCSI_REQ_LIMIT`.
- Request tracking struct: `vscsi_req` (SRP IU buffer, SCSI request pointer, RDMA descriptor walk state, sense buffer).
- CRQ handling: `vscsi_do_crq()`, `vscsi_got_payload()`.
- SRP flows:
  - login: `vscsi_process_login()`,
  - task mgmt: `vscsi_process_tsk_mgmt()`,
  - command queueing: `vscsi_queue_cmd()`.
- Data transfer engine:
  - descriptor parsing `vscsi_preprocess_desc()`,
  - direct/indirect descriptor DMA walkers,
  - callback hooks `vscsi_transfer_data()`, `vscsi_command_complete()`, `vscsi_request_cancelled()`.
- Bus callbacks (`vscsi_scsi_info`): `transfer_data`, `complete`, `cancel`, save/load request state.
- MAD handling: adapter info/capabilities responses.

**Dependencies**
- Depends on `scsi-bus` APIs for request creation/execution/cancel/migration hooks.
- Uses sPAPR VIO DMA and CRQ messaging (`spapr_vio_dma_{read,write}`, `spapr_vio_send_crq`).
- SRP and VIOSRP wire formats (`srp.h`, `viosrp.h`).

**Integration role**
- Host adapter layer for PPC pSeries guests; maps SRP protocol semantics to generic QEMU SCSI device model behavior.
- Supports legacy cmdline attach via `scsi_bus_legacy_handle_cmdline()` during creation.

**Risks / edge cases**
- Fixed request pool (`24`) can throttle or reject under high parallelism.
- TODOs in file header note known gaps (residuals, indirect descriptors coverage, autosense behavior).
- Descriptor parsing and DMA offsets are sensitive; malformed guest descriptors can trigger transfer cancellation/hardware error sense.
- Migration resumes request structures but comments indicate restart-from-beginning limitations.

**Study notes**
- Understand protocol bridge in sequence: CRQ payload -> SRP decode -> `scsi_req_new/enqueue` -> data callbacks -> SRP response IU.
- Compare `REPORT LUNS`/no-target inquiry special handling with generic SCSI path.
- Tracepoints (`trace_spapr_vscsi_*`) are useful for reconstructing request flow.

---

## `sources/virtualization-containers/qemu/hw/scsi/srp.h`

**Purpose**
- Protocol header definitions for SRP (SCSI RDMA Protocol): opcodes, task mgmt codes, descriptor formats, and wire structs.

**Important symbols / configuration**
- Opcodes: `SRP_LOGIN_REQ`, `SRP_CMD`, `SRP_RSP`, etc.
- Descriptor formats: `SRP_NO_DATA_DESC`, `SRP_DATA_DESC_DIRECT`, `SRP_DATA_DESC_INDIRECT`.
- Task mgmt funcs and return codes.
- Packed wire structs: `srp_login_req/rsp`, `srp_tsk_mgmt`, `srp_cmd`, `srp_rsp`, `srp_indirect_buf`.
- Response flags: `SRP_RSP_FLAG_*` (sense valid, over/underflow bits).

**Dependencies**
- Included by SRP-speaking adapters (here, `spapr_vscsi.c`).
- Uses QEMU packing macros (`QEMU_PACKED`) to preserve wire layout.

**Integration role**
- Contract layer between emulated SRP transport and SCSI execution backend.
- Ensures IU parsing/serialization matches spec-defined byte offsets.

**Risks / edge cases**
- Packing/alignment is critical; incorrect struct layout breaks protocol interoperability.
- Endianness handling is external to this header and must be consistently applied by callers.

**Study notes**
- Treat this file as wire schema, not logic.
- Cross-reference each field with its usage in `spapr_vscsi.c` (especially `srp_cmd` descriptor offsets and `srp_rsp` flags).

