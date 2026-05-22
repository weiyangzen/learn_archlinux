# Research: sources/arch-packaging/mkinitcpio/Makefile

## Purpose
Compatibility wrapper and release helper now that meson is primary build system.

## Important symbols/config
- `all/prepare/install/check/shellcheck/coverage` print meson guidance instead of performing legacy make builds.
- `clean` removes `build` and dist artifacts.
- `dist` runs `meson setup` + `meson dist`, copies tarball.
- `upload` scp’s release artifacts to Arch infra path.

## Dependencies
- Uses `tools/dist.sh get-version`, meson, gpg, scp.

## Integration role
- Provides familiar entrypoints for maintainers while delegating real build/test to meson.

## Risks
- Mixed artifact extensions and dual tooling could confuse automation expecting old make behavior.
- `upload` is environment-specific and high-impact.

## Study notes
- Changelog confirms meson migration; this file intentionally preserves transitional UX.
