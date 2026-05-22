# Research: sources/arch-packaging/aurweb/doc/maintenance.txt

## Purpose
Comprehensive maintenance playbook: component overview, upgrade procedure, scheduled jobs, and administrative controls for aurweb production operation.

## Important Symbols / Config
- Components documented:
- Git/SSH interface (`doc/git-interface.txt`)
- Web interface
- RPC interface
- Upgrade safety controls:
- `enable-maintenance` and `maintenance-exceptions` in `/etc/aurweb/config`.
- Validate `conf/config.defaults` vs deployed config each release.
- Reinstall steps after upgrades:
- `python3 setup.py install`
- `make install` in `po/`
- Scheduled scripts:
- `aurweb-aurblup`, `aurweb-votereminder`, `aurweb-popupdate`, `aurweb-pkgmaint`, deprecated `aurweb-mkpkglists`, `aurweb-usermaint`, `aurweb-git-archive --spec ...`.
- Example cron cadence every 5 minutes for archive/spec jobs and 2h/12h windows for maintenance tasks.
- Advanced controls:
- `AUR_OVERWRITE` for privileged non-fast-forward pushes.
- RPC ratelimit settings: `request_limit`, `window_length`; data in `ApiRateLimit` table.
- `PackageBlacklist` and `Bans` tables as DBA-controlled policy levers.

## Dependencies
- Web server + SQL DB + Python modules + Git; optional APCu/memcached.
- Cron/system scheduler and Poetry-installed CLI scripts.
- Tight coupling to DB tables used by moderation, rate-limit, and package policy logic.

## Integration Role
- Central operator reference tying application updates, backend jobs, and abuse-control mechanisms into a coherent maintenance lifecycle.
- Links legacy and newer archive generation pipelines.

## Risks
- Skipping maintenance mode during schema upgrades can produce partial outages or data inconsistencies.
- Deprecated `aurweb-mkpkglists` still in sample cron may create confusion during migration.
- Heavy cron jobs every 5 minutes can cause resource contention if host sizing is insufficient.
- DBA-only tables (`PackageBlacklist`, `Bans`) require careful governance to avoid opaque moderation failures.

## Study Notes
- This document is the best cross-component operational map; useful for incident runbooks and release checklists.
