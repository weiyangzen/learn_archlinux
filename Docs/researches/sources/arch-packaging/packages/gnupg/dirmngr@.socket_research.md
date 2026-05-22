# Research: sources/arch-packaging/packages/gnupg/dirmngr@.socket

## Purpose
Templated socket for `dirmngr` per explicit homedir path.

## Important Symbols/Config
- Preconditions: `ConditionPathExists=%f`, `ConditionPathIsReadWrite=%f`.
- `ListenStream=%f/S.dirmngr`
- `SocketMode=0600`

## Dependencies
- Instance parameter resolution `%f` and paired `@` service.

## Integration Role
Binds socket directly inside selected gnupg home, enabling profile-specific daemon autostart.

## Risks
- Homedir writeability checks can block launch in read-only contexts.

## Study Notes
- Strong guardrails reduce accidental socket creation in invalid paths.
