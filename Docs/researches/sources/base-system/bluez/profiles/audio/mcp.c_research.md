# Research: `sources/base-system/bluez/profiles/audio/mcp.c`

## Purpose
`mcp.c` implements MCP (Media Control Profile) integration, including media state discovery, control-point command execution, and notification-driven updates for LE Audio media control services.

## Important symbols/config
- MCP object model:
  - media player/control context per device
  - characteristic-backed state cache (track/title/duration/position/playback state/supported ops as exposed)
  - control-point request handling with async completion paths
- Key logic includes:
  - service/characteristic discovery and subscription
  - read/write wrappers for control operations (play/pause/next/previous/seek-style commands when supported)
  - change notification parsing and state-diff publication
- Capability flags and opcode mapping tables are central for command gating.

## Dependencies
- GATT client stack and BlueZ utility/event infrastructure.
- Audio profile/session registry to expose MCP state to broader system.
- Potential coordination with BAP/CSIP for multi-device synchronized media behavior.

## Integration role
- LE Audio media-control plane; complements transport-oriented BAP module.
- Supplies higher-level applications/services with current media state and command execution channel.

## Risks and maintenance concerns
- Notification/read coherence issues can produce stale state if updates arrive during command round-trips.
- Command gating errors (sending unsupported opcodes) hurt interoperability.
- Long-running async request cleanup must be robust across disconnect/reconnect boundaries.

## Study notes
- Trace one command path end-to-end: request issuance, write completion, resulting notification, cache update.
- Validate state model correctness under rapid track changes and intermittent link quality.

