# Research: sources/base-system/bluez/monitor/analyze.c

## Purpose
`analyze.c` performs offline statistical analysis of BTSnoop HCI traces. It reconstructs controllers/connections/channels, tracks traffic counters, estimates latency and throughput, and prints summary diagnostics per device/connection/L2CAP channel.

## Important Symbols and Structures
- Core state models:
  - `struct hci_dev`: per-controller counters and connection list.
  - `struct hci_conn`: per-connection lifecycle, tx queue, latency/stats, channel list.
  - `struct l2cap_chan`: per-CID directional channel stats (PSM/MTU/MPS/mode).
  - `struct hci_stats`: packet counts/bytes/min/max, latency summary, windowed speed tracking.
- Trace entry point:
  - `void analyze_trace(const char *path)`.
- Major packet handlers:
  - HCI command/event/ACL/SCO/ISO handlers (`command_pkt`, `event_pkt`, `acl_pkt`, `sco_pkt`, `iso_pkt`).
  - LE meta-event and classic event decoders (connection complete/disconnect/cmd complete/etc.).
- L2CAP signaling parsers:
  - `l2cap_sig()` for BR/EDR signaling CIDs.
  - `l2cap_le_sig()` for LE credit/ecred signaling.
- Plotting:
  - `plot_draw()` emits latency impulse chart through `gnuplot` if available.

## Dependencies
- Shared components: `src/shared/btsnoop.h`, `src/shared/queue.h`, `src/shared/util.h`.
- Monitor internals: `monitor/packet.h`, `monitor/display.h`, `monitor/bt.h`.
- Uses queue utilities heavily for lifecycle and latency bins.

## Integration Role
- Standalone analyzer workflow for already captured snoop files.
- Complements live monitor decoding by summarizing performance/quality over full traces.
- Uses opcode-level demultiplexing against BTSnoop monitor opcodes and HCI event subevents.

## Risks and Edge Cases
- Several decoder paths assume well-formed payload lengths; malformed captures may silently short-circuit portions of stats.
- Throughput estimates are wall-clock based; sparse captures or missing timestamps can skew min/max windows.
- `gnuplot` is optional; missing binary just suppresses plots.
- Connection-type inference can be incomplete if setup events are absent (`setup_seen` flags this).

## Study Notes
- Strong emphasis on directional accounting (`in`/`out`) and matching TX completion events to queued transmissions.
- Channel mode/MTU/MPS extraction from signaling options enables useful postmortem profile even without full protocol decoding.
- Good reference for mapping BTSnoop opcodes to higher-level connection lifecycle logic.
