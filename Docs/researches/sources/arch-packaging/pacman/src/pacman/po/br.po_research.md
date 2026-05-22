# Research: `sources/arch-packaging/pacman/src/pacman/po/br.po`

## Purpose
Breton (`br`) GNU gettext catalog for the `pacman` CLI. It localizes runtime status lines, prompts, errors, and help text emitted by `src/pacman/*.c`.

## Important symbols and configuration
- File type: PO text catalog (UTF-8), 51,241 bytes, 2,019 lines.
- Header fields:
  - `Language: br`
  - `Plural-Forms: nplurals=5; ...`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
- Entry profile:
  - Active translatable entries: 359 (`msgid != ""`)
  - Plural entries: 8, all with slots `msgstr[0..4]` matching `nplurals=5`
  - `c-format` flagged entries: 359
  - Fuzzy entries: 0
  - Untranslated entries (`msgstr ""`): 73
- Source reference hotspots (`#:`):
  - `src/pacman/pacman.c` (91)
  - `src/pacman/util.c` (55)
  - `src/pacman/callback.c` (48)
  - `src/pacman/sync.c` (46)

## Dependencies
- GNU gettext workflow (`xgettext`/`msgmerge`/`msgfmt`) for extraction, merge, and MO compilation.
- pacman source string keys; msgids are coupled to C source literals and format specifiers.
- Locale runtime selection (`LANG`/`LC_MESSAGES`) to activate this catalog.

## Integration role
- One locale unit in pacman i18n set under `src/pacman/po`.
- At build/install, this PO is compiled to a Breton MO and loaded via gettext when users run pacman in Breton locale.
- Covers transaction lifecycle text, dependency/conflict messaging, config parse errors, and network/download status.

## Risks
- Coverage gap: 73 untranslated strings, including conflict prompts, key import prompts, checksum diagnostics, and download/update lines. Breton users will see fallback English for these paths.
- All entries are `c-format`; placeholder integrity must remain exact (`%s`, `%d`, ordering) to avoid runtime formatting issues.
- `PO-Revision-Date` remains `2010-11-29`; operational freshness must be inferred from translator metadata, not that field.

## Study notes
- Highest-value improvement is filling untranslated entries in `callback.c`, `check.c`, and `conf.c` referenced strings.
- Run `msgfmt --check --statistics br.po` during updates to catch format or plural issues early.
- Keep Breton 5-form plural logic intact when editing any pluralized entries.
