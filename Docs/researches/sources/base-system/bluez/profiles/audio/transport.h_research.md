# Research: `sources/base-system/bluez/profiles/audio/transport.h`

## Purpose
Public header declaring the media transport API used by other BlueZ audio modules to create/manage transport objects and query/update transport-related state.

## Important symbols and configuration
- Opaque type: `struct media_transport`.
- Lifecycle and lookup API:
  - `media_transport_create`, `media_transport_destroy`.
  - `media_transport_get_path`, `media_transport_get_stream`, `media_transport_get_dev`, `media_transport_stream_path`.
- Property/update hooks:
  - `media_transport_update_delay`, `media_transport_update_volume`, `transport_get_properties`.
- A2DP device volume bridge:
  - `media_transport_get_a2dp_volume`, `media_transport_set_a2dp_volume`, `media_transport_volume_changed`.

## Dependencies
- Depends on BlueZ device type declarations (`struct btd_device`) and D-Bus iter usage in declared signatures.
- Backed by implementation in `transport.c`; consumers include audio profile modules needing transport state exposure.

## Integration role
- Defines the stable local contract between profile logic (A2DP/BAP/ASHA/VCP integration points) and the shared transport manager.
- Keeps call sites decoupled from transport internals by exposing only opaque handles and helper functions.

## Risks and edge cases
- Header/implementation drift risk: this header declares `media_transport_update_volume` and `transport_get_properties`, but `transport.c` in this tree primarily exposes other functions; verify symbol availability at link time in full build context.
- Since the structure is opaque, all behavior assumptions must be validated through exported APIs rather than direct field access.

## Study notes
- Use this header as a map of intended external API; then confirm each declaration against `transport.c` definitions and call sites.
- If extending transport behavior, update both API declaration and D-Bus semantics documentation together to avoid mismatched expectations.
