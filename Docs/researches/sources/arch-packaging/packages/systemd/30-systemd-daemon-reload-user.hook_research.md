# Research: sources/arch-packaging/packages/systemd/30-systemd-daemon-reload-user.hook

## Purpose
ALPM hook to reload user manager instances when user unit files change.

## Important symbols/config
- Trigger path `usr/lib/systemd/user/*` for install/upgrade/remove.
- PostTransaction action: `systemd-hook daemon-reload-user`.

## Dependencies
- Helper script calls `systemctl reload 'user@*.service'` and requires live systemd environment.

## Integration role
- Propagates unit metadata updates to running user managers.

## Risks
- User services may continue with stale definitions if reload does not execute.

## Study notes
- Uses broad wildcard reload rather than per-user targeting.
