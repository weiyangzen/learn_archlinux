# File Research: sources/base-system/bluez/doc/org.bluez.Profile.rst

## Purpose
Defines callback interface `org.bluez.Profile1` that applications implement when registering custom profile endpoints.

## Important Symbols / Config
- Methods: `Release()`, `NewConnection(device, fd, fd_properties)`.
- `fd_properties` may include `Version` and `Features`.
- `NewConnection` errors: `Rejected`, `Canceled`.

## Dependencies
- Activated via `org.bluez.ProfileManager1.RegisterProfile`.
- Requires D-Bus service ownership and fd-passing support.

## Integration Role
Forms the app-side hook for accepting authorized profile sockets and handling lifecycle cleanup.

## Risks
- Mishandling passed fd leaks resources or blocks profile I/O.
- Failure to implement cleanup on `Release` can leave stale app state.

## Study Notes
- Treat this as server callback API, not a service-discovery interface.
