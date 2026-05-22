# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/pkgver.sh.in

- Purpose: Validates `pkgver` string constraints.
- Important symbols/config: `check_pkgver`, `lint_pkgver`; disallows empty values, whitespace, `/`, `:`, `-`, and non-ASCII characters.
- Dependencies: `util/message.sh`.
- Integration role: Base version validator for both global PKGBUILD variable and parsed dependency/provide versions via `fullpkgver.sh`.
- Risks: Hyphen disallowance is strict by design; tooling that receives upstream versions with hyphens must transform versions in `pkgver()`.
- Study notes: Combines lexical restrictions with explicit ASCII policy for reproducible parser behavior.
