# File Research: sources/base-system/bluez/doc/org.bluez.obex.Client.rst

## Purpose
Defines `org.bluez.obex.Client1` session creation/removal API for outgoing OBEX client operations.

## Important Symbols / Config
- Methods: `CreateSession(destination, args)`, `RemoveSession(session)`.
- `Target` types include `ftp`, `map`, `opp`, `pbap`, `sync`, `bip-avrcp`.
- Optional args include `Source`, `Channel`, `PSM`.

## Dependencies
- Created session exposes `org.bluez.obex.Session1` plus profile-specific interfaces.
- Managed by `org.bluez.obex` service.

## Integration Role
Entry point for initiating OBEX transports and selecting protocol flavor.

## Risks
- Wrong target/channel/PSM combinations fail late during connect.
- Session removal aborts pending transfers; callers must coordinate cancellation handling.

## Study Notes
- Treat returned session object path as root for all subsequent OBEX operations.
