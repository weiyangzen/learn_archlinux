# Research: sources/base-system/bash/locale.c

## Purpose
Manages locale initialization and runtime locale-variable updates, translation helpers for `$"..."`, and locale-sensitive lexer blank-character table updates.

## Important symbols and configuration
- Global locale state: `locale_utf8locale`, `locale_mb_cur_max`, `locale_shiftstates`, `singlequote_translations`.
- Locale setup/update API:
  - `set_default_locale`, `set_default_locale_vars`, `set_default_lang`
  - `set_locale_var`, `set_lang`, `get_locale_var`
- Internal reset path: `reset_locale_vars()` enforces POSIX precedence (`LC_ALL` > `LC_*` > `LANG`).
- Translation path (`TRANSLATABLE_STRINGS`): `localetrans`, `locale_expand`, `mk_msgstr` with optional translatable-string dump modes.
- Lexer coupling: `locale_setblanks()` rewrites `sh_syntaxtab` blank/break bits based on current locale and UTF-8 checks.
- Decimal point utility: `locale_decpoint()`.

## Dependencies
- libc locale APIs (`setlocale`, `localeconv`, `nl_langinfo`), gettext domain binding, shell var access, lexer table globals from syntax subsystem.

## Integration role
Bridges environment variable assignment and parser/runtime behavior (character classification, multibyte handling, translated strings).

## Risks and study notes
- Runtime locale mutation has parser-visible effects; incorrect update ordering can desynchronize syntax tables and multibyte state.
- UTF-8 blank handling workaround is platform-sensitive (explicitly guarding macOS-style misclassification).
