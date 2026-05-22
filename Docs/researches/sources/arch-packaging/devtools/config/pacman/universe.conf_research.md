# Research: sources/arch-packaging/devtools/config/pacman/universe.conf

## Purpose
Unified "all channels" profile that combines unstable desktop feeds, staged/testing/stable core+extra, and full multilib stacks.

## Important symbols/config
- `Architecture = auto`.
- Repo priority sequence: `gnome-unstable`, `kde-unstable`, `core-staging`, `core-testing`, `core`, `extra-staging`, `extra-testing`, `extra`, `multilib-staging`, `multilib-testing`, `multilib`.
- Keeps common signature enforcement and download controls.

## Dependencies
- Mirrorlist must provide every listed repository.
- Pacman keyring bootstrapped with Arch keys.
- Consistent mirror sync is critical due to broad repo mix.

## Integration role
Catch-all research/QA profile for integration testing across nearly every pre-release channel.

## Risks
- Maximum precedence complexity; easiest profile to hit dependency conflicts or unexpected package selection.
- Unstable desktop feeds can override downstream stack versions broadly.

## Study notes
Most expansive config in this set; useful for broad integration tests, unsuitable for production stability.
