# File Research: sources/base-system/bluez/doc/org.bluez.MediaTransport.rst

## Purpose
Defines `org.bluez.MediaTransport1` for acquiring audio transport FDs and configuring stream runtime parameters (A2DP and LE Audio).

## Important Symbols / Config
- FD lifecycle: `Acquire`, `TryAcquire`, `Release`.
- Broadcast controls: `Select`, `Unselect`.
- Key properties: `State`, `Volume`, `Delay`, `Configuration`, `Endpoint`, `Metadata`, `Links`, `QoS`, `Desynchronized`.
- QoS dictionary has separate unicast and broadcast fields plus common ISO fields.

## Dependencies
- Bound to endpoints (`MediaEndpoint1`) and device objects.
- Client tooling reference: `bluetoothctl-transport(1)`.

## Integration Role
This is the handoff point from control plane to media data plane: callers acquire an FD/MTU then stream audio.

## Risks
- Incorrect acquire/release sequencing can stall or leak transport state.
- Experimental ISO/BIS/CIS fields and testing-only `Desynchronized` can be unstable.
- Link-group behavior for broadcast sync is easy to mis-handle.

## Study Notes
- `TryAcquire` is useful for non-blocking orchestration; expect `NotAvailable` as normal flow.
