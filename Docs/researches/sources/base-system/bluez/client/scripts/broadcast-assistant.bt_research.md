# Research: sources/base-system/bluez/client/scripts/broadcast-assistant.bt

## Purpose
Guided workflow script/comments for operating a Broadcast Assistant scenario: discover a Scan Delegator, connect, discover broadcast sources, and push selected BIS streams.

## Important symbols/config
- Active command: `power on`, `scan on`.
- Commented operational steps:
- `scan off`, `connect <MAC>` once delegator is discovered.
- restart scan to detect sources.
- `assistant.push <MediaAssistant object path>` to transfer stream selection.
- Metadata prompt path supports `auto` or custom LTV override.
- Broadcast code prompt supports encrypted streams.
- Success condition: assistant object state change to `active`.

## Dependencies
- BlueZ LE Audio features: MediaAssistant/Scan Delegator object model.
- Discovery/connectivity with real delegator and sources.
- Operator interaction with prompted fields.

## Integration role
Primarily a procedural test playbook encoded as a script file; it documents expected interactive commands and state transitions for assistant-mediated broadcast delegation.

## Risks
- Most operational commands are comments, not executable steps; automation coverage is limited.
- Heavily path- and timing-dependent (`/org/bluez/...` objects are dynamic).
- Broadcast code handling requires secure operator process; errors can stall transition.

## Study notes
This file functions more as scenario documentation than strict non-interactive script. It captures key expected transitions (`active`) and operator decision points (metadata/code strategy).
