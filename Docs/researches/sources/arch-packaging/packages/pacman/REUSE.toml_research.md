# Research: sources/arch-packaging/packages/pacman/REUSE.toml

## Purpose
REUSE compliance mapping file assigning SPDX copyright and license metadata to packaging files.

## Important Symbols / Config
- `version = 1`.
- Annotation block 1 applies `0BSD` + `Arch Linux contributors` to broad file globs and named configs (`PKGBUILD`, `.SRCINFO`, `makepkg.conf`, etc.).
- Annotation block 2 applies `GPL-2.0-or-later` + `pacman contributors` specifically to `0001-libalpm-invalidate-curl-data-in-child.patch`.

## Dependencies
- Consumed by REUSE lint/compliance tools.
- Must match files present in repository and their effective licensing.

## Integration Role
Supports automated license auditing and keeps mixed-license packaging assets explicit.

## Risks
- New files not covered by glob/path rules can create compliance gaps.
- Wrong SPDX mapping can misrepresent patch provenance.

## Study Notes
- Clear separation between packaging glue (0BSD) and upstream code patch (GPL-2.0-or-later).
