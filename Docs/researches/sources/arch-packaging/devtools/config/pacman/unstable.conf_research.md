# Research: sources/arch-packaging/devtools/config/pacman/unstable.conf

## Purpose
Minimal unstable desktop profile that tracks only `gnome-unstable` and `kde-unstable` repositories.

## Important symbols/config
- `Architecture = auto`.
- Enabled repos: `gnome-unstable`, `kde-unstable` only.
- Does not include `core`, `extra`, or multilib repositories directly.
- Retains default signature rules and operational flags.

## Dependencies
- Mirrorlist definitions for both unstable desktop repositories.
- Proper pacman keyring/signature trust chain.
- Practical use generally assumes base packages are already present in the target root.

## Integration role
Specialized overlay profile for focused unstable desktop package testing rather than full-system provisioning.

## Risks
- Fresh environments may fail dependency resolution due to missing base repos.
- Unstable feeds are high-churn and can produce frequent breakage.

## Study notes
This is intentionally narrow compared with `universe.conf`; it isolates desktop-unstable overlays.
