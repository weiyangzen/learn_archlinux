# Research: sources/base-system/bluez/gobex/gobex-packet.h

## Purpose
Declares OBEX operation/response code constants and packet API for building/parsing protocol messages.

## Important symbols/config
- Request opcode constants:
  - `G_OBEX_OP_CONNECT`, `DISCONNECT`, `PUT`, `GET`, `SETPATH`, `ACTION`, `SESSION`, `ABORT`.
- Response code constants:
  - `G_OBEX_RSP_CONTINUE`, `SUCCESS`, common 4x/5x errors, DB-specific 6x codes.
- Opaque type: `GObexPacket`.
- API surface:
  - header/body accessors and mutators,
  - data section setters/getters,
  - constructors/free,
  - `g_obex_packet_decode()` / `g_obex_packet_encode()`.

## Dependencies
- GLib and `<stdarg.h>`.
- `gobex-defs.h`, `gobex-header.h`.

## Integration role
- Shared abstraction boundary between transport/controller (`gobex.c`) and feature layers that produce protocol traffic.

## Risks
- Numeric constants are protocol-critical; misuse of request vs response opcodes can produce malformed flow.

## Study notes
- Header includes complete response taxonomy used by `g_obex_strerror()` and transfer error handling.
