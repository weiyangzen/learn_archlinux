# Research: `sources/base-system/bluez/profiles/audio/ccp.c`

## Purpose
`ccp.c` provides Call Control Profile wiring in BlueZ audio profiles. It is a smaller glue module that registers CCP-related service behavior and bridges call-control signaling into shared media/telephony abstractions.

## Important symbols/config
- Initialization/teardown entry points for CCP profile registration.
- Per-device/session CCP context allocation and lifecycle hooks.
- Callback plumbing for call-control state/events (incoming, active, terminated, hold/retrieve style operations, depending on peer role support).

## Dependencies
- BlueZ profile registration framework and D-Bus/audio shared infrastructure.
- GATT service accessors for Call Control Service characteristics.
- Potential linkage points with telephony-facing or media-control subsystems in audio stack.

## Integration role
- Lightweight profile adapter that ensures CCP appears in profile matrix and events are routed correctly.
- Keeps CCP handling isolated so it can be enabled/disabled with other LE Audio role modules.

## Risks and maintenance concerns
- Because this file is compact, hidden complexity is often in callbacks registered here; miswiring silently breaks call-control features.
- Error propagation on registration failure must avoid partially initialized profile state.

## Study notes
- Track all exported symbols from this file to understand where the real behavior lives.
- Verify role assumptions (initiator/acceptor/control-point ownership) against spec and peer implementations.

