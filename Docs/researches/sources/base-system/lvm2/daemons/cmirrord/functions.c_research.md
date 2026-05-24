# Research: sources/base-system/lvm2/daemons/cmirrord/functions.c

Source group: `group-003779-cd109ad47a07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/daemons/cmirrord/.gitignore`
- **Purpose:** Ignore the built daemon binary `cmirrord`.
- **Important symbols/config:** Single pattern `cmirrord`.
- **Dependencies:** Build output naming in `Makefile.in`.
- **Integration role:** Keeps generated executable out of VCS.
- **Risks:** If binary name changes, ignore rule may become stale.
- **Study notes:** Confirms in-tree build artifact is expected in this directory.

### `sources/base-system/lvm2/daemons/cmirrord/Makefile.in`
- **Purpose:** Build/install recipe for `cmirrord`.
- **Important symbols/config:** `SOURCES`, `TARGETS`, `CPG_LIBS/CPG_CFLAGS`, `LMLIBS += ... -ldevmapper`.
- **Dependencies:** Corosync CPG libs, `libdevmapper`, shared build template `make.tmpl`.
- **Integration role:** Produces daemon from local source set and installs to `$(usrsbindir)`.
- **Risks:** Link/runtime failures if cluster libs mismatch target system.
- **Study notes:** `install` aliases to `install_cluster`; daemon-specific extra exec flags are injected via `EXTRA_EXEC_*`.

### `sources/base-system/lvm2/daemons/cmirrord/clogd.c`
- **Purpose:** Main daemon entrypoint, lifecycle, signal handling, daemonization.
- **Important symbols/config:** `exit_now`, `signal_mask`, `CMIRRORD_PIDFILE`, `init_all()/cleanup_all()`, foreground `-f`.
- **Dependencies:** Local/kernel path (`local.*`), cluster path (`cluster.*`), poll loop (`link_mon.*`), lockfile/SELinux helpers from devmapper.
- **Integration role:** Runs event loop: `links_monitor()` -> `links_issue_callbacks()`; coordinates clean shutdown only when no active logs.
- **Risks:** Uses legacy `signal()` with noted race/FIXME around shared `signal_mask`; parent/child startup sync relies on signals/wait semantics.
- **Study notes:** Exit refusal when cluster logs exist is intentional data-safety behavior.

### `sources/base-system/lvm2/daemons/cmirrord/cluster.c`
- **Purpose:** Cluster transport/state machine for distributed mirror log operations via Corosync CPG.
- **Important symbols/config:** `struct clog_cpg`, states `INVALID/VALID/LEAVING`, `my_cluster_id`, `startup_list`, `working_list`, checkpoint pipeline (`prepare/export/import`), `DM_ULOG_*` handling.
- **Dependencies:** Corosync `cpg_*`; optional OpenAIS checkpoint API gated by `CMIRROR_HAS_CHECKPOINT` (currently `0`); request endian/version conversion in `compat.*`; local execution path (`do_request`, `kernel_send`).
- **Integration role:** Broadcasts requests, elects server as lowest nodeid, routes responses back to kernel, handles joins/leaves, startup replay, and resend-on-server-change behavior.
- **Risks:** Multiple explicit FIXMEs: list corruption risk in checkpoint export failures, stale-checkpoint timing hazards, partial error recovery, heavy retry loops, complex state transitions around rapid membership churn.
- **Study notes:** Critical file for correctness; read along with `functions.c` to understand request semantics and with `compat.c` for wire-format assumptions.

### `sources/base-system/lvm2/daemons/cmirrord/cluster.h`
- **Purpose:** Public cluster interface and cluster request wrapper definition.
- **Important symbols/config:** `DM_ULOG_RESPONSE`, `DM_ULOG_CHECKPOINT_READY`, `DM_ULOG_MEMBER_JOIN`, `struct clog_request` with version union/originator/pit_server.
- **Dependencies:** `libdevmapper` list types and `dm-log-userspace` request structure.
- **Integration role:** Contract between local, cluster, and compatibility layers.
- **Risks:** Wire-layout sensitivity; comments emphasize 32/64-bit size stability requirements.
- **Study notes:** Version union is both ABI padding and endian negotiation mechanism.

