# Research: sources/arch-packaging/packages/openssh/ssh-agent.socket

## Purpose
User-level systemd socket unit exposing OpenSSH agent socket endpoint.

## Important symbols/config
- Guard: `ConditionEnvironment=!SSH_AGENT_PID`.
- `ListenStream=%t/ssh-agent.socket` places socket in user runtime dir.
- `RemoveOnStop=yes` cleans stale socket file.
- Enabled by `WantedBy=sockets.target`.

## Dependencies
Consumed by `ssh-agent.service` and clients pointing `SSH_AUTH_SOCK` at this path.

## Integration role
Enables socket-activated SSH agent behavior and stable socket location for user sessions.

## Risks
- If environment variables point elsewhere, clients cannot find the managed agent.
- Race/conflict possible with other agent managers creating different sockets.

## Study notes
Service/socket pair is intentionally minimal and conditionally disabled when an external agent PID exists.
