# Research: sources/arch-packaging/packages/systemd/25-systemd-catalog.hook

## Purpose
ALPM hook to rebuild journal message catalog when catalog entries change.

## Important symbols/config
- Trigger path: `usr/lib/systemd/catalog/*` for install/upgrade/remove.
- PostTransaction action: `systemd-hook catalog`.

## Dependencies
- Delegates to `journalctl --update-catalog` through helper script.

## Integration role
- Keeps `journalctl` message catalog translations/descriptions current.

## Risks
- On failure, logs still work but message catalog enrichment may be stale.

## Study notes
- Includes `Remove` operation because catalog cleanup also requires refresh.
