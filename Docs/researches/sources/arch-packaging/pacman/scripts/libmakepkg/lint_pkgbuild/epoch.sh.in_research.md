# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/epoch.sh.in

- Purpose: Provides epoch integer validation and top-level lint for `epoch`.
- Important symbols/config: `check_epoch`, `lint_epoch`; accepts optional `type` for contextual error text.
- Dependencies: `util/message.sh` only.
- Integration role: Reused by `fullpkgver.sh` to validate embedded `epoch:` prefixes in dependency/version strings.
- Risks: Regex allows empty string in shell pattern form if called incorrectly; direct `lint_epoch` passes current `epoch` variable and relies on higher-level defaults.
- Study notes: The function is intentionally minimal and composable for both PKGBUILD vars and inline version expressions.
