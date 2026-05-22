# Research: `sources/base-system/bluez/tools/mpris-proxy.service.in`

## Purpose
Systemd user-unit template to run `mpris-proxy` as a simple service.

## Important Symbols / Config
- `ExecStart=@PKGBINDIR@/mpris-proxy` (substituted at build/install time).
- `Wants=dbus.socket`, `After=dbus.socket dbus.service` for bus availability.
- `ConditionUser=!@system` to avoid running as system user.
- `WantedBy=default.target` enables normal user-session startup.

## Dependencies
- User session systemd.
- DBus user service/socket.

## Integration Role
- Provides operational packaging glue so MPRIS bridging is active in user sessions without manual invocation.

## Risks / Caveats
- Uses build-time path substitution; wrong `@PKGBINDIR@` breaks startup.
- Assumes DBus session lifecycle managed by systemd user environment.

## Study Notes
- Verify generated unit path and user enablement (`systemctl --user enable mpris-proxy`).
- If service fails, inspect DBus availability and user-session constraints first.
