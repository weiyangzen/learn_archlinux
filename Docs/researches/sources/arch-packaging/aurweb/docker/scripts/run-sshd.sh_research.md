# Research: `sources/arch-packaging/aurweb/docker/scripts/run-sshd.sh`

## Purpose
Launches OpenSSH daemon in foreground mode on non-default port `2222` for container access/debug workflows.

## Important symbols and config
- `exec /usr/sbin/sshd -e -p 2222 -D`
- `-e`: log to stderr (container-friendly logging).
- `-D`: do not daemonize.

## Dependencies
- External command: `/usr/sbin/sshd`.
- Valid sshd host keys and base config in container image.

## Integration role
- Auxiliary service runner for interactive access, troubleshooting, or automation inside aurweb container environments.

## Risks
- SSH exposure increases attack surface if network controls/credentials are weak.
- Script does not enforce auth hardening; relies on external sshd config and orchestrator security.

## Study notes
- Minimal entrypoint; all policy is externalized to sshd configuration and deployment networking.
