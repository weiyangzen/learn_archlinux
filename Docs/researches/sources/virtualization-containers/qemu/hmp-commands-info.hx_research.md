# Research: sources/virtualization-containers/qemu/hmp-commands-info.hx

Source group: `group-036047-fbd34335c2e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/blockdev-nbd.c`

- **Purpose**: Implements QEMU’s built-in NBD server lifecycle and legacy QMP compatibility wrappers (`nbd-server-start/add/remove/stop`) on top of modern block export APIs.
- **Important symbols/config**: `NBDServerData` (listener, TLS creds/authz, connection counters), `NBDConn` list, global `nbd_server`, `qemu_nbd_connections`; defaults via `NBD_DEFAULT_MAX_CONNECTIONS` and `NBD_DEFAULT_HANDSHAKE_MAX_SECS`.
- **Dependencies**: QIO networking (`QIONetListener`, `QIOChannelSocket`), block export layer (`blk_exp_add`, `qmp_block_export_del`, `blk_exp_close_all_type`), TLS object model (`QCryptoTLSCreds`).
- **Integration role**: Bridges inbound NBD sockets to `nbd_client_new()`, exports block nodes as NBD exports, and keeps legacy QMP behavior compatible (e.g., writable downgrade for read-only devices).
- **Risks**: Global singleton state and main-thread assertions; potential shutdown waits (`AIO_WAIT_WHILE_UNLOCKED`) if clients do not close promptly; compatibility paths may hide user intent (silent writable downgrade in old command path).
- **Study notes**: Good entry points are `nbd_server_start()`, `qmp_nbd_server_add()`, and `nbd_blockdev_client_closed()` to understand connection accounting and export teardown coupling.

---

### FILE: `sources/virtualization-containers/qemu/blockdev.c`

- **Purpose**: Central block-device control plane for legacy `-drive` parsing, QMP block graph operations, snapshot/backup/mirror/stream orchestration, block job commands, and transaction semantics.
- **Important symbols/config**: `monitor_bdrv_states`; interface mappings `if_name[]`/`if_max_devs[]`; option schemas `qemu_common_drive_opts`, `qemu_legacy_drive_opts`; transaction action drivers (`internal_snapshot_drv`, `external_snapshot_drv`, backup/bitmap drivers).
- **Dependencies**: Block graph core (`bdrv_*`), block jobs (`job_*`, `block_job_*`), QMP/QAPI visitors/types, throttle subsystem, dirty bitmap APIs, runstate/replay, AioContext migration.
- **Integration role**: Converts user-facing CLI/QMP into graph mutations and jobs with locking/drain discipline; acts as glue between monitor commands and low-level block layer operations.
- **Risks**: Very high complexity and many lock contexts (graph rd/wr locks, drain windows, job lock); transactional rollback paths are nuanced and partial for some job classes; legacy/compat behavior (`-drive`, alias renames) can surprise newer callers.
- **Study notes**: Read in slices: (1) `drive_new()`/`blockdev_init()` option pipeline, (2) `qmp_transaction()` action dispatch and rollback contracts, (3) job entrypoints (`qmp_block_stream`, `qmp_block_commit`, backup/mirror helpers), (4) node lifecycle (`qmp_blockdev_add/del/reopen/set_active`).

---

### FILE: `sources/virtualization-containers/qemu/blockjob.c`

- **Purpose**: Shared block-job framework utilities: job discovery/filtering, BDS attachment and blocking, rate limiting, query/event emission, error-to-action mapping, and job creation scaffolding.
- **Important symbols/config**: `is_block_job()` type filter; `child_job` `BdrvChildClass`; `block_job_create()` setup path; notifier callbacks for QAPI events (`BLOCK_JOB_*`); rate limiter (`BLOCK_JOB_SLICE_TIME`).
- **Dependencies**: Generic job framework (`job_*`), block graph (`bdrv_*` and child attachments), QAPI block-core events, main loop/AIO wait.
- **Integration role**: Provides common behavior consumed by concrete job drivers (backup/mirror/commit/stream), ensuring uniform lifecycle, permissions blocking, and user-visible status/events.
- **Risks**: Concurrency-sensitive interactions across graph lock + job lock + AioContext changes; incorrect unblock/unref order could leak blockers or refs; iostatus/pause behavior affects external management flows.
- **Study notes**: Focus on `block_job_create()`, `block_job_add_bdrv()/remove_all_bdrv()`, and `block_job_error_action()` for correctness-critical control flow.

---

### FILE: `sources/virtualization-containers/qemu/clippy.toml`

- **Purpose**: Rust Clippy lint policy for this tree.
- **Important symbols/config**: `msrv = "1.83.0"`, `allow-mixed-uninlined-format-args = false`, `doc-valid-idents` allowlist.
- **Dependencies**: Rust toolchain/Clippy in build/test workflows.
- **Integration role**: Enforces lint consistency for Rust components and CI expectations.
- **Risks**: MSRV pin can break contributors with older toolchains; stricter lint toggles may cause CI churn when compiler lint behavior changes.
- **Study notes**: Keep aligned with Rust support in `configure`/Meson and CI images.

---

### FILE: `sources/virtualization-containers/qemu/configure`

