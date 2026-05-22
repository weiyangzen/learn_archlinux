# Research: sources/arch-packaging/packages/gnupg/REUSE.toml

## Purpose
SPDX/REUSE attribution map declaring copyright and license metadata per file classes.

## Important Symbols/Config
- Packaging/admin files (`PKGBUILD`, `.SRCINFO`, units, sockets, install hooks, etc.) mapped to `0BSD` + `Arch Linux contributors`.
- Patch set, `keyboxd.8`, and beta-warning patch mapped to `GPL-2.0-or-later` + `freepg/gnupg contributors`.

## Dependencies
- REUSE tooling for license linting.
- Accurate file pattern coverage.

## Integration Role
Prevents license ambiguity for mixed-origin files in the package directory.

## Risks
- Missing future files from path patterns can cause compliance drift.
- Imported patch provenance changes require updates here.

## Study Notes
- Explains why directory has both permissive packaging license and GPL patch/manpage artifacts.
