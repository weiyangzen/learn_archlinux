# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgrel.sh.in

- Purpose: Validates `pkgrel` format and non-empty requirement.
- Important symbols/config: `check_pkgrel`, `lint_pkgrel`; accepted pattern is `integer` or `integer.integer`.
- Dependencies: `util/message.sh`.
- Integration role: Direct lint for global `pkgrel` and helper for composite version checking in `fullpkgver.sh`.
- Risks: Pattern matching depends on extglob semantics in shell environment; callers typically run in makepkg-controlled bash context.
- Study notes: Error text includes optional context (`type`) so same checker can report array-specific violations.
