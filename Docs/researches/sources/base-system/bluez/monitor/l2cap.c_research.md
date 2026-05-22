# Research: `sources/base-system/bluez/monitor/l2cap.c`

## Purpose
Core L2CAP decoder and dispatcher for btmon. Handles ACL fragmentation/reassembly, channel state tracking, signaling command decoding (BR/EDR + LE + ECRED), AMP manager packets, SMP packets, and payload dispatch to upper protocols (SDP/RFCOMM/BNEP/ATT/AVCTP/AVDTP).

## Important symbols/config
- Channel/fragment state:
  - `struct chan_data chan_list[MAX_CHAN]`
  - `struct index_data index_list[MAX_INDEX][2]`
  - assignment helpers: `assign_scid`, `assign_dcid`, `assign_mode`, `assign_ext_ctrl`.
- Frame abstraction:
  - `l2cap_frame_init(...)`
  - shared field extractors from `l2cap.h` inline helpers.
- Entry points:
  - `l2cap_packet(...)`: HCI ACL payload reassembly + frame dispatch.
  - `l2cap_frame(...)`: CID/PSM-specific decode and routing.
  - `l2cap_dequeue_frame(...)`: correlates outgoing queued frame with latency stats.
- Major decode tables:
  - `bredr_sig_opcode_table`, `le_sig_opcode_table` (+ `SIG_ECRED` macro block).
  - `amp_opcode_table`, `smp_opcode_table`.

## Dependencies
- Local protocol modules: `sdp.h`, `rfcomm.h`, `att.h`, `bnep.h`, `avctp.h`, `avdtp.h`.
- Shared infra: `queue`, display/packet formatting helpers, `keys.h` for SMP identity updates.
- Bluetooth structure definitions from `bt.h` and core util helpers.

## Integration role
Central hub between low-level HCI ACL streams (`packet` layer) and service-level decoders. Maintains per-connection/channel context that downstream decoders rely on (PSM/mode/sequence metadata).

## Risks
- High statefulness with many arrays and inferred mappings; malformed traces can desynchronize state and reduce decode quality.
- Fixed-size tables (`MAX_CHAN`, `MAX_INDEX`) cap concurrent channel/index tracking.
- Many decode branches treat malformed lengths by hexdumping and continuing; resilient but can mask root-cause data corruption.
- Some protocol paths are mostly structural/pass-through (e.g., several AMP handlers), so semantic coverage is partial.

## Study notes
- Understand two-level dispatch: `flags` -> full L2CAP frame assembly -> `cid`/`psm` routing.
- LE credit-based and ECRED handling is embedded in channel mode logic and affects payload framing (`sdu` handling).
- SMP handlers are where `keys.c` gets populated, enabling later identity resolution elsewhere.

