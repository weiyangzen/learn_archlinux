# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/checkdepends.sh.in

- Purpose: Lints `checkdepends` entries (name validity and optional version constraints).
- Important symbols/config: `lint_checkdepends`; parses with extglob (`name=${entry%%@(<|>|=|>=|<=)*}`) and validates with `lint_one_pkgname`/`check_fullpkgver`.
- Dependencies: `fullpkgver.sh`, `pkgname.sh`, `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Ensures test dependency metadata is parser-safe and version grammar compliant.
- Risks: Depends on temporary `shopt -s extglob`; script restores previous state, but any early non-local exit would risk shell-option leakage.
- Study notes: Uses `get_pkgbuild_all_split_attributes` so global and split-package declarations are linted together.
