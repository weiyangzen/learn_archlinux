# Research: sources/base-system/bluez/doc/org.bluez.Agent.rst

## Purpose
Defines `org.bluez.Agent1` callback contract for user interaction during pairing/auth flows.

## Important symbols/config
- Core callbacks: `RequestPinCode`, `DisplayPinCode`, `RequestPasskey`, `DisplayPasskey`, `RequestConfirmation`, `RequestAuthorization`, `AuthorizeService`, `Cancel`, `Release`.
- Error responses use `org.bluez.Error.Rejected`/`Canceled` for user denial or cancellation.
- Service side is app-owned unique bus name/path.

## Dependencies and relations
- Registered through `AgentManager1`.
- Consumed by `Device1.Pair` and inbound authorization sequences.

## Integration role
Human approval/input bridge between bluetoothd security procedures and UI/agent apps.

## Risks and edge cases
- Missing/slow replies can stall pairing state machine.
- UI assumptions about passkey formatting (always six digits when displayed) must be respected.

## Study notes
- Implement agent callbacks as non-blocking with clear timeout and cancel behavior.
