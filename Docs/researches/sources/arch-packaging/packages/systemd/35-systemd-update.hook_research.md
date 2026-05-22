# Research: sources/arch-packaging/packages/systemd/35-systemd-update.hook

## Purpose
ALPM hook to arm `ConditionNeedsUpdate` via timestamp touch after filesystem changes.

## Important symbols/config
- Broad trigger target `usr/` on install/upgrade/remove.
- Action calls `systemd-hook update`, which runs `touch -c /usr`.

## Dependencies
- Depends on helper script only; no systemd-live guard for this operation.

## Integration role
- Signals update state for services using `ConditionNeedsUpdate=` semantics.

## Risks
- Very broad trigger can fire frequently; behavior is lightweight but global.

## Study notes
- `touch -c` avoids file creation, only updates existing `/usr` timestamp.
