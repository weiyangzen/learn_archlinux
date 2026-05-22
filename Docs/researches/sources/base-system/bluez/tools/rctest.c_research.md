# Research: `sources/base-system/bluez/tools/rctest.c`

## Purpose
Legacy RFCOMM throughput/connectivity test program supporting multiple active and passive traffic modes for manual stress testing.

## Important Symbols / Config
- Test modes enum: `SEND`, `RECV`, `RECONNECT`, `MULTY`, `DUMP`, `CONNECT`, `CRECV`, `LSEND`, `AUTO`.
- Data controls: `data_size`, `num_frames`, `count`, `delay`.
- Security/link options: `central`, `auth`, `encr`, `secure`, `linger`, `defer_setup`, `priority`, optional timestamping.
- Core routines:
  - `do_connect`: RFCOMM connect path with optional SDP channel lookup by UUID.
  - `do_listen`: listener/fork-per-connection server path.
  - `recv_mode`, `send_mode`, `dump_mode`, `save_mode`.
  - `automated_send_recv` for local sender/receiver forked automation.
- CLI accepts adapter selection, channel/UUID, frame counts, delay, file send/save options.

## Dependencies
- BlueZ RFCOMM + HCI + SDP libraries.
- POSIX sockets/signals/syslog/file APIs.

## Integration Role
- Bench and diagnostics utility for RFCOMM data path behavior and socket option effects.

## Risks / Caveats
- Uses fork-heavy patterns and global mutable state; less predictable under modern sandboxing.
- Partial error handling in some branches (comments note ignored failures).
- Legacy style; not built as deterministic unit tests.

## Study Notes
- For performance analysis, focus on `recv_mode` timing and send pacing (`count`/`delay`).
- For interoperability, inspect SDP lookup path in `get_channel` and option-driven link mode bits.
