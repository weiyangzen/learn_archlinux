# Research: sources/base-system/bluez/src/shared/log.h

## Purpose
Public declarations for shared Bluetooth logging transport helpers.

## Important symbols/config
- `bt_log_open`, `bt_log_sendmsg`, `bt_log_vprintf`, `bt_log_printf`, `bt_log_close`.

## Dependencies
- Depends on types from includers (`uint16_t`, `iovec`, `va_list`), so include ordering matters at call sites.

## Integration role
Thin API boundary for modules that emit logs over the HCI logging channel.

## Risks
- Header itself has no guards/includes; misuse can cause compile fragility if prerequisite headers are missing.

## Study notes
- Pure declaration header, semantics defined in `log.c`.
