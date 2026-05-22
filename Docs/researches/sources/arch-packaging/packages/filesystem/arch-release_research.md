# Research: sources/arch-packaging/packages/filesystem/arch-release

## Purpose
Release marker file installed as `/etc/arch-release` and factory copy.

## Important symbols/config
- File is 1 byte (newline-only placeholder).

## Dependencies
- Referenced by `tmpfiles` copy rules and `PKGBUILD` install map.

## Integration role
Presence-based distro marker used by scripts/tools expecting `/etc/arch-release`.

## Risks
- Removing file can break compatibility checks relying on existence.

## Study notes
- Identity details are primarily in `os-release`; this file is intentionally minimal.
