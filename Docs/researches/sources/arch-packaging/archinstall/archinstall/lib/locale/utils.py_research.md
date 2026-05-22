# Research: `sources/arch-packaging/archinstall/archinstall/lib/locale/utils.py`

## Purpose
Provides core locale/keymap/timezone utility functions used by Archinstall for discovery, validation, and runtime keyboard layout changes. This module is the system-command and filesystem-facing backend for locale workflows.

## Important Symbols / Configuration
- Discovery functions:
  - `list_keyboard_languages()` via `localectl --no-pager list-keymaps`
  - `list_x11_keyboard_languages()` via `localectl --no-pager list-x11-keymap-layouts`
  - `list_timezones()` via `timedatectl --no-pager list-timezones`
  - `list_locales()` reads `/usr/share/i18n/SUPPORTED`, excluding literal `C.UTF-8 UTF-8`
  - `list_console_fonts()` scans `/usr/share/kbd/consolefonts/*.gz`, strips extension, sorts result; cached with `@lru_cache`
- Validation:
  - `verify_keyboard_layout(layout)` and `verify_x11_keyboard_layout(layout)` perform case-insensitive membership checks.
- State/query:
  - `get_kb_layout()` parses `localectl --no-pager status`, extracts `VC Keymap`, verifies it, otherwise returns empty string.
- Mutation:
  - `set_kb_layout(locale)`:
    - Short-circuits to `True` when not running from ISO (`running_from_iso() == False`) to avoid host changes.
    - Validates requested layout and runs `localectl set-keymap <locale>`.
    - Returns `False` for invalid/blank input; raises `ServiceException` on command failure.
- Command environment:
  - Command calls set `SYSTEMD_COLORS=0` for stable parse-friendly output.

## Dependencies
- Internal:
  - `SysCommand` (command execution)
  - `ServiceException`, `SysCallError` (error modeling)
  - `error` logger
  - `running_from_iso` runtime context check
- Standard library:
  - `functools.lru_cache`
  - `pathlib.Path`
- External system tools/files:
  - `localectl`, `timedatectl`
  - `/usr/share/i18n/SUPPORTED`
  - `/usr/share/kbd/consolefonts`

## Integration Role
- Supplies authoritative locale datasets and validation used by TUI selectors (`locale_menu.py`) and other installer logic.
- Encapsulates privileged/system-specific interactions behind project abstractions (`SysCommand`, typed exceptions).
- Enforces safety boundary between ISO installer runtime and host runtime for keymap mutation.

## Risks
- Platform coupling:
  - Hard dependency on systemd tools and Arch filesystem layout; behavior may degrade on non-standard environments.
- Parsing fragility:
  - `get_kb_layout()` depends on exact `'VC Keymap: '` substring and simple `split(': ')[1]` parsing.
- Silent fallback:
  - `get_kb_layout()` catches broad `Exception` and returns `''`, which avoids crashes but hides root-cause diagnostics.
- Input validation cost:
  - `verify_*` functions linearly scan full lists each call; acceptable at current scale but not optimized.
- Shell argument handling:
  - `set_kb_layout` interpolates `locale` into command string; upstream validation reduces risk, but command construction remains string-based.

## Study Notes
- `list_console_fonts()` caching is useful for repeated menu access in one process, reducing filesystem scans.
- The host-mode short-circuit in `set_kb_layout()` is a key behavioral rule: installer config may change while host keyboard state remains untouched outside ISO mode.