### `sources/base-system/lvm2/daemons/cmirrord/common.h`
- **Purpose:** Shared constants for daemon exit codes and fixed request buffer sizing.
- **Important symbols/config:** `EXIT_*` startup failure codes, `DM_ULOG_REQUEST_SIZE` (`1024`), `DM_ULOG_REQUEST_DATA_SIZE`.
- **Dependencies:** Used broadly by startup, local netlink messaging, and request marshalling.
- **Integration role:** Standardizes parent-visible failure reasons and message size limits.
- **Risks:** Fixed 1 KiB request envelope can truncate future larger payload needs.
- **Study notes:** Parent-side daemon startup diagnostics in `clogd.c` map directly to these codes.

### `sources/base-system/lvm2/daemons/cmirrord/compat.c`
- **Purpose:** Cross-version and endian compatibility for inter-node `clog_request` payloads.
- **Important symbols/config:** `COMPAT_OFFSET` (`256`) for older formats, `CLOG_TFR_VERSION` path, `v5_*` endian converters, type-specific data conversion switch.
- **Dependencies:** `cluster.h` request layout; endian helpers from `lib/mm/xlate.h`.
- **Integration role:** Called before cluster send and after cluster receive to keep mixed-endian/mixed-version nodes interoperable.
- **Risks:** Manual per-request-type conversion is brittle; unknown request types may hard-fail (`exit`) in some paths.
- **Study notes:** Older versions (2/3/4) are partially handled by offsetting into embedded upstream structure.

### `sources/base-system/lvm2/daemons/cmirrord/compat.h`
- **Purpose:** Compatibility-layer API and transfer version constant.
- **Important symbols/config:** `CLOG_TFR_VERSION 5`, `clog_request_to_network`, `clog_request_from_network`.
- **Dependencies:** Consumed by cluster send/receive path.
- **Integration role:** Declares wire-format normalization boundary.
- **Risks:** Version constant drift would break cluster interoperability.
- **Study notes:** Inline version history comment is useful for historical support scope.

### `sources/base-system/lvm2/daemons/cmirrord/functions.c`
- **Purpose:** Core userspace mirror-log logic and request dispatcher (`do_request`).
- **Important symbols/config:** `struct log_c` state, `log_list/log_pending_list`, bitmap operations (`clean_bits/sync_bits`), disk log header (`MIRROR_MAGIC`), resume/suspend flow, checkpoint state push/pull.
- **Dependencies:** Devmapper bitset/list APIs, kernel request definitions, filesystem/block device syscalls, cluster callbacks (`cluster_postsuspend`, `create/destroy_cluster_cpg`).
- **Integration role:** Implements semantics for all `DM_ULOG_*` operations, including region tracking, resync work allocation, disk-backed log persistence, and debug/status reporting.
- **Risks:** Many FIXMEs and race comments; device-path discovery is racy; manual parsing and memory management are error-prone; behavior under rapid suspend/resume is guarded by timing workaround (`sleep`).
- **Study notes:** This is the behavioral core; start with `do_request`, then `clog_resume`, `clog_get_resync_work`, `clog_set_region_sync`, and checkpoint `push_state/pull_state`.

### `sources/base-system/lvm2/daemons/cmirrord/functions.h`
- **Purpose:** Public API for request execution and log/checkpoint helpers.
- **Important symbols/config:** `LOG_RESUMED`, `LOG_SUSPENDED`, `do_request`, `local_resume`, `push_state/pull_state`, debug/status exports.
- **Dependencies:** `cluster.h`, `dm-log-userspace`, devmapper utilities.
- **Integration role:** Bridge header used by local transport and cluster transport to invoke log operations.
- **Risks:** State constants are simple ints; misuse across modules could cause subtle logic errors.
- **Study notes:** Useful index of which operations are intentionally cross-module.

