# Research: `sources/base-system/bluez/src/error.c`

## Purpose
`error.c` centralizes creation of BlueZ D-Bus error replies, including generic `org.bluez.Error.*` helpers and errno-to-domain-specific connection failure string mapping for BR/EDR and LE connect paths.

## Important Symbols and Config
- Generic error builders:
  - `btd_error_invalid_args[_str]`, `btd_error_busy`, `btd_error_not_ready[_str]`, `btd_error_failed`, etc.
- Specialized mapping helpers:
  - `btd_error_bredr_errno`, `btd_error_le_errno`.
  - Internal mappers: `btd_error_bredr_str`, `btd_error_le_str` convert negative errno values to stable string identifiers.
- Uses `g_dbus_create_error` consistently for message construction.

## Dependencies
- GLib D-Bus wrapper (`gdbus/gdbus.h`), libc `errno`, and constants from `error.h`.

## Integration Role
- Ensures consistent error namespace and message semantics across many device/adapter method handlers.
- Decouples low-level errno values from externally visible D-Bus failure strings expected by clients.

## Risks and Edge Cases
- Errno mapping coverage is finite; unknown values collapse to `*_UNKNOWN`, reducing diagnosability.
- Mapping assumes negative errno convention at call sites; inconsistent sign handling would misclassify errors.
- String identifiers are API surface for clients; changing them can break consumers.

## Study Notes
- When adding new connect failure modes, update both `error.h` constants and mapper switch statements together.
- Prefer these helpers over ad-hoc `g_dbus_create_error` usage to keep client behavior stable.
