# Research: sources/base-system/bluez/tools/isotest.c

## Purpose
`isotest.c` is a manual/CLI ISO exerciser (not the automated tester framework). It can run sender, receiver, dump, reconnect, multiple-connect, and silent-connect flows for unicast or broadcast ISO sockets.

## Important symbols and configuration
- Runtime modes enum: `SEND`, `RECV`, `RECONNECT`, `MULTY`, `DUMP`, `CONNECT`.
- Global runtime knobs:
  - `data_size`, `mgmt_index`, `bdaddr`, `bdaddr_type`, `defer_setup`, `sndbuf`, `sndto`, `quiet`, `num_bis`.
  - `iso_qos` and `inout` control QoS directionality and effective settings.
- Mgmt helpers:
  - `mgmt_open`, `mgmt_send_cmd`, `mgmt_set_le`, `mgmt_set_experimental` to enable ISO socket experimental support.
- IO/control functions:
  - connect/listen: `do_connect`, `bcast_do_connect_mbis`, `do_listen`, `accept_conn`.
  - data plane: `do_send`, `recv_mode`, `dump_mode`.
  - pacing/buffering: `send_wait`, `SO_SNDBUF` sizing from latency/interval.
- QoS presets:
  - macro-based `QOS_PRESET` table (`presets[]`) with ~44 named presets (`8_1_1`..`48_4_gr`).
- CLI parsing:
  - long options include QoS fields (`--interval`, `--latency`, `--phy`, `--rtn`, `--CIG/BIG`, `--CIS/BIS`), broadcast encryption/bcode (`-e`, `-k`), and BIS count (`-N`).

## Dependencies
- BlueZ headers: `bluetooth/iso.h`, `bluetooth/mgmt.h`, HCI helpers.
- Shared utility: `src/shared/util.h`.
- System APIs: sockets, poll, timing (`clock_gettime`, `usleep`, `ioctl(TIOCOUTQ)`), fork/wait.

## Integration role in repository
- Provides operator-facing ISO test utility complementary to `iso-tester.c` automation.
- Useful for ad-hoc throughput, pacing, deferred setup, and multi-BIS experiments against real or emulated peers.
- Encodes practical socket tuning behavior (jitter buffer sizing, send timeout, pacing cadence).

## Risks and maintenance concerns
- Heavy global mutable state; mode combinations can be fragile.
- Process-forking model for per-peer/per-BIS handling complicates cleanup and observability.
- Error handling is mostly immediate `exit(1)` in worker paths; little recovery.
- Option parsing for broadcast/unicast mixes fields on shared `iso_qos` object; easy to produce inconsistent config.

## Study notes
- Start from `main()` option parsing, then branch to mode handlers.
- For broadcast behavior, focus on `peer == 00:00:00:00:00:00` conditionals and `num_bis` logic.
- `do_send` pacing math (`latency/interval` -> packet window) is key to understanding traffic behavior.
