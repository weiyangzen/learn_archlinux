# Research: sources/base-system/bluez/doc/isotest.rst

## Purpose
Manual for `isotest`, a BlueZ test utility for CIS/BIS send/receive/dump/reconnect workflows and QoS parameter experimentation.

## Important symbols/config
- Modes: dump/receive/send/silent plus reconnect/multiple-connect options.
- QoS knobs: SDU/MTU, interval, latency, PHY, RTN, packing, framing, CIG/BIG ID, CIS/BIS ID.
- Broadcast knobs: encryption (`0x00`/`0x01`), broadcast code, number of BIS.
- Address type control: `le_public`/`le_random`.

## Dependencies
- Kernel ISO socket support and controller LE Audio capabilities.
- Peer/broadcaster topology based on selected mode.

## Integration role
Hands-on validation tool for transport-level LE Audio behavior and parameter boundary testing.

## Risks
- Aggressive settings can induce failures that look like stack bugs but are parameter incompatibilities.
- Requires careful role selection; same command shape maps to different transport semantics by mode.

## Study notes
- Examples cover central/peripheral and broadcaster/receiver cases succinctly.
- `--continue` and file-backed payloads are useful for repeatability in throughput/jitter tests.
