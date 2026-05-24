# Research: sources/base-system/systemd/src/sysupdate/sysupdated.c

Source group: `group-008847-b1069540b961`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/sysupdate/sysupdate.c`

- **Purpose**
  - Main CLI implementation for `systemd-sysupdate`.
  - Loads update definitions/features, discovers installed/available instances, computes update sets, and executes verbs (`list`, `check-new`, `acquire`, `update`, `vacuum`, `pending`, `reboot`, `components`, `features`).

- **Important symbols/config**
  - Global args: `arg_sync`, `arg_instances_max`, `arg_root`, `arg_image`, `arg_component`, `arg_verify`, `arg_offline`, `arg_transfer_source`, JSON/pager flags.
  - `Context`: owns `transfers`, `disabled_transfers`, `features`, `update_sets`, `newest_installed`, `candidate`, `web_cache`.
  - Update discovery core: `context_discover_update_sets_by_flag()` with flag logic (`UPDATE_INCOMPLETE`, `UPDATE_PARTIAL`, `UPDATE_PENDING`, `UPDATE_OBSOLETE`, `UPDATE_PROTECTED`, `UPDATE_NEWEST`).
  - Execution path: `context_acquire()` -> `context_install()`; pending/partial handling via `context_process_partial_and_pending()`.
  - Definition loading: `context_read_definitions()` reads `.feature` and `.transfer` (fallback `.conf` for compatibility).

- **Dependencies**
  - Internal sysupdate modules: transfer/instance/resource/update-set/feature utilities.
  - systemd infra: conf file discovery, JSON APIs, table rendering, pager, sd-notify, image mount/dissection utilities.
  - Version comparison relies on `strverscmp_improved()` semantics.

- **Integration role**
  - Worker binary used directly by users and indirectly by `sysupdated` daemon (daemon shells out to this binary with `--json=short`).
  - Emits progress/status via sd-notify keys (`X_SYSUPDATE_PROGRESS`, `X_SYSUPDATE_VERSION`) consumed by daemon/job tracking.

- **Risks**
  - Complex candidate selection and flag merging can regress easily under partial/incomplete/pending edge cases.
  - Compatibility fallback from `.transfer` to `.conf` may mask config migration issues.
  - `--offline`, `--reboot`, `--root/--image`, and component/definitions mutual exclusions are safety-critical CLI constraints.
  - Vacuum/install ordering is careful; path validation before vacuum avoids destructive cleanup on invalid metadata.

- **Study notes**
  - Read this file with `sysupdate-transfer.*`, `sysupdate-update-set.*`, and `sysupdate-instance.*` to follow lifecycle.
  - Track “pending vs partial vs incomplete” separately; behavior differs intentionally for safety.
  - Observe JSON schema outputs for each verb; daemon/clients depend on key names and types.

---

## `sources/base-system/systemd/src/sysupdate/sysupdate.h`

- **Purpose**
  - Minimal shared header exposing selected global CLI state for other sysupdate compilation units.

- **Important symbols/config**
  - Extern globals: `arg_sync`, `arg_instances_max`, `arg_root`, `arg_transfer_source`.
  - `specifier_table` export for `%`-style specifier expansion.

- **Dependencies**
  - Includes `specifier.h` and `sysupdate-forward.h` for cross-module types.

- **Integration role**
  - Provides linkage surface so helper modules can read process-wide runtime options set by argument parsing in `sysupdate.c`.

- **Risks**
  - Global mutable state coupling: behavior depends on parse order and shared process context.
  - Any ABI/name drift between declarations and definitions would break linkage quickly.

- **Study notes**
  - Keep this header synchronized with actual globals in `sysupdate.c`.
  - Useful map for “which options are intended to influence lower-level transfer/resource code.”

---

## `sources/base-system/systemd/src/sysupdate/sysupdated.c`

- **Purpose**
  - D-Bus system service (`org.freedesktop.sysupdate1`) orchestrating sysupdate jobs/targets.
  - Discovers targets, starts worker subprocesses (`systemd-sysupdate`), tracks progress, exposes async job model.

- **Important symbols/config**
  - `Manager`: event loop, bus, target cache, job table, polkit registry, notify socket.
  - `Target`: class/name/path/id/image_type/busy state; classes include image classes plus `host`/`component`.
  - `Job`: job metadata, D-Bus object path, progress, child process handles, JSON output, callbacks.
  - Job lifecycle: `job_start()` -> notify parsing (`manager_on_notify`) -> `job_on_exit()`.
  - Target methods: `List`, `Describe`, `CheckNew`, `Acquire`, `Install`, `Vacuum`, `GetAppStream`, `GetVersion`, feature methods.
  - Feature mutation: `SetFeatureEnabled` writes/deletes drop-ins under `/etc/sysupdate.d`.

- **Dependencies**
  - Heavy `sd-bus` + `sd-event` integration, polkit async checks, systemd notify socket receiver.
  - Uses `systemd-sysupdate` CLI as execution backend (JSON contract is strict).
  - Target discovery via `image_discover()` and component listing via `systemd-sysupdate components`.

- **Integration role**
  - Central service API used by `updatectl` and other D-Bus clients.
  - Bridges synchronous CLI functionality into cancellable, observable, policy-gated asynchronous jobs.

- **Risks**
  - Tight JSON contract dependency on worker output keys/types (`all`, `available`, `removed`, etc.).
  - Job cancellation/escalation (`SIGTERM` then `SIGKILL`) and busy-target exclusivity are concurrency-sensitive.
  - Target cache invalidation only on idle; stale target enumeration possible during long-lived activity windows.
  - Feature file naming assumptions (`50-systemd-sysupdate-enabled`) and host-only enforcement are policy assumptions.

- **Study notes**
  - Follow `JobRemoved` signaling and detach flow (`READY=1`) to understand client-visible async behavior.
  - Review polkit action mapping per method, especially acquire/install/version-specific actions.
  - Compare “simple direct run” helpers vs full job model (`sysupdate_run_simple()` vs `job_start()`).

---

## `sources/base-system/systemd/src/sysupdate/updatectl.c`

- **Purpose**
  - User-facing CLI client for `org.freedesktop.sysupdate1` D-Bus API.
  - Provides multi-target operations (`list`, `check`, `update`, `vacuum`, `features`, `enable/disable`) with terminal UX.

- **Important symbols/config**
  - CLI args: `arg_reboot`, `arg_offline`, `arg_now`, pager flags, bus transport/host, ask-password.
  - `Operation`: async state per target job, tracks job IDs/paths, bus slots, cancellation hooks.
  - Parsing helpers: `parse_target()` / `parse_targets()` support `TARGET[@VERSION]`.
  - Update flow: `do_update()` orchestrates `Acquire` then `Install` per target with signal-driven progress.
  - Progress states: sentinel ints (`UPDATE_PROGRESS_ACQUIRED`, `UPDATE_PROGRESS_DONE`, failures) rendered by `update_render_progress()`.

- **Dependencies**
  - Depends on daemon D-Bus object model and method signatures exactly.
  - Uses bus helpers, table/pager/terminal drawing utilities, JSON parse/dispatch for `Describe*` payloads.
  - Polkit agent integration for interactive auth.

- **Integration role**
  - Primary operator tool over daemon API; aggregates across many targets and manages async fan-out/fan-in.
  - Converts machine JSON/DBus replies into human-readable tables and progress bars.

- **Risks**
  - Complex async ownership (`Operation` cleanup via remaining-counter + signal callbacks) can leak or double-free if changed incorrectly.
  - Progress map uses pointer-encoded ints; misuse can create subtle bugs on refactors.
  - For `update`, success/failure semantics combine errno-like negatives and synthetic sentinels; callers must interpret carefully.
  - Feature `--now` path triggers immediate update/vacuum, which can have side effects beyond simple config toggling.

- **Study notes**
  - Read alongside `sysupdated.c` to align callback expectations (`Acquire`/`Install` return tuple + `JobRemoved` semantics).
  - Verify UI behavior on dumb terminals vs TTY (cursor save/restore, redraw strategy).
  - Focus on error normalization (`log_bus_error`) to understand user-facing failure messages.

