# Research: sources/virtualization-containers/qemu/hw/usb/dev-smartcard-reader.c

Source group: `group-036338-24e7401b5ce6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-mtp.c`

- **Purpose**: Emulates a USB MTP device backed by a host directory (`rootdir`), exposing files/dirs as MTP objects and supporting read/write/delete plus object-change events.
- **Important symbols/config**:
  - Core state: `MTPState`, `MTPObject`, `MTPData`, `MTPControl`.
  - Protocol enums: MTP commands/responses/events (`CMD_*`, `RES_*`, `EVT_*`), object/prop/data-type codes.
  - Properties: `rootdir` (required, absolute), `desc`, `readonly` (default true); writable mode via `MTP_FLAG_WRITABLE`.
  - USB descriptors for full/high speed and MTP-compatible MS OS descriptor.
- **Dependencies**:
  - QEMU USB stack (`usb.h`, `desc.h`), object model (`qom`), migration (`vmstate` unmigratable), file monitor (`qemu/filemonitor.h`), GLib memory/date/path helpers, POSIX FS APIs.
- **Integration role**:
  - On session open, builds root object tree and optional file-monitor watches; serves MTP over bulk/control/event endpoints.
  - Bridges guest MTP ops to host FS operations (`open/read/lseek/write/remove/rmdir/statvfs`).
- **Risks / edge cases**:
  - Large transfer complexity (`pending`, chunked `MTP_WRITE_BUF_SZ`) is fragile.
  - UTF-16 conversion has explicit surrogate-pair limitation.
  - Path validation only blocks `/`; other filename/path edge cases rely on host FS behavior.
  - Multiple TODOs and approximations (e.g., persistent object ID semantics).
  - Potential correctness smells: delete-all handle constant uses `0xFFFFFFF` (7 Fs), and event container `type` assignment width mismatch.
- **Study notes**:
  - Trace flow through `usb_mtp_handle_data()` (command/data/response/event) and `usb_mtp_write_metadata()` + `usb_mtp_write_data()` for upload path.
  - Compare session lifecycle (`OPEN_SESSION`/`CLOSE_SESSION`/reset) to cleanup paths for leaks/state drift.

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-network.c`

- **Purpose**: Emulates USB network device supporting both CDC Ethernet and RNDIS modes, mapped to QEMU NIC backend.
- **Important symbols/config**:
  - State: `USBNetState` (RNDIS state, in/out buffers, queued RNDIS responses, NIC config).
  - Dual USB configurations: RNDIS config value `2`, CDC config value `1`.
  - Control handling for CDC encapsulated RNDIS commands and packet filter setup.
  - OID handling via `ndis_query()` / `ndis_set()`.
- **Dependencies**:
  - QEMU USB descriptors/control path, net subsystem (`NICConf`, `qemu_new_nic`, `qemu_send_packet`), queue utilities.
- **Integration role**:
  - Receives guest USB frames and injects into QEMU network queue.
  - Receives backend packets (`usbnet_receive`) and exposes them to guest as raw CDC frame or RNDIS packet envelope.
- **Risks / edge cases**:
  - Fixed 2 KB in/out buffers; oversized/fragmented behavior can drop traffic.
  - Many OIDs return constant/dummy stats; guest driver expectations may vary.
  - `fprintf(stderr, ...)` paths instead of structured logging/tracing.
- **Study notes**:
  - Follow endpoint split: EP1 interrupt/status, EP2 bulk data.
  - For RNDIS debugging, inspect response queue functions (`rndis_queue_response`, `rndis_get_response`) and state transitions (`RNDIS_*`).

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-serial.c`

- **Purpose**: Emulates FTDI FT232BM-like USB serial device (`usb-serial`) plus a braille variant (`usb-braille`) over QEMU chardevs.
- **Important symbols/config**:
  - State: `USBSerialState` with ring buffer (`recv_buf`), FTDI modem/flow/latency params, `CharFrontend`.
  - FTDI vendor requests (`FTDI_SET_BAUD`, `FTDI_SET_DATA`, `FTDI_GET_MDM_ST`, etc.).
  - Properties: required `chardev`; optional `always-plugged`.
