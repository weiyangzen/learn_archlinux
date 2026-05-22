# Research: sources/base-system/bluez/client/btpclient/btpclientctl.c

## Purpose
Interactive/non-interactive CLI controller for BTP testing. It acts as a Unix socket server, accepts one `btpclient` peer, sends BTP commands, and decodes/prints responses/events.

## Important symbols/config
- Core runtime structs:
  - `struct btpclientctl`: server/client socket state, tx/rx buffers, options.
  - `struct client_data`: per-connected-client FD + receive buffer.
  - `struct opcode_data`, `struct service_data`: protocol decoding/dispatch tables.
- Transport:
  - `open_socket`, `server_callback`, `client_read_callback`, `write_packet`.
- Command emit path:
  - `send_cmd(service, opcode, index, len, data)` creates `struct btp_hdr` and writes to peer.
- Decode/print path:
  - `btp_print_cmd`, `btp_print_rsp`, `btp_print_evt` + per-op pretty-printers.
- Menus/UX:
  - `main_menu`, `gap_menu`, `ad_menu` built on `src/shared/shell.h`.
  - Uses `bt_ad` API to build advertising + scan response payloads.

## Dependencies
- BlueZ shared libs: `ad`, `btp`, `io`, `mainloop`, `queue`, `shell`, `util`.
- Bluetooth address/UUID helpers.
- Relies on exact BTP structs/opcodes from `src/shared/btp.h`.

## Integration role
Developer/test harness companion to `btpclient` daemon: this tool drives BTP command traffic and interprets outputs for manual testing and scripted invocation.

## Risks
- Packet parsing in `client_read_callback` trusts `btp_hdr->data_len` without full bounds validation against bytes read; malformed input could desynchronize parsing.
- Some option metadata appears inconsistent (`"dump  "` name with spaces); potential CLI parsing oddity.
- AD conversion logic mutates generated data buffers in place; format assumptions must stay aligned with `bt_ad_generate` outputs.

## Study notes
The file embeds protocol knowledge in static opcode tables rather than generated schemas. To add new services/opcodes, update both command handlers and table-driven printer metadata.
