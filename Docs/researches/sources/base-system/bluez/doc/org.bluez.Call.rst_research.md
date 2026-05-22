# Research: sources/base-system/bluez/doc/org.bluez.Call.rst

## Purpose
Documents experimental telephony call object API `org.bluez.Call1` for HFP call state control and metadata.

## Important symbols/config
- Methods: `Answer()`, `Hangup()` with state-sensitive validity.
- Key properties: `LineIdentification`, optional `IncomingLine`, `Name`, `Multiparty`, `State`.
- State enum includes `active`, `held`, `dialing`, `incoming`, `waiting`, `disconnected`, etc.

## Dependencies and relations
- Exposed under per-device telephony subtree.
- Used by `bluetoothctl-telephony`.
- Behavior is constrained by GSM 27.007/HFP semantics.

## Integration role
Per-call control endpoint for telephony UX layers.

## Risks and edge cases
- Held/waiting/multiparty release semantics vary by implementation/vendor extensions.
- UI must handle cases where selective call release is not possible.

## Study notes
- Gate actions by current `State` and surface network/stack constraints clearly to users.
