# Research: sources/base-system/bluez/gobex/gobex-packet.c

## Purpose
Implements OBEX packet container, including opcode/final-bit handling, header list management, optional non-header data region, packet encode/decode, and streaming body callback insertion.

## Important symbols/config
- `struct _GObexPacket` fields:
  - `opcode`, `final`, `data_policy`, optional pre-header `data`, header list + encoded length, optional body producer callback.
- Header APIs:
  - `g_obex_packet_get_header()`, `get_body()`, `add/prepend_header()`, typed add helpers.
- Packet lifecycle:
  - `g_obex_packet_new(_valist)`, `g_obex_packet_free()`.
- Data region:
  - `g_obex_packet_set_data()` with policy (`COPY/REF/INHERIT`), `g_obex_packet_get_data()`.
- Codec:
  - `g_obex_packet_decode()` validates packet length and decodes headers via `g_obex_header_decode()`.
  - `g_obex_packet_encode()` serializes opcode/len + data + headers + optional produced BODY/BODY_END header.
- Protocol bit:
  - `FINAL_BIT` (`0x80`) merged into opcode on wire.

## Dependencies
- GLib lists and memory.
- `gobex-defs`, `gobex-header`, debug helpers.
- `util_memdup` from `src/shared/util.h`.

## Integration role
- Core wire framing layer used directly by `gobex.c` transport loop and `gobex-transfer.c` transfer orchestration.

## Risks
- For `G_OBEX_DATA_INHERIT`, packet free unconditionally frees pointer; caller must pass heap-owned memory.
- `g_obex_packet_encode()` returns raw negative errno-style values (`-ENOBUFS`, callback errors), requiring disciplined caller handling.
- Body callback may mutate opcode finality (`CONTINUE` -> `SUCCESS`) when payload ends, which is correct but subtle.

## Study notes
- Clear separation between fixed packet scaffolding and dynamic transfer body generation.
- Decode rejects `G_OBEX_DATA_INHERIT` intentionally to avoid ambiguous ownership for input buffers.
