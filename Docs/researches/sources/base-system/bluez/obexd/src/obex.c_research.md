# Research: sources/base-system/bluez/obexd/src/obex.c

## Purpose
Core OBEX protocol engine: parses headers, dispatches OBEX operations, manages object transfer streams, and coordinates service/mimetype drivers.

## Important symbols/config
- Command handlers: `cmd_connect`, `cmd_disconnect`, `cmd_put`, `cmd_get`, `cmd_setpath`, `cmd_action`, `cmd_abort`.
- Session lifecycle: `obex_session_start`, `obex_session_destroy`, `os_reset_session`.
- Transfer helpers: `driver_read`, `driver_write`, async callback `handle_async_io`, body callbacks `send_data`/`recv_data`.
- Header parsing helpers: `parse_service/type/name/length/time/apparam/destname/action`.
- Size sentinels from `obex.h`: `OBJECT_SIZE_UNKNOWN`, `OBJECT_SIZE_DELETE`.
- Utility `memncmp0` and accessor APIs (`obex_get_*`, `obex_copy/move/remove`).

## Dependencies
- `gobex` packet/header/request APIs.
- Service registry (`service.c`), mimetype registry (`mimetype.c`), manager/server/transport hooks.
- GLib and POSIX file/stat APIs.

## Integration role
Central runtime data plane connecting transport-level connections to service-specific behavior and D-Bus-visible transfer progression.

## Risks
- Complex async state transitions around `-EAGAIN` suspend/resume paths are easy to break.
- PUT without length and abort cleanup logic can impact partial-file handling.
- Uses extensive mutable session state; ordering bugs can surface under unusual client behavior.

## Study notes
- CONNECT selects service using TARGET/WHO, then subsequent operations route through selected service and MIME driver.
