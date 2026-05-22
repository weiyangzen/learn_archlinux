# Research: `sources/arch-packaging/pacman/src/pacman/util.c`

## Purpose
Implements pacman’s core CLI utility layer: transaction setup/teardown, repo validity checks, text/table rendering, package target summaries, optional dependency presentation, interactive selection prompts, terminal cursor handling, and colored/log-masked message formatting.

## Important Symbols and Behavior
- Transaction and repo handling:
- `trans_init()`, `trans_release()`, `trans_init_error()` wrap ALPM transaction lifecycle and lock errors.
- `needs_root()` encodes root privilege requirements per operation/flags.
- `check_syncdbs()` validates configured sync DBs; `sync_syncdbs()` runs db update with force level.
- Terminal and layout:
- `getcols()` + `columns_cache_reset()` cache terminal width with `COLUMNS` env fallback and default `80`.
- `indentprint()` performs width-aware wrapping for multibyte text.
- `console_cursor_*` functions manage ANSI cursor visibility/movement and line erasure.
- String/list/table formatting:
- `strreplace()` replaces all token occurrences via collected match list.
- `string_length()` computes display width and strips ANSI color sequences for alignment.
- Table pipeline: `table_cell_t`, `table_calc_widths()`, `table_display()`, `table_print_line()`, `table_free()`.
- Transaction display:
- `display_targets()` builds `pm_target_t` list from ALPM add/remove sets.
- `_display_targets()` renders verbose table or wrapped list and total size summaries.
- `create_verbose_row()`/`create_verbose_header()` populate per-package details.
- Package print formatting (`--print-format`):
- `print_packages()` expands placeholders like `%n`, `%v`, `%l`, `%D`, `%O`, etc.
- `pkg_get_location()` resolves cache path / server URL / local fallback by package origin.
- Optional deps and selection UX:
- `display_optdepends()`, `display_new_optdepends()` annotate `[installed]`/`[pending]`.
- `select_display()`, `select_question()`, `multiselect_question()` provide interactive package choice parsing.
- Prompt/logging wrappers:
- `yesno()`/`noyes()` use localized matching through `mbscasecmp()`.
- `pm_printf()`, `pm_vfprintf()`, `pm_asprintf()`, `pm_sprintf()`, `pm_vasprintf()` enforce logmask and colorized prefixes.
- Misc utilities:
- `rmrf()` recursive delete helper.
- `humanize_size()` converts bytes to IEC units and avoids negative zero display.
- `resolve_path()` wraps `realpath()` and reports option-scoped errors.

## Dependencies
- System interfaces: `ioctl`, `stat`, `dirent`, `unistd`, `termios` (optional), `wchar`/`wctype`.
- ALPM APIs for packages, databases, signatures, transactions, and list utilities.
- Pacman globals from `conf.h` (`config`) and callback integration (`multibar_move_completed_up`).

## Integration Role
- Central utility backbone invoked by command execution paths across sync/upgrade/remove/query.
- Converts ALPM model data into user-facing output while honoring locale, color settings, and non-interactive flags (`noconfirm`, `print`, logmask).
- Ensures consistent prompting and status messaging for both TTY and redirected output contexts.

## Risks and Caveats
- Global `config` dependency is pervasive, making behavior context-heavy and harder to unit-test.
- `rmrf()` uses recursive traversal and stack recursion depth may be risky on deep trees.
- Interactive parsing is robust but complex; malformed multiselect ranges or localization edge cases can still regress UX.
- Table rendering depends on terminal width + multibyte calculations; ANSI/Unicode edge cases may still misalign on some terminals.
- `resolve_path()` error format string appears to include an extra leading quote in output text.

## Study Notes
- Read flow in this order: transaction setup (`trans_*`) -> target construction (`display_targets`) -> rendering helpers (`table_*`, `list_display*`, `indentprint`).
- For CLI UX changes, validate behavior in both TTY and piped modes (notably prompt output on `stderr`).
- For performance/safety work, focus on repeated string allocations in `print_packages()` and recursion in `rmrf()`.
