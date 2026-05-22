# Research: sources/base-system/bluez/doc/org.bluez.Bearer.BREDR.rst

## Purpose
Defines experimental bearer-specific BR/EDR connection control via `org.bluez.Bearer.BREDR1`.

## Important symbols/config
- Methods: `Connect()`, `Disconnect()`.
- Signal: `Disconnected(reason, message)` with reason taxonomy (`Timeout`, `Local`, `Remote`, etc.).
- Properties: `Adapter`, `Paired`, `Bonded`, `Connected`.

## Dependencies and relations
- Complements `Device1` high-level connect semantics with explicit bearer targeting.

## Integration role
Fine-grained BR/EDR bearer orchestration and diagnostics.

## Risks and edge cases
- Disconnect can terminate ACL even when profile disconnects fail.
- For non-trusted devices, disconnect changes future incoming connection behavior.

## Study notes
- Use reason codes for reconnection policies rather than generic disconnect handling.
