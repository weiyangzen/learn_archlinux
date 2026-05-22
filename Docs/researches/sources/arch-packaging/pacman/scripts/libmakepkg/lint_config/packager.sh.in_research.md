# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_config/packager.sh.in

## Purpose
Checks `PACKAGER` formatting to align with pacman expectations for parsing maintainer email addresses (used by WKD lookup flows).

## Important Symbols / Config
- Include guard: `LIBMAKEPKG_LINT_CONFIG_PACKAGER_SH`
- Registry hook: `lint_config_functions+=('lint_packager')`
- Validator: `lint_packager()`
- Accepted forms:
  - Exact `Unknown Packager`
  - Regex match `^([^<>]+ )?<[^<>]*>$` (name optional; angle-bracket email required)

## Dependencies
- Sources `"$MAKEPKG_LIBRARY/util/message.sh"` for `warning` and `gettext`.
- Consumes scalar `PACKAGER` from config context.

## Integration Role
Applies non-fatal policy linting for maintainer identity metadata so downstream pacman tooling can extract email consistently.

## Risks
- Emits `warning` instead of `error`; invalid format may proceed and fail later in workflows that expect parseable emails.
- Regex is permissive for content inside `<...>` and does not validate email syntax strictly.
- File header comment says `source_date_epoch.sh` (copy/paste mismatch), which can mislead maintainers.

## Study Notes
- Design choice favors compatibility and guidance over hard blocking.
