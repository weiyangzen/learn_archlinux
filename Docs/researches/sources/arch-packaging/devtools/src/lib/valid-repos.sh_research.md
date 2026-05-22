# Research: sources/arch-packaging/devtools/src/lib/valid-repos.sh

## Purpose
Defines valid official and build-target repository names.

## Important symbols/config
- `DEVTOOLS_VALID_REPOS`: includes stable, staging/testing, and unstable repos (`core`, `extra`, `multilib`, `gnome-unstable`, `kde-unstable` families).
- `DEVTOOLS_VALID_BUILDREPOS`: build-eligible subset (excludes stable `core`, includes `extra`).

## Dependencies
- Consumed by repo/release/build option validators.

## Integration role
Static guardrail for repository-target arguments.

## Risks
- Hardcoded lists require maintenance when repository policy changes.

## Study notes
`release.sh` directly checks `DEVTOOLS_VALID_REPOS` when `--repo` is provided.
