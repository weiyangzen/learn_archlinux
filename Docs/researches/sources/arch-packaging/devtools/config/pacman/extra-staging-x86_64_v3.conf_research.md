# Research: sources/arch-packaging/devtools/config/pacman/extra-staging-x86_64_v3.conf

## Purpose
v3-first staged profile for validating `extra-staging` content with full core/extra staged dependency coverage.

## Important symbols/config
- `Architecture = x86_64_v3 x86_64`.
- Repo order includes all staged/testing/stable core and extra channels.
- Integrity/performance defaults align with other devtools pacman profiles.

## Dependencies
- Mirrorlist plus mirrors carrying `core-staging`, `core-testing`, `extra-staging`, `extra-testing`.
- Proper pacman keyring setup.

## Integration role
Supports pre-release package builds where extra packages depend on staged core and staged extra content.

## Risks
- Very broad pre-release dependency graph increases breakage probability.
- v3 bias may reduce compatibility coverage for baseline x86_64.

## Study notes
Repository layout is equivalent to `core-staging-x86_64_v3.conf`; naming indicates extra-focused workflow intent.
