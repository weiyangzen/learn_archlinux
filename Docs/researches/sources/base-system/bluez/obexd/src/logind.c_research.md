# Research: sources/base-system/bluez/obexd/src/logind.c

## Purpose
SYSTEMD-only session-activity gate: enables/disables OBEX functionality based on whether the user is active.

## Important symbols/config
- Compiled under `#ifdef SYSTEMD`.
- Uses `sd_login_monitor` and `sd_uid_get_state/sd_uid_get_seats`.
- Callback registry: `logind_register(init_cb, exit_cb)` and `logind_unregister(...)`.
- GLib event wiring via `g_io_add_watch` and timeout source from `sd_login_monitor_get_timeout`.
- `logind_set(gboolean enabled)` toggles monitoring and forces callback transitions.

## Dependencies
- `libsystemd` login APIs.
- GLib main-loop and GSList.
- `log.h` for diagnostics.

## Integration role
Protects daemon activation flows by notifying subsystems when user becomes active/inactive; when unsupported/failing, falls back to permissive mode.

## Risks
- State toggle logic (`active ^= TRUE`) is compact and subtle; easy to regress when editing.
- Callback list nodes are deleted without freeing callback payload in unregister path (lifetime assumptions matter).
- Monitoring disable path sets `active = TRUE`, intentionally bypassing gate.

## Study notes
- Failure path intentionally disables monitoring rather than failing daemon startup.
