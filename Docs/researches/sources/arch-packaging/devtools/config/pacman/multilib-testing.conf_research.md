# Research: sources/arch-packaging/devtools/config/pacman/multilib-testing.conf

## Purpose
Testing-tier multilib profile without staging repos, for 64-bit and 32-bit package interaction checks.

## Important symbols/config
- `Architecture = auto`.
- Core/extra repos: `core-testing`, `core`, `extra-testing`, `extra`.
- Multilib repos: `multilib-testing`, `multilib`.
- Same baseline signature and download settings as sibling configs.

## Dependencies
- Mirrorlist endpoints for testing/stable core/extra/multilib.
- Initialized keyring and signed repo data.

## Integration role
Used after staging, when testing channel validation still needs multilib compatibility coverage.

## Risks
- Testing feeds can break i686 consumer packages unexpectedly.
- Cross-repo version skew may produce temporary dependency mismatches.

## Study notes
Middle-ground profile between `multilib-staging.conf` and stable `multilib.conf`.
