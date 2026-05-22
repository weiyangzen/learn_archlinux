# File Research: sources/base-system/bluez/doc/org.bluez.obex.Session.rst

## Purpose
Documents `org.bluez.obex.Session1`, the base metadata/capabilities interface for OBEX client/server sessions.

## Important Symbols / Config
- Method: `GetCapabilities()` for remote feature retrieval.
- Properties: `Source`, `Destination`, `Channel`, `PSM`, `Target`, `Root`.
- Object path pattern distinguishes server vs client sessions.

## Dependencies
- Session objects are created by `Client1.CreateSession` or server-side accept paths.
- Profile-specific interfaces (OPP/PBAP/MAP/etc.) hang off the same session path.

## Integration Role
Provides transport/session identity and discovery data shared by higher-level OBEX profile operations.

## Risks
- `GetCapabilities` may return `NotSupported`; clients need graceful fallback.
- Address/channel fields should be treated as connection-state metadata, not static config.

## Study Notes
- `Root` can be used to scope session-owned objects (transfers/messages/etc.) in object manager views.
