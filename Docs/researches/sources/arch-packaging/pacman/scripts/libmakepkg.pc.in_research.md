# Research: sources/arch-packaging/pacman/scripts/libmakepkg.pc.in

## Purpose
`pkg-config` template for exposing libmakepkg metadata (location, version, project identity) to downstream consumers.

## Important symbols/config
- `libmakepkgdir=@libmakepkgdir@`: install-time substituted path to libmakepkg shell library.
- Package metadata fields: `Name`, `Description`, `URL`, `Version=@PACKAGE_VERSION@`.

## Dependencies
- Substitutions come from Meson `configure_file()` in `scripts/meson.build`.
- Installed to `DATAROOTDIR/pkgconfig` for `pkg-config` discovery.

## Integration role
- Provides a stable machine-readable interface to discover where `libmakepkg` scripts are installed.
- Supports external tools/scripts that need to integrate with makepkg internals without hardcoding paths.

## Risks
- Wrong `libmakepkgdir` substitution breaks runtime sourcing of makepkg utility modules by consumers.
- Version mismatch can confuse tool compatibility checks.

## Study notes
- Minimal template by design; almost all value is in correct substitution and install path.
