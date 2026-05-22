# Research: sources/base-system/btrfs-progs/tests/check-setup.sh

## Purpose
Quick prerequisite scanner across `*-tests` directories by grepping `check_global_prereq` usage inside test scripts.

## Important symbols/config
- Iterates test dirs and extracts tokens from lines containing `check_global_prereq`.
- Uses `type -p` to verify command presence.
- Skips literal token `check_global_prereq`.

## Dependencies
- `find`, `grep`, `sort`, shell builtins.

## Integration role
Lightweight environment sanity check before running full suites.

## Risks
- Parsing is textual, so complex shell formatting or indirect calls may be missed.
- Reports missing commands but does not fail hard or validate versions.

## Study notes
- Complements runtime checks in `common` but is less authoritative than actual execution paths.
