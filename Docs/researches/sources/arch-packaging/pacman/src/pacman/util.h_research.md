# Research: `sources/arch-packaging/pacman/src/pacman/util.h`

## Purpose
This header defines the public utility surface for pacman CLI internals. It centralizes transaction helpers, terminal/display helpers, user-prompt functions, path resolution, and pacman-specific formatted logging wrappers.

## Important Symbols and Config Contracts
- `pm_target_t`: transaction display model containing `remove`, `install`, and `is_explicit` markers.
- I18n macros:
- `_()` and `_n()` map to gettext/ngettext when `ENABLE_NLS` is enabled.
- Fallback returns raw string literals when NLS is disabled.
- Cursor control constants:
- `CURSOR_HIDE_ANSICODE`, `CURSOR_SHOW_ANSICODE` used by interactive UI/status rendering.
- Transaction lifecycle API:
- `trans_init()`, `trans_release()`, `trans_init_error()`.
- Sync DB/privilege helpers:
- `needs_root()`, `check_syncdbs()`, `sync_syncdbs()`.
- Display/format API:
- `humanize_size()`, `list_display*()`, `signature_display()`, `display_targets()`, `print_packages()`.
- Prompt/input API:
- `yesno()`, `noyes()`, `select_question()`, `multiselect_question()`, `safe_fgets_stdin()`.
- Logging/format wrappers:
- `pm_printf()`, `pm_vfprintf()`, `pm_asprintf()`, `pm_sprintf()`, `pm_vasprintf()`.

## Dependencies
- Standard C headers: allocation, variadics, string.
- `alpm_list.h` and ALPM domain types (`alpm_pkg_t`, `alpm_siglist_t`, `alpm_loglevel_t`).
- Local dependency `util-common.h` for shared utilities/macros used by implementations.

## Integration Role
- Serves as the bridge between command modules and common utility logic in `util.c`.
- Exposes all user-facing formatting/prompt APIs used by operational flows (sync/remove/upgrade/query).
- Encodes compile-time behavior for localization and printf-format checking attributes.

## Risks and Caveats
- Header mixes unrelated concerns (transactions, terminal control, logging, string/path utilities), increasing coupling and broad rebuild impact.
- NLS fallback casts string literals to non-const `char *`; callers must avoid mutation assumptions.
- Broadly exposed API surface makes refactors difficult without cross-module changes.

## Study Notes
- Start with `pm_target_t`, transaction APIs, and logging wrappers to understand control flow from operation handlers to user output.
- The format attributes on variadic functions are important for compiler diagnostics; preserve during refactors.
- Compare with `util.c` to distinguish externally used functions from internal-only helpers.
