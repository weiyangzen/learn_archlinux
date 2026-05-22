# Research: `sources/base-system/bluez/profiles/audio/bap.c`

## Purpose
`bap.c` is the core BlueZ BAP (Basic Audio Profile) implementation for LE Audio stream lifecycle management. It handles endpoint discovery, codec capability/configuration parsing, ASE state transitions, stream setup/teardown, and publication of BAP-facing objects to upper layers (including D-Bus-facing profile logic through shared audio infrastructure).

## Important symbols/config
- Core domain objects: local/remote PACs, endpoints, streams, ASE bookkeeping, QoS metadata, and per-device BAP contexts.
- State/control flow covers: endpoint selection, configuration negotiation, QoS application, enabling, starting, stopping, releasing.
- Typical control helpers in this file family include:
  - codec capability/configuration serializers/parsers
  - PAC and endpoint registration/unregistration handlers
  - stream attach/detach and state-notify callbacks
  - broadcast/unicast branch handling for BAP roles
- Uses BlueZ queue/list patterns (`queue_*`) and GLib event/timer integration for asynchronous transitions.

## Dependencies
- BlueZ shared subsystems: ATT/GATT client/server abstractions, btio/BT transport primitives, queue/util wrappers, error mapping, logging.
- Audio profile peers: broadcast modules (`bass.c`), coordinated profile hooks (`csip.c`), media control hooks (`mcp.c`) through shared device/session graph.
- Kernel Bluetooth stack behavior (ISO and LE Audio primitives) is assumed by state and timing logic.

## Integration role
- Acts as the central LE Audio transport-profile engine in `profiles/audio`.
- Feeds higher-level policy modules with endpoint and stream state.
- Coordinates with remote service discovery and local capability export.
- Provides the profile-level “truth” for whether a stream is configured, connected, or actively running.

## Risks and maintenance concerns
- Large state machine surface area: ordering bugs between async callbacks can produce stale stream state or leaked endpoint objects.
- Error unwinding complexity: partial setup failures must consistently roll back QoS/ASE/transport objects.
- Capability parsing strictness: malformed remote codec metadata can trigger interop regressions if parser assumptions drift from spec.
- Concurrency edges: reconnect/disconnect races under rapid peer churn.

## Study notes
- Read this file together with BASS/MCP/CSIP modules to understand cross-profile orchestration.
- Build a state transition table (ASE + stream) while reading; this file is easiest to understand as explicit transition arcs.
- Validate assumptions against BlueZ LE Audio D-Bus interfaces and btmon traces during practical study.
