# Research: sources/arch-packaging/packages/openssh/ssh-agent.service

## Purpose
User-level systemd service unit for running `ssh-agent` in foreground mode.

## Important symbols/config
- Guard: `ConditionEnvironment=!SSH_AGENT_PID` avoids duplicate agent when already present.
- `Requires=ssh-agent.socket` ties service lifecycle to socket activation endpoint.
- `ExecStart=/usr/bin/ssh-agent -D` and `Type=simple`.
- `SuccessExitStatus=2` treats a specific non-zero exit as expected.
- Install hint: `Also=ssh-agent.socket`.

## Dependencies
Depends on corresponding `ssh-agent.socket` and user systemd instance.

## Integration role
Provides standardized agent startup path for desktop/session environments using systemd user units.

## Risks
- Requires `SSH_AUTH_SOCK` environment mapping to `%t/ssh-agent.socket` for client usability.
- Existing custom agent startup scripts may conflict.

## Study notes
Comment explicitly documents required `SSH_AUTH_SOCK` path contract.
