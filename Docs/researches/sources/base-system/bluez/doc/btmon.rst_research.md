# Research: sources/base-system/bluez/doc/btmon.rst

## Purpose
Primary btmon manual and analysis guide: CLI options, output grammar (`<`, `>`, `@`, `=`), timestamp modes, frame metadata, analyze mode, protocol error references, and automated trace analysis workflows.

## Important symbols/config
- Capture/read/write/analyze options: `-w`, `-r`, `-a`.
- Scope/filter options: `-i`, `-M`, `-K`, `-S`, `-A`, `-I`, `-p`.
- Time rendering: default offset, `-t` wall-clock time, `-T` date+time.
- Structural distinctions:
  - Frame numbers only for HCI traffic.
  - MGMT socket IDs for management traffic.
- Includes modular flow docs (`btmon-hci-init`, `btmon-smp`, `btmon-l2cap`, `btmon-le-audio`, etc.).

## Dependencies
- btsnoop input/output format and monitor channel.
- Controller firmware and kernel monitor infrastructure.
- Optional `gnuplot` for analyze-mode latency plots.

## Integration role
Anchor documentation for all lower-level protocol guides in `doc/`. It defines the canonical interpretation model used by BlueZ debugging workflows.

## Risks
- Manual date/version may lag feature growth.
- Analyze metrics can be misunderstood without caveats on latency denominator semantics.
- Users may conflate D-Bus note arrows with HCI direction arrows.

## Study notes
- Provides practical, script-friendly diagnosis sequences for pairing, GATT, LE Audio, discovery, and error triage.
- Useful cross-layer correlation patterns (ATT/SMP/L2CAP/HCI).
