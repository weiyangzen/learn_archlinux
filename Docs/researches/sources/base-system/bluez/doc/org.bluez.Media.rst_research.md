# Research: sources/base-system/bluez/doc/org.bluez.Media.rst

## Purpose
Defines `org.bluez.Media1` for registering media endpoints, players, and object-manager applications.

## Important symbols/config
- Methods: `RegisterEndpoint`, `UnregisterEndpoint`, `RegisterPlayer`, `UnregisterPlayer`, `RegisterApplication`, `UnregisterApplication`.
- Endpoint properties include `UUID`, `Codec`, optional vendor tuple, `Capabilities`, optional `Metadata`.
- Players must provide at least `org.mpris.MediaPlayer2.Player` semantics.
- Properties: `SupportedUUIDs`, `SupportedFeatures` (e.g., `tx-timestamping`).

## Dependencies and relations
- Interacts with endpoint/player interfaces and MPRIS spec.
- Used by `bluetoothctl-endpoint`.

## Integration role
Media control-plane extension point for A2DP/LE Audio style endpoint and player integration.

## Risks and edge cases
- Capability blobs are opaque and profile-specific; malformed bytes break negotiation.
- Bus disconnect auto-unregisters objects.

## Study notes
- Validate codec/vendor/capability coherence against target profile specification.
