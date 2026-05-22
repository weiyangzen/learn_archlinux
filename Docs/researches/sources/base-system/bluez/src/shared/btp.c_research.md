# Research: `sources/base-system/bluez/src/shared/btp.c`

## Purpose
Implements a Unix-domain-socket BTP transport client with handler registration, framed message RX/TX, queued writes, and disconnect callback plumbing.

## Important Symbols and Config
- `BTP_MTU` = 512 byte IO buffer.
- Core structs:
  - `btp` (socket IO, pending queue, handler queue, callbacks).
  - `btp_handler` (service/opcode dispatch entry).
  - `pending_message` (queued outbound frame + read wakeup flag).
- Connection/path setup: `btp_connect()`, `btp_new()`, `btp_cleanup()`.
- RX path: `can_read_data()` parses `btp_hdr`, dispatches registered handler or sends `BTP_ERROR_UNKNOWN_CMD`.
- TX path: `btp_send()`, `btp_send_error()`, `can_write_data()`.
- Handler management: `btp_register()`, `btp_unregister()`, `btp_unregister_service()`.

## Dependencies
- Uses `ell` (`l_io`, `l_queue`, alloc/log helpers).
- POSIX socket APIs (`AF_UNIX`, `read`, `write`, `connect`).
- BTP protocol definitions from `btp.h`.

## Integration Role
- Shared test/control transport for BlueZ test tooling and protocol exercisers.
- Decouples protocol service handlers from socket plumbing via service/opcode dispatch table.

## Risks and Edge Cases
- Reader/writer activity flags must stay synchronized with ELL handler lifecycle; bugs here can stall IO.
- `can_read_data()` expects full frame in a single read; partial-frame handling is minimal (returns false).
- Outbound write errors drop the message and deactivate write path until next wakeup.
- Caller must ensure command handlers are registered before traffic arrives to avoid repeated error replies.

## Study Notes
- Good entrypoint for protocol tracing: instrument `can_read_data()` and `btp_send()`.
- Message grouping/fragmentation is not implemented at this layer; upper layers should keep payloads within negotiated limits.
