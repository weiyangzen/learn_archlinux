# admin.c research

## Purpose
Implements the `admin` bt-shell submenu for BlueZ admin policy control. It discovers admin-policy DBus interfaces and exposes a single `allow` command to read or set service allowlists.

## Important symbols and config
- `AdminPolicySet1` and `AdminPolicyStatus1` interfaces are discovered via `GDBusClient` on `/org/bluez`.
- Global state: `set_proxy`, `status_proxy`, `admin_proxies`, `dbus_conn`, `client`.
- Command handler: `cmd_admin_allow`.
- DBus calls:
  - Read property `ServiceAllowList` from `status_proxy`.
  - Method `SetServiceAllowList` on `set_proxy`.
- Menu registration: `admin_add_submenu`, `admin_remove_submenu`.

## Dependencies
- `gdbus/gdbus.h` for DBus proxy/client handling.
- `src/shared/shell.h` for shell command registration and status exits.
- GLib `GList` for proxy tracking.

## Integration role
Bridges interactive shell commands to BlueZ daemon admin policy objects. It is passive until submenu pre-run creates a DBus client and proxy handlers.

## Risks and caveats
- `admin_policy_status_removed` always nulls `status_proxy`; if multiple status proxies exist, active proxy selection is simplistic.
- `admin_proxies` stores proxies but does not enforce ordering/selection semantics.
- Error handling is shell-oriented (`noninteractive_quit`) and may terminate command flow aggressively.

## Study notes
- `allow` with no args prints current allowlist.
- `allow clear` sends an empty list (implemented by decrementing `argc`).
- Good reference for minimal DBus method-call setup/reply pattern in bt-shell modules.
