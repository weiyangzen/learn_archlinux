# Research: sources/base-system/systemd/test/integration-tests/TEST-06-SELINUX/TEST-06-SELINUX.units/hola.service

Source group: `group-008952-db30e031335c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/test/integration-tests/TEST-06-SELINUX/TEST-06-SELINUX.units/hola.service`

### Purpose
Minimal `systemd` service unit used in SELinux integration tests. It provides predictable start/reload/stop actions with visible output and no long-running process.

### Important symbols / configuration
- `[Service]`
- `Type=oneshot`: service runs short commands and exits.
- `ExecStart=echo Start Hola`
- `ExecReload=echo Reload Hola`
- `ExecStop=echo Stop Hola`
- `RemainAfterExit=yes`: keeps unit in `active` state after `ExecStart` exits, enabling later `reload`/`stop` behavior checks.

### Dependencies
- `systemd` service manager semantics for `oneshot`, reload, and stop handlers.
- Shell/binary availability for `echo` execution path in test environment.
- SELinux test harness context (implied by directory) that likely exercises label/policy behavior around unit operations.

### Integration role
Acts as a lightweight fixture unit under `TEST-06-SELINUX.units`, likely paired with other test logic that starts, reloads, and stops this service to verify SELinux + systemd interactions without daemon complexity.

### Risks / caveats
- `echo` behavior/path can vary by execution environment (builtin vs external), which may affect strict assertions if tests depend on exact command execution details.
- No explicit `User=`, `SELinuxContext=`, or dependencies here; SELinux-specific behavior is probably controlled externally, so this file alone does not encode policy expectations.
- `oneshot` + `RemainAfterExit=yes` can mask failures if test assertions only check active state and not command exit status/log output.

### Study notes
- When reviewing related tests, confirm how they assert success: unit state, journal lines, and exit status.
- Check companion unit/test files for SELinux label setup, since this unit is intentionally minimal and mostly lifecycle-oriented.


