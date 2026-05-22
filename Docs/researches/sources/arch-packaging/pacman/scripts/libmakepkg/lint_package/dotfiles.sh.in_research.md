# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_package/dotfiles.sh.in

## Purpose
Defines a lint check (`check_dotfiles`) that rejects hidden files/directories directly under package root (`$pkgdir/.*`), excluding `.` and `..`.

## Important symbols and config
- `LIBMAKEPKG_LINT_PACKAGE_DOTFILES_SH`: guard against repeated sourcing.
- `MAKEPKG_LIBRARY` defaulting to `@libmakepkgdir@` and sourcing `util/message.sh`.
- `lint_package_functions+=('check_dotfiles')`: adds the check to lint sequence.
- `check_dotfiles()`:
  - Saves current `nullglob` state: `shellopts=$(shopt -p nullglob)`.
  - Enables `nullglob` to avoid literal `.*` when no matches.
  - Iterates root dotfiles and emits `error` per finding.
  - Restores shell option state with `eval "$shellopts"`.
  - Returns `1` if any offending entry exists.

## Dependencies
- Bash `shopt` behavior (`nullglob`) and glob expansion.
- Message utilities from `util/message.sh` (`error`, `gettext`).
- `pkgdir` provided by higher-level makepkg flow.

## Integration role
Acts as a policy enforcement check in package linting; unlike warning-only checks, this one is error-level and contributes a non-zero return, enabling lint failure behavior.

## Risks and edge cases
- Only checks top-level package root dotfiles, not nested hidden files.
- Emits full matched path; if `pkgdir` is long this can reduce output readability.
- Correct shell option restoration depends on trusted `shopt -p` output and `eval`.

## Study notes
- This module is careful about shell hygiene by preserving and restoring option state.
- Error string includes quoted path, helping identify exact offending filesystem object.
