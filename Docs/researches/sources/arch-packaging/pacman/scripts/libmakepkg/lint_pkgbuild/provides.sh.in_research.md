# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/provides.sh.in

- Purpose: Lints `provides` entries with package-name checks and optional `=version` validation.
- Important symbols/config: `lint_provides`; explicitly rejects `<`/`>` comparators, allows only name or `name=version`.
- Dependencies: `fullpkgver.sh`, `pkgname.sh`, `util/pkgbuild.sh`, `util/message.sh`.
- Integration role: Keeps virtual-provide metadata aligned with pacman grammar.
- Risks: Comparator rejection is hard-coded; any future syntax extension would require this module change.
- Study notes: Continues loop after comparator rejection to avoid misleading secondary parse failures.
