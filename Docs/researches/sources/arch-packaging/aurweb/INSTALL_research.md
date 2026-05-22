# Research: sources/arch-packaging/aurweb/INSTALL

## Purpose
Provides bare-metal deployment instructions for a full aurweb installation (web, DB, git/ssh, optional cache/services).

## Important symbols/config
- Nginx examples for FastAPI proxying, cgit integration, and smart HTTP git backend.
- Required packages include git/cgit/openssh/uwsgi/python-poetry/devtools/reuse.
- System setup covers `aur` user, service/cron configuration, DB initialization, bare git repo hooks, sshd `AuthorizedKeysCommand` integration.
- Optional Redis cache and systemd `aurweb.service` usage.

## Dependencies
- Depends on config files in `conf/`, scripts in `examples/`, docs in `doc/git-interface.txt`.
- External services: MariaDB, nginx, sshd, cronie, optionally Redis/fcgiwrap.

## Integration role
Operational runbook for production-like, non-container deployments.

## Risks
- Multi-service manual setup is error-prone; misconfigurations in proxy headers, sshd hooks, or git hook wiring can break auth/push flows.
- Instructions mix optional and required components; operators must tailor carefully.

## Study notes
Best read alongside `TESTING` to separate developer quick-start from full-service deployment requirements.
