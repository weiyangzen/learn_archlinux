# Research: sources/arch-packaging/packages/systemd/30-systemd-daemon-reload-system.hook

## Purpose
ALPM hook to reload system manager unit metadata when system unit files change.

## Important symbols/config
- Trigger on `usr/lib/systemd/system/*` for install/upgrade/remove.
- Runs `systemd-hook daemon-reload-system` in PostTransaction.

## Dependencies
- Requires live systemd PID1 and `systemctl --system daemon-reload`.

## Integration role
- Makes new or changed system units visible without reboot.

## Risks
- If skipped/fails, unit changes are not recognized until manual daemon-reload.

## Study notes
- Named `30-*` to occur after content-generation hooks (`20/25` series).
