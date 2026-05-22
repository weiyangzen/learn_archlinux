# Research: sources/arch-packaging/packages/kmod/depmod.hook

## Purpose
Pacman ALPM hook that triggers module dependency refresh after module tree changes.

## Important symbols/config
- Trigger section:
  - `Type = Path`
  - `Operation = Install|Upgrade|Remove`
  - `Target = usr/lib/modules/*/`
  - Exclusion target: `!usr/lib/modules/*/?*` (avoids deeper path noise)
- Action section:
  - Post-transaction execution
  - `Exec = /usr/share/libalpm/scripts/depmod`
  - `NeedsTargets` passes matched paths to script stdin

## Dependencies
Requires ALPM hook support and the installed script at `/usr/share/libalpm/scripts/depmod`.

## Integration role
Bridges package transactions with `depmod` regeneration/cleanup logic in `depmod.script`.

## Risks
- Target pattern mistakes can under-trigger or over-trigger depmod runs.
- Missing script or wrong path breaks post-transaction maintenance.

## Study notes
The hook is event wiring; behavior details are in the script it invokes.
