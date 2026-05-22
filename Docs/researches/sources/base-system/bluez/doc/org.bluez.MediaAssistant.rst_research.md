# Research: sources/base-system/bluez/doc/org.bluez.MediaAssistant.rst

## Purpose
Documents `org.bluez.MediaAssistant1` experimental interface for pushing broadcast stream metadata/QoS to peers (ISO contexts).

## Important symbols/config
- Method: `Push(dict properties)`; optional target `Device` for local-state ISO push.
- Properties: `State` (`idle`, `pending`, `requesting`, `active`, `local`), `Metadata`, `QoS`.
- QoS fields include encryption toggle and `BCode` broadcast code.

## Dependencies and relations
- Used by `bluetoothctl-assistant` and depends on connected device with active BASS session for targeted pushes.

## Integration role
Runtime assistant channel for broadcast audio stream coordination.

## Risks and edge cases
- State-gated operations; pushing at wrong phase can fail or be ignored.
- Experimental API and ISO feature availability are platform-dependent.

## Study notes
- Treat `State` as authoritative and gate `Push` payload shape by ISO mode.
