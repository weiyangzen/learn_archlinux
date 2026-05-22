# Research: `sources/base-system/bluez/monitor/tty.h`

## Purpose
Defines framing header for monitor data read from TTY sources, including optional extended header metric IDs.

## Important symbols/config
- `struct tty_hdr`:
  - `data_len`, `opcode`, `flags`, `hdr_len`, flexible `ext_hdr`.
- Extended header type constants:
  - `TTY_EXTHDR_*` drop counters and `TTY_EXTHDR_TS32`.

## Dependencies
- Fixed-width integer types.

## Integration role
Consumed by TTY control/reader path to parse serialized btmon packet stream from external firmware or adapters.

## Risks
- Packed/flexible header parsing requires strict bounds checks in users; malformed streams can misalign decode.
- Only IDs are declared here; interpretation depends on implementation elsewhere.

## Study notes
- This header is protocol metadata rather than active logic; pair with TTY ingest implementation for end-to-end behavior.

