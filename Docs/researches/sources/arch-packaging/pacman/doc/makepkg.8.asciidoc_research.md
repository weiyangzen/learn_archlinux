# Research: `sources/arch-packaging/pacman/doc/makepkg.8.asciidoc`

## Purpose
Primary CLI manual for `makepkg`, defining build pipeline behavior, command options, reproducibility behavior, environment overrides, and error codes.

## Important Symbols / Config
- Workflow options: source verification, extraction control, build/check toggles, packaging/signing/install
- Dependency controls: `--syncdeps`, `--nodeps`, `--rmdeps`
- Output controls: `--packagelist`, `--printsrcinfo`, `--log`, `--nocolor`
- Reproducibility note: `SOURCE_DATE_EPOCH` handling
- Extensive env overrides: `MAKEPKG_CONF`, `PKGDEST`, `SRCDEST`, `BUILDDIR`, `PACMAN`, `GPGKEY`, `BUILDTOOL`, `BUILDTOOLVER`, etc.
- Explicit exit code map (`0`..`17`)

## Dependencies
- Strongly tied to `PKGBUILD(5)`, `makepkg.conf(5)`, and `pacman(8)` behavior.

## Integration Role
Operational contract for builders, CI jobs, and packaging automation that drive package artifact creation.

## Risks
- Option interactions are complex (`--noextract`, `--nobuild`, `--repackage`, signing flags).
- Running without locale normalization may complicate shared debugging (`LC_ALL=C` recommendation).

## Study Notes
- Exit code table is useful for robust scripting around makepkg failures.
