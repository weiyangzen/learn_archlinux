# Research: sources/arch-packaging/packages/gnupg/0013-ssh-agent-emulation-under-systemd-inject-SSH_AUTH_SO.patch

## Purpose
Extend sample `gpg-agent-ssh.socket` unit to set/unset `SSH_AUTH_SOCK` in systemd user environment based on ssh-agent support status.

## Important Symbols/Config
- Adds `ExecStartPost` to set environment variable via `systemctl --user set-environment` if `enable-ssh-support` is active.
- Adds `ExecStopPre` to `unset-environment SSH_AUTH_SOCK`.
- Includes comment coupling path in `ListenStream` and injected variable value.

## Dependencies
- systemd user manager environment API.
- `gpgconf --list-options gpg-agent` output parsing with `awk`.

## Integration Role
Improves session-wide discoverability of active SSH auth socket when using gpg-agent emulation.

## Risks
- Shell/awk parsing brittleness if `gpgconf` output format changes.
- Environment mutation side effects for users with custom ssh-agent setups.

## Study Notes
- Patch only touches sample unit templates; packaging-level units may or may not include same logic.