- **Dependencies**:
  - QEMU USB core/descriptors, chardev frontend APIs (`qemu_chr_fe_*`), serial ioctl abstraction (`CHR_IOCTL_SERIAL_*`), tracing.
- **Integration role**:
  - USB OUT writes to chardev; chardev input queued into USB IN ring with FTDI status header.
  - Attach/detach behavior can follow chardev open/close events unless `always-plugged`.
- **Risks / edge cases**:
  - Explicit TODO: USB OUT path uses blocking `qemu_chr_fe_write_all`, potentially stalling thread.
  - Several FTDI behaviors partial/unimplemented (event/error chars, full purge semantics).
- **Study notes**:
  - Key control-plane logic is in `usb_serial_handle_control()`.
  - Data-path behavior and packet framing are in `usb_serial_token_in()` and `usb_serial_read()`.

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-smartcard-reader.c`

- **Purpose**: Emulates a USB CCID smartcard reader with one slot and pluggable `CCIDCard` child device on a dedicated `ccid-bus`.
- **Important symbols/config**:
  - State: `USBCCIDState` tracks bulk-in queue, bulk-out assembly buffer, pending APDU answer mapping (`slot/seq`), protocol params, slot-change notifications.
  - CCID message structs/constants for bulk/control/interrupt channels.
  - Properties: reader `debug`; card property `slot` (must be `0`).
- **Dependencies**:
  - QEMU USB core + descriptor framework, QOM bus/hotplug, `ccid.h` card interface callbacks, VMState migration definitions.
- **Integration role**:
  - Converts guest CCID commands into card callbacks (`apdu_from_guest`, ATR query) and wraps card replies back to guest CCID frames.
  - Emits interrupt notifications for card insertion/removal state changes.
- **Risks / edge cases**:
  - Known-bugs note about short packets/removal races.
  - Many control requests explicitly unimplemented (ABORT, GET_CLOCK_FREQUENCIES, GET_DATA_RATES).
  - Fixed-size queues/buffers can drop messages under pressure.
- **Study notes**:
  - Understand two queues separately: `bulk_in_pending[]` (USB payloads) vs `pending_answers[]` (APDU correlation).
  - Migration is supported here (unlike many other USB devices in this batch); review `ccid_pre_save/post_load`.

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-storage-bot.c`

- **Purpose**: BOT-specific realizable subtype (`usb-bot`) for USB mass-storage base implementation.
- **Important symbols/config**:
  - `usb_msd_scsi_info_bot`: SCSI bus callbacks into shared USB MSD logic; `max_lun = 15`.
  - `usb_msd_bot_realize()`: initializes descriptors, SCSI-storage flag, optional auto-attach tweak for hotplug.
- **Dependencies**:
  - Shared MSD core (`hw/usb/msd.h`), SCSI bus init path.
- **Integration role**:
  - Thin protocol/profile wrapper over common `TYPE_USB_STORAGE` behavior in `dev-storage.c`.
- **Risks / edge cases**:
  - Behavior correctness largely delegated to shared core; this file itself is simple.
- **Study notes**:
  - Read together with `dev-storage.c` for transport state machine details.

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-storage-classic.c`

- **Purpose**: Classic `usb-storage` device that binds one block backend as one emulated SCSI LUN behind USB MSD.
- **Important symbols/config**:
  - `usb_msd_storage_realize()`: requires `drive`; performs detach/reattach hack around `blk` ownership before `scsi_bus_legacy_add_drive`.
  - Properties: block props/error props, `removable`, `commandlog`, and dynamic `bootindex` property forwarding.
- **Dependencies**:
  - Block backend/system APIs, SCSI legacy device creation, shared USB MSD core.
- **Integration role**:
  - Creates concrete storage device instance using shared transport/control logic from `dev-storage.c`.
- **Risks / edge cases**:
  - Code comments call out the detach/reattach flow as a hack.
  - Single-LUN only (`max_lun = 0`) versus BOT subtype’s broader LUN range.
- **Study notes**:
  - Track bootindex synchronization between USB wrapper and created `SCSIDevice`.

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-storage.c`

