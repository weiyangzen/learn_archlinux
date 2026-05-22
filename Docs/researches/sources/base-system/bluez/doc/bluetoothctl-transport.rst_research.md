# Research: sources/base-system/bluez/doc/bluetoothctl-transport.rst

- Purpose: Media transport submenu docs for acquiring/releasing stream transports and moving broadcast sink transports through select/unselect states.
- Important symbols/config: `list`, `show`, `acquire`, `select`, `unselect`, `release`, `send`, `receive`, `volume`, `metadata`.
- Dependencies: `org.bluez.MediaTransport(5)` and often external audio server orchestration (notably PipeWire for LE Audio).
- Integration role: Direct transport session control, including fd ownership and stream IO path coordination.
- Risks: Ownership conflicts when audio server has already acquired transports; multi-transport linking semantics can be misunderstood.
- Study notes: Distinguish transport lifecycle states (`idle`, `broadcasting`, acquired) before attempting send/receive operations.
