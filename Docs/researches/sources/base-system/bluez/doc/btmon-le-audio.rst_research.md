# Research: sources/base-system/bluez/doc/btmon-le-audio.rst

## Purpose
Provides a full LE Audio trace interpretation guide in btmon, spanning PACS/ASCS ATT control, CIS setup, ISO data path activation, BIG broadcast flows, and PAST-assisted synchronization.

## Important symbols/config
- PACS capabilities: LC3, sampling frequency, frame duration, frame length, channel allocation.
- ASCS ASE state machine: Idle -> Codec Configured -> QoS Configured -> Enabling -> Streaming.
- ASE control opcodes: Config Codec/QoS, Enable, Receiver Start/Stop Ready, Disable, Release.
- CIS path: `LE Set CIG Parameters`, `LE Create CIS`, `LE CIS Established`, `LE Setup ISO Data Path`.
- BIG receiver gate event: `LE BIG Info Advertising Report` before `LE BIG Create Sync`.
- PAST path: BASS Add Source + PA Sync Transfer parameters/received events.

## Dependencies
- ATT/GATT services (PACS/ASCS/BASS).
- LE Isochronous HCI commands/events.
- Periodic advertising and BIG/BIS semantics.

## Integration role
Critical troubleshooting reference for modern LE Audio unicast and broadcast scenarios; tightly integrates with btmon diagnosis workflows.

## Risks
- Missing BIG Info is often host-perceived failure but actually a broadcaster/state issue.
- Bidirectional ASE timing differences can be mistaken for errors.
- Multi-layer sequencing makes partial captures hard to diagnose reliably.

## Study notes
- Excellent ordered checklists for unicast and broadcast failure triage.
- Clear framing of normal vs abnormal behavior in source/sink dual-ASE setups.
