# Research: sources/arch-packaging/packages/gnupg/keyboxd@.socket

## Purpose
Templated keyboxd socket for per-homedir instance activation.

## Important Symbols/Config
- Guards: `ConditionPathExists=%f`, `ConditionPathIsReadWrite=%f`.
- `ListenStream=%f/S.keyboxd`
- `FileDescriptorName=std`, `SocketMode=0600`.

## Dependencies
- Matching templated keyboxd service.

## Integration Role
Routes keyboxd IPC inside chosen gnupg homedir while preserving activation model.

## Risks
- Invalid `%f` paths prevent service activation.

## Study Notes
- Completes full unit/socket matrix for default and templated keyboxd deployment.
