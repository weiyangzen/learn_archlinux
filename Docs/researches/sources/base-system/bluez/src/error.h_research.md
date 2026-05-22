# Research: `sources/base-system/bluez/src/error.h`

## Purpose
`error.h` declares BlueZ D-Bus error interface constants, standardized BR/EDR and LE connection error reason string macros, and prototypes for all error reply helper functions.

## Important Symbols and Config
- Interface constants:
  - `ERROR_INTERFACE` (`org.bluez.Error`)
  - `ERROR_INTERFACE_BREDR` (`org.bluez.Error.BREDR`)
- BR/EDR reason string macros (`ERR_BREDR_CONN_*`).
- LE reason string macros (`ERR_LE_CONN_*`).
- Function declarations for generic and errno-based helper APIs (`btd_error_*`).

## Dependencies
- Requires `dbus/dbus.h` and integer types.
- Consumed broadly by method handlers that need typed D-Bus failure replies.

## Integration Role
- Single source of truth for externally visible error-domain strings.
- Keeps error naming consistent between implementation (`error.c`) and callers (`device.c`, adapter/profile paths).

## Risks and Edge Cases
- Macro strings are part of effective API contract; inconsistent edits create client-side mismatch.
- BR/EDR and LE domains are separate; wrong domain usage can confuse diagnostics.

## Study Notes
- Treat reason-string additions as interface changes; audit all consumers and mapping code for completeness.
- Keep naming style consistent (`*-connection-*`) to preserve tooling/client pattern matching.
