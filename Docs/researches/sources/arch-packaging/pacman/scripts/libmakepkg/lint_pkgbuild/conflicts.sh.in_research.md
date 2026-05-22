# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/conflicts.sh.in

- Purpose: Validates `conflicts` array entries for package-name syntax and full-version grammar.
- Important symbols/config: `lint_conflicts`; extglob-based name/operator/version split; `lint_one_pkgname`, `check_fullpkgver`.
- Dependencies: `fullpkgver.sh`, `pkgname.sh`, `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Protects conflict metadata correctness before final package metadata emission.
- Risks: Same extglob sensitivity as other dependency linters; malformed operator patterns can still trigger generic errors rather than targeted guidance.
- Study notes: Accepts comparator operators and delegates actual EVR grammar checks to shared validator (`check_fullpkgver`).
