# Research: `sources/base-system/bluez/profiles/audio/bass.c`

## Purpose
`bass.c` implements BASS (Broadcast Audio Scan Service) handling for LE Audio broadcast discovery and reception orchestration. It tracks broadcast sources, scan/delegation state, subgroup selection, and synchronization metadata shared with BAP broadcast paths.

## Important symbols/config
- Core objects model:
  - broadcast source records (address, SID, BIS/subgroup data)
  - receive state structures mirrored from BASS characteristics
  - per-device scan delegation context
- Key logic areas:
  - parsing/updating BASS receive state characteristic payloads
  - add/modify/remove source command composition
  - subgroup and metadata preference handling
  - notification-driven state refresh and callbacks
- Typical constants include BASS opcodes/field widths and validation bounds for source/subgroup entries.

## Dependencies
- ATT/GATT client layers for BASS characteristic reads/writes and notifications.
- Shared LE Audio data types and conversion helpers from BlueZ audio stack.
- Interaction with `bap.c` for mapping broadcast source data to stream configuration/synchronization decisions.

## Integration role
- Broadcast control-plane module for scan delegation.
- Bridges remote BASS service state into BlueZ-internal audio source/receiver model.
- Supplies broadcast session context consumed by BAP stream creation for broadcast sink flows.

## Risks and maintenance concerns
- Receive-state parser robustness is critical; malformed or partial updates must fail safely.
- Source list synchronization races (remote notification vs local write completion) can leave stale cache entries.
- Interop sensitivity with vendor implementations that diverge in metadata ordering/optional fields.

## Study notes
- Compare command builders and parse paths side-by-side to verify round-trip field consistency.
- Observe behavior under repeated source updates and rapid rescan with btmon traces.
- Cross-check BASS state with BAP broadcast stream creation sequence to understand handoff boundaries.

