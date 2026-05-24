# Research: sources/base-system/lvm2/daemons/dmeventd/plugins/thin/dmeventd_thin.c

Source group: `group-003786-478901050480`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/thin/.exported_symbols`
- **Purpose:** Declares the plugin ABI surface exported from the thin dmeventd plugin shared object.
- **Important symbols:** `process_event`, `register_device`, `unregister_device`.
- **Integration role:** These names match the dmeventd plugin lifecycle hooks, allowing the daemon to load and call this module dynamically.
- **Risk:** Export list is strict; symbol rename/signature drift in `dmeventd_thin.c` can break runtime loading even if build succeeds.
- **Study notes:** Treat this file as the contract between plugin binary and dmeventd loader.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/thin/Makefile.in`
- **Purpose:** Builds and installs the thin-pool dmeventd plugin library.
- **Important configuration:**
  - `SOURCES = dmeventd_thin.c`
  - `LIB_NAME = libdevmapper-event-lvm2thin`
  - `LIB_SHARED = $(LIB_NAME).$(LIB_SUFFIX)`
  - `CLDFLAGS += -L.../plugins/lvm2`
  - `LIBS += -ldevmapper-event-lvm2`
- **Dependencies:** Links against `libdevmapper-event-lvm2` from sibling plugin infrastructure; inherits common build/install logic from `$(top_builddir)/make.tmpl`.
- **Integration role:** Wires this plugin into LVM2’s standard `install_dm_plugin` path via `install_lvm2`/`install`.
- **Risk:** Build/link coupling to lvm2 plugin support library path; packaging or out-of-tree layout mismatches can cause unresolved linkage.

### `sources/base-system/lvm2/daemons/dmeventd/plugins/thin/dmeventd_thin.c`
- **Purpose:** Implements dmeventd monitoring logic for `thin-pool` targets, triggering policy actions (typically auto-extend or admin command) as pool usage crosses thresholds.
- **Key symbols and state:**
  - Exported hooks: `register_device`, `process_event`, `unregister_device`.
  - Internal state `struct dso_state`: memory pool, usage thresholds, known pool sizes, retry/backoff counters, child-process tracking (`pid`, `argv`, `cmd_str`), signal-mask restore info.
  - Threshold constants: `WARNING_THRESH` 80%, `UMOUNT_THRESH` 95% (declared but not used in this file), `CHECK_STEP` 5%, `CHECK_MINIMUM` 50%, `MAX_FAILS` 256.
- **Behavior summary:**
  - `register_device` initializes plugin state, reads `_dmeventd_thin_command`, supports either `lvm ...` (run via internal helper) or absolute-path command with one `vg/lv` arg (run via `fork/execvp`).
  - `process_event` reads thin-pool status, recalculates data/metadata percentages, logs warnings above 80%, triggers policy only when crossing step boundaries (>50%, every +5%).
  - Error events (`DM_EVENT_DEVICE_ERROR`) force immediate policy attempt and refresh status via a separate non-flushing `DM_DEVICE_STATUS` task.
  - Failure throttling uses exponential backoff (`max_fails <<= 1` up to `MAX_FAILS`) to reduce retry spam; success resets backoff.
  - `unregister_device` waits for child completion, escalates `SIGINT/SIGTERM` then `SIGKILL`, restores thread signal mask, frees pooled state.
- **Dependencies:**
  - LVM/dm event APIs: `dmeventd_lvm2_*`, `dm_task_*`, `dm_get_status_thin_pool`, `dm_make_percent`.
  - POSIX process/signal primitives: `fork`, `execvp`, `waitpid(WNOHANG)`, `sigaction`, `pthread_sigmask`, `kill`.
  - Environment contract: sets `LVM_RUN_BY_DMEVENTD`, `DMEVENTD_THIN_POOL_DATA`, `DMEVENTD_THIN_POOL_METADATA`.
- **Integration role:** Serves as the thin-pool-specific policy trigger module loaded by dmeventd; bridges runtime pool telemetry to configurable remediation command execution.
- **Risks / caveats:**
  - Single in-flight child command; concurrent events are skipped while child runs.
  - External command parsing is strict (absolute path + trailing `vg/lv` token), making config format sensitive.
  - `UMOUNT_THRESH`/`UMOUNT_COMMAND` are defined but unused here, suggesting dead/legacy intent or split logic elsewhere.
  - Child cleanup is best-effort; persistent unkillable child is only warned about.
- **Study notes:** Focus on threshold progression and retry/backoff interactions; these govern when auto-remediation runs and how noisy/frequent retries become under transient failures.

