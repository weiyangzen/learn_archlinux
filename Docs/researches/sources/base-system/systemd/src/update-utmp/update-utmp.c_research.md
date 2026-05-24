# Research: sources/base-system/systemd/src/update-utmp/update-utmp.c

Source group: `group-008883-26d4e6835ab5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/update-utmp/meson.build`
- **Purpose**: Registers the `systemd-update-utmp` executable in systemd’s build graph.
- **Key configuration/symbols**:
  - `name: 'systemd-update-utmp'`
  - `conditions: ['ENABLE_UTMP']` gates build on UTMP support.
  - `sources: files('update-utmp.c')`
  - `dependencies: libaudit_cflags` adds audit-related compile flags/deps.
- **Dependencies**:
  - Build-time dependency wiring is conditional; binary is omitted when UTMP feature is disabled.
- **Integration role**:
  - Connects this helper into the `libexec_template` executable set used by systemd packaging/install flow.
- **Risks/notes**:
  - Feature toggles (`ENABLE_UTMP`, audit flags) can produce behavior drift across builds (binary missing or audit codepaths unavailable).

### `sources/base-system/systemd/src/update-utmp/update-utmp.c`
- **Purpose**: Small command helper that updates `utmp/wtmp` records for boot/shutdown events and emits audit events when available.
- **Important symbols/configuration**:
  - `Context { sd_bus *bus; int audit_fd; }` stores reusable bus/audit handles.
  - `context_clear()` handles cleanup (`sd_bus_flush_close_unref`, `close_audit_fd`).
  - `get_startup_monotonic_time()` fetches `UserspaceTimestampMonotonic` from systemd manager over D-Bus.
  - Verbs:
    - `verb_on_reboot` (`"reboot"`): optional audit boot message, computes boot wallclock via `map_clock_usec(...)`, writes `utmp_put_reboot(...)`.
    - `verb_on_shutdown` (`"shutdown"`): optional audit shutdown message, writes `utmp_put_shutdown()`.
  - `run()`:
    - sets logging and `umask(0022)`,
    - opens audit fd (`open_audit_fd_or_warn()`),
    - dispatches CLI verb via `dispatch_verb(strv_skip(argv, 1), &c)`.
  - `DEFINE_MAIN_FUNCTION(run)` provides entrypoint.
- **Dependencies**:
  - Internal systemd subsystems: bus helpers, logging, verb dispatcher, time conversion, UTMP/WTMP helpers.
  - Optional Linux audit (`HAVE_AUDIT`, `sym_audit_log_user_comm_message`, `AUDIT_SYSTEM_BOOT/SHUTDOWN`).
- **Integration role**:
  - Acts as an event-driven utility (verb-based CLI) to keep login accounting state aligned with lifecycle transitions.
  - Uses systemd manager timestamp to improve reboot record time accuracy during early-boot clock instability.
- **Risks**:
  - D-Bus timestamp fetch failures are downgraded to warnings; fallback behavior relies on downstream `utmp_put_reboot()` time fixing.
  - Audit failures (except `EPERM`) are logged and propagated as nonzero `q`, but UTMP write can still succeed.
  - If UTMP support is compiled out (build condition), behavior is absent entirely.
- **Study notes**:
  - Follow `utmp_put_reboot()`/`utmp_put_shutdown()` implementations for exact record fields and fallback timestamp logic.
  - Trace callers/unit wiring to see when `"reboot"` vs `"shutdown"` verbs are invoked in boot/shutdown pipeline.

