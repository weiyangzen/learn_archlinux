# Research: sources/arch-packaging/packages/gnupg/gpg-agent.socket

## Purpose
Primary gpg-agent socket activation endpoint.

## Important Symbols/Config
- `ListenStream=%t/gnupg/S.gpg-agent`
- `FileDescriptorName=std`
- restrictive modes `0600` and `0700` directory.

## Dependencies
- `gpg-agent.service` and systemd user socket activation.

## Integration Role
Default local agent IPC channel for signing/decryption operations.

## Risks
- FD naming mismatch can break supervised service behavior.

## Study Notes
- `FileDescriptorName=std` mirrors gnupg expected supervised fd labels.
