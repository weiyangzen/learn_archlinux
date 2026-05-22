# Research: `sources/arch-packaging/aurweb/docker/scripts/run-cron.sh`

## Purpose
Performs scheduled aurweb maintenance tasks once at startup, logs successful runs, then launches `crond` in foreground/proc mode.

## Important symbols and config
- `cd /aurweb`: assumes repository/application root mount.
- `aurweb-aurblup` and `aurweb-mkpkglists --extended`: two maintenance commands run sequentially.
- Success-only logging pattern:
  - `echo "[$(date -u)] executed aurblup" >> /var/log/aurblup.log`
  - `echo "[$(date -u)] executed mkpkglists" >> /var/log/mkpkglists.log`
- `exec /usr/bin/crond -nx proc`: no-daemon mode with logging suitable for containers.

## Dependencies
- External commands: `aurweb-aurblup`, `aurweb-mkpkglists`, `crond`, `date`.
- Writable log paths under `/var/log`.
- Valid runtime data/config for aurweb maintenance commands.

## Integration role
- Acts as background scheduler container entrypoint for package list/blocklist upkeep.
- Complements web/API services by maintaining derived data and external state freshness.

## Risks
- Script does not use strict mode; intermediate command failures do not abort automatically.
- `$?` checks after each maintenance command only log success; failures are silent unless stderr is captured elsewhere.
- Writes logs without rotation logic in-script.

## Study notes
- Startup task execution before `crond` suggests immediate consistency update on container boot, not just periodic cron cadence.
