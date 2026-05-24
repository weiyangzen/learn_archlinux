# Research: sources/base-system/lvm2/daemons/dmeventd/libdevmapper-event.pc.in

Source group: `group-003780-3e1ccfe6505f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/daemons/dmeventd/.exported_symbols`
- **Purpose**: Defines the small symbol surface exported from this subcomponent.
- **Important symbols**: `init_fifos`, `fini_fifos`, `daemon_talk`, `dm_event_get_version`.
- **Dependencies**: These map to implementations in `libdevmapper-event.c` / declarations in `dmeventd.h`.
- **Integration role**: Exposes daemon-communication helpers without exposing all internal functions.
- **Risks**: ABI coupling if symbol list and headers drift.
- **Study notes**: Treat this as the intended internal/public boundary for daemon handshake/IPC helpers.

### `sources/base-system/lvm2/daemons/dmeventd/.gitignore`
- **Purpose**: Ignores built daemon binary `dmeventd`.
- **Integration role**: Keeps build artifacts out of version control.
- **Risks**: Minimal; only relevant if output name changes.
- **Study notes**: Confirms in-tree build produces a top-level `dmeventd` executable here.

### `sources/base-system/lvm2/daemons/dmeventd/Makefile.in`
- **Purpose**: Build/install rules for `dmeventd` and `libdevmapper-event` (shared, optionally static).
- **Important configuration/symbols**:
  - `SOURCES=libdevmapper-event.c`, `SOURCES2=dmeventd.c`.
  - `TARGETS=dmeventd` (+ static targets when `@STATIC_LINK@=yes`).
  - Plugin subdir build enabled except `MAKECMDGOALS=device-mapper`.
  - Export policy via `EXPORTED_HEADER=libdevmapper-event.h`, `EXPORTED_FN_PREFIX=dm_event`.
- **Dependencies**: `-ldevmapper`, pthread libs, optional pkg-config generation.
- **Integration role**: Connects daemon binary, client library, and plugin build/install flow.
- **Risks**:
  - Static-link path divergence (`dmeventd.static`, `.a`) may get less runtime coverage.
  - Conditional plugin build behavior tied to make goals can surprise packagers.
- **Study notes**: Installation splits include/lib/daemon targets cleanly; `install_device-mapper` mirrors `install`.

### `sources/base-system/lvm2/daemons/dmeventd/dmeventd.c`
- **Purpose**: Main daemon process for device-mapper event monitoring, IPC handling, thread lifecycle, plugin (DSO) loading, and restart/info flows.
- **Important symbols/configuration**:
  - Lifecycle flags: `_exit_now` with `DM_SIGNALED_EXIT`, `DM_SCHEDULED_EXIT`, `DM_EXITING`.
  - Registries: `_dso_registry`, `_thread_registry`, `_thread_registry_unused`, `_timeout_registry`.
  - Thread states: `DM_THREAD_REGISTERING/RUNNING/GRACE_PERIOD/TERMINATING/DONE`.
  - IPC: FIFO client/server protocol (`_client_read`, `_client_write`, `_process_request`).
  - Timeout engine: dedicated `_timeout_thread` + SIGALRM wakeups.
  - Systemd activation path (`SD_ACTIVATION`, preloaded FIFO FDs), OOM tuning, daemonization logic.
- **Dependencies**:
  - Internal LVM2/libdm APIs (`dm_task_*`, logging, lockfile, SELinux helpers).
  - POSIX threads/signals/poll/fifo/dlopen.
  - Plugin contract symbols: `process_event`, `register_device`, `unregister_device`.
- **Integration role**:
  - Server-side endpoint for `libdevmapper-event` client calls.
  - Orchestrates per-device monitoring threads and DSO callback execution.
  - Supports restart and state reinjection (`GET_STATUS` + replay registrations).
- **Risks**:
  - High concurrency complexity (global mutex + per-thread mutex + timeout mutex + signals).
  - FIFO security relies on file attribute checks but comments note parent-dir trust assumptions.
  - Signal-driven control (`SIGALRM`) mixed with blocking ioctls is fragile and hard to reason about.
  - Manual string protocol parsing (`atoi`, delimiter parsing) can be brittle.
- **Study notes**:
  - Lock ordering is explicitly documented and central to correctness.
  - Grace-period reuse is a major optimization; track state transitions carefully.
  - Monotonic time path (`HAVE_REALTIME`) is a key anti-clock-jump safeguard.