- **Purpose**: Shared USB Mass Storage (Bulk-Only Transport) core implementing CBW/data/CSW state machine and SCSI request plumbing.
- **Important symbols/config**:
  - State machine modes (`USB_MSDM_CBW`, `DATAIN`, `DATAOUT`, `CSW`) in `MSDState`.
  - Class requests: `MassStorageReset`, `GetMaxLun`.
  - Key functions: `usb_msd_handle_data`, `usb_msd_transfer_data`, `usb_msd_command_complete`, `usb_msd_handle_reset`.
  - Multi-speed descriptors (full/high/super).
- **Dependencies**:
  - QEMU USB stack, SCSI core APIs (`scsi_req_*`, `scsi_device_find`), trace and migration VMState.
- **Integration role**:
  - Base `TYPE_USB_STORAGE` class used by concrete variants (`usb-storage`, `usb-bot`).
  - Arbitrates async USB packets with async SCSI completions.
- **Risks / edge cases**:
  - On protocol violations it enters `needs_reset` hard-fail mode until guest reset.
  - Async packet handling is subtle (`s->packet` ownership, completion ordering).
- **Study notes**:
  - Understand CBW validation + residue handling first; then follow async transitions where packet is parked with `USB_RET_ASYNC`.

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-uas.c`

- **Purpose**: Emulates USB Attached SCSI (UAS) host bus adapter with command/status/data IUs and optional USB 3 streams.
- **Important symbols/config**:
  - IU structs (`uas_iu_*`) and response/task codes.
  - `UASDevice` holds request queue + status queue; stream-indexed packet slots for superspeed.
  - SCSI callbacks (`usb_uas_scsi_transfer_data`, `...command_complete`, `...free_request`).
  - Property: `log-scsi-req`.
- **Dependencies**:
  - QEMU USB core, SCSI bus/core, bottom halves (`qemu_bh_*`) for deferred status completion.
- **Integration role**:
  - Maps UAS command/task management IUs to SCSI requests and returns sense/response/read-ready/write-ready statuses on status pipe.
  - Supports USB 2 fallback (no streams) with explicit transfer gating (`datain2`/`dataout2`).
- **Risks / edge cases**:
  - Additional CDB length not supported (explicit unimplemented path).
  - Stream/tag validation strict; invalid tags map to sense/response failures.
  - Complex async interplay across data/status endpoints and BH scheduling.
- **Study notes**:
  - Compare stream vs non-stream flow (`uas_using_streams`) to understand dual-path logic.
  - Start from `usb_uas_handle_data()` dispatch, then per-request lifecycle.

---

## FILE: `sources/virtualization-containers/qemu/hw/usb/dev-wacom.c`

- **Purpose**: Emulates Wacom PenPartner tablet with two modes: HID mouse-like reports and vendor-style Wacom reports.
- **Important symbols/config**:
  - State: motion/button accumulators, absolute pen coords, mode (`WACOM_MODE_HID`/`WACOM_MODE_WACOM`), idle timer semantics.
  - HID report descriptor includes multiple report IDs and feature reports.
  - Interface control requests: `WACOM_SET_REPORT`, `WACOM_GET_REPORT`, plus HID get/set idle/report.
- **Dependencies**:
  - QEMU USB/HID descriptor handling, UI mouse event handler APIs.
- **Integration role**:
  - Hooks into QEMU input subsystem (`qemu_add_mouse_event_handler`) and emits USB interrupt IN reports.
  - Supports mode switching by guest control request.
- **Risks / edge cases**:
  - Report behavior depends on guest-selected mode; unsupported requests stall.
  - Event-handler lifecycle needs correct cleanup (`usb_wacom_unrealize`) to avoid stale handlers.
- **Study notes**:
  - Polling/report construction is concentrated in `usb_mouse_poll()` and `usb_wacom_poll()`.
  - Control path determines active report format and is critical for guest driver compatibility.

