# Research: sources/arch-packaging/devtools/config/pacman/gnome-unstable.conf

## Purpose
Profile for GNOME pre-release validation layered over testing+stable core/extra repositories.

## Important symbols/config
- `Architecture = auto`.
- Highest-priority repo: `gnome-unstable`.
- Follow-on repos: `core-testing`, `core`, `extra-testing`, `extra`.
- Standard signature and download execution defaults remain unchanged.

## Dependencies
- Mirrorlist must expose `gnome-unstable` in addition to testing/stable channels.
- Pacman keyring and trusted signatures.

## Integration role
Used by maintainers/testers who need GNOME stack updates before they enter broader repositories.

## Risks
- GNOME-specific unstable packages can outrank/testing/stable dependencies and trigger ABI/UI regressions.
- Fast-moving desktop stack may break dependent packages and tooling.

## Study notes
Channel layering mirrors `kde-unstable.conf`, but focuses on GNOME feed precedence.