- **Purpose**: Top-level shell configure driver that probes host/toolchain/features, prepares Python venv + Meson/Ninja environment, derives targets, and generates build config files.
- **Important symbols/config**: feature toggles (`tcg`, `plugins`, `docs`, `rust`, `download`, `static`, `pie`), host/cpu detection logic, target list expansion, cross-compiler/container probing, `config-host.mak`, `config-meson.cross/native`, `config.status`.
- **Dependencies**: shell toolchain (`cc`, `pkg-config`, `ninja`, etc.), Python ≥3.9, bundled `mkvenv.py`, Meson, optional container engine (docker/podman), git submodules.
- **Integration role**: Canonical pre-build orchestration layer bridging legacy configure UX to Meson-based build internals; also sets per-target firmware/test prerequisites.
- **Risks**: Large monolithic script with many compatibility branches; subtle host/cross/target interactions; environment-sensitive behavior can be hard to reproduce; failure modes around missing subprojects/venv/tool versions.
- **Study notes**: Trace execution in phases: argument parse, host/tool detection, feature validation, target/compiler probing, config file emission, Meson invocation.

---

### FILE: `sources/virtualization-containers/qemu/cpu-common.c`

- **Purpose**: Common CPU-thread coordination primitives for user/system emulation: CPU list management, exclusive execution sections, and run-on-CPU work queueing.
- **Important symbols/config**: global locks/conds (`qemu_cpu_list_lock`, `exclusive_cond`, `exclusive_resume`, `qemu_work_cond`), `pending_cpus`, `cpus_queue`, thread-local `current_cpu`, `qemu_work_item`.
- **Dependencies**: CPU core structures (`CPUState`), main-loop synchronization, BQL handling for exclusive work, tracing.
- **Integration role**: Core synchronization substrate used by CPU execution loops and cross-thread CPU control operations.
- **Risks**: Deadlock/ordering hazards around exclusive sections and BQL; memory ordering relies on atomics + barriers; queueing synchronous work waits on condition variable and thread-local `current_cpu` restoration.
- **Study notes**: Understand `start_exclusive()/end_exclusive()` with `cpu_exec_start()/cpu_exec_end()` as a matched protocol; then inspect `process_queued_cpu_work()` for lock/BQL transitions.

---

### FILE: `sources/virtualization-containers/qemu/cpu-target.c`

- **Purpose**: Target-side CPU helpers for single-step toggling and fatal abort reporting.
- **Important symbols/config**: `cpu_single_step()` (updates `singlestep_enabled` and accelerator debug hooks), `cpu_abort()` (state dump, log duplication, replay finalization, abort path).
- **Dependencies**: accelerator ops (`cpus_get_accel()`), CPU dump/logging, replay subsystem, tracing.
- **Integration role**: Connects target CPU state changes to accelerator backends and provides consistent fatal diagnostics.
- **Risks**: `cpu_abort()` is terminal and intentionally forceful; debug/replay side effects depend on subsystem state at crash time.
- **Study notes**: Small file; primary interest is how single-step interacts with accelerator `update_guest_debug`.

---

### FILE: `sources/virtualization-containers/qemu/event-loop-base.c`

- **Purpose**: Abstract QOM base type for event loop backends with common tunables and user-creatable lifecycle hooks.
- **Important symbols/config**: `EventLoopBaseParamInfo` offset-based property dispatch; properties `aio-max-batch`, `thread-pool-min`, `thread-pool-max`; class hooks `init`, `update_params`, `can_be_deleted`.
- **Dependencies**: QOM/object interfaces, QAPI visitors, thread-pool defaults (`THREAD_POOL_MAX_THREADS_DEFAULT`).
- **Integration role**: Shared parameter handling and creation semantics reused by concrete event-loop implementations.
- **Risks**: Offset-based generic field access depends on struct layout correctness; runtime param updates can fail via subclass hook.
- **Study notes**: Map subclass implementations of `EventLoopBaseClass` to see where `update_params()` and `init()` actually apply settings.

---

### FILE: `sources/virtualization-containers/qemu/gitdm.config`

- **Purpose**: Configuration for LWN `gitdm` contributor/employer analytics on QEMU history.
- **Important symbols/config**: `EmailAliases`, `EmailMap`, multiple `GroupMap` entries (companies, individuals, academics/interns, robots), `FileTypeMap`.
- **Dependencies**: External gitdm tooling and referenced mapping files under `contrib/gitdm/`.
- **Integration role**: Reporting/maintainer analytics metadata, not runtime/build behavior.
- **Risks**: Stale mappings can misattribute contributions; requires upkeep as affiliations/emails evolve.
- **Study notes**: Validate referenced map files for completeness/sort order when updating contributor analytics.

---

### FILE: `sources/virtualization-containers/qemu/hmp-commands-info.hx`

- **Purpose**: Declarative command table + embedded docs for HMP `info ...` commands; consumed by code/doc generation pipeline.
- **Important symbols/config**: `HMPCommand` entries (`name`, `args_type`, `params`, `help`, handler pointers/arch masks/flags), paired `SRST/ERST` documentation blocks.
- **Dependencies**: HMP command handlers (`hmp_info_*`, `qmp_x_query_*` bridges), architecture feature macros, doc tooling format conventions.
- **Integration role**: Single source for monitor command metadata and help/docs synchronization.
- **Risks**: Drift risk between handler behavior and SRST text; conditional compilation blocks can hide commands by build config/arch.
- **Study notes**: When adding commands, ensure both command struct and SRST docs are updated together, and verify `args_type` parsing semantics match handler expectations.

