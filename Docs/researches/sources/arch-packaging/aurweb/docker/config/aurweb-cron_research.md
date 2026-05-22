# Research: sources/arch-packaging/aurweb/docker/config/aurweb-cron

## Purpose
Defines scheduled maintenance/refresh jobs for an `aurweb` containerized deployment via cron. It centralizes periodic background tasks that keep package metadata, user/package maintenance state, popularity counters, and vote reminders up to date.

## Important Symbols And Config
- `AUR_CONFIG='/aurweb/conf/config'`: environment variable passed to cron job shells so `aurweb-*` commands resolve runtime configuration.
- `*/5 * * * * aurweb-mkpkglists --extended`: rebuilds package list artifacts every 5 minutes.
- `*/2 * * * * aurweb-aurblup`: updates AUR backend state every 2 minutes.
- `*/2 * * * * aurweb-pkgmaint`: package maintenance task every 2 minutes.
- `*/2 * * * * aurweb-usermaint`: user maintenance task every 2 minutes.
- `*/2 * * * * aurweb-popupdate`: popularity/statistics update every 2 minutes.
- `*/12 * * * * aurweb-votereminder`: vote reminder notifications every 12 minutes.

## Dependencies
- Cron daemon loading this file as a crontab fragment.
- Executables available in container PATH: `aurweb-mkpkglists`, `aurweb-aurblup`, `aurweb-pkgmaint`, `aurweb-usermaint`, `aurweb-popupdate`, `aurweb-votereminder`.
- Valid config file at `/aurweb/conf/config`.

## Integration Role
Acts as the operational heartbeat for non-request background processing in the Dockerized aurweb stack. The web/API layer depends on these jobs to keep indexes and derived data current.

## Risks
- High cadence (`*/2`) can create load spikes if jobs overlap or runtime exceeds interval.
- Failures are not handled inline here (no retries/backoff/alerting in this file).
- Hardcoded config path couples schedule file to container filesystem layout.

## Study Notes
- This file is intentionally minimal and delegates logic to `aurweb-*` commands.
- Any migration to systemd timers/Kubernetes CronJobs must preserve relative frequencies and idempotency assumptions.
