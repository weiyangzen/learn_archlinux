# Research: sources/virtualization-containers/qemu/backends/tpm/tpm_passthrough.c

Source group: `group-036073-d00df042bb5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/backends/tpm/Kconfig`
- **Purpose:** Defines build-time feature toggles for TPM backends.
- **Important config:** `TPM_BACKEND` (base), `TPM_PASSTHROUGH` (default `y`, requires `LINUX`), `TPM_EMULATOR` (default `y`).
- **Dependencies:** All depend on top-level `TPM`; passthrough additionally depends on Linux host support.
- **Integration role:** Gates which TPM backend implementations are compiled/available in QEMU.
- **Risks/notes:** Comment notes missing host-arch check for passthrough (`FIXME`), so config constraints may be incomplete.

## `sources/virtualization-containers/qemu/backends/tpm/meson.build`
- **Purpose:** Build wiring for TPM backend sources.
- **Important symbols/config:** `have_tpm`, `CONFIG_TPM_PASSTHROUGH`, `CONFIG_TPM_EMULATOR`.
- **Dependencies:** Always adds `tpm_backend.c` + `tpm_util.c` when TPM is enabled; conditionally adds backend-specific files.
- **Integration role:** Couples Kconfig outputs to actual compilation units in `system_ss`.
- **Risks/notes:** Misalignment between Kconfig/meson flags would silently drop backend features at build time.

## `sources/virtualization-containers/qemu/backends/tpm/tpm_backend.c`
- **Purpose:** Abstract TPM backend base class + async request dispatch framework.
- **Important symbols/config:** `TPMBackend`, `TPMBackendClass`, `TPMIfClass`, `tpm_backend_deliver_request`, `tpm_backend_finish_sync`, `tpm_backend_startup_tpm`.
- **Dependencies:** QOM type system, thread pool (`thread_pool_submit_aio`), AIO polling, QAPI error reporting.
- **Integration role:** Normalizes lifecycle (`init/startup/reset/cancel/query`) for concrete backends (passthrough/emulator) and notifies TPM frontend interface on completion.
- **Risks/notes:** Single in-flight command enforced (`s->cmd`); concurrent submit attempts only log error. `finish_sync` busy-polls until completion. Correctness relies on BQL assumption for `s->cmd` transitions.

## `sources/virtualization-containers/qemu/backends/tpm/tpm_emulator.c`
- **Purpose:** Full TPM emulator backend using a control chardev plus data channel protocol.
- **Important symbols/config:** `TPMEmulator`, `tpm_emulator_ctrlcmd`, `CMD_*` protocol ops, capability checks (`PTM_CAP_*`), migration hooks (`pre_save`, `post_load`, VMState blobs).
- **Dependencies:** Chardev frontend, QIO channels/sockets, runstate/migration APIs, `tpm_ioctl.h` protocol structs, `tpm_util` helpers, QAPI clone/visit.
- **Integration role:** Implements all backend virtuals (request handling, startup, cancel, established flag, buffer size, options export) and migration state transfer of TPM blobs.
- **Risks/notes:** Some operations are explicitly blocking (`cancel_cmd` FIXME). State blob transfer assumes strict size/protocol consistency and can fail hard on partial I/O. Migration is blocked if required caps are absent; good safety but feature-sensitive. Endianness conversion is pervasive and critical.

## `sources/virtualization-containers/qemu/backends/tpm/tpm_int.h`
- **Purpose:** Internal TPM constants, packet header structs, shared utility declarations.
- **Important symbols/config:** `tpm_req_hdr`, `tpm_resp_hdr`, TPM 1.2/2.0 ordinals/capability constants, `TPMSizedBuffer`, `TPM_STANDARD_CMDLINE_OPTS`.
- **Dependencies:** `qemu/option.h`, `system/tpm.h`.
- **Integration role:** Common contract layer used by both emulator and passthrough/util code for command framing and option schema.
- **Risks/notes:** Header fields are protocol-level and packed; any layout drift breaks wire compatibility.

