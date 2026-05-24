# Research: sources/base-system/lvm2/daemons/dmeventd/plugins/vdo/dmeventd_vdo.c

Source group: `group-003787-2b2145134f1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/daemons/dmeventd/plugins/vdo/.exported_symbols`

**Purpose**
- Declares the plugin ABI surface exported to `dmeventd`.

**Important symbols**
- `process_event`
- `register_device`
- `unregister_device`

**Integration role**
- Confirms this module is a dynamically loaded `dmeventd` plugin with the standard lifecycle/event entrypoints.

**Risks / study notes**
- Export list is minimal and strict; renaming/removing these breaks plugin loading/runtime dispatch.


## FILE: `sources/base-system/lvm2/daemons/dmeventd/plugins/vdo/Makefile.in`

**Purpose**
- Build/install recipe for the VDO event plugin shared object.

**Important configuration**
- `SOURCES = dmeventd_vdo.c`
- `LIB_NAME = libdevmapper-event-lvm2vdo`
- `LIB_SHARED = $(LIB_NAME).$(LIB_SUFFIX)`
- Links against `-ldevmapper-event-lvm2` with `CLDFLAGS` pointing at `.../plugins/lvm2`.
- `install_lvm2: install_dm_plugin` and `install: install_lvm2`.

**Dependencies**
- Uses top-level LVM build templates via `include $(top_builddir)/make.tmpl`.
- Depends on the core lvm2 dmeventd plugin support library.

**Integration role**
- Produces the plugin artifact expected by dmeventd’s plugin loader and hooks into normal LVM install flow.

**Risks / study notes**
- Correct runtime behavior depends on matching plugin ABI/version from shared `lvm2` event library (`LIB_VERSION_LVM` coupling).


## FILE: `sources/base-system/lvm2/daemons/dmeventd/plugins/vdo/dmeventd_vdo.c`

**Purpose**
- Implements VDO-specific monitoring policy for `dmeventd`: watches pool usage, warns at high utilization, and triggers configured remediation commands.

**Important symbols/configuration**
- Threshold constants:
- `WARNING_THRESH = 80%`
- `CHECK_STEP = 5%`
- `CHECK_MINIMUM = 50%`
- `MAX_FAILS = 256` (bounded retry backoff)
- State container `struct dso_state` tracks memory pool, thresholds, failure backoff, child process state, command argv/string, signal mask state.
- Exported entrypoints:
- `register_device(...)`: initialize per-device state and resolve policy command.
- `process_event(...)`: parse VDO status, evaluate thresholds/retries, run policy.
- `unregister_device(...)`: stop monitoring, reap/terminate child if needed, cleanup.
- Internal helpers:
- `_run_command`, `_use_policy`, `_wait_for_pid`
- `_init_thread_signals`, `_restore_thread_signals` (SIGCHLD handling)

**Dependencies**
- LVM/dm APIs: `dmeventd_lvm2_*`, `dm_task_*`, `dm_get_next_target`, `dm_vdo_status_parse`, `dm_make_percent`, `dm_pool_*`.
- POSIX process/signal APIs: `fork`, `execvp`, `waitpid`, `sigaction`, `pthread_sigmask`, `kill`, `sleep`.
- Environment variables used:
- `LVM_RUN_BY_DMEVENTD=1`
- `DMEVENTD_VDO_POOL=<percent>`

**Integration role**
- Acts as policy bridge between kernel/device-mapper VDO status events and user/admin-configured command execution (either internal `lvm` command path or external absolute-path command).
- Handles `DM_EVENT_DEVICE_ERROR` specially by forcing immediate policy attempt and trying a non-flushing status refresh.

**Risks**
- Command parsing is format-sensitive:
- For external commands, expects absolute path and derives exactly one device argument via last-space split.
- Complex quoting/multi-arg commands are not robustly modeled.
- Child execution model allows only one concurrent command; events are skipped while child runs.
- FD cleanup in child closes `3..254`; descriptors above 254 are not explicitly handled.
- Retry logic intentionally delays repeated failures (exponential-ish via `max_fails <<= 1`), which may postpone remediation under persistent faults.
- Signal/thread interactions are delicate; SIGCHLD unblocking/restoration failures only log warnings.

**Study notes**
- Key behavior to trace first: `process_event()` threshold progression (`percent_check`) plus failure backoff (`fails/max_fails`).
- Registration path decision point: `_dmeventd_vdo_command` resolution and branch between internal `lvm` execution vs external `execvp`.
- Cleanup semantics worth testing: unregister escalation (`SIGINT/SIGTERM` then `SIGKILL`) and post-kill state handling.

