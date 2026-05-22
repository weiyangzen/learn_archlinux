# File Research: sources/base-system/bluez/doc/org.bluez.obex.Transfer.rst

## Purpose
Specifies shared `org.bluez.obex.Transfer1` lifecycle/status interface used by all asynchronous OBEX data operations.

## Important Symbols / Config
- Control methods: `Cancel`, `Suspend`, `Resume`.
- Status state machine: `queued`, `active`, `suspended`, `complete`, `error`.
- Metadata properties: `Session`, `Name`, `Type`, `Time`, `Size`, `Transferred`, `Filename`.

## Dependencies
- Returned by OPP/FTP/PBAP/MAP/BIP operations across OBEX APIs.
- `Filename` may be modified by agent authorization callback.

## Integration Role
Central progress and cancellation abstraction for OBEX transfers.

## Risks
- Not all controls valid in all states (`NotInProgress` on queued).
- Callers must poll/subscribe property changes; method return alone is insufficient for success.

## Study Notes
- Implement consistent transfer watcher utility to reuse across profile-specific clients.
