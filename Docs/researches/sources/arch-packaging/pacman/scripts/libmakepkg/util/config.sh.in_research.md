# Research: `config.sh.in`

## Purpose
Loads `makepkg.conf` and related override files while preserving key environment variable precedence for caller overrides.

## Important Symbols / Config
- `source_makepkg_config([override_conf])`:
  - Sources main config (`@sysconfdir@/makepkg.conf` default).
  - Sources drop-ins from `makepkg.conf.d/*.conf`.
  - Loads user override config from `${XDG_CONFIG_HOME:-$HOME/.config}/pacman/makepkg.conf` or `$HOME/.makepkg.conf` only when using default system config path.
  - Exits with `E_CONFIG_ERROR` if base config unreadable.
- `load_makepkg_config([override_conf])`:
  - Preserves selected env vars (`PKGDEST`, `SRCDEST`, `PKGEXT`, `CARCH`, etc.) by capturing/restoring assignments.
  - Marks `BUILDENV` and `OPTIONS` readonly after sourcing config.

## Dependencies
- Sources `util/error.sh` (`E_CONFIG_ERROR`).
- Sources `util/message.sh` (`error`, `plainerr`).
- Sources `util/util.sh` (`source_safe`).

## Integration Role
Central configuration bootstrap for makepkg utility stack; establishes deterministic precedence between system config, config fragments, user overrides, and process env overrides.

## Risks
- Uses `eval` to restore environment declarations; correctness depends on trusted shell-escaped values produced internally.
- Any syntax/runtime error in sourced conf snippets can terminate processing via `source_safe`.

## Study Notes
- User config is intentionally ignored when an explicit config path override is provided.
- Drop-in directory loading is lexicographic by shell glob expansion.
