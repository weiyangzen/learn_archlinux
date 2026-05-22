# Research: `sources/arch-packaging/pacman/src/pacman/po/ca.po`

## Purpose
Catalan (`ca`) gettext catalog for pacman CLI messages. It provides full localization coverage for user-facing command output and prompts.

## Important symbols and configuration
- File type: PO text catalog (UTF-8), 55,624 bytes, 2,065 lines.
- Header fields:
  - `Language: ca`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Last-Translator: Davidmp ... 2015-2019,2021,2023-2025`
- Entry profile:
  - Active translatable entries: 359
  - Plural entries: 8, all with slots `msgstr[0..1]` matching `nplurals=2`
  - `c-format` flagged entries: 359
  - Fuzzy entries: 0
  - Untranslated entries: 0
- Source reference hotspots mirror pacman command surface:
  - `src/pacman/pacman.c` (91)
  - `src/pacman/util.c` (55)
  - `src/pacman/callback.c` (48)
  - `src/pacman/sync.c` (46)

## Dependencies
- gettext toolchain for POT sync and MO output.
- Direct dependency on pacman source msgids and format placeholders.
- Transifex-style collaborative update flow implied by translator/team metadata.

## Integration role
- Production locale for Catalan users in pacman distribution.
- Participates in transaction, package, config, and networking message localization at runtime.
- Serves as a near-complete reference locale for translation quality within this PO subset.

## Risks
- No coverage gaps detected, but `c-format` saturation means accidental placeholder edits are high impact.
- `PO-Revision-Date` is static/legacy (`2010-11-29`) and not a reliable freshness signal.
- Any upstream msgid churn in pacman C files can introduce silent drift until msgmerge/update is performed.

## Study notes
- Use this file as a baseline when evaluating incomplete locales (`br`, `da`) for missing strings.
- Preserve `%` specifier semantics and punctuation because many strings map to script-parsed CLI output.
- Validate with `msgfmt --check --statistics ca.po` in translation update cycles.
