# Research: sources/arch-packaging/devtools/src/lib/util/term.sh

## Purpose
Terminal UX utility layer for cursor control, multi-line erase, animated spinner rendering with status-file handoff, and simple yes/no prompting.

## Important Symbols / Config
- `DEVTOOLS_INCLUDE_UTIL_TERM_SH`: include guard.
- Exported constants:
  - Icon: `PKGCTL_TERM_ICON_CONFIDENTIAL`.
  - Spinner names: `PKGCTL_TERM_SPINNER_*` and array `PKGCTL_TERM_SPINNER_TYPES`.
- Cursor/line primitives: `term_cursor_hide/show/up`, `term_carriage_return`, `term_erase_line`, `term_erase_lines(lines)`.
- Spinner control:
  - `_pkgctl_spinner_type`, `term_spinner_set_type(type)`.
  - `term_spinner_start(status_dir)`: background renderer, replaces `%spinner%` placeholder, tracks `status/next/drawn` files, random spinner selection support.
  - `term_spinner_stop(status_dir)`: kills spinner process, clears last frame, restores cursor.
- `prompt(message)`: `(y/N)` input gate returning success only for explicit yes variants.

## Dependencies
- External binaries: `tput`, `ps`, `mv`, `cat`, `awk`, `sleep`, `kill`, `seq`, `read` (builtin).
- No internal library sourcing in this file.

## Integration Role
Supplies shared terminal behavior for interactive pkgctl/devtools commands, enabling dynamic progress display while long-running operations update status atomically through files.

## Risks
- Unicode spinner glyphs may render poorly on limited terminals/locales.
- Spinner lifecycle depends on parent PID polling and file-move conventions; edge cases can leave stale status files or hidden cursor if interrupted unexpectedly.
- Uses global `_pkgctl_spinner_pid`; concurrent spinner users in same shell can conflict.

## Study Notes
- Animation frames are buffered and erased line-count-aware, allowing multi-line status templates.
- Random spinner mode improves UX variety but can complicate snapshot-based output tests.
