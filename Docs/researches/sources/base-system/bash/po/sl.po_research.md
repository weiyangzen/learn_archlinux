# Research: `sources/base-system/bash/po/sl.po`

## Purpose
Slovenian GNU gettext PO catalog for Bash user-facing strings (errors, builtin help text, runtime diagnostics, signal names, usage banners). It is source translation data consumed by gettext tooling.

## Important Symbols / Config
- File type: UTF-8 gettext `.po` text catalog.
- Size / shape: 207,017 bytes, 6,111 lines.
- Header highlights:
  - `Project-Id-Version: bash-4.2`
  - `POT-Creation-Date: 2025-04-22 09:37-0400`
  - `PO-Revision-Date: 2013-03-09 20:21+0100`
  - `Language: sl`
  - `Plural-Forms: nplurals=4; plural=(n%100==1 ? 1 : n%100==2 ? 2 : n%100==3 || n%100==4 ? 3 : 0);`
- Coverage indicators observed in file:
  - `#, fuzzy` markers: 147
  - Empty `msgstr ""` entries: 142
  - Plural entries (`msgid_plural`): 1
  - Obsolete entries (`#~`): 70
- References span many Bash subsystems via source-location comments (e.g., `builtins/*.def`, `parse.y`, `execute_cmd.c`, `subst.c`, `jobs.c`, `variables.c`).

## Dependencies
- GNU gettext workflow (`msgfmt`, `msgmerge`, `xgettext`) for compile/merge/update.
- Bash source message ids must remain stable enough for translation matching.
- Locale runtime (`LANG/LC_*`) controls activation at execution.

## Integration Role
- Primary translation source for Slovenian locale in Bash.
- Typically compiled into binary MO/GMO artifacts during build or packaging.
- Integrated alongside other locale catalogs under `sources/base-system/bash/po/`.

## Risks
- Header mismatch risk: `Project-Id-Version` is very old relative to recent POT timestamp, implying long-lived catalog drift.
- Translation quality risk: high fuzzy and empty counts indicate incomplete or uncertain localization coverage.
- Behavioral/documentation drift risk: builtin help strings changed over time; stale translations can mislead users.
- Maintenance noise risk: many obsolete entries suggest repeated upstream msgid churn without full cleanup.

## Study Notes
- To assess effective runtime completeness, compile and inspect MO stats after `msgfmt --statistics`.
- Prioritize non-help critical diagnostics first (execution/parsing/error paths) when reducing fuzzy/empty entries.
- Compare with upstream latest POT and run `msgmerge` to evaluate newly introduced or removed keys.