### `sources/base-system/lvm2/daemons/cmirrord/link_mon.c`
- **Purpose:** Minimal FD registration/poll/callback dispatcher.
- **Important symbols/config:** Dynamic `pfds` array (`used_pfds/free_pfds`), linked callback list, `links_monitor`, `links_issue_callbacks`.
- **Dependencies:** `poll(2)` and memory allocation.
- **Integration role:** Shared event loop substrate for both netlink socket and cluster CPG fd(s).
- **Risks:** No explicit handling for `POLLHUP/POLLERR`; unregister scans all entries without early break; callback ordering depends on insertion.
- **Study notes:** Designed for single-threaded daemon loop; correctness relies on cooperative callbacks.

### `sources/base-system/lvm2/daemons/cmirrord/link_mon.h`
- **Purpose:** Event-loop callback registration interface.
- **Important symbols/config:** `links_register`, `links_unregister`, `links_monitor`, `links_issue_callbacks`.
- **Dependencies:** Implemented in `link_mon.c`.
- **Integration role:** Common contract used by `local.c`, `cluster.c`, and main loop.
- **Risks:** No opaque handle; fd uniqueness enforced at runtime only.
- **Study notes:** Keep in mind callbacks are invoked only after `links_monitor` marks readiness.

### `sources/base-system/lvm2/daemons/cmirrord/local.c`
- **Purpose:** Kernel-facing transport over netlink connector for dm userspace log requests.
- **Important symbols/config:** `cn_fd`, `recv_buf/send_buf`, `kernel_recv`, `kernel_send`, `kernel_ack`, `do_local_work`.
- **Dependencies:** Linux connector/netlink headers, `do_request` and `cluster_send` for execution/routing, `link_mon` for event wiring.
- **Integration role:** Entry point for kernel requests; handles local-only ops directly, forwards cluster-coordinated ops to CPG, returns responses/acks to kernel.
- **Risks:** Buffer/size assumptions are tight; stack-buffer reuse and wrapper reinterpretation in `kernel_recv` is subtle; limited error handling for partial/transient netlink issues.
- **Study notes:** Request routing switch here defines which operations require cluster consensus vs local processing.

### `sources/base-system/lvm2/daemons/cmirrord/local.h`
- **Purpose:** Local netlink module interface.
- **Important symbols/config:** `init_local`, `cleanup_local`, `kernel_send`.
- **Dependencies:** Consumed by daemon main and cluster response path.
- **Integration role:** Encapsulates kernel IPC initialization and response emission.
- **Risks:** `kernel_send(void *data)` is loosely typed, so caller discipline matters.
- **Study notes:** Minimal header; behavior details live entirely in `local.c`.

### `sources/base-system/lvm2/daemons/cmirrord/logging.c`
- **Purpose:** Logging globals, request-type string table, compile-time conditional log toggles.
- **Important symbols/config:** `__rq_types_off_by_one`, `log_is_open`, `log_membership_change/log_checkpoint/log_resend_requests`.
- **Dependencies:** Macros from `logging.h`; compile flags `MEMB/CKPT/RESEND`.
- **Integration role:** Centralizes runtime flags used by conditional debug pathways across daemon.
- **Risks:** Off-by-one lookup table requires valid request_type indexing discipline.
- **Study notes:** Useful for mapping numeric request types during tracing.

### `sources/base-system/lvm2/daemons/cmirrord/logging.h`
- **Purpose:** Logging macros and shared logging state declarations.
- **Important symbols/config:** `SHORT_UUID`, `RQ_TYPE`, `LOG_OPEN/CLOSE`, `LOG_DBG/LOG_PRINT/LOG_ERROR`, `LOG_COND`.
- **Dependencies:** `syslog` and stdio; externs provided by `logging.c`.
- **Integration role:** Uniform logging API across all cmirrord modules, with foreground/syslog dual-mode behavior.
- **Risks:** `RQ_TYPE(x)` assumes valid range; `SHORT_UUID` macro evaluates `strlen` multiple times.
- **Study notes:** Debug verbosity is compile-time (`DEBUG`) plus runtime conditional flags.

