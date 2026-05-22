# Research: sources/arch-packaging/devtools/config/pacman/multilib-staging.conf

## Purpose
Comprehensive staged/testing/stable profile including 32-bit multilib staged/testing/stable repositories.

## Important symbols/config
- `Architecture = auto`.
- Core/extra chain: `core-staging`, `core-testing`, `core`, `extra-staging`, `extra-testing`, `extra`.
- Multilib chain: `multilib-staging`, `multilib-testing`, `multilib`.
- Maintains required signatures and chroot-friendly output defaults.

## Dependencies
- Mirrorlist coverage for all core/extra/multilib staged and testing repos.
- Working pacman keyring.
- x86_64 environment where multilib is relevant.

## Integration role
Key config for validating 32-bit dependency impacts while packages are still in staging/testing.

## Risks
- Largest dependency surface in this group; high chance of sync conflicts and partial-upgrade hazards.
- Multilib adds cross-arch complexity and extra rebuild pressure.

## Study notes
This is effectively the "maximal pre-release" profile across core, extra, and multilib.
