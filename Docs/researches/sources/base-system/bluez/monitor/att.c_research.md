# Research: sources/base-system/bluez/monitor/att.c

## Purpose
`att.c` is the largest ATT/GATT monitor decoder in this subtree. It parses ATT PDUs, correlates request/response flows, updates in-memory GATT DB models, and provides deep characteristic-specific decoding for many modern Bluetooth profiles (LE Audio, VCS, CSIP, BASS, TBS/MCS, GMAP, RAS, HoG, etc.).

## Important Symbols and Structures
- Request correlation and DB context:
  - `struct att_read`: tracks pending reads across request/response direction.
  - `struct att_conn_data`: per-connection local/remote GATT DBs, MTU, read queue.
  - `struct gatt_cache`: cache keyed by identity address for DB reuse.
- Core decoder entrypoint:
  - `void att_packet(uint16_t index, bool in, uint16_t handle, uint16_t cid, const void *data, uint16_t size)`.
- ATT opcode dispatch table:
  - `att_opcode_table[]` maps opcode -> label, parser callback, size contract.
- GATT semantic dispatch table:
  - `gatt_handlers[]` maps characteristic UUIDs to read/write/notify interpreters.
- Profile-specific command tables:
  - `ase_cmd_table[]`, `vcs_cmd_table[]`, `bcast_audio_scan_cp_cmd_table[]`, `ras_cmd_table[]`.

## Dependencies
- Heavy use of shared subsystems:
  - `src/shared/att.h`, `src/shared/gatt-db.h`, `src/shared/queue.h`, `src/shared/util.h`.
  - Settings/text DB load helpers: `src/settings.h`, `src/textfile.h`.
  - GLib for UTF-8 sanitization (`g_utf8_validate`, `g_strndup`, `g_strstrip`, `g_strdup`).
- Monitor parsing/printing helpers:
  - `l2cap_frame_get_*`, `l2cap_frame_pull/clone`, `print_field`, `packet_hexdump`, bitfield utilities.
- Identity resolution support via `keys.h` (`keys_resolve_identity`).

## Integration Role
- Central ATT decode engine for monitor output.
- Maintains dynamic model of local/remote attributes to enrich later value prints (`print_attribute`, handler callbacks).
- Bridges low-level ATT packets to profile-level semantic messages (e.g., ASE state transitions, RAS ranging step internals).
- Supports long-read reassembly and multi-PDU parsing using queued `att_read` objects.

## Risks and Edge Cases
- Very broad protocol surface increases maintenance burden and risk of partial spec drift.
- Some paths print raw fallback when payloads are nonconforming; malformed packets may not fully decode but remain observable.
- Complex parsing paths (notably RAS segmentation/steps) include heuristic behavior; continuation segment reassembly is intentionally not fully reconstructed.
- Mixed insertion/update of GATT DB from observed traffic can be inaccurate when traces are incomplete/out-of-order.
- Duplicate/overlapping UUID handlers (e.g., same UUID used in different profile contexts) depend on usage context and may produce ambiguous interpretation.

## Study Notes
- Architecture is two-stage:
  - ATT opcode parser interprets transport-level payload shape.
  - UUID-based handler layer adds profile-specific semantic decoding.
- The read queue + direction matching (`match_read_frame`) is key to understanding how responses are mapped to earlier read requests.
- File also acts as an evolving spec notebook: many contemporary BLE feature decoders are directly embedded here.
