# File Research: sources/base-system/bluez/doc/org.bluez.MediaEndpoint.rst

## Purpose
Defines the `org.bluez.MediaEndpoint1` D-Bus contract for codec endpoint implementations used by BlueZ media transport setup (A2DP and LE Audio/BAP flows).

## Important Symbols / Config
- Methods: `SetConfiguration`, `SelectConfiguration`, `SelectProperties`, `ClearConfiguration`, `Reconfigure`, `Release`.
- Core properties: `UUID`, `Codec`, `Vendor`, `Capabilities`, `Metadata`, `Device`, `DelayReporting`, `Locations`, `SupportedContext`.
- Extensive A2DP-specific error namespace (`org.bluez.Error.A2DP.*`) for negotiation failures.
- ISO-only and experimental fields are explicitly marked.

## Dependencies
- Strongly coupled to `org.bluez.MediaTransport1` semantics (transport properties and QoS dictionary shape).
- Operational examples reference `bluetoothctl-endpoint(1)`.

## Integration Role
This is the negotiation boundary between BlueZ and media servers/endpoints. It controls capability selection, stream reconfiguration, and teardown behavior.

## Risks
- Byte blobs (`Capabilities`, `Metadata`) are raw and format-sensitive.
- Experimental ISO properties can change across BlueZ releases.
- Reconfigure/deferred reconfigure requires multi-stream coordination correctness.

## Study Notes
- Treat returned selected config/properties as authoritative and transient; doc states no caching is needed.
- For LE Audio work, focus on QoS and `SelectProperties` schema first.
