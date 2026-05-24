# Research: sources/virtualization-containers/qemu/include/scsi/pr-manager.h

Source group: `group-036452-263f834cc8a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/scsi/constants.h`

**Purpose**
- Central SCSI protocol constant catalog: opcodes, status/sense keys, device types, mode pages, MMC profiles, persistent reservation (PR) action/type values.

**Important symbols / configuration**
- Command opcodes: `READ_10`, `WRITE_10`, `INQUIRY`, `MODE_SENSE_10`, `UNMAP`, `REPORT_LUNS`, `PERSISTENT_RESERVE_IN/OUT`, `SERVICE_ACTION_IN_16`, etc.
- Status/sense basics: `GOOD`, `CHECK_CONDITION`, `STATUS_MASK`; sense keys like `NOT_READY`, `ILLEGAL_REQUEST`, `DATA_PROTECT`.
- Device typing: `TYPE_DISK`, `TYPE_ROM`, `TYPE_ZBC`, `TYPE_WLUN`, etc.
- Optical/media constants: mode pages, event notification (`GESN_*`, `MEC_*`), CD geometry (`CD_MINS`, `CD_FRAMESIZE`, `CD_MAX_BYTES`), MMC profiles (`MMC_PROFILE_*`).
- PR-specific constants: `PRI_*`, `PRO_*`, `PR_TYPE_*`.

**Dependencies**
- Pure macro header; no includes in this file.
- Consumers must already have integer types if needed, but macros here are standalone.

**Integration role**
- Shared vocabulary for SCSI emulation, passthrough, decoding/logging, and command dispatch tables across QEMU SCSI-related modules.
- Supports consistent mapping between numeric wire values and semantic names.

**Risks**
- Duplicate opcode values with different semantic aliases (`0x1b`, `0x2a`, `0x34`, etc.) can confuse command-name mapping if device class/context is ignored.
- Spec drift risk: constants may lag newer SPC/SBC/MMC revisions.
- Mixed historical/Linux-origin naming may produce ambiguity for contributors.

**Study notes**
- Treat this as a protocol dictionary, not behavior.
- When tracing a command path, combine opcode here with device type and service-action fields to resolve real meaning.

---

### `sources/virtualization-containers/qemu/include/scsi/pr-manager.h`

**Purpose**
- Declares an abstract QOM interface/class for persistent reservation management backends (`PRManager`), including async execution hooks.

**Important symbols / configuration**
- Type ID: `TYPE_PR_MANAGER` and `OBJECT_DECLARE_TYPE(...)`.
- `PRManagerClass` virtuals:
  - `run(PRManager*, int fd, struct sg_io_hdr *hdr)` for PR command execution (thread-pool context).
  - `is_connected(PRManager*)` for backend availability.
- Public API:
  - `pr_manager_is_connected(...)`
  - `pr_manager_execute(...)` (`coroutine_fn`, `AioContext` aware)
  - `pr_manager_lookup(const char *id, Error **errp)`

**Dependencies**
- QEMU object system: `qom/object.h`, `qom/object_interfaces.h`
- QAPI visitor/error infrastructure: `qapi/visitor.h`
- Async I/O/coroutines: `qemu/aio.h`
- Linux SG interface coupling through forward-declared `struct sg_io_hdr`.

**Integration role**
- Provides pluggable PR backend abstraction so SCSI/block code can issue PR operations without hardwiring one transport/implementation.
- Bridges coroutine/Aio call sites with threaded execution for potentially blocking SG IO.

**Risks**
- Backend misimplementation of `run`/`is_connected` can cause silent PR failures or hangs.
- Thread-pool + coroutine boundary implies synchronization/lifetime hazards around `fd`/`sg_io_hdr`.
- `sg_io_hdr` dependency ties behavior to Linux SG semantics at interface boundary.

**Study notes**
- Follow implementations of `PRManagerClass.run` to understand real PR command flow and error propagation.
- Check how `pr_manager_lookup` IDs are configured (object creation path) for deployment behavior.

---

### `sources/virtualization-containers/qemu/include/scsi/utils.h`

**Purpose**
- Declares shared SCSI utility types/functions for CDB parsing, sense encoding/decoding, errno/status translation, and command metadata.

**Important symbols / configuration**
- Sizes/constants: `SCSI_CMD_BUF_SIZE` (16), `SCSI_SENSE_LEN` (18), scanner sense len, inquiry len.
- Core types:
  - `enum SCSIXferMode` (`NONE`, `FROM_DEV`, `TO_DEV`)
  - `enum SCSIHostStatus` host-side transport/status codes
  - `SCSICommand` (raw CDB, length, xfer size, LBA, mode)
  - `SCSISense` (`key/asc/ascq`)
- Sense helpers:
  - Build/parse/convert sense buffers (`scsi_build_sense*`, `scsi_parse_sense_buf`, `scsi_convert_sense`)
  - Predefined canonical sense constants (`sense_code_*`, `SENSE_CODE(x)`)
  - Mapping to/from host/errno (`scsi_sense_to_errno`, `scsi_sense_from_errno`, `..._host_status`)
- CDB helpers: `scsi_cmd_lba`, `scsi_cdb_xfer`, `scsi_cdb_length`, `scsi_command_name`.
- Linux-specific SG driver flags behind `#ifdef CONFIG_LINUX`.

**Dependencies**
- Conditional Linux dependency: `<scsi/sg.h>` only when `CONFIG_LINUX`.
- Requires standard integer/bool/size types from surrounding includes in translation units.

**Integration role**
- Shared protocol utility surface used by emulated devices, passthrough paths, and error handling/reporting code.
- Normalizes how SCSI errors are surfaced to guest vs host errno domains.

**Risks**
- Sense/errno translation is inherently lossy; wrong mapping can mislead guest retry behavior.
- Buffer-length mismatches (fixed vs descriptor sense, short input) can cause subtle decoding bugs.
- `SCSI_CMD_BUF_SIZE` fixed at 16 means variable-length CDB (`0x7f`) handling must be carefully managed elsewhere.

**Study notes**
- Pair this header with its `.c` implementation to see exact ASC/ASCQ tables and retryability logic.
- Verify guest-recoverability decisions (`scsi_sense_buf_is_guest_recoverable`) in any reliability/debug work.