### `sources/base-system/lvm2/daemons/dmeventd/dmeventd.h`
- **Purpose**: Shared internal protocol/constant header between daemon and client library.
- **Important symbols/configuration**:
  - FIFO paths: `DM_EVENT_FIFO_CLIENT`, `DM_EVENT_FIFO_SERVER`.
  - Command enum `dm_event_command` (ACTIVE, REGISTER, UNREGISTER, STATUS, PARAMETERS, etc.).
  - Wire message struct `dm_event_daemon_message`.
  - Exit codes (`EXIT_FIFO_FAILURE`, etc.).
  - Internal IPC APIs: `daemon_talk`, `init_fifos`, `fini_fifos`, `dm_event_get_version`.
- **Dependencies**: `DEFAULT_DM_RUN_DIR` and other build-time macros from broader project config.
- **Integration role**: Defines the daemon/client command protocol contract.
- **Risks**:
  - Multiple `FIXME` notes indicate interface uncertainty and bitmask/enum misuse.
  - If changed without coordinated update, daemon-client compatibility breaks.
- **Study notes**: Not purely public API; includes internal transport details consumed by library.

### `sources/base-system/lvm2/daemons/dmeventd/libdevmapper-event.c`
- **Purpose**: Client-side library that starts/contacts `dmeventd`, marshals protocol messages, and exposes registration/query APIs.
- **Important symbols/configuration**:
  - `struct dm_event_handler` stores DSO path, target device identity, mask, timeout.
  - Public API implementations: `dm_event_register_handler`, `dm_event_unregister_handler`, `dm_event_get_registered_device`.
  - IPC core: `daemon_talk`, `_daemon_write`, `_daemon_read`, sequence check `_check_message_id`.
  - Daemon bootstrap/probing: `_check_for_usable_fifos`, `_start_daemon`, `init_fifos`, `fini_fifos`.
  - Version handshake helper: `dm_event_get_version`.
- **Dependencies**:
  - libdm device queries (`DM_DEVICE_INFO`) to normalize to UUID before daemon calls.
  - FIFO/poll/flock/exec/fork syscalls.
  - Shared protocol constants/structs from `dmeventd.h`.
- **Integration role**:
  - Primary API boundary for other components/tools to control daemon monitoring.
  - Encapsulates daemon startup and communication sequencing.
- **Risks**:
  - Text protocol parsing and reply-format assumptions are fragile.
  - FIFO synchronization relies on file locks and polling timeouts; failure modes can be noisy.
  - Contains deprecation warning path for non-core plugins.
- **Study notes**:
  - Sequence-numbered message IDs are critical for request/response pairing.
  - Device identity is resolved via UUID to stabilize daemon-side matching.

### `sources/base-system/lvm2/daemons/dmeventd/libdevmapper-event.h`
- **Purpose**: Library API and DSO callback contract header for device-mapper event handling.
- **Important symbols/configuration**:
  - `enum dm_event_mask` bitfields for settings/errors/status/timeout and registration-pending flag.
  - `DM_EVENT_PROTOCOL_VERSION 2`.
  - `dm_event_handler_*` create/set/get/register/unregister API.
  - Logging hooks: `dm_event_log_set`, `dm_event_log`, `DM_EVENT_LOG_FN`.
  - Plugin callback prototypes: `process_event`, `register_device`, `unregister_device`.
- **Dependencies**: Requires `dm_task` type and libdm logging conventions.
- **Integration role**:
  - Declares the contract used by both daemon clients and event plugins.
  - Bridges public-ish API and plugin ABI.
- **Risks**:
  - Header explicitly marks interface as technology preview (compatibility may change).
  - Repeated `FIXME` notes about bitmask-as-enum suggest typing/design debt.
- **Study notes**: Distinguish stable practical usage from formal ABI guarantees; versioned protocol constant matters for compatibility checks.

### `sources/base-system/lvm2/daemons/dmeventd/libdevmapper-event.pc.in`
- **Purpose**: `pkg-config` metadata template for consumers of `libdevmapper-event`.
- **Important configuration**:
  - Name `devmapper-event`, version `@DM_LIB_PATCHLEVEL@`.
  - `Cflags: -I${includedir}`, `Libs: -L${libdir} -ldevmapper-event`.
- **Dependencies**: Autoconf substitutions for prefix/lib/include/version.
- **Integration role**: Enables downstream build systems to discover compiler/linker flags.
- **Risks**: Minimal; wrong substitutions would break consumer linking.
- **Study notes**: No transitive libs listed here, so consumers may rely on linker behavior/project packaging for indirect deps.

