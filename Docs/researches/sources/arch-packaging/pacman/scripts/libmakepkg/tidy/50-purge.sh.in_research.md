# Research: sources/arch-packaging/pacman/scripts/libmakepkg/tidy/50-purge.sh.in

## Purpose
Implements configurable file purging through `tidy_purge`, removing user-specified unwanted files from package staging.

## Important symbols and config
- Guard variable: `LIBMAKEPKG_TIDY_PURGE_SH`.
- Imports `message.sh` and `option.sh` from `MAKEPKG_LIBRARY`.
- Registers:
  - `packaging_options+=('purge')`
  - `tidy_remove+=('tidy_purge')`
- Core function `tidy_purge()`:
  - Runs when `check_option "purge" "y"` and `PURGE_TARGETS` has values.
  - For each target:
    - If target has no slash, applies filename-based purge via `find . ! -type d -name "${pt}" -exec rm -f -- '{}' +`.
    - If target contains `/`, executes direct path delete `rm -f ${pt}`.

## Dependencies
- makepkg variables: `PURGE_TARGETS`, option arrays.
- Standard tools: `find`, `rm`.

## Integration role
Mid-pipeline (`50-`) policy-driven cleanup hook. It allows packager/site configuration to enforce extra removals without editing core script logic.

## Risks
- `rm -f ${pt}` uses unquoted expansion; spaces/globs in configured paths can misbehave.
- Pattern branch can remove more files than intended if target names are too generic.
- No dry-run or audit output of removed paths.

## Study notes
- Distinguishes basename patterns vs explicit paths by slash presence, a compact but brittle heuristic.
- Default option check is `"y"`, so purge logic is designed to be enabled unless packager disables it.
