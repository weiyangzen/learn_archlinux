# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/makedepends.sh.in

- Purpose: Lints `makedepends` entries (package-name grammar and optional version constraints).
- Important symbols/config: `lint_makedepends`; extglob parser and `check_fullpkgver` validation chain.
- Dependencies: `fullpkgver.sh`, `pkgname.sh`, `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Validates build-time dependency metadata before package build orchestration.
- Risks: Same parsing assumptions as `depends/checkdepends`; unusual operator/value combinations rely on downstream validators for final rejection.
- Study notes: Uses merged split attributes so both shared and per-package declarations are checked in one pass.