## `sources/virtualization-containers/qemu/backends/tpm/tpm_ioctl.h`
- **Purpose:** Defines PTM control protocol structures, capability bits, ioctl IDs, and non-ioctl command IDs.
- **Important symbols/config:** `ptm_*` structs, `PTM_CAP_*`, `PTM_BLOB_TYPE_*`, `PTM_STATE_FLAG_*`, `CMD_*` enum.
- **Dependencies:** Platform ioctl headers (`sys/ioctl.h`, optional `sys/ioccom.h`), endian-aware consumers.
- **Integration role:** Shared protocol ABI between QEMU TPM emulator backend and external TPM emulator/service (e.g., swtpm-like control plane).
- **Risks/notes:** Comments note special transport behavior (response contains only `resp` part; large buffer limits differ), so misuse of size assumptions can cause subtle interoperability bugs.

## `sources/virtualization-containers/qemu/backends/tpm/tpm_passthrough.c`
- **Purpose:** TPM passthrough backend that forwards guest TPM commands to host `/dev/tpm*`.
- **Important symbols/config:** `TPMPassthruState`, `tpm_passthrough_unix_tx_bufs`, `tpm_passthrough_open_sysfs_cancel`, `TPM_PASSTHROUGH_DEFAULT_DEVICE`.
- **Dependencies:** Host TPM character device, sysfs cancel entry, `tpm_util_test_tpmdev`/`tpm_util_get_buffer_size`, QAPI options clone.
- **Integration role:** Concrete `TPMBackendClass` implementation for direct host TPM usage, including cancel/reset behavior and option export.
- **Risks/notes:** Source has explicit concurrency FIXME around shared flags (`tpm_executing`, `tpm_op_canceled`). Cancel semantics depend on kernel/driver behavior and may fail or affect only some TPM implementations.

## `sources/virtualization-containers/qemu/backends/tpm/tpm_util.c`
- **Purpose:** Shared TPM helper utilities: property binding, probing, buffer-size queries, error response generation, tracing dump support.
- **Important symbols/config:** `qdev_prop_tpm`, `tpm_util_test_tpmdev`, `tpm_util_get_buffer_size`, `tpm_util_write_fatal_error_response`, `tpm_sized_buffer_reset`.
- **Dependencies:** QOM property/visitor APIs, low-level fd I/O + `g_poll`, TPM constants from `tpm_int.h`, trace subsystem.
- **Integration role:** Bridges device property assignment to backend lookup/init; provides protocol probing used by emulator and passthrough setup paths.
- **Risks/notes:** `tpm_util_request` uses a fixed 1-second poll timeout; slow TPM/responders may be treated as failure. Robustness depends on strict response length/header checks.

## `sources/virtualization-containers/qemu/backends/tpm/trace-events`
- **Purpose:** Declares tracepoints for TPM backend operations.
- **Important symbols/config:** Events for passthrough request/reset, util buffer-size diagnostics, emulator lifecycle/capability/state-blob/migration paths.
- **Dependencies:** QEMU tracing framework (`docs/devel/tracing.rst` syntax).
- **Integration role:** Observability surface for debugging protocol flow, capability negotiation, migration state handling, and sizing mismatches.
- **Risks/notes:** Coverage is good for emulator path; passthrough has fewer detailed events, so some failures rely on error logs instead of trace detail.

## `sources/virtualization-containers/qemu/backends/tpm/trace.h`
- **Purpose:** Includes generated trace header for this backend directory.
- **Important symbols/config:** `#include "trace/trace-backends_tpm.h"`.
- **Dependencies:** Build-generated trace artifacts.
- **Integration role:** Single include point enabling trace macros used across TPM backend sources.
- **Risks/notes:** Build/trace generation mismatch would break compile-time trace macro resolution.

