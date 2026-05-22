# Research: sources/arch-packaging/packages/gnupg/gpg-agent@.socket

## Purpose
Templated base socket for homedir-specific gpg-agent instances.

## Important Symbols/Config
- `ConditionPathExists=%f`, `ConditionPathIsReadWrite=%f`
- `ListenStream=%f/S.gpg-agent`
- `FileDescriptorName=std`, `SocketMode=0600`

## Dependencies
- Matching `gpg-agent@.service`.

## Integration Role
Routes standard agent IPC to specific key home directory instance.

## Risks
- Wrong `%f` mapping causes inaccessible or duplicate sockets.

## Study Notes
- Condition checks prevent launching against missing/unwritable homes.
