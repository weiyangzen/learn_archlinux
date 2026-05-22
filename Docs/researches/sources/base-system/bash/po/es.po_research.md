# Research: `sources/base-system/bash/po/es.po`

## Purpose
Spanish (`es`) GNU gettext PO catalog for Bash user-facing diagnostics, builtins help text, usage strings, and runtime warnings/errors. It localizes shell behavior without changing execution semantics.

## Important symbols/config
- Header metadata:
  - `Project-Id-Version: GNU bash 5.3-rc2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2025-06-03 20:06+0200`
  - `Language: es`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `Content-Type: text/plain; charset=UTF-8`
- Translation structure:
  - 613 `msgid` entries including header; 612 active translatable entries.
  - 612 `msgstr` entries; no empty non-header `msgstr` found.
  - 1 pluralized entry (`msgid_plural` with `msgstr[0]`/`msgstr[1]`).
  - 246 `#, c-format` entries (format placeholders must stay compatible).
  - 13 obsolete entries (`#~ msgid` blocks) retained as history.
- High-reference source domains (by `#:` markers) include `builtins.c`, `siglist.c`, `variables.c`, `builtins/common.c`, `jobs.c`, `subst.c`, `parse.y`, `expr.c`, `shell.c`.

## Dependencies
- GNU gettext tooling and PO grammar (`msgid`, `msgstr`, plural forms, flags, references).
- Bash source message keys generated from C and `.def` files.
- Build/install locale pipeline that compiles `.po` into `.gmo/.mo` for runtime lookup.

## Integration role
- Feeds Bash internationalization in Spanish locale environments (`LANG=es*` / `LC_MESSAGES`).
- Couples strongly to exact English `msgid` strings emitted by Bash code paths.
- Includes both short diagnostics and long builtin help paragraphs, so it affects CLI UX, docs-at-runtime, and supportability for Spanish-speaking users.

## Risks
- `c-format` entries can break runtime formatting if placeholder order/types diverge.
- Stale translations can lag new upstream strings when POT changes.
- Obsolete (`#~`) blocks can confuse maintenance if accidentally revived.
- Locale-sensitive phrasing differences may alter user interpretation of safety-critical warnings.

## Study notes
- File is mature and comprehensive (no fuzzy flags detected; complete active translations in current snapshot).
- Translation style is consistent with Bash terminology (`orden interna`, `matriz`, `especificación`, etc.).
- Verification run (`msgfmt --check --statistics`) reports `612 translated messages`, indicating catalog consistency for the active entries.
