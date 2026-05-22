# Research: `sources/arch-packaging/pacman/src/pacman/po/cs.po`

## Purpose
Czech (`cs`) gettext catalog for pacman CLI internationalization. It translates operational output across package management flows.

## Important symbols and configuration
- File type: PO text catalog (UTF-8), 55,888 bytes, 2,045 lines.
- Header fields:
  - `Language: cs`
  - `Plural-Forms: nplurals=4; ...`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Last-Translator: Jiří Podhorný ... 2023-2025`
- Entry profile:
  - Active translatable entries: 359
  - Plural entries: 8, all with slots `msgstr[0..3]` matching `nplurals=4`
  - `c-format` flagged entries: 359
  - Fuzzy entries: 0
  - Untranslated entries: 0
- Source mapping concentration:
  - `src/pacman/pacman.c` (91)
  - `src/pacman/util.c` (55)
  - `src/pacman/callback.c` (48)
  - `src/pacman/sync.c` (46)

## Dependencies
- gettext parsing/merge/compile pipeline.
- Tight linkage to pacman C source references and format-string contracts.
- Build/install i18n step that emits Czech MO catalogs.

## Integration role
- Full-coverage Czech locale in pacman’s multilingual CLI layer.
- Localizes installation/upgrade callbacks, conflict checks, signature prompts, config warnings, and sync output.
- Helps maintain parity with upstream `pacman.pot` for one Slavic plural-logic profile.

## Risks
- High format-string density (`c-format` on all active entries) increases regression risk from small textual edits.
- Complex Czech plural expression should not be normalized casually; slot indices and grammar rules must stay aligned.
- As with peer files, `PO-Revision-Date` is historical and does not reflect active update cadence.

## Study notes
- Good reference for 4-form plural handling when validating other locales.
- Keep source references intact when rebasing against new POT, as they assist targeted translator workflows.
- Recommended check command: `msgfmt --check --statistics cs.po`.
