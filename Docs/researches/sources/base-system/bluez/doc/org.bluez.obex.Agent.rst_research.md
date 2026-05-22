# File Research: sources/base-system/bluez/doc/org.bluez.obex.Agent.rst

## Purpose
Defines `org.bluez.obex.Agent1` callback interface for OBEX object-push authorization.

## Important Symbols / Config
- Methods: `Release`, `AuthorizePush(transfer)`, `Cancel`.
- `AuthorizePush` returns destination path or directory for storing incoming object.
- Error model: `org.bluez.obex.Error.Rejected`, `Canceled`.

## Dependencies
- Transfer object follows `org.bluez.obex.Transfer1` schema.
- Lifecycle managed by `obexd` and `AgentManager1`.

## Integration Role
Security/UX gate for accepting or rejecting pushed files.

## Risks
- Path selection must be sanitized to avoid unsafe write targets.
- Async request cancellation must be handled to avoid stale prompts.

## Study Notes
- Default filename can be read from transfer `Filename` and overridden in authorization response.
