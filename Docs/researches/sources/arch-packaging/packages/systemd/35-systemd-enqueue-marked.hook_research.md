# Research: sources/arch-packaging/packages/systemd/35-systemd-enqueue-marked.hook

## Purpose
ALPM hook to enqueue restarts for services marked `needs-restart` during upgrade.

## Important symbols/config
- Trigger: upgrade of `usr/lib/systemd/system/*`.
- Action: `systemd-hook enqueue-marked` PostTransaction.

## Dependencies
- Requires marker properties set earlier (e.g., by `systemd.install`) and `systemctl enqueue-marked` support.

## Integration role
- Defers disruptive restarts into controlled post-transaction processing.

## Risks
- If markers are missing or command unavailable, restart intent may be dropped.

## Study notes
- Complements marker assignment logic in `systemd.install` (`Markers=needs-restart`).
