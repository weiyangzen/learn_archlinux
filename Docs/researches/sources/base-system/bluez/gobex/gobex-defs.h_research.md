# Research: sources/base-system/bluez/gobex/gobex-defs.h

## Purpose
Defines shared enums/types for gobex data ownership, error handling, and streaming callbacks.

## Important symbols/config
- Data policy enum:
  - `G_OBEX_DATA_INHERIT`, `G_OBEX_DATA_COPY`, `G_OBEX_DATA_REF`.
- Error framing:
  - `G_OBEX_ERROR_FIRST` and `G_OBEX_PROTO_ERROR(code)` helper.
- Gobex-local errors:
  - `G_OBEX_ERROR_PARSE_ERROR`, `INVALID_ARGS`, `DISCONNECTED`, `TIMEOUT`, `CANCELLED`, `FAILED`.
- Callback types:
  - `GObexDataProducer`, `GObexDataConsumer`.
- Error domain macro/function:
  - `G_OBEX_ERROR`, `g_obex_error_quark()`.

## Dependencies
- GLib primitive/error types.

## Integration role
- Core cross-cutting contract used by packet/header/core/transfer modules.
- Standardizes memory-ownership semantics for parsed/encoded payloads.

## Risks
- `G_OBEX_DATA_INHERIT` requires strict ownership discipline by callers; misuse can cause dangling memory.

## Study notes
- Clean separation between protocol response codes (raw OBEX) and local library error codes.
