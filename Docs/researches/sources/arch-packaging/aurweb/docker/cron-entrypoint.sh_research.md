# Research: sources/arch-packaging/aurweb/docker/cron-entrypoint.sh

## Purpose
Prepares cron container state for aurweb scheduled jobs, including DB config, aurblup mirror sync settings, mkpkglists archive outputs, and cron table installation.

## Important Symbols / Config
- DB pre-setup: `NO_INITDB=1 /docker/mariadb-init-entrypoint.sh`.
- Aurblup:
  - `AURBLUP_DIR="/aurweb/aurblup/"`
  - `sync-dbs='core extra multilib core-testing extra-testing multilib-testing'`
  - server URL format `https://mirrors.kernel.org/archlinux/%s/os/x86_64`
- Mkpkglists archive base: `ARCHIVE_DIR='/var/lib/aurweb/archives'` with multiple output files (`packages.gz`, `packages-meta-v1.json.gz`, etc.).
- Cron install: `/docker/config/aurweb-cron` copied to `/etc/cron.d/aurweb-cron`, mode `0644`, loaded via `crontab`.
- Lock recovery: removes `/aurweb/aurblup/db.lck`.

## Dependencies
- `aurweb-config` CLI, cron daemon environment, and mariadb socket-based connectivity assumptions.
- Writable directories for aurblup database and archive outputs.

## Integration Role
Enables periodic repository metadata maintenance and package list publication for the broader aurweb stack.

## Risks
- Hardcoded mirror and DB list may drift from desired mirror policy.
- Blind lockfile deletion can hide underlying interrupted sync issues.
- Cron file copy assumes correct external config artifact at `/docker/config/aurweb-cron`.

## Study Notes
- Uses `NO_INITDB=1` to avoid schema initialization while still enforcing runtime DB config.
