# Research: sources/virtualization-containers/qemu/scsi/pr-manager-helper.c

Source group: `group-036644-73acc919cfae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/scsi/meson.build`
- **Purpose:** Selects SCSI PR manager implementation files for build.
- **Important symbols/config:** `host_os == 'linux'` gates real helper-backed implementation; non-Linux gets `pr-manager-stub.c`.
- **Dependencies:** Meson target `block_ss`; source files `utils.c`, `pr-manager.c`, `pr-manager-helper.c`, `pr-manager-stub.c`.
- **Integration role:** Compile-time platform split that determines whether PR manager features are functional or stubbed.
- **Risks:** Feature parity differs by OS; runtime behavior can silently degrade to “not supported” on non-Linux.
- **Study notes:** Start here to understand why QMP/object PR manager APIs may exist but do nothing on some targets.

### `sources/virtualization-containers/qemu/scsi/pr-helper.h`
- **Purpose:** Wire protocol constants/response struct shared between QEMU and `qemu-pr-helper`.
- **Important symbols/config:** `PR_HELPER_CDB_SIZE=16`, `PR_HELPER_SENSE_SIZE=96`, `PR_HELPER_DATA_SIZE=8192`, `PRHelperResponse { result, sz, sense[] }`.
- **Dependencies:** Fixed-width integer types; consumed by both client (`pr-manager-helper.c`) and server (`qemu-pr-helper.c`).
- **Integration role:** ABI contract for request/response framing and max buffer sizes.
- **Risks:** Any size/layout change is protocol-breaking unless both sides update together.
- **Study notes:** Treat as protocol boundary; verify endianness handling around `result/sz`.

### `sources/virtualization-containers/qemu/scsi/pr-manager-helper.c`
- **Purpose:** Linux PR manager implementation that forwards SCSI PR IN/OUT to external helper daemon over Unix socket.
- **Important symbols/config:** `PR_MAX_RECONNECT_ATTEMPTS`, QOM type `TYPE_PR_MANAGER_HELPER`, `path` property, `run/is_connected/complete` class hooks.
- **Dependencies:** QIO channel/socket APIs, `sg_io_hdr`, SCSI constants/utils (`scsi_cdb_xfer`, sense builders), QAPI event `pr_manager_status_changed`.
- **Integration role:** Bridge between block layer PR operations and privileged helper process; does validation, reconnect, response decoding, sense propagation.
- **Risks:** Communication failures map to `LUN_COMM_FAILURE`; assert-based checks (`resp.sz`, opcode assumptions) can hard-fail in debug if protocol peer misbehaves; feature-negotiation field currently fixed to zero.
- **Study notes:** Key flow is `pr_manager_helper_run()`; lock protects socket lifecycle and reconnection state.

### `sources/virtualization-containers/qemu/scsi/pr-manager-stub.c`
- **Purpose:** Non-Linux fallback that disables PR manager functionality.
- **Important symbols/config:** `pr_manager_lookup()` always errors; `qmp_query_pr_managers()` returns `NULL`.
- **Dependencies:** QAPI error/types headers and PR manager interface.
- **Integration role:** Keeps build/API shape intact where helper backend is unavailable.
- **Risks:** Callers must handle `NULL` list vs empty list semantics correctly.
- **Study notes:** Confirms PR managers are intentionally absent, not partially implemented, on non-Linux.

### `sources/virtualization-containers/qemu/scsi/pr-manager.c`
- **Purpose:** Abstract PR manager base class plus lookup/query helpers and async execution wrapper.
- **Important symbols/config:** `TYPE_PR_MANAGER` (abstract, `TYPE_USER_CREATABLE`), `pr_manager_execute()`, `pr_manager_lookup()`, `qmp_query_pr_managers()`.
- **Dependencies:** QOM object model, thread pool coroutine API (`thread_pool_submit_co`), QAPI PR manager info types, tracing.
- **Integration role:** Defines common lifecycle/dispatch contract (`run`, optional `is_connected`) used by concrete implementations.
- **Risks:** Async worker relies on correct refcount pairing (`object_ref`/`object_unref`); implementation-specific `run()` errors flow directly to callers.
- **Study notes:** `qmp_query_pr_managers` enumerates under `objects` container, so object IDs and QOM paths matter operationally.

### `sources/virtualization-containers/qemu/scsi/qemu-pr-helper.c`
- **Purpose:** Privileged daemon that executes persistent reservation commands on passed block-device FDs.
- **Important symbols/config:** Unix socket server, optional daemon mode, pidfile/socket args, `RUNNING/TERMINATE/TERMINATING` state machine, protocol handshake flags, PR IN/OUT dispatch.
- **Dependencies:** QEMU main loop/QIO/thread-pool/trace, Linux SG_IO, optional `libcap-ng` (priv drop), optional multipath stack (`libudev`, `libmpathpersist`, DM ioctls).
- **Integration role:** Security boundary: unprivileged QEMU sends CDB + FD via SCM_RIGHTS; helper performs privileged I/O and returns SCSI status/sense/data.
- **Risks:** Complex parsing path for PR OUT transport IDs; malformed client input closes connection; capability/setup errors are fatal; multipath sense reconstruction is heuristic in some cases.
- **Study notes:** Read `prh_co_entry()` as protocol loop, then `do_pr_in/out()`, then multipath-specific branches for behavioral differences.

### `sources/virtualization-containers/qemu/scsi/trace-events`
- **Purpose:** Declares tracepoints for PR manager command execution.
- **Important symbols/config:** `pr_manager_execute`, `pr_manager_run` with fd/cmd/service-action fields.
- **Dependencies:** QEMU trace backend generation.
- **Integration role:** Observability for command path before and inside worker dispatch.
- **Risks:** Limited coverage (only two points), so deeper helper/socket failures need other logs.
- **Study notes:** Match emitted fields with PR CDB opcode and service-action bytes.

### `sources/virtualization-containers/qemu/scsi/trace.h`
- **Purpose:** Local trace include shim.
- **Important symbols/config:** Includes generated `trace/trace-scsi.h`.
- **Dependencies:** QEMU trace codegen output.
- **Integration role:** Gives SCSI sources access to trace macros declared in `trace-events`.
- **Risks:** Build dependency on generated trace headers.
- **Study notes:** Minimal file; behavior is defined by `trace-events` and trace backend config.

### `sources/virtualization-containers/qemu/scsi/utils.c`
- **Purpose:** Core SCSI utility library: CDB transfer/LBA parsing, sense encode/decode/conversion, errno/status mapping, command-name table.
- **Important symbols/config:** `scsi_cdb_xfer`, `scsi_data_cdb_xfer`, `scsi_cmd_lba`, `scsi_cdb_length`, `scsi_build_sense*`, `scsi_sense_from_errno`, `scsi_sense_from_host_status`, large predefined `sense_code_*` constants.
- **Dependencies:** SCSI constants/types, endian helpers, Linux-conditional errno mappings.
- **Integration role:** Shared foundation used by PR manager/helper and broader SCSI stack for protocol-correct lengths/sense/status behavior.
- **Risks:** Returning `-1` through unsigned-return paths can become large sentinel values if not checked; platform-specific errno mappings can diverge from non-Linux behavior.
- **Study notes:** This file is a semantic hub; audit callers for assumptions on transfer length validity and sense-buffer format (fixed vs descriptor).

